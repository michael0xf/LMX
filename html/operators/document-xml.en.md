# XML documents

XML documents — the Apache APR-util and libxml2 libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\xml`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L107329) | XML parsing, creation and editing, XPath queries and document validation. |

## Operations by purpose

| Section | Operations |
| --- | ---: |
| [XML parsing and SAX](document-xml--parsing.en.md) | 239 |
| [Streaming input](document-xml--read.en.md) | 83 |
| [Nodes, attributes and tree structure](document-xml--tree.en.md) | 171 |
| [Text, encodings and URIs](document-xml--strings.en.md) | 72 |
| [DTD and document validation](document-xml--validation.en.md) | 134 |
| [Catalogs and external resources](document-xml--catalogs.en.md) | 94 |
| [Streaming output and serialization](document-xml--write.en.md) | 122 |
| [Memory, errors and options](document-xml--utilities.en.md) | 75 |

## Contents

- [Patterns, regular expressions and automata](#purpose-patterns)
- [Retrieving external documents](#purpose-network)
- [Input, output and buffers](#purpose-io)

<a id="purpose-patterns"></a>
## Patterns, regular expressions and automata

Patterns match XML nodes, while automata describe state transitions. Compilation prepares a representation for repeated matching.

### Path patterns and streaming matching

| Arguments | Meaning and use |
| --- | --- |
| `reader`, `node` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `comp`, `stream`, `pattern`, `namespaces`, `name`, `ns`, `dict`, `flags` | Path-pattern text/compiled pattern and namespace environment; stream retains the current-path stack, and name/ns/nodeType describes the next node. |

- [`document\xml\xmlFreePattern`](../../docs/core_catalog/bindings/document.lm2#L119642)

  Free up the memory allocated by `comp`

  **Call shape [`xmlFreePattern`](../../docs/core_catalog/bindings/document.lm2#L119642):**

  ```lm2
  document\xml\libxml2\xmlFreePattern(input_comp)
  ```

  **C implementation:** [pattern.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-222)

  Source: [pattern.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-216) · [pattern.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=en#line-45) · [LMX adapter: document.lm2:119637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119637)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b4104191c4ee0c99).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreePatternList`](../../docs/core_catalog/bindings/document.lm2#L119648)

  Free up the memory allocated by all the elements of `comp`

  **Call shape [`xmlFreePatternList`](../../docs/core_catalog/bindings/document.lm2#L119648):**

  ```lm2
  document\xml\libxml2\xmlFreePatternList(input_comp)
  ```

  **C implementation:** [pattern.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-262)

  Source: [pattern.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-256) · [pattern.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=en#line-48) · [LMX adapter: document.lm2:119637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119637)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f8c1573992f99c54).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeStreamCtxt`](../../docs/core_catalog/bindings/document.lm2#L119783)

  Free the stream context

  **Call shape [`xmlFreeStreamCtxt`](../../docs/core_catalog/bindings/document.lm2#L119783):**

  ```lm2
  document\xml\libxml2\xmlFreeStreamCtxt(input_stream)
  ```

  **C implementation:** [pattern.c:1548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-1548)

  Source: [pattern.c:1542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-1542) · [pattern.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=en#line-80) · [LMX adapter: document.lm2:119778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119778)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5990d4940586f60c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPatternCompileSafe`](../../docs/core_catalog/bindings/document.lm2#L110104)

  Compile a pattern.

  **Result:** 0 on success, 1 on error, -1 if a memory allocation failed.

  **Call shape [`xmlPatternCompileSafe`](../../docs/core_catalog/bindings/document.lm2#L110104):**

  ```lm2
  document\xml\libxml2\xmlPatternCompileSafe(input_pattern input_dict input_flags input_namespaces input_patternOut)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.13.0

  </details>

  **C implementation:** [pattern.c:2078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2078)

  Source: [pattern.c:2065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2065) · [pattern.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=en#line-56) · [LMX adapter: document.lm2:110089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110089)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_11a959fa37667ee0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPatternFromRoot`](../../docs/core_catalog/bindings/document.lm2#L119601)

  Check if the pattern must be looked at from the root.

  **Result:** 1 if true, 0 if false and -1 in case of error

  **Call shape [`xmlPatternFromRoot`](../../docs/core_catalog/bindings/document.lm2#L119601):**

  ```lm2
  document\xml\libxml2\xmlPatternFromRoot(input_comp)
  ```

  **C implementation:** [pattern.c:2345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2345)

  Source: [pattern.c:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2338) · [pattern.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=en#line-76) · [LMX adapter: document.lm2:119594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119594)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c19eb807171847ae).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPatternGetStreamCtxt`](../../docs/core_catalog/bindings/document.lm2#L119633)

  Get a streaming context for that pattern Use #xmlFreeStreamCtxt to free the context.

  **Result:** a pointer to the context or NULL in case of failure

  **Call shape [`xmlPatternGetStreamCtxt`](../../docs/core_catalog/bindings/document.lm2#L119633):**

  ```lm2
  document\xml\libxml2\xmlPatternGetStreamCtxt(input_comp)
  ```

  **C implementation:** [pattern.c:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2242)

  Source: [pattern.c:2234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2234) · [pattern.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=en#line-78) · [LMX adapter: document.lm2:119626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119626)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1bb57b191ff8cd26).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPatternMatch`](../../docs/core_catalog/bindings/document.lm2#L114532)

  Test whether the node matches the pattern

  **Result:** 1 if it matches, 0 if it doesn't and -1 in case of failure

  **Call shape [`xmlPatternMatch`](../../docs/core_catalog/bindings/document.lm2#L114532):**

  ```lm2
  document\xml\libxml2\xmlPatternMatch(input_comp input_node)
  ```

  **C implementation:** [pattern.c:2218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2218)

  Source: [pattern.c:2210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2210) · [pattern.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=en#line-62) · [LMX adapter: document.lm2:114523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114523)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_504adcf6dcf62f37).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPatternMaxDepth`](../../docs/core_catalog/bindings/document.lm2#L119608)

  Check the maximum depth reachable by a pattern

  **Result:** -2 if no limit (using //), otherwise the depth,
  and -1 in case of error

  **Call shape [`xmlPatternMaxDepth`](../../docs/core_catalog/bindings/document.lm2#L119608):**

  ```lm2
  document\xml\libxml2\xmlPatternMaxDepth(input_comp)
  ```

  <a id="worked-capi_39c96492762a0ae4"></a>
  **LMX example · `xmlPatternMaxDepth`**

  Compare the result of `xmlPatternMaxDepth` with a threshold of 16, including the boundary.

  ```lm2
  int: measured := document\xml\libxml2\xmlPatternMaxDepth(comp)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [pattern.c:2297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2297)

  Source: [pattern.c:2289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2289) · [pattern.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=en#line-72) · [LMX adapter: document.lm2:119594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119594)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_39c96492762a0ae4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPatternMinDepth`](../../docs/core_catalog/bindings/document.lm2#L119615)

  Check the minimum depth reachable by a pattern, 0 mean the / or . are part of the set.

  **Result:** -1 in case of error otherwise the depth,

  **Call shape [`xmlPatternMinDepth`](../../docs/core_catalog/bindings/document.lm2#L119615):**

  ```lm2
  document\xml\libxml2\xmlPatternMinDepth(input_comp)
  ```

  **C implementation:** [pattern.c:2322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2322)

  Source: [pattern.c:2314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2314) · [pattern.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=en#line-74) · [LMX adapter: document.lm2:119594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119594)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fff975d22ba69cf6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPatternStreamable`](../../docs/core_catalog/bindings/document.lm2#L119622)

  Check if the pattern is streamable i.e. #xmlPatternGetStreamCtxt should work.

  **Result:** 1 if streamable, 0 if not and -1 in case of error.

  **Call shape [`xmlPatternStreamable`](../../docs/core_catalog/bindings/document.lm2#L119622):**

  ```lm2
  document\xml\libxml2\xmlPatternStreamable(input_comp)
  ```

  **C implementation:** [pattern.c:2278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2278)

  Source: [pattern.c:2270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2270) · [pattern.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=en#line-70) · [LMX adapter: document.lm2:119594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119594)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a2945aa41b65f53f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPatterncompile`](../../docs/core_catalog/bindings/document.lm2#L110084)

  Compile a pattern.

  **Result:** the compiled form of the pattern or NULL in case of error

  **Call shape [`xmlPatterncompile`](../../docs/core_catalog/bindings/document.lm2#L110084):**

  ```lm2
  document\xml\libxml2\xmlPatterncompile(input_pattern input_dict input_flags input_namespaces)
  ```

  **C implementation:** [pattern.c:2203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2203)

  Source: [pattern.c:2193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2193) · [pattern.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=en#line-51) · [LMX adapter: document.lm2:110071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110071)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f04d436c85b1fcb3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStreamPop`](../../docs/core_catalog/bindings/document.lm2#L119766)

  push one level from the stream.

  **Result:** -1 in case of error, 0 otherwise.

  **Call shape [`xmlStreamPop`](../../docs/core_catalog/bindings/document.lm2#L119766):**

  ```lm2
  document\xml\libxml2\xmlStreamPop(input_stream)
  ```

  **C implementation:** [pattern.c:2001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2001)

  Source: [pattern.c:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-1994) · [pattern.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=en#line-95) · [LMX adapter: document.lm2:119759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119759)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a510e8c2c6d1e8c1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStreamPush`](../../docs/core_catalog/bindings/document.lm2#L114998)

  Push new data onto the stream. NOTE: if the call #xmlPatterncompile indicated a dictionary, then strings for name and ns will be expected to come from the dictionary. Both `name` and `ns` being NULL means the / i.e. the root of the document. This can also act as a reset. Otherwise the function will act as if it has been given an element-node.

  **Result:** -1 in case of error, 1 if the current state in the stream is a
  match and 0 otherwise.

  **Call shape [`xmlStreamPush`](../../docs/core_catalog/bindings/document.lm2#L114998):**

  ```lm2
  document\xml\libxml2\xmlStreamPush(input_stream input_name input_ns)
  ```

  **C implementation:** [pattern.c:1940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-1940)

  Source: [pattern.c:1925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-1925) · [pattern.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=en#line-87) · [LMX adapter: document.lm2:114984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114984)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_14727a8fbe2a029f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStreamPushAttr`](../../docs/core_catalog/bindings/document.lm2#L115007)

  Push new attribute data onto the stream.

  **Result:** -1 in case of error, 1 if the current state in the stream
  is a match and 0 otherwise.

  **Call shape [`xmlStreamPushAttr`](../../docs/core_catalog/bindings/document.lm2#L115007):**

  ```lm2
  document\xml\libxml2\xmlStreamPushAttr(input_stream input_name input_ns)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: If the call to #xmlPatterncompile indicated a dictionary,
  then strings for `name` and `ns` will be expected to come from
  the dictionary.

  Both `name` and `ns` being NULL means the root of the document.
  This can also act as a reset. Otherwise the function will act as
  if it has been given an attribute-node.

  </details>

  **C implementation:** [pattern.c:1989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-1989)

  Source: [pattern.c:1971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-1971) · [pattern.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=en#line-91) · [LMX adapter: document.lm2:114984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114984)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b6787248c3e97fb9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStreamPushNode`](../../docs/core_catalog/bindings/document.lm2#L115028)

  Push new data onto the stream. NOTE: if the call #xmlPatterncompile indicated a dictionary, then strings for name and ns will be expected to come from the dictionary. Both `name` and `ns` being NULL means the / i.e. the root of the document. This can also act as a reset. Different from #xmlStreamPush this function can be fed with nodes of type: element-, attribute-, text-, cdata-section-, comment- and processing-instruction-node.

  **Result:** -1 in case of error, 1 if the current state in the stream is a
  match and 0 otherwise.

  **Call shape [`xmlStreamPushNode`](../../docs/core_catalog/bindings/document.lm2#L115028):**

  ```lm2
  document\xml\libxml2\xmlStreamPushNode(input_stream input_name input_ns input_nodeType)
  ```

  **C implementation:** [pattern.c:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-1963)

  Source: [pattern.c:1945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-1945) · [pattern.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=en#line-82) · [LMX adapter: document.lm2:115012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115012)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9b9f862e4e5fa34a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlStreamWantsAnyNode`](../../docs/core_catalog/bindings/document.lm2#L119774)

  Query if the streaming pattern additionally needs to be fed with text-, cdata-section-, comment- and processing-instruction-nodes. If the result is 0 then only element-nodes and attribute-nodes need to be pushed.

  **Result:** 1 in case of need of nodes of the above described types,
  0 otherwise. -1 on API errors.

  **Call shape [`xmlStreamWantsAnyNode`](../../docs/core_catalog/bindings/document.lm2#L119774):**

  ```lm2
  document\xml\libxml2\xmlStreamWantsAnyNode(input_stream)
  ```

  **C implementation:** [pattern.c:2047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2047)

  Source: [pattern.c:2036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2036) · [pattern.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=en#line-97) · [LMX adapter: document.lm2:119759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119759)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cd7c181271118f53).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextReaderPreservePattern`](../../docs/core_catalog/bindings/document.lm2#L115305)

  This tells the XML Reader to preserve all nodes matched by the pattern. The caller must also use #xmlTextReaderCurrentDoc to keep an handle on the resulting document once parsing has finished

  **Result:** a non-negative number in case of success and -1 in case of error

  **Call shape [`xmlTextReaderPreservePattern`](../../docs/core_catalog/bindings/document.lm2#L115305):**

  ```lm2
  document\xml\libxml2\xmlTextReaderPreservePattern(input_reader input_pattern input_namespaces)
  ```

  **C implementation:** [xmlreader.c:3851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3851)

  Source: [xmlreader.c:3840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3840) · [xmlreader.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-285) · [LMX adapter: document.lm2:115293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115293)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_936ce7ac85ef8c70).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Building automata

| Arguments | Meaning and use |
| --- | --- |
| `am`, `from`, `to`, `token`, `data`, `min`, `max`, `token2` | An automaton, source/destination states and transition label. Min/max/counter bounds repetition; data is passed to the transition handler. |

- [`document\xml\xmlAutomataCompile`](../../docs/core_catalog/bindings/document.lm2#L118204)

  Compile the automata into a Reg Exp ready for being executed. The automata should be free after this point.

  **Result:** the compiled regexp or NULL in case of error

  **Call shape [`xmlAutomataCompile`](../../docs/core_catalog/bindings/document.lm2#L118204):**

  ```lm2
  document\xml\libxml2\xmlAutomataCompile(input_am)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:6366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6366)

  Source: [xmlregexp.c:6356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6356) · [xmlautomata.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-153) · [LMX adapter: document.lm2:118197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118197)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_73c1265e67b2cbc2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataGetInitState`](../../docs/core_catalog/bindings/document.lm2#L118215)

  Initial state lookup

  **Result:** the initial state of the automata

  **Call shape [`xmlAutomataGetInitState`](../../docs/core_catalog/bindings/document.lm2#L118215):**

  ```lm2
  document\xml\libxml2\xmlAutomataGetInitState(input_am)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:5703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5703)

  Source: [xmlregexp.c:5694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5694) · [xmlautomata.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-52) · [LMX adapter: document.lm2:118208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118208)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_07df8119261b24cb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataIsDeterminist`](../../docs/core_catalog/bindings/document.lm2#L118183)

  Checks if an automata is determinist.

  **Result:** 1 if true, 0 if not, and -1 in case of error

  **Call shape [`xmlAutomataIsDeterminist`](../../docs/core_catalog/bindings/document.lm2#L118183):**

  ```lm2
  document\xml\libxml2\xmlAutomataIsDeterminist(input_am)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:6388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6388)

  Source: [xmlregexp.c:6379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6379) · [xmlautomata.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-156) · [LMX adapter: document.lm2:118176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118176)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2374d5b61f79312d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewAllTrans`](../../docs/core_catalog/bindings/document.lm2#L110586)

  If `to` is NULL, this creates first a new target state in the automata and then adds a an ALL transition from the `from` state to the target state. That transition is an epsilon transition allowed only when all transitions from the `from` node have been activated.

  **Result:** the target state or NULL in case of error

  **Call shape [`xmlAutomataNewAllTrans`](../../docs/core_catalog/bindings/document.lm2#L110586):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewAllTrans(input_am input_from input_to input_lax)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:6273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6273)

  Source: [xmlregexp.c:6258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6258) · [xmlautomata.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-124) · [LMX adapter: document.lm2:110571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110571)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e2dc667c7bbeae5e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewCountTrans`](../../docs/core_catalog/bindings/document.lm2#L110713)

  If `to` is NULL, this creates first a new target state in the automata and then adds a transition from the `from` state to the target state activated by a succession of input of value `token` and whose number is between `min` and `max`

  **Result:** the target state or NULL in case of error

  **Call shape [`xmlAutomataNewCountTrans`](../../docs/core_catalog/bindings/document.lm2#L110713):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewCountTrans(input_am input_from input_to input_token input_min input_max input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:6008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6008)

  Source: [xmlregexp.c:5990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5990) · [xmlautomata.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-86) · [LMX adapter: document.lm2:110692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110692)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_73d72b15e254bb0a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewCountTrans2`](../../docs/core_catalog/bindings/document.lm2#L110651)

  If `to` is NULL, this creates first a new target state in the automata and then adds a transition from the `from` state to the target state activated by a succession of input of value `token` and `token2` and whose number is between `min` and `max`

  **Result:** the target state or NULL in case of error

  **Call shape [`xmlAutomataNewCountTrans2`](../../docs/core_catalog/bindings/document.lm2#L110651):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewCountTrans2(input_am input_from input_to input_token input_token2 input_min input_max input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:5913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5913)

  Source: [xmlregexp.c:5894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5894) · [xmlautomata.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-95) · [LMX adapter: document.lm2:110628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110628)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_de0a705aabe03bd0).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewCountedTrans`](../../docs/core_catalog/bindings/document.lm2#L110556)

  If `to` is NULL, this creates first a new target state in the automata and then adds an epsilon transition from the `from` state to the target state which will increment the counter provided

  **Result:** the target state or NULL in case of error

  **Call shape [`xmlAutomataNewCountedTrans`](../../docs/core_catalog/bindings/document.lm2#L110556):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewCountedTrans(input_am input_from input_to input_counter)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:6322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6322)

  Source: [xmlregexp.c:6308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6308) · [xmlautomata.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-135) · [LMX adapter: document.lm2:110542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110542)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c90fdcbc5703584f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewCounter`](../../docs/core_catalog/bindings/document.lm2#L110506)

  Create a new counter

  **Result:** the counter number or -1 in case of error

  **Call shape [`xmlAutomataNewCounter`](../../docs/core_catalog/bindings/document.lm2#L110506):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewCounter(input_am input_min input_max)
  ```

  <a id="worked-capi_8c58b7861cf116e2"></a>
  **LMX example · `xmlAutomataNewCounter`**

  Collect the inputs of `xmlAutomataNewCounter` in one method description.

  ```lm2
  ReadXmlAutomataNewCounter:
      @document\xml\libxml2\xmlAutomata: am
      int: min
      int: max
      return: document\xml\libxml2\XML_DEPRECATED_int
      run:
          return: document\xml\libxml2\xmlAutomataNewCounter(am min max)
  ```

  Calling `run` yields a `XML_DEPRECATED_int` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:6294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6294)

  Source: [xmlregexp.c:6283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6283) · [xmlautomata.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-147) · [LMX adapter: document.lm2:110495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110495)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8c58b7861cf116e2).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewCounterTrans`](../../docs/core_catalog/bindings/document.lm2#L110567)

  If `to` is NULL, this creates first a new target state in the automata and then adds an epsilon transition from the `from` state to the target state which will be allowed only if the counter is within the right range.

  **Result:** the target state or NULL in case of error

  **Call shape [`xmlAutomataNewCounterTrans`](../../docs/core_catalog/bindings/document.lm2#L110567):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewCounterTrans(input_am input_from input_to input_counter)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:6346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6346)

  Source: [xmlregexp.c:6332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6332) · [xmlautomata.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-141) · [LMX adapter: document.lm2:110542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110542)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_62ead8ceac0608b0).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewEpsilon`](../../docs/core_catalog/bindings/document.lm2#L110537)

  If `to` is NULL, this creates first a new target state in the automata and then adds an epsilon transition from the `from` state to the target state

  **Result:** the target state or NULL in case of error

  **Call shape [`xmlAutomataNewEpsilon`](../../docs/core_catalog/bindings/document.lm2#L110537):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewEpsilon(input_am input_from input_to)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:6248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6248)

  Source: [xmlregexp.c:6235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6235) · [xmlautomata.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-130) · [LMX adapter: document.lm2:110525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110525)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c5328f496a6c28ae).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewNegTrans`](../../docs/core_catalog/bindings/document.lm2#L110610)

  If `to` is NULL, this creates first a new target state in the automata and then adds a transition from the `from` state to the target state activated by any value except (`token`,`token2`) Note that if `token2` is not NULL, then (X, NULL) won't match to follow the semantic of XSD \#\#other

  **Result:** the target state or NULL in case of error

  **Call shape [`xmlAutomataNewNegTrans`](../../docs/core_catalog/bindings/document.lm2#L110610):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewNegTrans(input_am input_from input_to input_token input_token2 input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:5846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5846)

  Source: [xmlregexp.c:5828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5828) · [xmlautomata.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-77) · [LMX adapter: document.lm2:110591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110591)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e3794d415376009d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewOnceTrans`](../../docs/core_catalog/bindings/document.lm2#L110728)

  If `to` is NULL, this creates first a new target state in the automata and then adds a transition from the `from` state to the target state activated by a succession of input of value `token` and whose number is between `min` and `max`, moreover that transition can only be crossed once.

  **Result:** the target state or NULL in case of error

  **Call shape [`xmlAutomataNewOnceTrans`](../../docs/core_catalog/bindings/document.lm2#L110728):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewOnceTrans(input_am input_from input_to input_token input_min input_max input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:6174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6174)

  Source: [xmlregexp.c:6155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6155) · [xmlautomata.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-105) · [LMX adapter: document.lm2:110692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110692)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9543f77ca350f07d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewOnceTrans2`](../../docs/core_catalog/bindings/document.lm2#L110667)

  If `to` is NULL, this creates first a new target state in the automata and then adds a transition from the `from` state to the target state activated by a succession of input of value `token` and `token2` and whose number is between `min` and `max`, moreover that transition can only be crossed once.

  **Result:** the target state or NULL in case of error

  **Call shape [`xmlAutomataNewOnceTrans2`](../../docs/core_catalog/bindings/document.lm2#L110667):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewOnceTrans2(input_am input_from input_to input_token input_token2 input_min input_max input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:6086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6086)

  Source: [xmlregexp.c:6066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6066) · [xmlautomata.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-114) · [LMX adapter: document.lm2:110628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110628)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7fa71123c535976e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewState`](../../docs/core_catalog/bindings/document.lm2#L118222)

  Create a new disconnected state in the automata

  **Result:** the new state or NULL in case of error

  **Call shape [`xmlAutomataNewState`](../../docs/core_catalog/bindings/document.lm2#L118222):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewState(input_am)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:6229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6229)

  Source: [xmlregexp.c:6220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6220) · [xmlautomata.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-59) · [LMX adapter: document.lm2:118208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118208)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_04f3d747cc7b6e5d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewTransition`](../../docs/core_catalog/bindings/document.lm2#L110687)

  Add a transition.

  **Result:** the target state or NULL in case of error

  **Call shape [`xmlAutomataNewTransition`](../../docs/core_catalog/bindings/document.lm2#L110687):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewTransition(input_am input_from input_to input_token input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `to` is NULL, this creates first a new target state in the automata
  and then adds a transition from the `from` state to the target state
  activated by the value of `token`

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:5743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5743)

  Source: [xmlregexp.c:5726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5726) · [xmlautomata.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-62) · [LMX adapter: document.lm2:110672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110672)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_76eb637c9ec92c89).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataNewTransition2`](../../docs/core_catalog/bindings/document.lm2#L110623)

  If `to` is NULL, this creates first a new target state in the automata and then adds a transition from the `from` state to the target state activated by the value of `token`

  **Result:** the target state or NULL in case of error

  **Call shape [`xmlAutomataNewTransition2`](../../docs/core_catalog/bindings/document.lm2#L110623):**

  ```lm2
  document\xml\libxml2\xmlAutomataNewTransition2(input_am input_from input_to input_token input_token2 input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:5786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5786)

  Source: [xmlregexp.c:5770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5770) · [xmlautomata.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-69) · [LMX adapter: document.lm2:110591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110591)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_dbc3e2c06b908f86).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAutomataSetFinalState`](../../docs/core_catalog/bindings/document.lm2#L110520)

  Makes that state a final state

  **Result:** 0 or -1 in case of error

  **Call shape [`xmlAutomataSetFinalState`](../../docs/core_catalog/bindings/document.lm2#L110520):**

  ```lm2
  document\xml\libxml2\xmlAutomataSetFinalState(input_am input_state)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:5719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5719)

  Source: [xmlregexp.c:5709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5709) · [xmlautomata.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-55) · [LMX adapter: document.lm2:110511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110511)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a0faf7226d723b19).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeAutomata`](../../docs/core_catalog/bindings/document.lm2#L118193)

  Free an automata

  **Call shape [`xmlFreeAutomata`](../../docs/core_catalog/bindings/document.lm2#L118193):**

  ```lm2
  document\xml\libxml2\xmlFreeAutomata(input_am)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:5673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5673)

  Source: [xmlregexp.c:5665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5665) · [xmlautomata.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-48) · [LMX adapter: document.lm2:118187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118187)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ef5d71770a668b87).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewAutomata`](../../docs/core_catalog/bindings/document.lm2#L117031)

  Building API

  **Result:** the new object or NULL in case of failure

  **Call shape [`xmlNewAutomata`](../../docs/core_catalog/bindings/document.lm2#L117031):**

  ```lm2
  document\xml\libxml2\xmlNewAutomata()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create a new automata

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:5643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5643)

  Source: [xmlregexp.c:5635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5635) · [xmlautomata.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-40) · [LMX adapter: document.lm2:117024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117024)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_774b0c54f6a285af).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Regular expressions and execution contexts

| Arguments | Meaning and use |
| --- | --- |
| `exec`, `regexp`, `comp`, `value`, `data`, `nbval`, `nbneg`, `values` | A compiled regex, execution context and next token. Callback/data handles events, while values/nbval returns permissible next values. |

- [`document\xml\xmlRegExecErrInfo`](../../docs/core_catalog/bindings/document.lm2#L114613)

  Extract error information from the regexp execution. The parameter `string` will be updated with the value pushed and not accepted, the parameter `values` must point to an array of `nbval` string pointers on return nbval will contain the number of possible strings in that state and the `values` array will be updated with them. The string values returned will be freed with the `exec` context and don't need to be deallocated.

  **Result:** 0 in case of success or -1 in case of error.

  **Call shape [`xmlRegExecErrInfo`](../../docs/core_catalog/bindings/document.lm2#L114613):**

  ```lm2
  document\xml\libxml2\xmlRegExecErrInfo(input_exec input_string input_nbval input_nbneg input_values input_terminal)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:4456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-4456)

  Source: [xmlregexp.c:4436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-4436) · [xmlregexp.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlregexp.h&lang=en#line-100) · [LMX adapter: document.lm2:114593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114593)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_37d497b18f16a3b1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Regular expression](https://en.wikipedia.org/wiki/Regular_expression) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegExecNextValues`](../../docs/core_catalog/bindings/document.lm2#L114588)

  Extract information from the regexp execution. The parameter `values` must point to an array of `nbval` string pointers on return nbval will contain the number of possible strings in that state and the `values` array will be updated with them. The string values returned will be freed with the `exec` context and don't need to be deallocated.

  **Result:** 0 in case of success or -1 in case of error.

  **Call shape [`xmlRegExecNextValues`](../../docs/core_catalog/bindings/document.lm2#L114588):**

  ```lm2
  document\xml\libxml2\xmlRegExecNextValues(input_exec input_nbval input_nbneg input_values input_terminal)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:4431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-4431)

  Source: [xmlregexp.c:4413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-4413) · [xmlregexp.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlregexp.h&lang=en#line-93) · [LMX adapter: document.lm2:114571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114571)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b6c1f11ec205426d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Regular expression](https://en.wikipedia.org/wiki/Regular_expression) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegExecPushString`](../../docs/core_catalog/bindings/document.lm2#L114548)

  Push one input token in the execution context

  **Result:** 1 if the regexp reached a final state, 0 if non-final, and
  a negative value in case of error.

  **Call shape [`xmlRegExecPushString`](../../docs/core_catalog/bindings/document.lm2#L114548):**

  ```lm2
  document\xml\libxml2\xmlRegExecPushString(input_exec input_value input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:4196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-4196)

  Source: [xmlregexp.c:4184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-4184) · [xmlregexp.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlregexp.h&lang=en#line-81) · [LMX adapter: document.lm2:114537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114537)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b3dd04b21d789d73).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Regular expression](https://en.wikipedia.org/wiki/Regular_expression) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegExecPushString2`](../../docs/core_catalog/bindings/document.lm2#L114566)

  Push one input token in the execution context

  **Result:** 1 if the regexp reached a final state, 0 if non-final, and
  a negative value in case of error.

  **Call shape [`xmlRegExecPushString2`](../../docs/core_catalog/bindings/document.lm2#L114566):**

  ```lm2
  document\xml\libxml2\xmlRegExecPushString2(input_exec input_value input_value2 input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:4214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-4214)

  Source: [xmlregexp.c:4201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-4201) · [xmlregexp.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlregexp.h&lang=en#line-86) · [LMX adapter: document.lm2:114553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114553)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cb4af7b2e00350f7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Regular expression](https://en.wikipedia.org/wiki/Regular_expression) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegFreeExecCtxt`](../../docs/core_catalog/bindings/document.lm2#L119691)

  Free the structures associated to a regular expression evaluation context.

  **Call shape [`xmlRegFreeExecCtxt`](../../docs/core_catalog/bindings/document.lm2#L119691):**

  ```lm2
  document\xml\libxml2\xmlRegFreeExecCtxt(input_exec)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:3674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-3674)

  Source: [xmlregexp.c:3666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-3666) · [xmlregexp.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlregexp.h&lang=en#line-78) · [LMX adapter: document.lm2:119685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119685)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_22a11015eb53cdb2).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegFreeRegexp`](../../docs/core_catalog/bindings/document.lm2#L119712)

  Free a regexp.

  **Call shape [`xmlRegFreeRegexp`](../../docs/core_catalog/bindings/document.lm2#L119712):**

  ```lm2
  document\xml\libxml2\xmlRegFreeRegexp(input_regexp)
  ```

  **C implementation:** [xmlregexp.c:5597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5597)

  Source: [xmlregexp.c:5591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5591) · [xmlregexp.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlregexp.h&lang=en#line-44) · [LMX adapter: document.lm2:119707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119707)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_901c4a0771c995a7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Regular expression](https://en.wikipedia.org/wiki/Regular_expression) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegNewExecCtxt`](../../docs/core_catalog/bindings/document.lm2#L114644)

  The progressive API

  **Result:** the new context

  **Call shape [`xmlRegNewExecCtxt`](../../docs/core_catalog/bindings/document.lm2#L114644):**

  ```lm2
  document\xml\libxml2\xmlRegNewExecCtxt(input_comp input_callback input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Build a context used for progressive evaluation of a regexp.

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:3615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-3615)

  Source: [xmlregexp.c:3603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-3603) · [xmlregexp.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlregexp.h&lang=en#line-68) · [LMX adapter: document.lm2:114632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114632)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cbd561e9ff74475c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegexpCompile`](../../docs/core_catalog/bindings/document.lm2#L117746)

  The POSIX like API

  **Result:** the compiled expression or NULL in case of error

  **Call shape [`xmlRegexpCompile`](../../docs/core_catalog/bindings/document.lm2#L117746):**

  ```lm2
  document\xml\libxml2\xmlRegexpCompile(input_regexp)
  ```

  <a id="worked-capi_cfa196f97efa8598"></a>
  **LMX example · `xmlRegexpCompile`**

  Save the address returned by `xmlRegexpCompile` and check it before accessing the data.

  ```lm2
  @document\xml\libxml2\xmlRegexp: address := document\xml\libxml2\xmlRegexpCompile(regexp)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  Parses an XML Schemas regular expression.

  Parses a regular expression conforming to XML Schemas Part 2 Datatype
  Appendix F and builds an automata suitable for testing strings against
  that regular expression.

  </details>

  **C implementation:** [xmlregexp.c:5486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5486)

  Source: [xmlregexp.c:5475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5475) · [xmlregexp.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlregexp.h&lang=en#line-39) · [LMX adapter: document.lm2:117739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117739)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cfa196f97efa8598).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Regular expression](https://en.wikipedia.org/wiki/Regular_expression) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegexpExec`](../../docs/core_catalog/bindings/document.lm2#L114627)

  Check if the regular expression matches a string.

  **Result:** 1 if it matches, 0 if not and a negative value in case of error

  **Call shape [`xmlRegexpExec`](../../docs/core_catalog/bindings/document.lm2#L114627):**

  ```lm2
  document\xml\libxml2\xmlRegexpExec(input_comp input_value)
  ```

  **C implementation:** [xmlregexp.c:5536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5536)

  Source: [xmlregexp.c:5528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5528) · [xmlregexp.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlregexp.h&lang=en#line-46) · [LMX adapter: document.lm2:114618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114618)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b83ad0672e4d4a19).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Regular expression](https://en.wikipedia.org/wiki/Regular_expression) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegexpIsDeterminist`](../../docs/core_catalog/bindings/document.lm2#L119703)

  Check if the regular expression is deterministic.

  **Result:** 1 if it yes, 0 if not and a negative value in case
  of error

  **Call shape [`xmlRegexpIsDeterminist`](../../docs/core_catalog/bindings/document.lm2#L119703):**

  ```lm2
  document\xml\libxml2\xmlRegexpIsDeterminist(input_comp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DTD and XML Schemas require a deterministic content model,
  so the automaton compiled from the regex must be a DFA.

  The runtime of this function is quadratic in the number of
  outgoing edges, causing serious worst-case performance issues.

  </details>

  **C implementation:** [xmlregexp.c:5558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5558)

  Source: [xmlregexp.c:5542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5542) · [xmlregexp.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlregexp.h&lang=en#line-53) · [LMX adapter: document.lm2:119696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-119696)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_72e43d2b92ba2845).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Regular expression](https://en.wikipedia.org/wiki/Regular_expression) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegexpPrint`](../../docs/core_catalog/bindings/document.lm2#L109214)

  **Call shape [`xmlRegexpPrint`](../../docs/core_catalog/bindings/document.lm2#L109214):**

  ```lm2
  document\xml\libxml2\xmlRegexpPrint(input_output input_regexp)
  ```

  **C implementation:** [xmlregexp.c:5471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5471)

  Source: [xmlregexp.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlregexp.h&lang=en#line-50) · [LMX adapter: document.lm2:109207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109207)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a4233b219c513477).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Regular expression](https://en.wikipedia.org/wiki/Regular_expression) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### XPointer expressions

| Arguments | Meaning and use |
| --- | --- |
| `ctx`, `doc` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `str`, `here`, `origin` | Expression text/compiled form and result storage. Node/here/origin selects XPath/XPointer context nodes. |

- [`document\xml\xmlXPtrEval`](../../docs/core_catalog/bindings/document.lm2#L110118)

  Evaluate an XPointer expression.

  **Result:** the xmlXPathObject resulting from the evaluation or NULL
  in case of error.

  **Call shape [`xmlXPtrEval`](../../docs/core_catalog/bindings/document.lm2#L110118):**

  ```lm2
  document\xml\libxml2\xmlXPtrEval(input_str input_ctx)
  ```

  <a id="worked-capi_25050b49d133e7b1"></a>
  **LMX example · `xmlXPtrEval`**

  Save the address returned by `xmlXPtrEval` and check it before accessing the data.

  ```lm2
  @document\xml\libxml2\xmlXPathObject: address := document\xml\libxml2\xmlXPtrEval(str ctx)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  This function can only return nodesets. The caller has to
  free the object.

  </details>

  **C implementation:** [xpointer.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpointer.c&lang=en#line-607)

  Source: [xpointer.c:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpointer.c&lang=en#line-595) · [xpointer.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpointer.h&lang=en#line-44) · [LMX adapter: document.lm2:110109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110109)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_25050b49d133e7b1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlXPtrNewContext`](../../docs/core_catalog/bindings/document.lm2#L112163)

  Functions.

  **Result:** the xmlXPathContext just allocated.

  **Call shape [`xmlXPtrNewContext`](../../docs/core_catalog/bindings/document.lm2#L112163):**

  ```lm2
  document\xml\libxml2\xmlXPtrNewContext(input_doc input_here input_origin)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create a new XPointer context

  deprecated: Same as xmlXPathNewContext.

  </details>

  **C implementation:** [xpointer.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpointer.c&lang=en#line-583)

  Source: [xpointer.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpointer.c&lang=en#line-572) · [xpointer.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpointer.h&lang=en#line-35) · [LMX adapter: document.lm2:112152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112152)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ae34408b12da7ffa).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

<a id="purpose-network"></a>
## Retrieving external documents

HTTP helpers fetch an external resource and expose response status, headers and body data. Close the network context after reading.

| Arguments | Meaning and use |
| --- | --- |
| `ctx`, `ctxt` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `URL`, `contentType`, `filename`, `method`, `input`, `ilen`, `headers`, `redir` | Address, HTTP method, body/length and headers. ContentType/redir receives response metadata; dest/len supplies body-read storage. |

- [`document\xml\xmlNanoHTTPAuthHeader`](../../docs/core_catalog/bindings/document.lm2#L117331)

  **Call shape [`xmlNanoHTTPAuthHeader`](../../docs/core_catalog/bindings/document.lm2#L117331):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPAuthHeader(input_ctx)
  ```

  **C implementation:** [nanohttp.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-186)

  Source: [nanohttp.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=en#line-69) · [LMX adapter: document.lm2:117325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117325) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-2)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e159a90b65314056).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPCleanup`](../../docs/core_catalog/bindings/document.lm2#L116942)

  **Call shape [`xmlNanoHTTPCleanup`](../../docs/core_catalog/bindings/document.lm2#L116942):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPCleanup()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: HTTP support was removed in 2.15.

  </details>

  **C implementation:** [nanohttp.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-28)

  Source: [nanohttp.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-24) · [nanohttp.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=en#line-29) · [LMX adapter: document.lm2:116874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116874)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a6ed54e84f47c364).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPClose`](../../docs/core_catalog/bindings/document.lm2#L117282)

  **Call shape [`xmlNanoHTTPClose`](../../docs/core_catalog/bindings/document.lm2#L117282):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPClose(input_ctx)
  ```

  **C implementation:** [nanohttp.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-89)

  Source: [nanohttp.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=en#line-95) · [LMX adapter: document.lm2:117276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117276) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-2)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_204366aa37c4d91e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPContentLength`](../../docs/core_catalog/bindings/document.lm2#L117266)

  **Call shape [`xmlNanoHTTPContentLength`](../../docs/core_catalog/bindings/document.lm2#L117266):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPContentLength(input_ctx)
  ```

  <a id="worked-capi_60f7fa9c1e6274db"></a>
  **LMX example · `xmlNanoHTTPContentLength`**

  Collect the inputs of `xmlNanoHTTPContentLength` in one method description.

  ```lm2
  ReadXmlNanoHTTPContentLength:
      @: ctx
      return: document\xml\libxml2\XML_DEPRECATED_int
      run:
          return: document\xml\libxml2\xmlNanoHTTPContentLength(ctx)
  ```

  Calling `run` yields a `XML_DEPRECATED_int` value that another method of the same input type can receive.

  **C implementation:** [nanohttp.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-197)

  Source: [nanohttp.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=en#line-75) · [LMX adapter: document.lm2:117260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117260) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-2)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_60f7fa9c1e6274db).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPEncoding`](../../docs/core_catalog/bindings/document.lm2#L117337)

  **Call shape [`xmlNanoHTTPEncoding`](../../docs/core_catalog/bindings/document.lm2#L117337):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPEncoding(input_ctx)
  ```

  **C implementation:** [nanohttp.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-219)

  Source: [nanohttp.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=en#line-78) · [LMX adapter: document.lm2:117325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117325) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-2)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b6aca7df5bc60724).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPFetch`](../../docs/core_catalog/bindings/document.lm2#L108316)

  **Call shape [`xmlNanoHTTPFetch`](../../docs/core_catalog/bindings/document.lm2#L108316):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPFetch(input_URL input_filename input_contentType)
  ```

  **C implementation:** [nanohttp.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-147)

  Source: [nanohttp.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=en#line-35) · [LMX adapter: document.lm2:108305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108305) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-2)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_77d761177be086e3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPInit`](../../docs/core_catalog/bindings/document.lm2#L116947)

  **Call shape [`xmlNanoHTTPInit`](../../docs/core_catalog/bindings/document.lm2#L116947):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPInit()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: HTTP support was removed in 2.15.

  </details>

  **C implementation:** [nanohttp.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-21)

  Source: [nanohttp.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-17) · [nanohttp.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=en#line-26) · [LMX adapter: document.lm2:116874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116874)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6d0bbe59924a0ce3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPMethod`](../../docs/core_catalog/bindings/document.lm2#L108211)

  **Call shape [`xmlNanoHTTPMethod`](../../docs/core_catalog/bindings/document.lm2#L108211):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPMethod(input_URL input_method input_input input_contentType input_headers input_ilen)
  ```

  **C implementation:** [nanohttp.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-128)

  Source: [nanohttp.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=en#line-40) · [LMX adapter: document.lm2:108190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108190) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-2)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d1f84c87560d1a19).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPMethodRedir`](../../docs/core_catalog/bindings/document.lm2#L108240)

  **Call shape [`xmlNanoHTTPMethodRedir`](../../docs/core_catalog/bindings/document.lm2#L108240):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPMethodRedir(input_URL input_method input_input input_contentType input_redir input_headers input_ilen)
  ```

  **C implementation:** [nanohttp.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-105)

  Source: [nanohttp.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=en#line-48) · [LMX adapter: document.lm2:108216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108216) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-2)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_77c85085ee6a470a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPMimeType`](../../docs/core_catalog/bindings/document.lm2#L117343)

  **Call shape [`xmlNanoHTTPMimeType`](../../docs/core_catalog/bindings/document.lm2#L117343):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPMimeType(input_ctx)
  ```

  **C implementation:** [nanohttp.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-230)

  Source: [nanohttp.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=en#line-81) · [LMX adapter: document.lm2:117325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117325) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-2)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a3b54dc6c65785f8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPOpen`](../../docs/core_catalog/bindings/document.lm2#L108631)

  **Call shape [`xmlNanoHTTPOpen`](../../docs/core_catalog/bindings/document.lm2#L108631):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPOpen(input_URL input_contentType)
  ```

  **C implementation:** [nanohttp.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-48)

  Source: [nanohttp.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=en#line-57) · [LMX adapter: document.lm2:108622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108622) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-2)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_edaedf2106f7b7bf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPOpenRedir`](../../docs/core_catalog/bindings/document.lm2#L108648)

  **Call shape [`xmlNanoHTTPOpenRedir`](../../docs/core_catalog/bindings/document.lm2#L108648):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPOpenRedir(input_URL input_contentType input_redir)
  ```

  **C implementation:** [nanohttp.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-63)

  Source: [nanohttp.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=en#line-61) · [LMX adapter: document.lm2:108636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108636) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-2)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2386403e898a9971).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPRead`](../../docs/core_catalog/bindings/document.lm2#L109269)

  **Call shape [`xmlNanoHTTPRead`](../../docs/core_catalog/bindings/document.lm2#L109269):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPRead(input_ctx input_dest input_len)
  ```

  **C implementation:** [nanohttp.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-79)

  Source: [nanohttp.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=en#line-84) · [LMX adapter: document.lm2:109258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109258) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-2)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cdb46916e59747b5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPRedir`](../../docs/core_catalog/bindings/document.lm2#L117349)

  **Call shape [`xmlNanoHTTPRedir`](../../docs/core_catalog/bindings/document.lm2#L117349):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPRedir(input_ctx)
  ```

  **C implementation:** [nanohttp.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-208)

  Source: [nanohttp.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=en#line-72) · [LMX adapter: document.lm2:117325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117325) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-2)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_047b67719597c85a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPReturnCode`](../../docs/core_catalog/bindings/document.lm2#L117272)

  **Call shape [`xmlNanoHTTPReturnCode`](../../docs/core_catalog/bindings/document.lm2#L117272):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPReturnCode(input_ctx)
  ```

  **C implementation:** [nanohttp.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-175)

  Source: [nanohttp.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=en#line-66) · [LMX adapter: document.lm2:117260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117260) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-2)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_35ab21dfb551961c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPSave`](../../docs/core_catalog/bindings/document.lm2#L109253)

  **Call shape [`xmlNanoHTTPSave`](../../docs/core_catalog/bindings/document.lm2#L109253):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPSave(input_ctxt input_filename)
  ```

  **C implementation:** [nanohttp.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-162)

  Source: [nanohttp.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=en#line-90) · [LMX adapter: document.lm2:109245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109245) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-2)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c0bc5011f5e2f645).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNanoHTTPScanProxy`](../../docs/core_catalog/bindings/document.lm2#L107749)

  **Call shape [`xmlNanoHTTPScanProxy`](../../docs/core_catalog/bindings/document.lm2#L107749):**

  ```lm2
  document\xml\libxml2\xmlNanoHTTPScanProxy(input_URL)
  ```

  **C implementation:** [nanohttp.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-36)

  Source: [nanohttp.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=en#line-32) · [LMX adapter: document.lm2:107743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107743) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-2)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_999f21d16578d648).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

<a id="purpose-io"></a>
## Input, output and buffers

Input handlers connect a URI or file to byte reading. Open, read and close form one set; registration selects a handler for a matching source.

| Arguments | Meaning and use |
| --- | --- |
| `ctxt` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `context`, `filename`, `buffer`, `len`, `path`, `matchFunc`, `openFunc`, `readFunc` | An I/O resource and callbacks to open, read/write and close it. A buffer has a length; context/ioctx links calls for the same resource. |

- [`document\xml\xmlCheckFilename`](../../docs/core_catalog/bindings/document.lm2#L107953)

  if stat is not available on the target machine,

  **Result:** 0 if stat fails, 2 if stat succeeds and the file is
  a directory, 1 otherwise.

  **Call shape [`xmlCheckFilename`](../../docs/core_catalog/bindings/document.lm2#L107953):**

  ```lm2
  document\xml\libxml2\xmlCheckFilename(input_path)
  ```

  <a id="worked-capi_bb182d0fdc95d7f7"></a>
  **LMX example · `xmlCheckFilename`**

  Collect the inputs of `xmlCheckFilename` in one method description.

  ```lm2
  ReadXmlCheckFilename:
      const: @char: path
      return: document\xml\libxml2\XML_DEPRECATED_int
      run:
          return: document\xml\libxml2\xmlCheckFilename(path)
  ```

  Calling `run` yields a `XML_DEPRECATED_int` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlIO.c:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-635)

  Source: [xmlIO.c:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-625) · [xmlIO.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-337) · [LMX adapter: document.lm2:107946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107946)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bb182d0fdc95d7f7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCheckHTTPInput`](../../docs/core_catalog/bindings/document.lm2#L114232)

  **Call shape [`xmlCheckHTTPInput`](../../docs/core_catalog/bindings/document.lm2#L114232):**

  ```lm2
  document\xml\libxml2\xmlCheckHTTPInput(input_ctxt input_ret)
  ```

  **C implementation:** [parserInternals.c:2415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-2415)

  Source: [xmlIO.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-322) · [LMX adapter: document.lm2:114223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114223)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ddaab9a35233f1b4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCheckVersion`](../../docs/core_catalog/bindings/document.lm2#L108185)

  check the compiled lib version against the include one.

  **Call shape [`xmlCheckVersion`](../../docs/core_catalog/bindings/document.lm2#L108185):**

  ```lm2
  document\xml\libxml2\xmlCheckVersion(input_version)
  ```

  **C implementation:** [parserInternals.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-72)

  Source: [parserInternals.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-66) · [xmlexports.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlexports.h&lang=en#line-90) · [LMX adapter: document.lm2:108180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108180)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_865b38068cd7cbfc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCleanupInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L117146)

  Interfaces for input

  **Call shape [`xmlCleanupInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L117146):**

  ```lm2
  document\xml\libxml2\xmlCleanupInputCallbacks()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  clears the entire input callback table. this includes the
  compiled-in I/O.

  </details>

  **C implementation:** [xmlIO.c:2851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2851)

  Source: [xmlIO.c:2846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2846) · [xmlIO.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-186) · [LMX adapter: document.lm2:117135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117135)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0c74599ac68e6961).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFileClose`](../../docs/core_catalog/bindings/document.lm2#L117250)

  **Result:** 0 or -1 an error code case of error

  **Call shape [`xmlFileClose`](../../docs/core_catalog/bindings/document.lm2#L117250):**

  ```lm2
  document\xml\libxml2\xmlFileClose(input_context)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlIO.c:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-1041)

  Source: [xmlIO.c:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-1034) · [xmlIO.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-352) · [LMX adapter: document.lm2:117244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117244)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f8a10795fee2c6ce).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFileMatch`](../../docs/core_catalog/bindings/document.lm2#L107791)

  **Call shape [`xmlFileMatch`](../../docs/core_catalog/bindings/document.lm2#L107791):**

  ```lm2
  document\xml\libxml2\xmlFileMatch(input_filename)
  ```

  **C implementation:** [xmlIO.c:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-881)

  Source: [xmlIO.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-341) · [LMX adapter: document.lm2:107786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107786)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fa54c07bff3fac4c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFileOpen`](../../docs/core_catalog/bindings/document.lm2#L107820)

  **Result:** an IO context or NULL in case or failure

  **Call shape [`xmlFileOpen`](../../docs/core_catalog/bindings/document.lm2#L107820):**

  ```lm2
  document\xml\libxml2\xmlFileOpen(input_filename)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlIO.c:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-953)

  Source: [xmlIO.c:946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-946) · [xmlIO.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-344) · [LMX adapter: document.lm2:107814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107814)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7b7547100b950b8e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFileRead`](../../docs/core_catalog/bindings/document.lm2#L109284)

  **Result:** the number of bytes read or < 0 in case of failure

  **Call shape [`xmlFileRead`](../../docs/core_catalog/bindings/document.lm2#L109284):**

  ```lm2
  document\xml\libxml2\xmlFileRead(input_context input_buffer input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlIO.c:969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-969)

  Source: [xmlIO.c:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-960) · [xmlIO.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-347) · [LMX adapter: document.lm2:109274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109274)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_168eaf0500a016b1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIOHTTPClose`](../../docs/core_catalog/bindings/document.lm2#L117256)

  **Call shape [`xmlIOHTTPClose`](../../docs/core_catalog/bindings/document.lm2#L117256):**

  ```lm2
  document\xml\libxml2\xmlIOHTTPClose(input_context)
  ```

  **C implementation:** [nanohttp.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-293)

  Source: [xmlIO.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-378) · [LMX adapter: document.lm2:117244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117244) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-2)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b612567c44953abb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIOHTTPMatch`](../../docs/core_catalog/bindings/document.lm2#L107797)

  IGNORE

  **Call shape [`xmlIOHTTPMatch`](../../docs/core_catalog/bindings/document.lm2#L107797):**

  ```lm2
  document\xml\libxml2\xmlIOHTTPMatch(input_filename)
  ```

  **C implementation:** [nanohttp.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-241)

  Source: [xmlIO.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-355) · [LMX adapter: document.lm2:107786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107786) · [xmlIO.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-358) · [LMX adapter: document.lm2:107786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107786)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5332422e4e9a7761).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIOHTTPOpen`](../../docs/core_catalog/bindings/document.lm2#L107825)

  **Call shape [`xmlIOHTTPOpen`](../../docs/core_catalog/bindings/document.lm2#L107825):**

  ```lm2
  document\xml\libxml2\xmlIOHTTPOpen(input_filename)
  ```

  **C implementation:** [nanohttp.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-252)

  Source: [xmlIO.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-361) · [LMX adapter: document.lm2:107814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107814)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_58addad0b88a4272).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIOHTTPOpenW`](../../docs/core_catalog/bindings/document.lm2#L108476)

  **Call shape [`xmlIOHTTPOpenW`](../../docs/core_catalog/bindings/document.lm2#L108476):**

  ```lm2
  document\xml\libxml2\xmlIOHTTPOpenW(input_post_uri input_compression)
  ```

  **C implementation:** [nanohttp.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-265)

  Source: [xmlIO.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-368) · [LMX adapter: document.lm2:108467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108467) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-2)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_79f5dce2dd025752).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIOHTTPRead`](../../docs/core_catalog/bindings/document.lm2#L109294)

  **Call shape [`xmlIOHTTPRead`](../../docs/core_catalog/bindings/document.lm2#L109294):**

  ```lm2
  document\xml\libxml2\xmlIOHTTPRead(input_context input_buffer input_len)
  ```

  **C implementation:** [nanohttp.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-281)

  Source: [xmlIO.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-373) · [LMX adapter: document.lm2:109274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109274) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-2)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6aab0cf2d6f129bb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPopInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L117004)

  Clear the top input callback from the input stack. this includes the compiled-in I/O.

  **Result:** the number of input callback registered or -1 in case of error.

  **Call shape [`xmlPopInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L117004):**

  ```lm2
  document\xml\libxml2\xmlPopInputCallbacks()
  ```

  **C implementation:** [xmlIO.c:2834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2834)

  Source: [xmlIO.c:2827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2827) · [xmlIO.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-193) · [LMX adapter: document.lm2:116975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116975)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bd1c5757646c61a3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegisterDefaultInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L117182)

  Registers the default compiled-in I/O handlers.

  **Call shape [`xmlRegisterDefaultInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L117182):**

  ```lm2
  document\xml\libxml2\xmlRegisterDefaultInputCallbacks()
  ```

  **C implementation:** [xmlIO.c:2823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2823)

  Source: [xmlIO.c:2819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2819) · [xmlIO.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-196) · [LMX adapter: document.lm2:117135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117135)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f5a0e0edaa5a7138).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegisterHTTPPostCallbacks`](../../docs/core_catalog/bindings/document.lm2#L116952)

  **Call shape [`xmlRegisterHTTPPostCallbacks`](../../docs/core_catalog/bindings/document.lm2#L116952):**

  ```lm2
  document\xml\libxml2\xmlRegisterHTTPPostCallbacks()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: HTTP support was removed in 2.15.

  </details>

  **C implementation:** [nanohttp.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-302)

  Source: [nanohttp.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-298) · [xmlIO.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-365) · [LMX adapter: document.lm2:116874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116874)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cd66fbe6e088b682).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegisterInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L116707)

  Register a new set of I/O callback for handling parser input.

  **Result:** the registered handler number or -1 in case of error

  **Call shape [`xmlRegisterInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L116707):**

  ```lm2
  document\xml\libxml2\xmlRegisterInputCallbacks(input_matchFunc input_openFunc input_readFunc input_closeFunc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #xmlCtxtSetResourceLoader or similar functions.

  </details>

  **C implementation:** [xmlIO.c:2804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2804)

  Source: [xmlIO.c:2792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2792) · [xmlIO.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-240) · [LMX adapter: document.lm2:116694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116694)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_71a045f9dc980c1f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

[All operator groups](../operators.en.md)
