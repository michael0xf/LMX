# Memory, errors and options

Memory, errors and options — the libxml2 library.

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\xml`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L107329) | XML parsing, creation and editing, XPath queries and document validation. |

<a id="purpose-utilities"></a>
## Memory, errors and options

Dictionaries intern names, hash tables associate keys with data, and error handlers deliver diagnostics. Release objects through the API that created them.

### Interned names

| Arguments | Meaning and use |
| --- | --- |
| `dict`, `name`, `len`, `sub`, `prefix`, `str`, `limit` | An interned-string dictionary, a name/length and optional prefix. Sub supplies the parent dictionary for a new child; limit bounds memory usage. |

- [`document\xml\xmlDictCleanup`](../../docs/core_catalog/bindings/document.lm2#L116915)

  Cleanup function

  **Call shape [`xmlDictCleanup`](../../docs/core_catalog/bindings/document.lm2#L116915):**

  ```lm2
  document\xml\libxml2\xmlDictCleanup()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: This function is a no-op. Call #xmlCleanupParser
  to free global state but see the warnings there. #xmlCleanupParser
  should be only called once at program exit. In most cases, you don't
  have call cleanup functions at all.

  </details>

  **C implementation:** [dict.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=en#line-109)

  Source: [dict.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=en#line-102) · [dict.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=en#line-75) · [LMX adapter: document.lm2:116874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116874)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_77bac484c83577c8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDictCreate`](../../docs/core_catalog/bindings/document.lm2#L117081)

  Constructor and destructor.

  **Result:** the newly created dictionary, or NULL if an error occurred.

  **Call shape [`xmlDictCreate`](../../docs/core_catalog/bindings/document.lm2#L117081):**

  ```lm2
  document\xml\libxml2\xmlDictCreate()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create a new dictionary

  </details>

  **C implementation:** [dict.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=en#line-264)

  Source: [dict.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=en#line-258) · [dict.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=en#line-37) · [LMX adapter: document.lm2:117074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117074)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4c74524d1eb921fd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDictCreateSub`](../../docs/core_catalog/bindings/document.lm2#L118395)

  Create a new dictionary, inheriting strings from the read-only dictionary `sub`. On lookup, strings are first searched in the new dictionary, then in `sub`, and if not found are created in the new dictionary.

  **Result:** the newly created dictionary, or NULL if an error occurred.

  **Call shape [`xmlDictCreateSub`](../../docs/core_catalog/bindings/document.lm2#L118395):**

  ```lm2
  document\xml\libxml2\xmlDictCreateSub(input_sub)
  ```

  **C implementation:** [dict.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=en#line-297)

  Source: [dict.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=en#line-287) · [dict.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=en#line-48) · [LMX adapter: document.lm2:118387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118387)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0ada64be3e683c12).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDictExists`](../../docs/core_catalog/bindings/document.lm2#L111416)

  Check if a string exists in the dictionary.

  **Result:** the internal copy of the name or NULL if not found.

  **Call shape [`xmlDictExists`](../../docs/core_catalog/bindings/document.lm2#L111416):**

  ```lm2
  document\xml\libxml2\xmlDictExists(input_dict input_name input_len)
  ```

  **C implementation:** [dict.c:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=en#line-869)

  Source: [dict.c:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=en#line-860) · [dict.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=en#line-62) · [LMX adapter: document.lm2:111405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111405)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4344b38b29bf944a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDictFree`](../../docs/core_catalog/bindings/document.lm2#L118383)

  Free the hash `dict` and its contents. The userdata is deallocated with `f` if provided.

  **Call shape [`xmlDictFree`](../../docs/core_catalog/bindings/document.lm2#L118383):**

  ```lm2
  document\xml\libxml2\xmlDictFree(input_dict)
  ```

  **C implementation:** [dict.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=en#line-330)

  Source: [dict.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=en#line-323) · [dict.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=en#line-52) · [LMX adapter: document.lm2:118378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118378)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8eacc44a6dd3ce9d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDictGetUsage`](../../docs/core_catalog/bindings/document.lm2#L118374)

  Get how much memory is used by a dictionary for strings Added in 2.9.0

  **Result:** the amount of strings allocated

  **Call shape [`xmlDictGetUsage`](../../docs/core_catalog/bindings/document.lm2#L118374):**

  ```lm2
  document\xml\libxml2\xmlDictGetUsage(input_dict)
  ```

  **C implementation:** [dict.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=en#line-430)

  Source: [dict.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=en#line-422) · [dict.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=en#line-46) · [LMX adapter: document.lm2:118367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118367)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7808f043e1e507e9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDictLookup`](../../docs/core_catalog/bindings/document.lm2#L111425)

  Lookup of entry in the dictionary.

  **Result:** the interned copy of the string or NULL if a memory allocation
  failed.

  **Call shape [`xmlDictLookup`](../../docs/core_catalog/bindings/document.lm2#L111425):**

  ```lm2
  document\xml\libxml2\xmlDictLookup(input_dict input_name input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Lookup a string and add it to the dictionary if it wasn't found.

  </details>

  **C implementation:** [dict.c:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=en#line-825)

  Source: [dict.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=en#line-815) · [dict.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=en#line-54) · [LMX adapter: document.lm2:111405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111405)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_51bea1f72a3034e7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDictOwns`](../../docs/core_catalog/bindings/document.lm2#L111400)

  check if a string is owned by the dictionary

  **Result:** 1 if true, 0 if false and -1 in case of error
  -1 in case of error

  **Call shape [`xmlDictOwns`](../../docs/core_catalog/bindings/document.lm2#L111400):**

  ```lm2
  document\xml\libxml2\xmlDictOwns(input_dict input_str)
  ```

  **C implementation:** [dict.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=en#line-371)

  Source: [dict.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=en#line-362) · [dict.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=en#line-70) · [LMX adapter: document.lm2:111391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111391)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d9876cd827ac023c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDictQLookup`](../../docs/core_catalog/bindings/document.lm2#L111441)

  Lookup the QName `prefix:name` and add it to the dictionary if it wasn't found.

  **Result:** the interned copy of the string or NULL if a memory allocation
  failed.

  **Call shape [`xmlDictQLookup`](../../docs/core_catalog/bindings/document.lm2#L111441):**

  ```lm2
  document\xml\libxml2\xmlDictQLookup(input_dict input_prefix input_name)
  ```

  **C implementation:** [dict.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=en#line-889)

  Source: [dict.c:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=en#line-878) · [dict.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=en#line-66) · [LMX adapter: document.lm2:111430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111430)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_21f12af44723fda1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDictReference`](../../docs/core_catalog/bindings/document.lm2#L118356)

  Increment the reference counter of a dictionary

  **Result:** 0 in case of success and -1 in case of error

  **Call shape [`xmlDictReference`](../../docs/core_catalog/bindings/document.lm2#L118356):**

  ```lm2
  document\xml\libxml2\xmlDictReference(input_dict)
  ```

  **C implementation:** [dict.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=en#line-315)

  Source: [dict.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=en#line-308) · [dict.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=en#line-50) · [LMX adapter: document.lm2:118349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118349)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ca831124f85d1bcd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDictSetLimit`](../../docs/core_catalog/bindings/document.lm2#L111455)

  Set a size limit for the dictionary Added in 2.9.0

  **Result:** the previous limit of the dictionary or 0

  **Call shape [`xmlDictSetLimit`](../../docs/core_catalog/bindings/document.lm2#L111455):**

  ```lm2
  document\xml\libxml2\xmlDictSetLimit(input_dict input_limit)
  ```

  **C implementation:** [dict.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=en#line-412)

  Source: [dict.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=en#line-403) · [dict.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=en#line-43) · [LMX adapter: document.lm2:111446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111446)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e5d8f7577d5b56b9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDictSize`](../../docs/core_catalog/bindings/document.lm2#L118363)

  Query the number of elements installed in the hash `dict`.

  **Result:** the number of elements in the dictionary or
  -1 in case of error

  **Call shape [`xmlDictSize`](../../docs/core_catalog/bindings/document.lm2#L118363):**

  ```lm2
  document\xml\libxml2\xmlDictSize(input_dict)
  ```

  <a id="worked-capi_dcda9fdfbccfeb9c"></a>
  **LMX example · `xmlDictSize`**

  Compare the result of `xmlDictSize` with a threshold of 16, including the boundary.

  ```lm2
  int: measured := document\xml\libxml2\xmlDictSize(dict)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [dict.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=en#line-395)

  Source: [dict.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=en#line-387) · [dict.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=en#line-73) · [LMX adapter: document.lm2:118349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118349)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_dcda9fdfbccfeb9c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Hash tables

| Arguments | Meaning and use |
| --- | --- |
| `hash`, `name`, `name2`, `userdata`, `name3`, `dealloc`, `data`, `scan` | A hash table with a one-to-three-name key and value. Scan/dealloc/copy defines traversal, value cleanup and copying. |

- [`document\xml\xmlHashAdd`](../../docs/core_catalog/bindings/document.lm2#L112471)

  Add a new entry to the hash table.

  **Result:** 1 on success, 0 if an entry exists and -1 in case of error.

  **Call shape [`xmlHashAdd`](../../docs/core_catalog/bindings/document.lm2#L112471):**

  ```lm2
  document\xml\libxml2\xmlHashAdd(input_hash input_name input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Add a hash table entry. If an entry with this key already exists,
  payload will not be updated and 0 is returned. This return value
  can't be distinguished from out-of-memory errors, so this function
  should be used with care.

  since: 2.13.0

  </details>

  **C implementation:** [hash.c:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-610)

  Source: [hash.c:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-596) · [hash.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=en#line-106) · [LMX adapter: document.lm2:112460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112460)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e98aeac219b9fa05).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashAdd2`](../../docs/core_catalog/bindings/document.lm2#L112550)

  Add a hash table entry with two strings as key.

  **Result:** 1 on success, 0 if an entry exists and -1 in case of error.

  **Call shape [`xmlHashAdd2`](../../docs/core_catalog/bindings/document.lm2#L112550):**

  ```lm2
  document\xml\libxml2\xmlHashAdd2(input_hash input_name input_name2 input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See #xmlHashAdd.

  since: 2.13.0

  </details>

  **C implementation:** [hash.c:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-628)

  Source: [hash.c:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-614) · [hash.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=en#line-123) · [LMX adapter: document.lm2:112537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112537)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e4a686026d4b57ed).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashAdd3`](../../docs/core_catalog/bindings/document.lm2#L112746)

  Add a hash table entry with three strings as key.

  **Result:** 1 on success, 0 if an entry exists and -1 in case of error.

  **Call shape [`xmlHashAdd3`](../../docs/core_catalog/bindings/document.lm2#L112746):**

  ```lm2
  document\xml\libxml2\xmlHashAdd3(input_hash input_name input_name2 input_name3 input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See #xmlHashAdd.

  since: 2.13.0

  </details>

  **C implementation:** [hash.c:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-648)

  Source: [hash.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-633) · [hash.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=en#line-139) · [LMX adapter: document.lm2:112731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112731)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_172df206d7790fe2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashAddEntry`](../../docs/core_catalog/bindings/document.lm2#L112482)

  Add a hash table entry. If an entry with this key already exists, payload will not be updated and -1 is returned. This return value can't be distinguished from out-of-memory errors, so this function should be used with care.

  **Result:** 0 on success and -1 in case of error.

  **Call shape [`xmlHashAddEntry`](../../docs/core_catalog/bindings/document.lm2#L112482):**

  ```lm2
  document\xml\libxml2\xmlHashAddEntry(input_hash input_name input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: This function doesn't allow to distinguish malloc failures from
  existing entries. Use #xmlHashAdd instead.

  </details>

  **C implementation:** [hash.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-669)

  Source: [hash.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-654) · [hash.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=en#line-114) · [LMX adapter: document.lm2:112460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112460)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_574834059f679550).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashAddEntry2`](../../docs/core_catalog/bindings/document.lm2#L112560)

  Add a hash table entry with two strings as key.

  **Result:** 0 on success and -1 in case of error.

  **Call shape [`xmlHashAddEntry2`](../../docs/core_catalog/bindings/document.lm2#L112560):**

  ```lm2
  document\xml\libxml2\xmlHashAddEntry2(input_hash input_name input_name2 input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See #xmlHashAddEntry.

  </details>

  **C implementation:** [hash.c:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-692)

  Source: [hash.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-680) · [hash.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=en#line-128) · [LMX adapter: document.lm2:112537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112537)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5df800638bc2afc4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashAddEntry3`](../../docs/core_catalog/bindings/document.lm2#L112757)

  Add a hash table entry with three strings as key.

  **Result:** 0 on success and -1 in case of error.

  **Call shape [`xmlHashAddEntry3`](../../docs/core_catalog/bindings/document.lm2#L112757):**

  ```lm2
  document\xml\libxml2\xmlHashAddEntry3(input_hash input_name input_name2 input_name3 input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See #xmlHashAddEntry.

  </details>

  **C implementation:** [hash.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-717)

  Source: [hash.c:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-704) · [hash.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=en#line-145) · [LMX adapter: document.lm2:112731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112731)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_341c4269c8e5b101).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashCopy`](../../docs/core_catalog/bindings/document.lm2#L112804)

  **Result:** the new table or NULL if a memory allocation failed.

  **Call shape [`xmlHashCopy`](../../docs/core_catalog/bindings/document.lm2#L112804):**

  ```lm2
  document\xml\libxml2\xmlHashCopy(input_hash input_copy)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Leaks memory in error case.

  Copy the hash table using `copy` to copy payloads.

  </details>

  **C implementation:** [hash.c:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-1161)

  Source: [hash.c:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-1150) · [hash.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=en#line-219) · [LMX adapter: document.lm2:112796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112796)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f1e05033c9bfb69f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashCopySafe`](../../docs/core_catalog/bindings/document.lm2#L112821)

  Helpers.

  **Result:** the new table or NULL if a memory allocation failed.

  **Call shape [`xmlHashCopySafe`](../../docs/core_catalog/bindings/document.lm2#L112821):**

  ```lm2
  document\xml\libxml2\xmlHashCopySafe(input_hash input_copy input_dealloc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.13.0

  </details>

  **C implementation:** [hash.c:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-1110)

  Source: [hash.c:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-1098) · [hash.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=en#line-211) · [LMX adapter: document.lm2:112809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112809)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_771a8c8a7c48a0f2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashCreate`](../../docs/core_catalog/bindings/document.lm2#L108066)

  Constructor and destructor.

  **Result:** the newly created object, or NULL if a memory allocation failed.

  **Call shape [`xmlHashCreate`](../../docs/core_catalog/bindings/document.lm2#L108066):**

  ```lm2
  document\xml\libxml2\xmlHashCreate(input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create a new hash table. Set size to zero if the number of entries
  can't be estimated.

  </details>

  **C implementation:** [hash.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-158)

  Source: [hash.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-150) · [hash.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=en#line-91) · [LMX adapter: document.lm2:108059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108059)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_71fbdccae17b3fd1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashCreateDict`](../../docs/core_catalog/bindings/document.lm2#L108977)

  Create a new hash table backed by a dictionary. This can reduce resource usage considerably if most keys passed to API functions originate from this dictionary.

  **Result:** the newly created object, or NULL if a memory allocation failed.

  **Call shape [`xmlHashCreateDict`](../../docs/core_catalog/bindings/document.lm2#L108977):**

  ```lm2
  document\xml\libxml2\xmlHashCreateDict(input_size input_dict)
  ```

  **C implementation:** [hash.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-205)

  Source: [hash.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-195) · [hash.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=en#line-97) · [LMX adapter: document.lm2:108967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108967)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_92d7f3499865ad62).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashDefaultDeallocator`](../../docs/core_catalog/bindings/document.lm2#L109385)

  **Call shape [`xmlHashDefaultDeallocator`](../../docs/core_catalog/bindings/document.lm2#L109385):**

  ```lm2
  document\xml\libxml2\xmlHashDefaultDeallocator(input_entry input_name)
  ```

  **C implementation:** [hash.c:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-592)

  Source: [hash.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=en#line-103) · [LMX adapter: document.lm2:109379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109379)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6c2a50b0c1ac33f0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashFree`](../../docs/core_catalog/bindings/document.lm2#L112833)

  Free the hash and its contents. The payload is deallocated with `dealloc` if provided.

  **Call shape [`xmlHashFree`](../../docs/core_catalog/bindings/document.lm2#L112833):**

  ```lm2
  document\xml\libxml2\xmlHashFree(input_hash input_dealloc)
  ```

  **C implementation:** [hash.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-224)

  Source: [hash.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-216) · [hash.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=en#line-100) · [LMX adapter: document.lm2:112826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112826)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a5a40e0fe0ef99eb).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashLookup`](../../docs/core_catalog/bindings/document.lm2#L112455)

  Retrieve the payload.

  **Result:** a pointer to the payload or NULL if no entry was found.

  **Call shape [`xmlHashLookup`](../../docs/core_catalog/bindings/document.lm2#L112455):**

  ```lm2
  document\xml\libxml2\xmlHashLookup(input_hash input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Find the entry specified by `key`.

  </details>

  **C implementation:** [hash.c:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-811)

  Source: [hash.c:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-803) · [hash.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=en#line-177) · [LMX adapter: document.lm2:112446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112446)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_95bfb46660a7642e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashLookup2`](../../docs/core_catalog/bindings/document.lm2#L112517)

  Find the payload specified by the (`key`, `key2`) tuple.

  **Result:** a pointer to the payload or NULL if no entry was found.

  **Call shape [`xmlHashLookup2`](../../docs/core_catalog/bindings/document.lm2#L112517):**

  ```lm2
  document\xml\libxml2\xmlHashLookup2(input_hash input_name input_name2)
  ```

  **C implementation:** [hash.c:824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-824)

  Source: [hash.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-815) · [hash.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=en#line-184) · [LMX adapter: document.lm2:112506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112506)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_080778255b48bea0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashLookup3`](../../docs/core_catalog/bindings/document.lm2#L112726)

  Find the payload specified by the (`key`, `key2`, `key3`) tuple.

  **Result:** a pointer to the payload or NULL if no entry was found.

  **Call shape [`xmlHashLookup3`](../../docs/core_catalog/bindings/document.lm2#L112726):**

  ```lm2
  document\xml\libxml2\xmlHashLookup3(input_hash input_name input_name2 input_name3)
  ```

  **C implementation:** [hash.c:870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-870)

  Source: [hash.c:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-860) · [hash.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=en#line-188) · [LMX adapter: document.lm2:112713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112713)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_84cafdb671adc108).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashQLookup`](../../docs/core_catalog/bindings/document.lm2#L112532)

  Find the payload specified by the QName `prefix:name` or `name`.

  **Result:** a pointer to the payload or NULL if no entry was found.

  **Call shape [`xmlHashQLookup`](../../docs/core_catalog/bindings/document.lm2#L112532):**

  ```lm2
  document\xml\libxml2\xmlHashQLookup(input_hash input_prefix input_name)
  ```

  **C implementation:** [hash.c:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-838)

  Source: [hash.c:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-829) · [hash.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=en#line-193) · [LMX adapter: document.lm2:112521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112521)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2e2ce14033ca1f69).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashQLookup2`](../../docs/core_catalog/bindings/document.lm2#L112600)

  Find the payload specified by the QNames tuple.

  **Result:** a pointer to the payload or NULL if no entry was found.

  **Call shape [`xmlHashQLookup2`](../../docs/core_catalog/bindings/document.lm2#L112600):**

  ```lm2
  document\xml\libxml2\xmlHashQLookup2(input_hash input_prefix input_name input_prefix2 input_name2)
  ```

  **C implementation:** [hash.c:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-854)

  Source: [hash.c:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-843) · [hash.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=en#line-197) · [LMX adapter: document.lm2:112585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112585)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_46be4481bd4c4bff).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashQLookup3`](../../docs/core_catalog/bindings/document.lm2#L112665)

  Find the payload specified by the QNames tuple.

  **Result:** a pointer to the payload or NULL if no entry was found.

  **Call shape [`xmlHashQLookup3`](../../docs/core_catalog/bindings/document.lm2#L112665):**

  ```lm2
  document\xml\libxml2\xmlHashQLookup3(input_hash input_prefix input_name input_prefix2 input_name2 input_prefix3 input_name3)
  ```

  **C implementation:** [hash.c:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-899)

  Source: [hash.c:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-885) · [hash.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=en#line-203) · [LMX adapter: document.lm2:112646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112646)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ebfc0c6d2a15d6c7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashRemoveEntry`](../../docs/core_catalog/bindings/document.lm2#L112791)

  Remove an entry from the hash table.

  **Result:** 0 on success and -1 if no entry was found.

  **Call shape [`xmlHashRemoveEntry`](../../docs/core_catalog/bindings/document.lm2#L112791):**

  ```lm2
  document\xml\libxml2\xmlHashRemoveEntry(input_hash input_name input_dealloc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Find the entry specified by the `key` and remove it from the hash table.
  Payload will be freed with `dealloc`.

  </details>

  **C implementation:** [hash.c:1188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-1188)

  Source: [hash.c:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-1179) · [hash.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=en#line-158) · [LMX adapter: document.lm2:112780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112780)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_aa5991c1f2fc9169).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashRemoveEntry2`](../../docs/core_catalog/bindings/document.lm2#L112775)

  Remove an entry with two strings as key.

  **Result:** 0 on success and -1 in case of error.

  **Call shape [`xmlHashRemoveEntry2`](../../docs/core_catalog/bindings/document.lm2#L112775):**

  ```lm2
  document\xml\libxml2\xmlHashRemoveEntry2(input_hash input_name input_name2 input_dealloc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See #xmlHashRemoveEntry.

  </details>

  **C implementation:** [hash.c:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-1205)

  Source: [hash.c:1193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-1193) · [hash.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=en#line-166) · [LMX adapter: document.lm2:112762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112762)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_717f924e298fc815).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashRemoveEntry3`](../../docs/core_catalog/bindings/document.lm2#L112641)

  Remove an entry with three strings as key.

  **Result:** 0 on success and -1 in case of error.

  **Call shape [`xmlHashRemoveEntry3`](../../docs/core_catalog/bindings/document.lm2#L112641):**

  ```lm2
  document\xml\libxml2\xmlHashRemoveEntry3(input_hash input_name input_name2 input_name3 input_dealloc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See #xmlHashRemoveEntry.

  </details>

  **C implementation:** [hash.c:1224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-1224)

  Source: [hash.c:1210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-1210) · [hash.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=en#line-171) · [LMX adapter: document.lm2:112626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112626)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fe3fe45814e7141d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashScan`](../../docs/core_catalog/bindings/document.lm2#L112861)

  Scan the hash `table` and apply `scan` to each value.

  **Call shape [`xmlHashScan`](../../docs/core_catalog/bindings/document.lm2#L112861):**

  ```lm2
  document\xml\libxml2\xmlHashScan(input_hash input_scan input_data)
  ```

  **C implementation:** [hash.c:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-959)

  Source: [hash.c:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-951) · [hash.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=en#line-224) · [LMX adapter: document.lm2:112852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112852)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e0083b1af1cf559f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashScan3`](../../docs/core_catalog/bindings/document.lm2#L112686)

  Scan the hash `table` and apply `scan` to each value matching (`key`, `key2`, `key3`) tuple. If one of the keys is null, the comparison is considered to match.

  **Call shape [`xmlHashScan3`](../../docs/core_catalog/bindings/document.lm2#L112686):**

  ```lm2
  document\xml\libxml2\xmlHashScan3(input_hash input_name input_name2 input_name3 input_scan input_data)
  ```

  **C implementation:** [hash.c:1028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-1028)

  Source: [hash.c:1015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-1015) · [hash.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=en#line-228) · [LMX adapter: document.lm2:112670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112670)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e51f3242a0b0f433).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashScanFull`](../../docs/core_catalog/bindings/document.lm2#L112847)

  Scan the hash `table` and apply `scan` to each value.

  **Call shape [`xmlHashScanFull`](../../docs/core_catalog/bindings/document.lm2#L112847):**

  ```lm2
  document\xml\libxml2\xmlHashScanFull(input_hash input_scan input_data)
  ```

  **C implementation:** [hash.c:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-974)

  Source: [hash.c:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-966) · [hash.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=en#line-235) · [LMX adapter: document.lm2:112838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112838)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_065a7c0b414d554e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashScanFull3`](../../docs/core_catalog/bindings/document.lm2#L112621)

  Scan the hash `table` and apply `scan` to each value matching (`key`, `key2`, `key3`) tuple. If one of the keys is null, the comparison is considered to match.

  **Call shape [`xmlHashScanFull3`](../../docs/core_catalog/bindings/document.lm2#L112621):**

  ```lm2
  document\xml\libxml2\xmlHashScanFull3(input_hash input_name input_name2 input_name3 input_scan input_data)
  ```

  **C implementation:** [hash.c:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-1050)

  Source: [hash.c:1037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-1037) · [hash.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=en#line-239) · [LMX adapter: document.lm2:112605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112605)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e148024f064e89dc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashSize`](../../docs/core_catalog/bindings/document.lm2#L118590)

  Query the number of elements in the hash table.

  **Result:** the number of elements in the hash table or
  -1 in case of error.

  **Call shape [`xmlHashSize`](../../docs/core_catalog/bindings/document.lm2#L118590):**

  ```lm2
  document\xml\libxml2\xmlHashSize(input_hash)
  ```

  <a id="worked-capi_b9bfdc7ea780998a"></a>
  **LMX example · `xmlHashSize`**

  Compare the result of `xmlHashSize` with a threshold of 16, including the boundary.

  ```lm2
  int: measured := document\xml\libxml2\xmlHashSize(hash)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [hash.c:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-1173)

  Source: [hash.c:1165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-1165) · [hash.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=en#line-222) · [LMX adapter: document.lm2:118583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118583)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b9bfdc7ea780998a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashUpdateEntry`](../../docs/core_catalog/bindings/document.lm2#L112501)

  Add a hash table entry. If an entry with this key already exists, the old payload will be freed and updated with the new value.

  **Result:** 0 in case of success, -1 if a memory allocation failed.

  **Call shape [`xmlHashUpdateEntry`](../../docs/core_catalog/bindings/document.lm2#L112501):**

  ```lm2
  document\xml\libxml2\xmlHashUpdateEntry(input_hash input_name input_userdata input_dealloc)
  ```

  **C implementation:** [hash.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-741)

  Source: [hash.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-730) · [hash.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=en#line-118) · [LMX adapter: document.lm2:112487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112487)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ff190d810b3faf79).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashUpdateEntry2`](../../docs/core_catalog/bindings/document.lm2#L112580)

  Add a hash table entry with two strings as key.

  **Result:** 0 on success and -1 in case of error.

  **Call shape [`xmlHashUpdateEntry2`](../../docs/core_catalog/bindings/document.lm2#L112580):**

  ```lm2
  document\xml\libxml2\xmlHashUpdateEntry2(input_hash input_name input_name2 input_userdata input_dealloc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See #xmlHashUpdateEntry.

  </details>

  **C implementation:** [hash.c:765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-765)

  Source: [hash.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-752) · [hash.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=en#line-133) · [LMX adapter: document.lm2:112565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112565)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7ac8310bc4afbc4b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHashUpdateEntry3`](../../docs/core_catalog/bindings/document.lm2#L112708)

  Add a hash table entry with three strings as key.

  **Result:** 0 on success and -1 in case of error.

  **Call shape [`xmlHashUpdateEntry3`](../../docs/core_catalog/bindings/document.lm2#L112708):**

  ```lm2
  document\xml\libxml2\xmlHashUpdateEntry3(input_hash input_name input_name2 input_name3 input_userdata input_dealloc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See #xmlHashUpdateEntry.

  </details>

  **C implementation:** [hash.c:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-791)

  Source: [hash.c:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fhash.c&lang=en#line-777) · [hash.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fhash.h&lang=en#line-151) · [LMX adapter: document.lm2:112691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112691)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d2dd3ccb95d21b34).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Memory allocation and accounting

| Arguments | Meaning and use |
| --- | --- |
| `size`, `ptr`, `freeFunc`, `mallocFunc`, `reallocFunc`, `strdupFunc`, `file`, `line` | Allocation size/address and a compatible allocator set. File/line identifies the allocation site for memory accounting. |

- [`document\xml\xmlCleanupMemory`](../../docs/core_catalog/bindings/document.lm2#L116898)

  Cleanup of the memory layer.

  **Call shape [`xmlCleanupMemory`](../../docs/core_catalog/bindings/document.lm2#L116898):**

  ```lm2
  document\xml\libxml2\xmlCleanupMemory()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: This function is a no-op. Call #xmlCleanupParser
  to free global state but see the warnings there. #xmlCleanupParser
  should be only called once at program exit. In most cases, you don't
  have call cleanup functions at all.

  </details>

  **C implementation:** [xmlmemory.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=en#line-417)

  Source: [xmlmemory.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=en#line-410) · [xmlmemory.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=en#line-150) · [LMX adapter: document.lm2:116874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116874)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_01424376bd35b49c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGcMemGet`](../../docs/core_catalog/bindings/document.lm2#L112423)

  Provides the memory access functions set currently in use The mallocAtomicFunc is specialized for atomic block allocations (i.e. of areas useful for garbage collected memory allocators

  **Result:** 0 on success

  **Call shape [`xmlGcMemGet`](../../docs/core_catalog/bindings/document.lm2#L112423):**

  ```lm2
  document\xml\libxml2\xmlGcMemGet(input_freeFunc input_mallocFunc input_mallocAtomicFunc input_reallocFunc input_strdupFunc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #xmlMemGet.

  </details>

  **C implementation:** [xmlmemory.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=en#line-544)

  Source: [xmlmemory.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=en#line-529) · [xmlmemory.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=en#line-137) · [LMX adapter: document.lm2:112407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112407)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e243184961eda2a2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGcMemSetup`](../../docs/core_catalog/bindings/document.lm2#L116670)

  Override the default memory access functions with a new set This has to be called before any other libxml routines ! The mallocAtomicFunc is specialized for atomic block allocations (i.e. of areas useful for garbage collected memory allocators

  **Result:** 0 on success

  **Call shape [`xmlGcMemSetup`](../../docs/core_catalog/bindings/document.lm2#L116670):**

  ```lm2
  document\xml\libxml2\xmlGcMemSetup(input_freeFunc input_mallocFunc input_mallocAtomicFunc input_reallocFunc input_strdupFunc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #xmlMemSetup.

  Should this be blocked if there was already some allocations
  done ?

  </details>

  **C implementation:** [xmlmemory.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=en#line-508)

  Source: [xmlmemory.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=en#line-489) · [xmlmemory.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=en#line-130) · [LMX adapter: document.lm2:116653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116653)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_38cc8fbce8220f1f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlInitMemory`](../../docs/core_catalog/bindings/document.lm2#L116864)

  Initialization of the memory layer.

  **Result:** 0.

  **Call shape [`xmlInitMemory`](../../docs/core_catalog/bindings/document.lm2#L116864):**

  ```lm2
  document\xml\libxml2\xmlInitMemory()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Alias for #xmlInitParser.

  </details>

  **C implementation:** [xmlmemory.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=en#line-397)

  Source: [xmlmemory.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=en#line-391) · [xmlmemory.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=en#line-143) · [LMX adapter: document.lm2:116843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116843)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2813001eb4d3ea17).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMallocAtomicLoc`](../../docs/core_catalog/bindings/document.lm2#L116599)

  **Call shape [`xmlMallocAtomicLoc`](../../docs/core_catalog/bindings/document.lm2#L116599):**

  ```lm2
  document\xml\libxml2\xmlMallocAtomicLoc(input_size input_file input_line)
  ```

  **C implementation:** [xmlmemory.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=en#line-82)

  Source: [xmlmemory.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=en#line-193) · [LMX adapter: document.lm2:116590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116590)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7f0c7a33cf0352c7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMallocLoc`](../../docs/core_catalog/bindings/document.lm2#L116606)

  **Call shape [`xmlMallocLoc`](../../docs/core_catalog/bindings/document.lm2#L116606):**

  ```lm2
  document\xml\libxml2\xmlMallocLoc(input_size input_file input_line)
  ```

  **C implementation:** [xmlmemory.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=en#line-67)

  Source: [xmlmemory.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=en#line-187) · [LMX adapter: document.lm2:116590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116590)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0d5822a6d3ccbc5b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemBlocks`](../../docs/core_catalog/bindings/document.lm2#L116990)

  Provides the number of memory areas currently allocated

  **Result:** an int representing the number of blocks

  **Call shape [`xmlMemBlocks`](../../docs/core_catalog/bindings/document.lm2#L116990):**

  ```lm2
  document\xml\libxml2\xmlMemBlocks()
  ```

  **C implementation:** [xmlmemory.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=en#line-300)

  Source: [xmlmemory.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=en#line-293) · [xmlmemory.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=en#line-164) · [LMX adapter: document.lm2:116975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116975)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7a6f2fef2d2e026c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemDisplay`](../../docs/core_catalog/bindings/document.lm2#L117427)

  **Call shape [`xmlMemDisplay`](../../docs/core_catalog/bindings/document.lm2#L117427):**

  ```lm2
  document\xml\libxml2\xmlMemDisplay(input_fp)
  ```

  **C implementation:** [xmlmemory.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=en#line-324)

  Source: [xmlmemory.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=en#line-167) · [LMX adapter: document.lm2:117422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117422)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bb161ff40b106261).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemDisplayLast`](../../docs/core_catalog/bindings/document.lm2#L109015)

  **Call shape [`xmlMemDisplayLast`](../../docs/core_catalog/bindings/document.lm2#L109015):**

  ```lm2
  document\xml\libxml2\xmlMemDisplayLast(input_fp input_nbBytes)
  ```

  **C implementation:** [xmlmemory.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=en#line-315)

  Source: [xmlmemory.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=en#line-170) · [LMX adapter: document.lm2:109008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109008)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6c7fdb579a54caa7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemFree`](../../docs/core_catalog/bindings/document.lm2#L117417)

  a free() equivalent, with error checking.

  **Call shape [`xmlMemFree`](../../docs/core_catalog/bindings/document.lm2#L117417):**

  ```lm2
  document\xml\libxml2\xmlMemFree(input_ptr)
  ```

  **C implementation:** [xmlmemory.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=en#line-185)

  Source: [xmlmemory.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=en#line-179) · [xmlmemory.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=en#line-182) · [LMX adapter: document.lm2:117412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117412)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_813ea9d5d61cb980).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemGet`](../../docs/core_catalog/bindings/document.lm2#L112441)

  Provides the memory access functions set currently in use

  **Result:** 0 on success

  **Call shape [`xmlMemGet`](../../docs/core_catalog/bindings/document.lm2#L112441):**

  ```lm2
  document\xml\libxml2\xmlMemGet(input_freeFunc input_mallocFunc input_reallocFunc input_strdupFunc)
  ```

  **C implementation:** [xmlmemory.c:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=en#line-480)

  Source: [xmlmemory.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=en#line-470) · [xmlmemory.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=en#line-124) · [LMX adapter: document.lm2:112428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112428)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b4f15af6e4d1b62b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemMalloc`](../../docs/core_catalog/bindings/document.lm2#L120367)

  a malloc() equivalent, with logging of the allocation info.

  **Result:** a pointer to the allocated area or NULL in case of lack of memory.

  **Call shape [`xmlMemMalloc`](../../docs/core_catalog/bindings/document.lm2#L120367):**

  ```lm2
  document\xml\libxml2\xmlMemMalloc(input_size)
  ```

  **C implementation:** [xmlmemory.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=en#line-95)

  Source: [xmlmemory.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=en#line-88) · [xmlmemory.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=en#line-178) · [LMX adapter: document.lm2:120360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120360)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5134e70d49ea3c32).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemRealloc`](../../docs/core_catalog/bindings/document.lm2#L109667)

  a realloc() equivalent, with logging of the allocation info.

  **Result:** a pointer to the allocated area or NULL in case of lack of memory.

  **Call shape [`xmlMemRealloc`](../../docs/core_catalog/bindings/document.lm2#L109667):**

  ```lm2
  document\xml\libxml2\xmlMemRealloc(input_ptr input_size)
  ```

  **C implementation:** [xmlmemory.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=en#line-142)

  Source: [xmlmemory.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=en#line-134) · [xmlmemory.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=en#line-180) · [LMX adapter: document.lm2:109658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109658)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_45796312e8a24ef2).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemSetup`](../../docs/core_catalog/bindings/document.lm2#L116689)

  The way to overload the existing functions. The xmlGc function have an extra entry for atomic block allocations useful for garbage collected memory allocators

  **Result:** 0 on success

  **Call shape [`xmlMemSetup`](../../docs/core_catalog/bindings/document.lm2#L116689):**

  ```lm2
  document\xml\libxml2\xmlMemSetup(input_freeFunc input_mallocFunc input_reallocFunc input_strdupFunc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Override the default memory access functions with a new set
  This has to be called before any other libxml routines !

  Should this be blocked if there was already some allocations
  done ?

  </details>

  **C implementation:** [xmlmemory.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=en#line-452)

  Source: [xmlmemory.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=en#line-438) · [xmlmemory.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=en#line-113) · [LMX adapter: document.lm2:116675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116675)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_16575edb95920a18).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemShow`](../../docs/core_catalog/bindings/document.lm2#L109003)

  **Call shape [`xmlMemShow`](../../docs/core_catalog/bindings/document.lm2#L109003):**

  ```lm2
  document\xml\libxml2\xmlMemShow(input_fp input_nr)
  ```

  **C implementation:** [xmlmemory.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=en#line-334)

  Source: [xmlmemory.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=en#line-173) · [LMX adapter: document.lm2:108996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108996)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_efa75a0fe7dba515).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemSize`](../../docs/core_catalog/bindings/document.lm2#L117408)

  These are specific to the XML debug memory wrapper.

  **Result:** the size of a memory allocation.

  **Call shape [`xmlMemSize`](../../docs/core_catalog/bindings/document.lm2#L117408):**

  ```lm2
  document\xml\libxml2\xmlMemSize(input_ptr)
  ```

  <a id="worked-capi_537591d3550a8c0a"></a>
  **LMX example · `xmlMemSize`**

  Compare the result of `xmlMemSize` with a threshold of 16, including the boundary.

  ```lm2
  size_t: measured := document\xml\libxml2\xmlMemSize(ptr)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [xmlmemory.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=en#line-269)

  Source: [xmlmemory.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=en#line-263) · [xmlmemory.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=en#line-156) · [LMX adapter: document.lm2:117401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117401)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_537591d3550a8c0a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemStrdupLoc`](../../docs/core_catalog/bindings/document.lm2#L108300)

  **Call shape [`xmlMemStrdupLoc`](../../docs/core_catalog/bindings/document.lm2#L108300):**

  ```lm2
  document\xml\libxml2\xmlMemStrdupLoc(input_str input_file input_line)
  ```

  **C implementation:** [xmlmemory.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=en#line-222)

  Source: [xmlmemory.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=en#line-196) · [LMX adapter: document.lm2:108291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108291)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4e0200ba4edd65ff).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemUsed`](../../docs/core_catalog/bindings/document.lm2#L116997)

  Provides the amount of memory currently allocated

  **Result:** an int representing the amount of memory allocated.

  **Call shape [`xmlMemUsed`](../../docs/core_catalog/bindings/document.lm2#L116997):**

  ```lm2
  document\xml\libxml2\xmlMemUsed()
  ```

  **C implementation:** [xmlmemory.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=en#line-289)

  Source: [xmlmemory.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=en#line-282) · [xmlmemory.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=en#line-162) · [LMX adapter: document.lm2:116975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116975)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2fdfd7eefc2fc7d0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlMemoryStrdup`](../../docs/core_catalog/bindings/document.lm2#L107974)

  a strdup() equivalent, with logging of the allocation info.

  **Result:** a pointer to the new string or NULL if allocation error occurred.

  **Call shape [`xmlMemoryStrdup`](../../docs/core_catalog/bindings/document.lm2#L107974):**

  ```lm2
  document\xml\libxml2\xmlMemoryStrdup(input_str)
  ```

  **C implementation:** [xmlmemory.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=en#line-235)

  Source: [xmlmemory.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=en#line-228) · [xmlmemory.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=en#line-184) · [LMX adapter: document.lm2:107967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107967)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_11a6d2d8e5a43151).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlModuleFree`](../../docs/core_catalog/bindings/document.lm2#L118743)

  The free operations free the data associated to the module but does not unload the associated shared library which may still be in use.

  **Result:** 0 in case of success, -1 in case of argument error

  **Call shape [`xmlModuleFree`](../../docs/core_catalog/bindings/document.lm2#L118743):**

  ```lm2
  document\xml\libxml2\xmlModuleFree(input_module)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Will be removed.

  </details>

  **C implementation:** [xmlmodule.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmodule.c&lang=en#line-150)

  Source: [xmlmodule.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmodule.c&lang=en#line-139) · [xmlmodule.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmodule.h&lang=en#line-52) · [LMX adapter: document.lm2:118728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118728)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7e04a226cc0bb608).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReallocLoc`](../../docs/core_catalog/bindings/document.lm2#L109683)

  **Call shape [`xmlReallocLoc`](../../docs/core_catalog/bindings/document.lm2#L109683):**

  ```lm2
  document\xml\libxml2\xmlReallocLoc(input_ptr input_size input_file input_line)
  ```

  **C implementation:** [xmlmemory.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmemory.c&lang=en#line-128)

  Source: [xmlmemory.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmemory.h&lang=en#line-190) · [LMX adapter: document.lm2:109672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109672)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f6ab69758c57772c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Diagnostics

| Arguments | Meaning and use |
| --- | --- |
| `ctx` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `handler`, `ctx`, `err`, `module`, `data`, `channel`, `from`, `to` | An error, copy/result location and diagnostic handler with user state. Module identifies a loaded module for support operations. |

- [`document\xml\xmlCopyError`](../../docs/core_catalog/bindings/document.lm2#L110319)

  Copy an error.

  **Result:** 0 in case of success and -1 in case of error.

  **Call shape [`xmlCopyError`](../../docs/core_catalog/bindings/document.lm2#L110319):**

  ```lm2
  document\xml\libxml2\xmlCopyError(input_from input_to)
  ```

  **C implementation:** [error.c:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=en#line-990)

  Source: [error.c:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=en#line-982) · [xmlerror.h:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=en#line-1059) · [LMX adapter: document.lm2:110310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110310)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cafdd1f0e693c195).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFormatError`](../../docs/core_catalog/bindings/document.lm2#L110333)

  Report a formatted error to a printf-like callback.

  **Call shape [`xmlFormatError`](../../docs/core_catalog/bindings/document.lm2#L110333):**

  ```lm2
  document\xml\libxml2\xmlFormatError(input_err input_channel input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This can result in a verbose multi-line report including additional
  information from the parser context.

  since: 2.13.0

  </details>

  **C implementation:** [error.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=en#line-413)

  Source: [error.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=en#line-401) · [xmlerror.h:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=en#line-1041) · [LMX adapter: document.lm2:110324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110324)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_76af3a167cd41727).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetLastError`](../../docs/core_catalog/bindings/document.lm2#L117051)

  Extended error information routines

  **Result:** a pointer to the error

  **Call shape [`xmlGetLastError`](../../docs/core_catalog/bindings/document.lm2#L117051):**

  ```lm2
  document\xml\libxml2\xmlGetLastError()
  ```

  <a id="worked-capi_d784b11b457f2f3d"></a>
  **LMX example · `xmlGetLastError`**

  Save the address returned by `xmlGetLastError` and check it before accessing the data.

  ```lm2
  const: @document\xml\libxml2\xmlError: address := document\xml\libxml2\xmlGetLastError()
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  Get the last error raised in this thread.

  </details>

  **C implementation:** [error.c:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=en#line-935)

  Source: [error.c:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=en#line-929) · [xmlerror.h:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=en#line-1045) · [LMX adapter: document.lm2:117044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117044)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d784b11b457f2f3d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlInitializeDict`](../../docs/core_catalog/bindings/document.lm2#L116871)

  Initializer

  **Result:** 0.

  **Call shape [`xmlInitializeDict`](../../docs/core_catalog/bindings/document.lm2#L116871):**

  ```lm2
  document\xml\libxml2\xmlInitializeDict()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Alias for #xmlInitParser.

  </details>

  **C implementation:** [dict.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=en#line-89)

  Source: [dict.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fdict.c&lang=en#line-83) · [dict.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fdict.h&lang=en#line-31) · [LMX adapter: document.lm2:116843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116843)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f9c56c86cb417668).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlModuleClose`](../../docs/core_catalog/bindings/document.lm2#L118735)

  The close operations unload the associated module and free the data associated to the module.

  **Result:** 0 in case of success, -1 in case of argument error and -2
  if the module could not be closed/unloaded.

  **Call shape [`xmlModuleClose`](../../docs/core_catalog/bindings/document.lm2#L118735):**

  ```lm2
  document\xml\libxml2\xmlModuleClose(input_module)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Will be removed.

  </details>

  **C implementation:** [xmlmodule.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmodule.c&lang=en#line-123)

  Source: [xmlmodule.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmodule.c&lang=en#line-112) · [xmlmodule.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmodule.h&lang=en#line-49) · [LMX adapter: document.lm2:118728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118728)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_64b11b8f440a9881).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlModuleOpen`](../../docs/core_catalog/bindings/document.lm2#L108449)

  **Call shape [`xmlModuleOpen`](../../docs/core_catalog/bindings/document.lm2#L108449):**

  ```lm2
  document\xml\libxml2\xmlModuleOpen(input_filename input_options)
  ```

  **C implementation:** [xmlmodule.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmodule.c&lang=en#line-60)

  Source: [xmlmodule.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmodule.h&lang=en#line-40) · [LMX adapter: document.lm2:108442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108442)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_72f5c0b40cd9a106).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlModuleSymbol`](../../docs/core_catalog/bindings/document.lm2#L112982)

  Lookup for a symbol address in the given module

  **Result:** 0 if the symbol was found, or -1 in case of error

  **Call shape [`xmlModuleSymbol`](../../docs/core_catalog/bindings/document.lm2#L112982):**

  ```lm2
  document\xml\libxml2\xmlModuleSymbol(input_module input_name input_result)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Will be removed.

  NOTE: that due to portability issues, behaviour can only be
  guaranteed with `name` using ASCII. We cannot guarantee that
  an UTF-8 string would work, which is why name is a const char *
  and not a const xmlChar * .

  </details>

  **C implementation:** [xmlmodule.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmodule.c&lang=en#line-97)

  Source: [xmlmodule.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlmodule.c&lang=en#line-81) · [xmlmodule.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlmodule.h&lang=en#line-44) · [LMX adapter: document.lm2:112971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112971)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3e27f93c04bd8282).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlResetError`](../../docs/core_catalog/bindings/document.lm2#L118578)

  Reset the error to success.

  **Call shape [`xmlResetError`](../../docs/core_catalog/bindings/document.lm2#L118578):**

  ```lm2
  document\xml\libxml2\xmlResetError(input_err)
  ```

  **C implementation:** [error.c:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=en#line-950)

  Source: [error.c:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=en#line-944) · [xmlerror.h:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=en#line-1057) · [LMX adapter: document.lm2:118573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118573)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_64209555d8cd6819).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlResetLastError`](../../docs/core_catalog/bindings/document.lm2#L117194)

  Reset the last error to success.

  **Call shape [`xmlResetLastError`](../../docs/core_catalog/bindings/document.lm2#L117194):**

  ```lm2
  document\xml\libxml2\xmlResetLastError()
  ```

  **C implementation:** [error.c:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=en#line-974)

  Source: [error.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=en#line-970) · [xmlerror.h:1051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=en#line-1051) · [LMX adapter: document.lm2:117135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117135)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8aa0495ad4205140).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSetGenericErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L109721)

  Thread-local variable containing user data for the structured error handler.

  **Call shape [`xmlSetGenericErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L109721):**

  ```lm2
  document\xml\libxml2\xmlSetGenericErrorFunc(input_ctx input_handler)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set the thread-local "generic" handler and context for error
  messages.

  deprecated: See xmlSetStructuredErrorFunc().

  deprecated: See #xmlSetStructuredErrorFunc for alternatives.

  If you only want to disable parser errors being printed to
  stderr, use xmlParserOption XML_PARSE_NOERROR.

  The generic error handler will only receive fragments of
  error messages which should be concatenated or printed to a
  stream.

  If `handler` is NULL, use the built-in default handler which prints
  to stderr.

  Since this is a thread-local setting, it's a good idea to reset
  the error handler to its default value after collecting the
  errors you're interested in. To get the original values, you
  have to access xmlGenericError and xmlGenericErrorContext
  directly, making this function kind of useless.

  For multi-threaded applications, this must be set separately for
  each thread.

  </details>

  **C implementation:** [error.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=en#line-272)

  Source: [error.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=en#line-243) · [xmlerror.h:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=en#line-991) · [LMX adapter: document.lm2:109714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109714)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cbfddf91f0b145ae).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSetStructuredErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L109745)

  Set the thread-local "structured" handler and context for error messages.

  **Call shape [`xmlSetStructuredErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L109745):**

  ```lm2
  document\xml\libxml2\xmlSetStructuredErrorFunc(input_ctx input_handler)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use a per-context error handler.

  If you only want to disable parser errors being printed to
  stderr, use xmlParserOption XML_PARSE_NOERROR.

  It's recommended to use the per-context error handlers instead:

  - #xmlCtxtSetErrorHandler (since 2.13.0)
  - #xmlTextReaderSetStructuredErrorHandler
  - #xmlXPathSetErrorHandler (since 2.13.0)
  - #xmlXIncludeSetErrorHandler (since 2.13.0)
  - #xmlSchemaSetParserStructuredErrors
  - #xmlSchemaSetValidStructuredErrors
  - #xmlRelaxNGSetParserStructuredErrors
  - #xmlRelaxNGSetValidStructuredErrors

  If `handler` is NULL, the error handler is deactivated.

  The structured error handler takes precedence over "generic"
  handlers, even per-context generic handlers.

  Since this is a thread-local setting, it's a good idea to reset
  the error handler to its default value after collecting the
  errors you're interested in. To get the original values, you
  have to access xmlStructuredError and xmlStructuredErrorContext
  directly, making this function kind of useless.

  For multi-threaded applications, this must be set separately for
  each thread.

  </details>

  **C implementation:** [error.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=en#line-318)

  Source: [error.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ferror.c&lang=en#line-280) · [xmlerror.h:1004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=en#line-1004) · [LMX adapter: document.lm2:109738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109738)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5327ae164aefb627).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefSetGenericErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L109710)

  Set per-thread default value.

  **Call shape [`xmlThrDefSetGenericErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L109710):**

  ```lm2
  document\xml\libxml2\xmlThrDefSetGenericErrorFunc(input_ctx input_handler)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Call #xmlSetGenericErrorFunc in each thread.

  </details>

  **C implementation:** [globals.c:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-866)

  Source: [globals.c:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-857) · [xmlerror.h:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=en#line-1009) · [LMX adapter: document.lm2:109702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109702)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_688e371aa47cbe99).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefSetStructuredErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L109734)

  Set per-thread default value.

  **Call shape [`xmlThrDefSetStructuredErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L109734):**

  ```lm2
  document\xml\libxml2\xmlThrDefSetStructuredErrorFunc(input_ctx input_handler)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Call #xmlSetStructuredErrorFunc in each thread.

  </details>

  **C implementation:** [globals.c:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-885)

  Source: [globals.c:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-876) · [xmlerror.h:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlerror.h&lang=en#line-1013) · [LMX adapter: document.lm2:109726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109726)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_eff0f3893fe11c0b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)
