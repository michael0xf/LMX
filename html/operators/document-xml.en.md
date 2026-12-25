# XML documents

XML documents — the Apache APR-util and libxml2 libraries.

[All operator groups](../operators.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document.xml`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L104976) | XML parsing, creation and editing, XPath queries and document validation. |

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

- [`document.xml\xmlFreePattern`](../../docs/core_catalog/bindings/document.lm2#L117076)

  Free up the memory allocated by `comp`

  **Call shape [`xmlFreePattern`](../../docs/core_catalog/bindings/document.lm2#L117076):**

  ```lm2
  document.xml\libxml2\xmlFreePattern(input_comp)
  ```

  **C implementation:** [pattern.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-222)

  Source: [pattern.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-216) · [pattern.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=en#line-45) · [LMX adapter: document.lm2:117071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117071)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b4104191c4ee0c99).

  <a id="reading-method-capi_b4104191c4ee0c99"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlFreePatternList`](../../docs/core_catalog/bindings/document.lm2#L117082)

  Free up the memory allocated by all the elements of `comp`

  **Call shape [`xmlFreePatternList`](../../docs/core_catalog/bindings/document.lm2#L117082):**

  ```lm2
  document.xml\libxml2\xmlFreePatternList(input_comp)
  ```

  **C implementation:** [pattern.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-262)

  Source: [pattern.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-256) · [pattern.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=en#line-48) · [LMX adapter: document.lm2:117071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117071)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f8c1573992f99c54).

  <a id="reading-method-capi_f8c1573992f99c54"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlFreeStreamCtxt`](../../docs/core_catalog/bindings/document.lm2#L117217)

  Free the stream context

  **Call shape [`xmlFreeStreamCtxt`](../../docs/core_catalog/bindings/document.lm2#L117217):**

  ```lm2
  document.xml\libxml2\xmlFreeStreamCtxt(input_stream)
  ```

  **C implementation:** [pattern.c:1548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-1548)

  Source: [pattern.c:1542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-1542) · [pattern.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=en#line-80) · [LMX adapter: document.lm2:117212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117212)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5990d4940586f60c).

  <a id="reading-method-capi_5990d4940586f60c"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlPatternCompileSafe`](../../docs/core_catalog/bindings/document.lm2#L107706)

  Compile a pattern.

  **Result:** 0 on success, 1 on error, -1 if a memory allocation failed.

  **Call shape [`xmlPatternCompileSafe`](../../docs/core_catalog/bindings/document.lm2#L107706):**

  ```lm2
  document.xml\libxml2\xmlPatternCompileSafe(input_pattern input_dict input_flags input_namespaces input_patternOut)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.13.0

  </details>

  **C implementation:** [pattern.c:2078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2078)

  Source: [pattern.c:2065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2065) · [pattern.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=en#line-56) · [LMX adapter: document.lm2:107691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107691)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_11a959fa37667ee0).

  <a id="reading-method-capi_11a959fa37667ee0"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlPatternFromRoot`](../../docs/core_catalog/bindings/document.lm2#L117035)

  Check if the pattern must be looked at from the root.

  **Result:** 1 if true, 0 if false and -1 in case of error

  **Call shape [`xmlPatternFromRoot`](../../docs/core_catalog/bindings/document.lm2#L117035):**

  ```lm2
  document.xml\libxml2\xmlPatternFromRoot(input_comp)
  ```

  **C implementation:** [pattern.c:2345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2345)

  Source: [pattern.c:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2338) · [pattern.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=en#line-76) · [LMX adapter: document.lm2:117028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117028)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c19eb807171847ae).

  <a id="reading-method-capi_c19eb807171847ae"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlPatternGetStreamCtxt`](../../docs/core_catalog/bindings/document.lm2#L117067)

  Get a streaming context for that pattern Use #xmlFreeStreamCtxt to free the context.

  **Result:** a pointer to the context or NULL in case of failure

  **Call shape [`xmlPatternGetStreamCtxt`](../../docs/core_catalog/bindings/document.lm2#L117067):**

  ```lm2
  document.xml\libxml2\xmlPatternGetStreamCtxt(input_comp)
  ```

  **C implementation:** [pattern.c:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2242)

  Source: [pattern.c:2234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2234) · [pattern.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=en#line-78) · [LMX adapter: document.lm2:117060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117060)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1bb57b191ff8cd26).

  <a id="reading-method-capi_1bb57b191ff8cd26"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlPatternMatch`](../../docs/core_catalog/bindings/document.lm2#L112042)

  Test whether the node matches the pattern

  **Result:** 1 if it matches, 0 if it doesn't and -1 in case of failure

  **Call shape [`xmlPatternMatch`](../../docs/core_catalog/bindings/document.lm2#L112042):**

  ```lm2
  document.xml\libxml2\xmlPatternMatch(input_comp input_node)
  ```

  **C implementation:** [pattern.c:2218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2218)

  Source: [pattern.c:2210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2210) · [pattern.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=en#line-62) · [LMX adapter: document.lm2:112033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112033)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_504adcf6dcf62f37).

  <a id="reading-method-capi_504adcf6dcf62f37"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlPatternMaxDepth`](../../docs/core_catalog/bindings/document.lm2#L117042)

  Check the maximum depth reachable by a pattern

  **Result:** -2 if no limit (using //), otherwise the depth,
  and -1 in case of error

  **Call shape [`xmlPatternMaxDepth`](../../docs/core_catalog/bindings/document.lm2#L117042):**

  ```lm2
  document.xml\libxml2\xmlPatternMaxDepth(input_comp)
  ```

  <a id="worked-capi_39c96492762a0ae4"></a>
  **LMX example · `xmlPatternMaxDepth`**

  Compare the result of `xmlPatternMaxDepth` with a threshold of 16, including the boundary.

  ```lm2
  int:
      measured := document.xml\libxml2\xmlPatternMaxDepth(comp)
      atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [pattern.c:2297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2297)

  Source: [pattern.c:2289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2289) · [pattern.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=en#line-72) · [LMX adapter: document.lm2:117028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117028)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_39c96492762a0ae4).

  <a id="reading-method-capi_39c96492762a0ae4"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlPatternMinDepth`](../../docs/core_catalog/bindings/document.lm2#L117049)

  Check the minimum depth reachable by a pattern, 0 mean the / or . are part of the set.

  **Result:** -1 in case of error otherwise the depth,

  **Call shape [`xmlPatternMinDepth`](../../docs/core_catalog/bindings/document.lm2#L117049):**

  ```lm2
  document.xml\libxml2\xmlPatternMinDepth(input_comp)
  ```

  **C implementation:** [pattern.c:2322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2322)

  Source: [pattern.c:2314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2314) · [pattern.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=en#line-74) · [LMX adapter: document.lm2:117028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117028)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fff975d22ba69cf6).

  <a id="reading-method-capi_fff975d22ba69cf6"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlPatternStreamable`](../../docs/core_catalog/bindings/document.lm2#L117056)

  Check if the pattern is streamable i.e. #xmlPatternGetStreamCtxt should work.

  **Result:** 1 if streamable, 0 if not and -1 in case of error.

  **Call shape [`xmlPatternStreamable`](../../docs/core_catalog/bindings/document.lm2#L117056):**

  ```lm2
  document.xml\libxml2\xmlPatternStreamable(input_comp)
  ```

  **C implementation:** [pattern.c:2278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2278)

  Source: [pattern.c:2270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2270) · [pattern.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=en#line-70) · [LMX adapter: document.lm2:117028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117028)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a2945aa41b65f53f).

  <a id="reading-method-capi_a2945aa41b65f53f"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlPatterncompile`](../../docs/core_catalog/bindings/document.lm2#L107686)

  Compile a pattern.

  **Result:** the compiled form of the pattern or NULL in case of error

  **Call shape [`xmlPatterncompile`](../../docs/core_catalog/bindings/document.lm2#L107686):**

  ```lm2
  document.xml\libxml2\xmlPatterncompile(input_pattern input_dict input_flags input_namespaces)
  ```

  **C implementation:** [pattern.c:2203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2203)

  Source: [pattern.c:2193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2193) · [pattern.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=en#line-51) · [LMX adapter: document.lm2:107673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107673)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f04d436c85b1fcb3).

  <a id="reading-method-capi_f04d436c85b1fcb3"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlStreamPop`](../../docs/core_catalog/bindings/document.lm2#L117200)

  push one level from the stream.

  **Result:** -1 in case of error, 0 otherwise.

  **Call shape [`xmlStreamPop`](../../docs/core_catalog/bindings/document.lm2#L117200):**

  ```lm2
  document.xml\libxml2\xmlStreamPop(input_stream)
  ```

  **C implementation:** [pattern.c:2001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2001)

  Source: [pattern.c:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-1994) · [pattern.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=en#line-95) · [LMX adapter: document.lm2:117193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117193)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a510e8c2c6d1e8c1).

  <a id="reading-method-capi_a510e8c2c6d1e8c1"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlStreamPush`](../../docs/core_catalog/bindings/document.lm2#L112501)

  Push new data onto the stream. NOTE: if the call #xmlPatterncompile indicated a dictionary, then strings for name and ns will be expected to come from the dictionary. Both `name` and `ns` being NULL means the / i.e. the root of the document. This can also act as a reset. Otherwise the function will act as if it has been given an element-node.

  **Result:** -1 in case of error, 1 if the current state in the stream is a
  match and 0 otherwise.

  **Call shape [`xmlStreamPush`](../../docs/core_catalog/bindings/document.lm2#L112501):**

  ```lm2
  document.xml\libxml2\xmlStreamPush(input_stream input_name input_ns)
  ```

  **C implementation:** [pattern.c:1940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-1940)

  Source: [pattern.c:1925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-1925) · [pattern.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=en#line-87) · [LMX adapter: document.lm2:112488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112488)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_14727a8fbe2a029f).

  <a id="reading-method-capi_14727a8fbe2a029f"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlStreamPushAttr`](../../docs/core_catalog/bindings/document.lm2#L112510)

  Push new attribute data onto the stream.

  **Result:** -1 in case of error, 1 if the current state in the stream
  is a match and 0 otherwise.

  **Call shape [`xmlStreamPushAttr`](../../docs/core_catalog/bindings/document.lm2#L112510):**

  ```lm2
  document.xml\libxml2\xmlStreamPushAttr(input_stream input_name input_ns)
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

  Source: [pattern.c:1971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-1971) · [pattern.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=en#line-91) · [LMX adapter: document.lm2:112488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112488)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b6787248c3e97fb9).

  <a id="reading-method-capi_b6787248c3e97fb9"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlStreamPushNode`](../../docs/core_catalog/bindings/document.lm2#L112530)

  Push new data onto the stream. NOTE: if the call #xmlPatterncompile indicated a dictionary, then strings for name and ns will be expected to come from the dictionary. Both `name` and `ns` being NULL means the / i.e. the root of the document. This can also act as a reset. Different from #xmlStreamPush this function can be fed with nodes of type: element-, attribute-, text-, cdata-section-, comment- and processing-instruction-node.

  **Result:** -1 in case of error, 1 if the current state in the stream is a
  match and 0 otherwise.

  **Call shape [`xmlStreamPushNode`](../../docs/core_catalog/bindings/document.lm2#L112530):**

  ```lm2
  document.xml\libxml2\xmlStreamPushNode(input_stream input_name input_ns input_nodeType)
  ```

  **C implementation:** [pattern.c:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-1963)

  Source: [pattern.c:1945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-1945) · [pattern.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=en#line-82) · [LMX adapter: document.lm2:112515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112515)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9b9f862e4e5fa34a).

  <a id="reading-method-capi_9b9f862e4e5fa34a"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlStreamWantsAnyNode`](../../docs/core_catalog/bindings/document.lm2#L117208)

  Query if the streaming pattern additionally needs to be fed with text-, cdata-section-, comment- and processing-instruction-nodes. If the result is 0 then only element-nodes and attribute-nodes need to be pushed.

  **Result:** 1 in case of need of nodes of the above described types,
  0 otherwise. -1 on API errors.

  **Call shape [`xmlStreamWantsAnyNode`](../../docs/core_catalog/bindings/document.lm2#L117208):**

  ```lm2
  document.xml\libxml2\xmlStreamWantsAnyNode(input_stream)
  ```

  **C implementation:** [pattern.c:2047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2047)

  Source: [pattern.c:2036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fpattern.c&lang=en#line-2036) · [pattern.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fpattern.h&lang=en#line-97) · [LMX adapter: document.lm2:117193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117193)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cd7c181271118f53).

  <a id="reading-method-capi_cd7c181271118f53"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlTextReaderPreservePattern`](../../docs/core_catalog/bindings/document.lm2#L112800)

  This tells the XML Reader to preserve all nodes matched by the pattern. The caller must also use #xmlTextReaderCurrentDoc to keep an handle on the resulting document once parsing has finished

  **Result:** a non-negative number in case of success and -1 in case of error

  **Call shape [`xmlTextReaderPreservePattern`](../../docs/core_catalog/bindings/document.lm2#L112800):**

  ```lm2
  document.xml\libxml2\xmlTextReaderPreservePattern(input_reader input_pattern input_namespaces)
  ```

  **C implementation:** [xmlreader.c:3851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3851)

  Source: [xmlreader.c:3840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlreader.c&lang=en#line-3840) · [xmlreader.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlreader.h&lang=en#line-285) · [LMX adapter: document.lm2:112788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112788)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_936ce7ac85ef8c70).

  <a id="reading-method-capi_936ce7ac85ef8c70"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

### Building automata

| Arguments | Meaning and use |
| --- | --- |
| `am`, `from`, `to`, `token`, `data`, `min`, `max`, `token2` | An automaton, source/destination states and transition label. Min/max/counter bounds repetition; data is passed to the transition handler. |

- [`document.xml\xmlAutomataCompile`](../../docs/core_catalog/bindings/document.lm2#L115644)

  Compile the automata into a Reg Exp ready for being executed. The automata should be free after this point.

  **Result:** the compiled regexp or NULL in case of error

  **Call shape [`xmlAutomataCompile`](../../docs/core_catalog/bindings/document.lm2#L115644):**

  ```lm2
  document.xml\libxml2\xmlAutomataCompile(input_am)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:6366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6366)

  Source: [xmlregexp.c:6356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6356) · [xmlautomata.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-153) · [LMX adapter: document.lm2:115637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115637)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_73c1265e67b2cbc2).

  <a id="reading-method-capi_73c1265e67b2cbc2"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlAutomataGetInitState`](../../docs/core_catalog/bindings/document.lm2#L115655)

  Initial state lookup

  **Result:** the initial state of the automata

  **Call shape [`xmlAutomataGetInitState`](../../docs/core_catalog/bindings/document.lm2#L115655):**

  ```lm2
  document.xml\libxml2\xmlAutomataGetInitState(input_am)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:5703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5703)

  Source: [xmlregexp.c:5694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5694) · [xmlautomata.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-52) · [LMX adapter: document.lm2:115648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115648)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_07df8119261b24cb).

  <a id="reading-method-capi_07df8119261b24cb"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlAutomataIsDeterminist`](../../docs/core_catalog/bindings/document.lm2#L115623)

  Checks if an automata is determinist.

  **Result:** 1 if true, 0 if not, and -1 in case of error

  **Call shape [`xmlAutomataIsDeterminist`](../../docs/core_catalog/bindings/document.lm2#L115623):**

  ```lm2
  document.xml\libxml2\xmlAutomataIsDeterminist(input_am)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:6388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6388)

  Source: [xmlregexp.c:6379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6379) · [xmlautomata.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-156) · [LMX adapter: document.lm2:115616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115616)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2374d5b61f79312d).

  <a id="reading-method-capi_2374d5b61f79312d"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlAutomataNewAllTrans`](../../docs/core_catalog/bindings/document.lm2#L108181)

  If `to` is NULL, this creates first a new target state in the automata and then adds a an ALL transition from the `from` state to the target state. That transition is an epsilon transition allowed only when all transitions from the `from` node have been activated.

  **Result:** the target state or NULL in case of error

  **Call shape [`xmlAutomataNewAllTrans`](../../docs/core_catalog/bindings/document.lm2#L108181):**

  ```lm2
  document.xml\libxml2\xmlAutomataNewAllTrans(input_am input_from input_to input_lax)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:6273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6273)

  Source: [xmlregexp.c:6258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6258) · [xmlautomata.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-124) · [LMX adapter: document.lm2:108167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108167)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e2dc667c7bbeae5e).

  <a id="reading-method-capi_e2dc667c7bbeae5e"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlAutomataNewCountTrans`](../../docs/core_catalog/bindings/document.lm2#L108300)

  If `to` is NULL, this creates first a new target state in the automata and then adds a transition from the `from` state to the target state activated by a succession of input of value `token` and whose number is between `min` and `max`

  **Result:** the target state or NULL in case of error

  **Call shape [`xmlAutomataNewCountTrans`](../../docs/core_catalog/bindings/document.lm2#L108300):**

  ```lm2
  document.xml\libxml2\xmlAutomataNewCountTrans(input_am input_from input_to input_token input_min input_max input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:6008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6008)

  Source: [xmlregexp.c:5990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5990) · [xmlautomata.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-86) · [LMX adapter: document.lm2:108281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108281)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_73d72b15e254bb0a).

  <a id="reading-method-capi_73d72b15e254bb0a"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlAutomataNewCountTrans2`](../../docs/core_catalog/bindings/document.lm2#L108241)

  If `to` is NULL, this creates first a new target state in the automata and then adds a transition from the `from` state to the target state activated by a succession of input of value `token` and `token2` and whose number is between `min` and `max`

  **Result:** the target state or NULL in case of error

  **Call shape [`xmlAutomataNewCountTrans2`](../../docs/core_catalog/bindings/document.lm2#L108241):**

  ```lm2
  document.xml\libxml2\xmlAutomataNewCountTrans2(input_am input_from input_to input_token input_token2 input_min input_max input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:5913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5913)

  Source: [xmlregexp.c:5894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5894) · [xmlautomata.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-95) · [LMX adapter: document.lm2:108221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108221)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_de0a705aabe03bd0).

  <a id="reading-method-capi_de0a705aabe03bd0"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlAutomataNewCountedTrans`](../../docs/core_catalog/bindings/document.lm2#L108152)

  If `to` is NULL, this creates first a new target state in the automata and then adds an epsilon transition from the `from` state to the target state which will increment the counter provided

  **Result:** the target state or NULL in case of error

  **Call shape [`xmlAutomataNewCountedTrans`](../../docs/core_catalog/bindings/document.lm2#L108152):**

  ```lm2
  document.xml\libxml2\xmlAutomataNewCountedTrans(input_am input_from input_to input_counter)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:6322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6322)

  Source: [xmlregexp.c:6308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6308) · [xmlautomata.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-135) · [LMX adapter: document.lm2:108139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108139)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c90fdcbc5703584f).

  <a id="reading-method-capi_c90fdcbc5703584f"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlAutomataNewCounter`](../../docs/core_catalog/bindings/document.lm2#L108104)

  Create a new counter

  **Result:** the counter number or -1 in case of error

  **Call shape [`xmlAutomataNewCounter`](../../docs/core_catalog/bindings/document.lm2#L108104):**

  ```lm2
  document.xml\libxml2\xmlAutomataNewCounter(input_am input_min input_max)
  ```

  <a id="worked-capi_8c58b7861cf116e2"></a>
  **LMX example · `xmlAutomataNewCounter`**

  Collect the inputs of `xmlAutomataNewCounter` in one method description.

  ```lm2
  ReadXmlAutomataNewCounter:
      am :@document.xml\libxml2\xmlAutomata
      int: min max
      return: document.xml\libxml2\XML_DEPRECATED_int
      run:
          return: document.xml\libxml2\xmlAutomataNewCounter(am min max)
  ```

  Calling `run` yields a `XML_DEPRECATED_int` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:6294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6294)

  Source: [xmlregexp.c:6283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6283) · [xmlautomata.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-147) · [LMX adapter: document.lm2:108094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108094)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8c58b7861cf116e2).

  <a id="reading-method-capi_8c58b7861cf116e2"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlAutomataNewCounterTrans`](../../docs/core_catalog/bindings/document.lm2#L108163)

  If `to` is NULL, this creates first a new target state in the automata and then adds an epsilon transition from the `from` state to the target state which will be allowed only if the counter is within the right range.

  **Result:** the target state or NULL in case of error

  **Call shape [`xmlAutomataNewCounterTrans`](../../docs/core_catalog/bindings/document.lm2#L108163):**

  ```lm2
  document.xml\libxml2\xmlAutomataNewCounterTrans(input_am input_from input_to input_counter)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:6346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6346)

  Source: [xmlregexp.c:6332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6332) · [xmlautomata.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-141) · [LMX adapter: document.lm2:108139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108139)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_62ead8ceac0608b0).

  <a id="reading-method-capi_62ead8ceac0608b0"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlAutomataNewEpsilon`](../../docs/core_catalog/bindings/document.lm2#L108134)

  If `to` is NULL, this creates first a new target state in the automata and then adds an epsilon transition from the `from` state to the target state

  **Result:** the target state or NULL in case of error

  **Call shape [`xmlAutomataNewEpsilon`](../../docs/core_catalog/bindings/document.lm2#L108134):**

  ```lm2
  document.xml\libxml2\xmlAutomataNewEpsilon(input_am input_from input_to)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:6248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6248)

  Source: [xmlregexp.c:6235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6235) · [xmlautomata.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-130) · [LMX adapter: document.lm2:108123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108123)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c5328f496a6c28ae).

  <a id="reading-method-capi_c5328f496a6c28ae"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlAutomataNewNegTrans`](../../docs/core_catalog/bindings/document.lm2#L108203)

  If `to` is NULL, this creates first a new target state in the automata and then adds a transition from the `from` state to the target state activated by any value except (`token`,`token2`) Note that if `token2` is not NULL, then (X, NULL) won't match to follow the semantic of XSD \#\#other

  **Result:** the target state or NULL in case of error

  **Call shape [`xmlAutomataNewNegTrans`](../../docs/core_catalog/bindings/document.lm2#L108203):**

  ```lm2
  document.xml\libxml2\xmlAutomataNewNegTrans(input_am input_from input_to input_token input_token2 input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:5846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5846)

  Source: [xmlregexp.c:5828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5828) · [xmlautomata.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-77) · [LMX adapter: document.lm2:108186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108186)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e3794d415376009d).

  <a id="reading-method-capi_e3794d415376009d"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlAutomataNewOnceTrans`](../../docs/core_catalog/bindings/document.lm2#L108315)

  If `to` is NULL, this creates first a new target state in the automata and then adds a transition from the `from` state to the target state activated by a succession of input of value `token` and whose number is between `min` and `max`, moreover that transition can only be crossed once.

  **Result:** the target state or NULL in case of error

  **Call shape [`xmlAutomataNewOnceTrans`](../../docs/core_catalog/bindings/document.lm2#L108315):**

  ```lm2
  document.xml\libxml2\xmlAutomataNewOnceTrans(input_am input_from input_to input_token input_min input_max input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:6174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6174)

  Source: [xmlregexp.c:6155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6155) · [xmlautomata.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-105) · [LMX adapter: document.lm2:108281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108281)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9543f77ca350f07d).

  <a id="reading-method-capi_9543f77ca350f07d"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlAutomataNewOnceTrans2`](../../docs/core_catalog/bindings/document.lm2#L108257)

  If `to` is NULL, this creates first a new target state in the automata and then adds a transition from the `from` state to the target state activated by a succession of input of value `token` and `token2` and whose number is between `min` and `max`, moreover that transition can only be crossed once.

  **Result:** the target state or NULL in case of error

  **Call shape [`xmlAutomataNewOnceTrans2`](../../docs/core_catalog/bindings/document.lm2#L108257):**

  ```lm2
  document.xml\libxml2\xmlAutomataNewOnceTrans2(input_am input_from input_to input_token input_token2 input_min input_max input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:6086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6086)

  Source: [xmlregexp.c:6066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6066) · [xmlautomata.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-114) · [LMX adapter: document.lm2:108221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108221)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7fa71123c535976e).

  <a id="reading-method-capi_7fa71123c535976e"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlAutomataNewState`](../../docs/core_catalog/bindings/document.lm2#L115662)

  Create a new disconnected state in the automata

  **Result:** the new state or NULL in case of error

  **Call shape [`xmlAutomataNewState`](../../docs/core_catalog/bindings/document.lm2#L115662):**

  ```lm2
  document.xml\libxml2\xmlAutomataNewState(input_am)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:6229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6229)

  Source: [xmlregexp.c:6220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-6220) · [xmlautomata.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-59) · [LMX adapter: document.lm2:115648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115648)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_04f3d747cc7b6e5d).

  <a id="reading-method-capi_04f3d747cc7b6e5d"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlAutomataNewTransition`](../../docs/core_catalog/bindings/document.lm2#L108276)

  Add a transition.

  **Result:** the target state or NULL in case of error

  **Call shape [`xmlAutomataNewTransition`](../../docs/core_catalog/bindings/document.lm2#L108276):**

  ```lm2
  document.xml\libxml2\xmlAutomataNewTransition(input_am input_from input_to input_token input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `to` is NULL, this creates first a new target state in the automata
  and then adds a transition from the `from` state to the target state
  activated by the value of `token`

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:5743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5743)

  Source: [xmlregexp.c:5726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5726) · [xmlautomata.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-62) · [LMX adapter: document.lm2:108262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108262)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_76eb637c9ec92c89).

  <a id="reading-method-capi_76eb637c9ec92c89"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlAutomataNewTransition2`](../../docs/core_catalog/bindings/document.lm2#L108216)

  If `to` is NULL, this creates first a new target state in the automata and then adds a transition from the `from` state to the target state activated by the value of `token`

  **Result:** the target state or NULL in case of error

  **Call shape [`xmlAutomataNewTransition2`](../../docs/core_catalog/bindings/document.lm2#L108216):**

  ```lm2
  document.xml\libxml2\xmlAutomataNewTransition2(input_am input_from input_to input_token input_token2 input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:5786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5786)

  Source: [xmlregexp.c:5770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5770) · [xmlautomata.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-69) · [LMX adapter: document.lm2:108186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108186)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_dbc3e2c06b908f86).

  <a id="reading-method-capi_dbc3e2c06b908f86"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlAutomataSetFinalState`](../../docs/core_catalog/bindings/document.lm2#L108118)

  Makes that state a final state

  **Result:** 0 or -1 in case of error

  **Call shape [`xmlAutomataSetFinalState`](../../docs/core_catalog/bindings/document.lm2#L108118):**

  ```lm2
  document.xml\libxml2\xmlAutomataSetFinalState(input_am input_state)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:5719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5719)

  Source: [xmlregexp.c:5709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5709) · [xmlautomata.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-55) · [LMX adapter: document.lm2:108109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108109)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a0faf7226d723b19).

  <a id="reading-method-capi_a0faf7226d723b19"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlFreeAutomata`](../../docs/core_catalog/bindings/document.lm2#L115633)

  Free an automata

  **Call shape [`xmlFreeAutomata`](../../docs/core_catalog/bindings/document.lm2#L115633):**

  ```lm2
  document.xml\libxml2\xmlFreeAutomata(input_am)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:5673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5673)

  Source: [xmlregexp.c:5665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5665) · [xmlautomata.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-48) · [LMX adapter: document.lm2:115627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115627)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ef5d71770a668b87).

  <a id="reading-method-capi_ef5d71770a668b87"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlNewAutomata`](../../docs/core_catalog/bindings/document.lm2#L114487)

  Building API

  **Result:** the new object or NULL in case of failure

  **Call shape [`xmlNewAutomata`](../../docs/core_catalog/bindings/document.lm2#L114487):**

  ```lm2
  document.xml\libxml2\xmlNewAutomata()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create a new automata

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:5643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5643)

  Source: [xmlregexp.c:5635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5635) · [xmlautomata.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlautomata.h&lang=en#line-40) · [LMX adapter: document.lm2:114480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114480)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_774b0c54f6a285af).

  <a id="reading-method-capi_774b0c54f6a285af"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

### Regular expressions and execution contexts

| Arguments | Meaning and use |
| --- | --- |
| `exec`, `regexp`, `comp`, `value`, `data`, `nbval`, `nbneg`, `values` | A compiled regex, execution context and next token. Callback/data handles events, while values/nbval returns permissible next values. |

- [`document.xml\xmlRegExecErrInfo`](../../docs/core_catalog/bindings/document.lm2#L112120)

  Extract error information from the regexp execution. The parameter `string` will be updated with the value pushed and not accepted, the parameter `values` must point to an array of `nbval` string pointers on return nbval will contain the number of possible strings in that state and the `values` array will be updated with them. The string values returned will be freed with the `exec` context and don't need to be deallocated.

  **Result:** 0 in case of success or -1 in case of error.

  **Call shape [`xmlRegExecErrInfo`](../../docs/core_catalog/bindings/document.lm2#L112120):**

  ```lm2
  document.xml\libxml2\xmlRegExecErrInfo(input_exec input_string input_nbval input_nbneg input_values input_terminal)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:4456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-4456)

  Source: [xmlregexp.c:4436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-4436) · [xmlregexp.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlregexp.h&lang=en#line-100) · [LMX adapter: document.lm2:112101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112101)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_37d497b18f16a3b1).

  <a id="reading-method-capi_37d497b18f16a3b1"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`document.xml\xmlRegExecNextValues`](../../docs/core_catalog/bindings/document.lm2#L112096)

  Extract information from the regexp execution. The parameter `values` must point to an array of `nbval` string pointers on return nbval will contain the number of possible strings in that state and the `values` array will be updated with them. The string values returned will be freed with the `exec` context and don't need to be deallocated.

  **Result:** 0 in case of success or -1 in case of error.

  **Call shape [`xmlRegExecNextValues`](../../docs/core_catalog/bindings/document.lm2#L112096):**

  ```lm2
  document.xml\libxml2\xmlRegExecNextValues(input_exec input_nbval input_nbneg input_values input_terminal)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:4431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-4431)

  Source: [xmlregexp.c:4413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-4413) · [xmlregexp.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlregexp.h&lang=en#line-93) · [LMX adapter: document.lm2:112080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112080)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b6c1f11ec205426d).

  <a id="reading-method-capi_b6c1f11ec205426d"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`document.xml\xmlRegExecPushString`](../../docs/core_catalog/bindings/document.lm2#L112058)

  Push one input token in the execution context

  **Result:** 1 if the regexp reached a final state, 0 if non-final, and
  a negative value in case of error.

  **Call shape [`xmlRegExecPushString`](../../docs/core_catalog/bindings/document.lm2#L112058):**

  ```lm2
  document.xml\libxml2\xmlRegExecPushString(input_exec input_value input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:4196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-4196)

  Source: [xmlregexp.c:4184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-4184) · [xmlregexp.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlregexp.h&lang=en#line-81) · [LMX adapter: document.lm2:112047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112047)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b3dd04b21d789d73).

  <a id="reading-method-capi_b3dd04b21d789d73"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`document.xml\xmlRegExecPushString2`](../../docs/core_catalog/bindings/document.lm2#L112075)

  Push one input token in the execution context

  **Result:** 1 if the regexp reached a final state, 0 if non-final, and
  a negative value in case of error.

  **Call shape [`xmlRegExecPushString2`](../../docs/core_catalog/bindings/document.lm2#L112075):**

  ```lm2
  document.xml\libxml2\xmlRegExecPushString2(input_exec input_value input_value2 input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:4214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-4214)

  Source: [xmlregexp.c:4201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-4201) · [xmlregexp.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlregexp.h&lang=en#line-86) · [LMX adapter: document.lm2:112063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112063)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cb4af7b2e00350f7).

  <a id="reading-method-capi_cb4af7b2e00350f7"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`document.xml\xmlRegFreeExecCtxt`](../../docs/core_catalog/bindings/document.lm2#L117125)

  Free the structures associated to a regular expression evaluation context.

  **Call shape [`xmlRegFreeExecCtxt`](../../docs/core_catalog/bindings/document.lm2#L117125):**

  ```lm2
  document.xml\libxml2\xmlRegFreeExecCtxt(input_exec)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:3674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-3674)

  Source: [xmlregexp.c:3666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-3666) · [xmlregexp.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlregexp.h&lang=en#line-78) · [LMX adapter: document.lm2:117119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117119)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_22a11015eb53cdb2).

  <a id="reading-method-capi_22a11015eb53cdb2"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlRegFreeRegexp`](../../docs/core_catalog/bindings/document.lm2#L117146)

  Free a regexp.

  **Call shape [`xmlRegFreeRegexp`](../../docs/core_catalog/bindings/document.lm2#L117146):**

  ```lm2
  document.xml\libxml2\xmlRegFreeRegexp(input_regexp)
  ```

  **C implementation:** [xmlregexp.c:5597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5597)

  Source: [xmlregexp.c:5591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5591) · [xmlregexp.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlregexp.h&lang=en#line-44) · [LMX adapter: document.lm2:117141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117141)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_901c4a0771c995a7).

  <a id="reading-method-capi_901c4a0771c995a7"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`document.xml\xmlRegNewExecCtxt`](../../docs/core_catalog/bindings/document.lm2#L112151)

  The progressive API

  **Result:** the new context

  **Call shape [`xmlRegNewExecCtxt`](../../docs/core_catalog/bindings/document.lm2#L112151):**

  ```lm2
  document.xml\libxml2\xmlRegNewExecCtxt(input_comp input_callback input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Build a context used for progressive evaluation of a regexp.

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlregexp.c:3615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-3615)

  Source: [xmlregexp.c:3603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-3603) · [xmlregexp.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlregexp.h&lang=en#line-68) · [LMX adapter: document.lm2:112139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112139)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cbd561e9ff74475c).

  <a id="reading-method-capi_cbd561e9ff74475c"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlRegexpCompile`](../../docs/core_catalog/bindings/document.lm2#L115194)

  The POSIX like API

  **Result:** the compiled expression or NULL in case of error

  **Call shape [`xmlRegexpCompile`](../../docs/core_catalog/bindings/document.lm2#L115194):**

  ```lm2
  document.xml\libxml2\xmlRegexpCompile(input_regexp)
  ```

  <a id="worked-capi_cfa196f97efa8598"></a>
  **LMX example · `xmlRegexpCompile`**

  Save the address returned by `xmlRegexpCompile` and check it before accessing the data.

  ```lm2
  address :@document.xml\libxml2\xmlRegexp document.xml\libxml2\xmlRegexpCompile(regexp)
  hasAddress :int (address != 0)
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

  Source: [xmlregexp.c:5475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5475) · [xmlregexp.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlregexp.h&lang=en#line-39) · [LMX adapter: document.lm2:115187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-115187)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cfa196f97efa8598).

  <a id="reading-method-capi_cfa196f97efa8598"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`document.xml\xmlRegexpExec`](../../docs/core_catalog/bindings/document.lm2#L112134)

  Check if the regular expression matches a string.

  **Result:** 1 if it matches, 0 if not and a negative value in case of error

  **Call shape [`xmlRegexpExec`](../../docs/core_catalog/bindings/document.lm2#L112134):**

  ```lm2
  document.xml\libxml2\xmlRegexpExec(input_comp input_value)
  ```

  **C implementation:** [xmlregexp.c:5536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5536)

  Source: [xmlregexp.c:5528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5528) · [xmlregexp.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlregexp.h&lang=en#line-46) · [LMX adapter: document.lm2:112125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112125)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b83ad0672e4d4a19).

  <a id="reading-method-capi_b83ad0672e4d4a19"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`document.xml\xmlRegexpIsDeterminist`](../../docs/core_catalog/bindings/document.lm2#L117137)

  Check if the regular expression is deterministic.

  **Result:** 1 if it yes, 0 if not and a negative value in case
  of error

  **Call shape [`xmlRegexpIsDeterminist`](../../docs/core_catalog/bindings/document.lm2#L117137):**

  ```lm2
  document.xml\libxml2\xmlRegexpIsDeterminist(input_comp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  DTD and XML Schemas require a deterministic content model,
  so the automaton compiled from the regex must be a DFA.

  The runtime of this function is quadratic in the number of
  outgoing edges, causing serious worst-case performance issues.

  </details>

  **C implementation:** [xmlregexp.c:5558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5558)

  Source: [xmlregexp.c:5542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5542) · [xmlregexp.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlregexp.h&lang=en#line-53) · [LMX adapter: document.lm2:117130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117130)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_72e43d2b92ba2845).

  <a id="reading-method-capi_72e43d2b92ba2845"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

- [`document.xml\xmlRegexpPrint`](../../docs/core_catalog/bindings/document.lm2#L106841)

  **Call shape [`xmlRegexpPrint`](../../docs/core_catalog/bindings/document.lm2#L106841):**

  ```lm2
  document.xml\libxml2\xmlRegexpPrint(input_output input_regexp)
  ```

  **C implementation:** [xmlregexp.c:5471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlregexp.c&lang=en#line-5471)

  Source: [xmlregexp.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlregexp.h&lang=en#line-50) · [LMX adapter: document.lm2:106834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106834)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a4233b219c513477).

  <a id="reading-method-capi_a4233b219c513477"></a>

  [Explore: How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en)

### XPointer expressions

| Arguments | Meaning and use |
| --- | --- |
| `ctx`, `doc` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `str`, `here`, `origin` | Expression text/compiled form and result storage. Node/here/origin selects XPath/XPointer context nodes. |

- [`document.xml\xmlXPtrEval`](../../docs/core_catalog/bindings/document.lm2#L107720)

  Evaluate an XPointer expression.

  **Result:** the xmlXPathObject resulting from the evaluation or NULL
  in case of error.

  **Call shape [`xmlXPtrEval`](../../docs/core_catalog/bindings/document.lm2#L107720):**

  ```lm2
  document.xml\libxml2\xmlXPtrEval(input_str input_ctx)
  ```

  <a id="worked-capi_25050b49d133e7b1"></a>
  **LMX example · `xmlXPtrEval`**

  Save the address returned by `xmlXPtrEval` and check it before accessing the data.

  ```lm2
  address :@document.xml\libxml2\xmlXPathObject document.xml\libxml2\xmlXPtrEval(str ctx)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  This function can only return nodesets. The caller has to
  free the object.

  </details>

  **C implementation:** [xpointer.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpointer.c&lang=en#line-607)

  Source: [xpointer.c:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpointer.c&lang=en#line-595) · [xpointer.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpointer.h&lang=en#line-44) · [LMX adapter: document.lm2:107711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107711)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_25050b49d133e7b1).

  <a id="reading-method-capi_25050b49d133e7b1"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlXPtrNewContext`](../../docs/core_catalog/bindings/document.lm2#L109731)

  Functions.

  **Result:** the xmlXPathContext just allocated.

  **Call shape [`xmlXPtrNewContext`](../../docs/core_catalog/bindings/document.lm2#L109731):**

  ```lm2
  document.xml\libxml2\xmlXPtrNewContext(input_doc input_here input_origin)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create a new XPointer context

  deprecated: Same as xmlXPathNewContext.

  </details>

  **C implementation:** [xpointer.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpointer.c&lang=en#line-583)

  Source: [xpointer.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpointer.c&lang=en#line-572) · [xpointer.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpointer.h&lang=en#line-35) · [LMX adapter: document.lm2:109721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109721)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ae34408b12da7ffa).

  <a id="reading-method-capi_ae34408b12da7ffa"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

<a id="purpose-network"></a>
## Retrieving external documents

HTTP helpers fetch an external resource and expose response status, headers and body data. Close the network context after reading.

| Arguments | Meaning and use |
| --- | --- |
| `ctx`, `ctxt` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `URL`, `contentType`, `filename`, `method`, `input`, `ilen`, `headers`, `redir` | Address, HTTP method, body/length and headers. ContentType/redir receives response metadata; dest/len supplies body-read storage. |

- [`document.xml\xmlNanoHTTPAuthHeader`](../../docs/core_catalog/bindings/document.lm2#L114787)

  **Call shape [`xmlNanoHTTPAuthHeader`](../../docs/core_catalog/bindings/document.lm2#L114787):**

  ```lm2
  document.xml\libxml2\xmlNanoHTTPAuthHeader(input_ctx)
  ```

  **C implementation:** [nanohttp.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-186)

  Source: [nanohttp.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=en#line-69) · [LMX adapter: document.lm2:114781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114781) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-2)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e159a90b65314056).

  <a id="reading-method-capi_e159a90b65314056"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlNanoHTTPCleanup`](../../docs/core_catalog/bindings/document.lm2#L114398)

  **Call shape [`xmlNanoHTTPCleanup`](../../docs/core_catalog/bindings/document.lm2#L114398):**

  ```lm2
  document.xml\libxml2\xmlNanoHTTPCleanup()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: HTTP support was removed in 2.15.

  </details>

  **C implementation:** [nanohttp.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-28)

  Source: [nanohttp.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-24) · [nanohttp.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=en#line-29) · [LMX adapter: document.lm2:114330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114330)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a6ed54e84f47c364).

  <a id="reading-method-capi_a6ed54e84f47c364"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlNanoHTTPClose`](../../docs/core_catalog/bindings/document.lm2#L114738)

  **Call shape [`xmlNanoHTTPClose`](../../docs/core_catalog/bindings/document.lm2#L114738):**

  ```lm2
  document.xml\libxml2\xmlNanoHTTPClose(input_ctx)
  ```

  **C implementation:** [nanohttp.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-89)

  Source: [nanohttp.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=en#line-95) · [LMX adapter: document.lm2:114732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114732) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-2)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_204366aa37c4d91e).

  <a id="reading-method-capi_204366aa37c4d91e"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlNanoHTTPContentLength`](../../docs/core_catalog/bindings/document.lm2#L114722)

  **Call shape [`xmlNanoHTTPContentLength`](../../docs/core_catalog/bindings/document.lm2#L114722):**

  ```lm2
  document.xml\libxml2\xmlNanoHTTPContentLength(input_ctx)
  ```

  <a id="worked-capi_60f7fa9c1e6274db"></a>
  **LMX example · `xmlNanoHTTPContentLength`**

  Collect the inputs of `xmlNanoHTTPContentLength` in one method description.

  ```lm2
  ReadXmlNanoHTTPContentLength:
      ctx :@
      return: document.xml\libxml2\XML_DEPRECATED_int
      run:
          return: document.xml\libxml2\xmlNanoHTTPContentLength(ctx)
  ```

  Calling `run` yields a `XML_DEPRECATED_int` value that another method of the same input type can receive.

  **C implementation:** [nanohttp.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-197)

  Source: [nanohttp.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=en#line-75) · [LMX adapter: document.lm2:114716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114716) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-2)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_60f7fa9c1e6274db).

  <a id="reading-method-capi_60f7fa9c1e6274db"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlNanoHTTPEncoding`](../../docs/core_catalog/bindings/document.lm2#L114793)

  **Call shape [`xmlNanoHTTPEncoding`](../../docs/core_catalog/bindings/document.lm2#L114793):**

  ```lm2
  document.xml\libxml2\xmlNanoHTTPEncoding(input_ctx)
  ```

  **C implementation:** [nanohttp.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-219)

  Source: [nanohttp.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=en#line-78) · [LMX adapter: document.lm2:114781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114781) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-2)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b6aca7df5bc60724).

  <a id="reading-method-capi_b6aca7df5bc60724"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlNanoHTTPFetch`](../../docs/core_catalog/bindings/document.lm2#L105953)

  **Call shape [`xmlNanoHTTPFetch`](../../docs/core_catalog/bindings/document.lm2#L105953):**

  ```lm2
  document.xml\libxml2\xmlNanoHTTPFetch(input_URL input_filename input_contentType)
  ```

  **C implementation:** [nanohttp.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-147)

  Source: [nanohttp.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=en#line-35) · [LMX adapter: document.lm2:105943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105943) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-2)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_77d761177be086e3).

  <a id="reading-method-capi_77d761177be086e3"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlNanoHTTPInit`](../../docs/core_catalog/bindings/document.lm2#L114403)

  **Call shape [`xmlNanoHTTPInit`](../../docs/core_catalog/bindings/document.lm2#L114403):**

  ```lm2
  document.xml\libxml2\xmlNanoHTTPInit()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: HTTP support was removed in 2.15.

  </details>

  **C implementation:** [nanohttp.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-21)

  Source: [nanohttp.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-17) · [nanohttp.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=en#line-26) · [LMX adapter: document.lm2:114330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114330)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6d0bbe59924a0ce3).

  <a id="reading-method-capi_6d0bbe59924a0ce3"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlNanoHTTPMethod`](../../docs/core_catalog/bindings/document.lm2#L105856)

  **Call shape [`xmlNanoHTTPMethod`](../../docs/core_catalog/bindings/document.lm2#L105856):**

  ```lm2
  document.xml\libxml2\xmlNanoHTTPMethod(input_URL input_method input_input input_contentType input_headers input_ilen)
  ```

  **C implementation:** [nanohttp.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-128)

  Source: [nanohttp.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=en#line-40) · [LMX adapter: document.lm2:105837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105837) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-2)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d1f84c87560d1a19).

  <a id="reading-method-capi_d1f84c87560d1a19"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlNanoHTTPMethodRedir`](../../docs/core_catalog/bindings/document.lm2#L105882)

  **Call shape [`xmlNanoHTTPMethodRedir`](../../docs/core_catalog/bindings/document.lm2#L105882):**

  ```lm2
  document.xml\libxml2\xmlNanoHTTPMethodRedir(input_URL input_method input_input input_contentType input_redir input_headers input_ilen)
  ```

  **C implementation:** [nanohttp.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-105)

  Source: [nanohttp.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=en#line-48) · [LMX adapter: document.lm2:105861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105861) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-2)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_77c85085ee6a470a).

  <a id="reading-method-capi_77c85085ee6a470a"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlNanoHTTPMimeType`](../../docs/core_catalog/bindings/document.lm2#L114799)

  **Call shape [`xmlNanoHTTPMimeType`](../../docs/core_catalog/bindings/document.lm2#L114799):**

  ```lm2
  document.xml\libxml2\xmlNanoHTTPMimeType(input_ctx)
  ```

  **C implementation:** [nanohttp.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-230)

  Source: [nanohttp.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=en#line-81) · [LMX adapter: document.lm2:114781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114781) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-2)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a3b54dc6c65785f8).

  <a id="reading-method-capi_a3b54dc6c65785f8"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlNanoHTTPOpen`](../../docs/core_catalog/bindings/document.lm2#L106263)

  **Call shape [`xmlNanoHTTPOpen`](../../docs/core_catalog/bindings/document.lm2#L106263):**

  ```lm2
  document.xml\libxml2\xmlNanoHTTPOpen(input_URL input_contentType)
  ```

  **C implementation:** [nanohttp.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-48)

  Source: [nanohttp.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=en#line-57) · [LMX adapter: document.lm2:106254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106254) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-2)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_edaedf2106f7b7bf).

  <a id="reading-method-capi_edaedf2106f7b7bf"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlNanoHTTPOpenRedir`](../../docs/core_catalog/bindings/document.lm2#L106279)

  **Call shape [`xmlNanoHTTPOpenRedir`](../../docs/core_catalog/bindings/document.lm2#L106279):**

  ```lm2
  document.xml\libxml2\xmlNanoHTTPOpenRedir(input_URL input_contentType input_redir)
  ```

  **C implementation:** [nanohttp.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-63)

  Source: [nanohttp.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=en#line-61) · [LMX adapter: document.lm2:106268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106268) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-2)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2386403e898a9971).

  <a id="reading-method-capi_2386403e898a9971"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlNanoHTTPRead`](../../docs/core_catalog/bindings/document.lm2#L106895)

  **Call shape [`xmlNanoHTTPRead`](../../docs/core_catalog/bindings/document.lm2#L106895):**

  ```lm2
  document.xml\libxml2\xmlNanoHTTPRead(input_ctx input_dest input_len)
  ```

  **C implementation:** [nanohttp.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-79)

  Source: [nanohttp.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=en#line-84) · [LMX adapter: document.lm2:106885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106885) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-2)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cdb46916e59747b5).

  <a id="reading-method-capi_cdb46916e59747b5"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlNanoHTTPRedir`](../../docs/core_catalog/bindings/document.lm2#L114805)

  **Call shape [`xmlNanoHTTPRedir`](../../docs/core_catalog/bindings/document.lm2#L114805):**

  ```lm2
  document.xml\libxml2\xmlNanoHTTPRedir(input_ctx)
  ```

  **C implementation:** [nanohttp.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-208)

  Source: [nanohttp.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=en#line-72) · [LMX adapter: document.lm2:114781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114781) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-2)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_047b67719597c85a).

  <a id="reading-method-capi_047b67719597c85a"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlNanoHTTPReturnCode`](../../docs/core_catalog/bindings/document.lm2#L114728)

  **Call shape [`xmlNanoHTTPReturnCode`](../../docs/core_catalog/bindings/document.lm2#L114728):**

  ```lm2
  document.xml\libxml2\xmlNanoHTTPReturnCode(input_ctx)
  ```

  **C implementation:** [nanohttp.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-175)

  Source: [nanohttp.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=en#line-66) · [LMX adapter: document.lm2:114716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114716) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-2)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_35ab21dfb551961c).

  <a id="reading-method-capi_35ab21dfb551961c"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlNanoHTTPSave`](../../docs/core_catalog/bindings/document.lm2#L106880)

  **Call shape [`xmlNanoHTTPSave`](../../docs/core_catalog/bindings/document.lm2#L106880):**

  ```lm2
  document.xml\libxml2\xmlNanoHTTPSave(input_ctxt input_filename)
  ```

  **C implementation:** [nanohttp.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-162)

  Source: [nanohttp.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=en#line-90) · [LMX adapter: document.lm2:106872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106872) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-2)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c0bc5011f5e2f645).

  <a id="reading-method-capi_c0bc5011f5e2f645"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlNanoHTTPScanProxy`](../../docs/core_catalog/bindings/document.lm2#L105397)

  **Call shape [`xmlNanoHTTPScanProxy`](../../docs/core_catalog/bindings/document.lm2#L105397):**

  ```lm2
  document.xml\libxml2\xmlNanoHTTPScanProxy(input_URL)
  ```

  **C implementation:** [nanohttp.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-36)

  Source: [nanohttp.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fnanohttp.h&lang=en#line-32) · [LMX adapter: document.lm2:105391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105391) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-2)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_999f21d16578d648).

  <a id="reading-method-capi_999f21d16578d648"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

<a id="purpose-io"></a>
## Input, output and buffers

Input handlers connect a URI or file to byte reading. Open, read and close form one set; registration selects a handler for a matching source.

| Arguments | Meaning and use |
| --- | --- |
| `ctxt` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `context`, `filename`, `buffer`, `len`, `path`, `matchFunc`, `openFunc`, `readFunc` | An I/O resource and callbacks to open, read/write and close it. A buffer has a length; context/ioctx links calls for the same resource. |

- [`document.xml\xmlCheckFilename`](../../docs/core_catalog/bindings/document.lm2#L105600)

  if stat is not available on the target machine,

  **Result:** 0 if stat fails, 2 if stat succeeds and the file is
  a directory, 1 otherwise.

  **Call shape [`xmlCheckFilename`](../../docs/core_catalog/bindings/document.lm2#L105600):**

  ```lm2
  document.xml\libxml2\xmlCheckFilename(input_path)
  ```

  <a id="worked-capi_bb182d0fdc95d7f7"></a>
  **LMX example · `xmlCheckFilename`**

  Collect the inputs of `xmlCheckFilename` in one method description.

  ```lm2
  ReadXmlCheckFilename:
      const: path :@char
      return: document.xml\libxml2\XML_DEPRECATED_int
      run:
          return: document.xml\libxml2\xmlCheckFilename(path)
  ```

  Calling `run` yields a `XML_DEPRECATED_int` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlIO.c:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-635)

  Source: [xmlIO.c:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-625) · [xmlIO.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-337) · [LMX adapter: document.lm2:105593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105593)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bb182d0fdc95d7f7).

  <a id="reading-method-capi_bb182d0fdc95d7f7"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlCheckHTTPInput`](../../docs/core_catalog/bindings/document.lm2#L111744)

  **Call shape [`xmlCheckHTTPInput`](../../docs/core_catalog/bindings/document.lm2#L111744):**

  ```lm2
  document.xml\libxml2\xmlCheckHTTPInput(input_ctxt input_ret)
  ```

  **C implementation:** [parserInternals.c:2415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-2415)

  Source: [xmlIO.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-322) · [LMX adapter: document.lm2:111735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111735)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ddaab9a35233f1b4).

  <a id="reading-method-capi_ddaab9a35233f1b4"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlCheckVersion`](../../docs/core_catalog/bindings/document.lm2#L105832)

  check the compiled lib version against the include one.

  **Call shape [`xmlCheckVersion`](../../docs/core_catalog/bindings/document.lm2#L105832):**

  ```lm2
  document.xml\libxml2\xmlCheckVersion(input_version)
  ```

  **C implementation:** [parserInternals.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-72)

  Source: [parserInternals.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FparserInternals.c&lang=en#line-66) · [xmlexports.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxmlexports.h&lang=en#line-90) · [LMX adapter: document.lm2:105827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105827)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_865b38068cd7cbfc).

  <a id="reading-method-capi_865b38068cd7cbfc"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlCleanupInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L114602)

  Interfaces for input

  **Call shape [`xmlCleanupInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L114602):**

  ```lm2
  document.xml\libxml2\xmlCleanupInputCallbacks()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  clears the entire input callback table. this includes the
  compiled-in I/O.

  </details>

  **C implementation:** [xmlIO.c:2851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2851)

  Source: [xmlIO.c:2846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2846) · [xmlIO.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-186) · [LMX adapter: document.lm2:114591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114591)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0c74599ac68e6961).

  <a id="reading-method-capi_0c74599ac68e6961"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlFileClose`](../../docs/core_catalog/bindings/document.lm2#L114706)

  **Result:** 0 or -1 an error code case of error

  **Call shape [`xmlFileClose`](../../docs/core_catalog/bindings/document.lm2#L114706):**

  ```lm2
  document.xml\libxml2\xmlFileClose(input_context)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlIO.c:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-1041)

  Source: [xmlIO.c:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-1034) · [xmlIO.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-352) · [LMX adapter: document.lm2:114700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114700)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f8a10795fee2c6ce).

  <a id="reading-method-capi_f8a10795fee2c6ce"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlFileMatch`](../../docs/core_catalog/bindings/document.lm2#L105439)

  **Call shape [`xmlFileMatch`](../../docs/core_catalog/bindings/document.lm2#L105439):**

  ```lm2
  document.xml\libxml2\xmlFileMatch(input_filename)
  ```

  **C implementation:** [xmlIO.c:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-881)

  Source: [xmlIO.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-341) · [LMX adapter: document.lm2:105434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105434)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fa54c07bff3fac4c).

  <a id="reading-method-capi_fa54c07bff3fac4c"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlFileOpen`](../../docs/core_catalog/bindings/document.lm2#L105468)

  **Result:** an IO context or NULL in case or failure

  **Call shape [`xmlFileOpen`](../../docs/core_catalog/bindings/document.lm2#L105468):**

  ```lm2
  document.xml\libxml2\xmlFileOpen(input_filename)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlIO.c:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-953)

  Source: [xmlIO.c:946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-946) · [xmlIO.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-344) · [LMX adapter: document.lm2:105462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105462)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7b7547100b950b8e).

  <a id="reading-method-capi_7b7547100b950b8e"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlFileRead`](../../docs/core_catalog/bindings/document.lm2#L106910)

  **Result:** the number of bytes read or < 0 in case of failure

  **Call shape [`xmlFileRead`](../../docs/core_catalog/bindings/document.lm2#L106910):**

  ```lm2
  document.xml\libxml2\xmlFileRead(input_context input_buffer input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xmlIO.c:969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-969)

  Source: [xmlIO.c:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-960) · [xmlIO.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-347) · [LMX adapter: document.lm2:106900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106900)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_168eaf0500a016b1).

  <a id="reading-method-capi_168eaf0500a016b1"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlIOHTTPClose`](../../docs/core_catalog/bindings/document.lm2#L114712)

  **Call shape [`xmlIOHTTPClose`](../../docs/core_catalog/bindings/document.lm2#L114712):**

  ```lm2
  document.xml\libxml2\xmlIOHTTPClose(input_context)
  ```

  **C implementation:** [nanohttp.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-293)

  Source: [xmlIO.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-378) · [LMX adapter: document.lm2:114700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114700) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-2)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b612567c44953abb).

  <a id="reading-method-capi_b612567c44953abb"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlIOHTTPMatch`](../../docs/core_catalog/bindings/document.lm2#L105445)

  IGNORE

  **Call shape [`xmlIOHTTPMatch`](../../docs/core_catalog/bindings/document.lm2#L105445):**

  ```lm2
  document.xml\libxml2\xmlIOHTTPMatch(input_filename)
  ```

  **C implementation:** [nanohttp.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-241)

  Source: [xmlIO.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-355) · [LMX adapter: document.lm2:105434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105434) · [xmlIO.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-358) · [LMX adapter: document.lm2:105434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105434)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5332422e4e9a7761).

  <a id="reading-method-capi_5332422e4e9a7761"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlIOHTTPOpen`](../../docs/core_catalog/bindings/document.lm2#L105473)

  **Call shape [`xmlIOHTTPOpen`](../../docs/core_catalog/bindings/document.lm2#L105473):**

  ```lm2
  document.xml\libxml2\xmlIOHTTPOpen(input_filename)
  ```

  **C implementation:** [nanohttp.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-252)

  Source: [xmlIO.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-361) · [LMX adapter: document.lm2:105462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105462)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_58addad0b88a4272).

  <a id="reading-method-capi_58addad0b88a4272"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlIOHTTPOpenW`](../../docs/core_catalog/bindings/document.lm2#L106110)

  **Call shape [`xmlIOHTTPOpenW`](../../docs/core_catalog/bindings/document.lm2#L106110):**

  ```lm2
  document.xml\libxml2\xmlIOHTTPOpenW(input_post_uri input_compression)
  ```

  **C implementation:** [nanohttp.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-265)

  Source: [xmlIO.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-368) · [LMX adapter: document.lm2:106101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106101) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-2)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_79f5dce2dd025752).

  <a id="reading-method-capi_79f5dce2dd025752"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlIOHTTPRead`](../../docs/core_catalog/bindings/document.lm2#L106920)

  **Call shape [`xmlIOHTTPRead`](../../docs/core_catalog/bindings/document.lm2#L106920):**

  ```lm2
  document.xml\libxml2\xmlIOHTTPRead(input_context input_buffer input_len)
  ```

  **C implementation:** [nanohttp.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-281)

  Source: [xmlIO.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-373) · [LMX adapter: document.lm2:106900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106900) · [nanohttp.c:2](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-2)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6aab0cf2d6f129bb).

  <a id="reading-method-capi_6aab0cf2d6f129bb"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlPopInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L114460)

  Clear the top input callback from the input stack. this includes the compiled-in I/O.

  **Result:** the number of input callback registered or -1 in case of error.

  **Call shape [`xmlPopInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L114460):**

  ```lm2
  document.xml\libxml2\xmlPopInputCallbacks()
  ```

  **C implementation:** [xmlIO.c:2834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2834)

  Source: [xmlIO.c:2827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2827) · [xmlIO.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-193) · [LMX adapter: document.lm2:114431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114431)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bd1c5757646c61a3).

  <a id="reading-method-capi_bd1c5757646c61a3"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlRegisterDefaultInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L114638)

  Registers the default compiled-in I/O handlers.

  **Call shape [`xmlRegisterDefaultInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L114638):**

  ```lm2
  document.xml\libxml2\xmlRegisterDefaultInputCallbacks()
  ```

  **C implementation:** [xmlIO.c:2823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2823)

  Source: [xmlIO.c:2819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2819) · [xmlIO.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-196) · [LMX adapter: document.lm2:114591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114591)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f5a0e0edaa5a7138).

  <a id="reading-method-capi_f5a0e0edaa5a7138"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlRegisterHTTPPostCallbacks`](../../docs/core_catalog/bindings/document.lm2#L114408)

  **Call shape [`xmlRegisterHTTPPostCallbacks`](../../docs/core_catalog/bindings/document.lm2#L114408):**

  ```lm2
  document.xml\libxml2\xmlRegisterHTTPPostCallbacks()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: HTTP support was removed in 2.15.

  </details>

  **C implementation:** [nanohttp.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-302)

  Source: [nanohttp.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fnanohttp.c&lang=en#line-298) · [xmlIO.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-365) · [LMX adapter: document.lm2:114330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114330)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cd66fbe6e088b682).

  <a id="reading-method-capi_cd66fbe6e088b682"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xml\xmlRegisterInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L114165)

  Register a new set of I/O callback for handling parser input.

  **Result:** the registered handler number or -1 in case of error

  **Call shape [`xmlRegisterInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L114165):**

  ```lm2
  document.xml\libxml2\xmlRegisterInputCallbacks(input_matchFunc input_openFunc input_readFunc input_closeFunc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #xmlCtxtSetResourceLoader or similar functions.

  </details>

  **C implementation:** [xmlIO.c:2804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2804)

  Source: [xmlIO.c:2792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-2792) · [xmlIO.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-240) · [LMX adapter: document.lm2:114152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-114152)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_71a045f9dc980c1f).

  <a id="reading-method-capi_71a045f9dc980c1f"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

[All operator groups](../operators.en.md)
