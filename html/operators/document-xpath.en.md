# XPath queries

XPath queries — the libxml2 library.

[All operator groups](../operators.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document.xpath`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L122073) | XML parsing, creation and editing, XPath queries and document validation. |

## Contents

- [XPath compilation and evaluation](#purpose-expressions)
- [Node sets and traversal](#purpose-nodes)
- [Values, conversions and functions](#purpose-values)
- [Contexts, namespaces and variables](#purpose-context)

<a id="purpose-expressions"></a>
## XPath compilation and evaluation

XPath evaluates against a document context and current node. Execute an expression directly or compile it for reuse; the result has its own type and lifetime.

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `ctx`, `node` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `str`, `comp`, `res`, `node` | Expression text/compiled form and result storage. Node/here/origin selects XPath/XPointer context nodes. |

- [`document.xpath\xmlXPathCompile`](../../docs/core_catalog/bindings/document.lm2#L123154)

  Separate compilation/evaluation entry points.

  **Result:** the xmlXPathCompExpr resulting from the compilation or NULL.
  the caller has to free the object.

  **Call shape [`xmlXPathCompile`](../../docs/core_catalog/bindings/document.lm2#L123154):**

  ```lm2
  document.xpath\libxml2\xmlXPathCompile(input_str)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Compile an XPath expression

  </details>

  **C implementation:** [xpath.c:11906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-11906)

  Source: [xpath.c:11898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-11898) · [xpath.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-542) · [LMX adapter: document.lm2:123147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123147)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cdde3f736adcc364).

  <a id="reading-method-capi_cdde3f736adcc364"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathCompiledEval`](../../docs/core_catalog/bindings/document.lm2#L122401)

  Evaluate the Precompiled XPath expression in the given context.

  **Result:** the xmlXPathObject resulting from the evaluation or NULL.
  the caller has to free the object.

  **Call shape [`xmlXPathCompiledEval`](../../docs/core_catalog/bindings/document.lm2#L122401):**

  ```lm2
  document.xpath\libxml2\xmlXPathCompiledEval(input_comp input_ctx)
  ```

  **C implementation:** [xpath.c:11969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-11969)

  Source: [xpath.c:11960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-11960) · [xpath.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-551) · [LMX adapter: document.lm2:122392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122392)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9a911a2a16af39d4).

  <a id="reading-method-capi_9a911a2a16af39d4"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathCompiledEvalToBoolean`](../../docs/core_catalog/bindings/document.lm2#L122414)

  Applies the XPath boolean() function on the result of the given compiled expression.

  **Result:** 1 if the expression evaluated to true, 0 if to false and
  -1 in API and internal errors.

  **Call shape [`xmlXPathCompiledEvalToBoolean`](../../docs/core_catalog/bindings/document.lm2#L122414):**

  ```lm2
  document.xpath\libxml2\xmlXPathCompiledEvalToBoolean(input_comp input_ctxt)
  ```

  **C implementation:** [xpath.c:11987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-11987)

  Source: [xpath.c:11977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-11977) · [xpath.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-554) · [LMX adapter: document.lm2:122405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122405)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b6beadce387b8b16).

  <a id="reading-method-capi_b6beadce387b8b16"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathCtxtCompile`](../../docs/core_catalog/bindings/document.lm2#L122485)

  Compile an XPath expression

  **Result:** the xmlXPathCompExpr resulting from the compilation or NULL.
  the caller has to free the object.

  **Call shape [`xmlXPathCtxtCompile`](../../docs/core_catalog/bindings/document.lm2#L122485):**

  ```lm2
  document.xpath\libxml2\xmlXPathCtxtCompile(input_ctxt input_str)
  ```

  **C implementation:** [xpath.c:11822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-11822)

  Source: [xpath.c:11813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-11813) · [xpath.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-548) · [LMX adapter: document.lm2:122476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122476)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1cde4a4f540369a4).

  <a id="reading-method-capi_1cde4a4f540369a4"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathEval`](../../docs/core_catalog/bindings/document.lm2#L122218)

  Evaluate the XPath Location Path in the given context.

  **Result:** the xmlXPathObject resulting from the evaluation or NULL.
  the caller has to free the object.

  **Call shape [`xmlXPathEval`](../../docs/core_catalog/bindings/document.lm2#L122218):**

  ```lm2
  document.xpath\libxml2\xmlXPathEval(input_str input_ctx)
  ```

  **C implementation:** [xpath.c:12060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-12060)

  Source: [xpath.c:12051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-12051) · [xpath.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-534) · [LMX adapter: document.lm2:122209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122209)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_05f04405e4ef547e).

  <a id="reading-method-capi_05f04405e4ef547e"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathEvalExpr`](../../docs/core_catalog/bindings/document.lm2#L123605)

  Parse and evaluate an XPath expression in the given context, then push the result on the context stack

  **Call shape [`xmlXPathEvalExpr`](../../docs/core_catalog/bindings/document.lm2#L123605):**

  ```lm2
  document.xpath\libxml2\xmlXPathEvalExpr(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [xpath.c:12002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-12002)

  Source: [xpath.c:11993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-11993) · [xpathInternals.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-496) · [LMX adapter: document.lm2:123599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123599)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ccce85227b0a0dff).

  <a id="reading-method-capi_ccce85227b0a0dff"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathEvalExpression`](../../docs/core_catalog/bindings/document.lm2#L122231)

  Alias for #xmlXPathEval.

  **Result:** the xmlXPathObject resulting from the evaluation or NULL.
  the caller has to free the object.

  **Call shape [`xmlXPathEvalExpression`](../../docs/core_catalog/bindings/document.lm2#L122231):**

  ```lm2
  document.xpath\libxml2\xmlXPathEvalExpression(input_str input_ctxt)
  ```

  **C implementation:** [xpath.c:12137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-12137)

  Source: [xpath.c:12128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-12128) · [xpath.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-537) · [LMX adapter: document.lm2:122222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122222)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f18f8f8f1b24992a).

  <a id="reading-method-capi_f18f8f8f1b24992a"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathEvalPredicate`](../../docs/core_catalog/bindings/document.lm2#L122611)

  Evaluate a predicate result for the current node. A PredicateExpr is evaluated by evaluating the Expr and converting the result to a boolean. If the result is a number, the result will be converted to true if the number is equal to the position of the context node in the context node list (as returned by the position function) and will be converted to false otherwise; if the result is not a number, then the result will be converted as if by a call to the boolean function.

  **Result:** 1 if predicate is true, 0 otherwise

  **Call shape [`xmlXPathEvalPredicate`](../../docs/core_catalog/bindings/document.lm2#L122611):**

  ```lm2
  document.xpath\libxml2\xmlXPathEvalPredicate(input_ctxt input_res)
  ```

  **C implementation:** [xpath.c:11589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-11589)

  Source: [xpath.c:11574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-11574) · [xpath.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-540) · [LMX adapter: document.lm2:122599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122599)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_877716a89a8a41e1).

  <a id="reading-method-capi_877716a89a8a41e1"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathEvaluatePredicateResult`](../../docs/core_catalog/bindings/document.lm2#L123073)

  Evaluate a predicate result for the current node. A PredicateExpr is evaluated by evaluating the Expr and converting the result to a boolean. If the result is a number, the result will be converted to true if the number is equal to the position of the context node in the context node list (as returned by the position function) and will be converted to false otherwise; if the result is not a number, then the result will be converted as if by a call to the boolean function.

  **Result:** 1 if predicate is true, 0 otherwise

  **Call shape [`xmlXPathEvaluatePredicateResult`](../../docs/core_catalog/bindings/document.lm2#L123073):**

  ```lm2
  document.xpath\libxml2\xmlXPathEvaluatePredicateResult(input_ctxt input_res)
  ```

  **C implementation:** [xpath.c:11625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-11625)

  Source: [xpath.c:11610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-11610) · [xpathInternals.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-508) · [LMX adapter: document.lm2:123061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123061)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ce46a79b1678cd8d).

  <a id="reading-method-capi_ce46a79b1678cd8d"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathFreeParserContext`](../../docs/core_catalog/bindings/document.lm2#L123720)

  Free up an xmlXPathParserContext

  **Call shape [`xmlXPathFreeParserContext`](../../docs/core_catalog/bindings/document.lm2#L123720):**

  ```lm2
  document.xpath\libxml2\xmlXPathFreeParserContext(input_ctxt)
  ```

  **C implementation:** [xpath.c:4879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4879)

  Source: [xpath.c:4873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4873) · [xpathInternals.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-455) · [LMX adapter: document.lm2:123703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123703)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f6ffa4c6534c95f1).

  <a id="reading-method-capi_f6ffa4c6534c95f1"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNewParserContext`](../../docs/core_catalog/bindings/document.lm2#L122244)

  Utilities to extend XPath.

  **Result:** the xmlXPathParserContext just allocated.

  **Call shape [`xmlXPathNewParserContext`](../../docs/core_catalog/bindings/document.lm2#L122244):**

  ```lm2
  document.xpath\libxml2\xmlXPathNewParserContext(input_str input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create a new xmlXPathParserContext

  </details>

  **C implementation:** [xpath.c:4807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4807)

  Source: [xpath.c:4799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4799) · [xpathInternals.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-448) · [LMX adapter: document.lm2:122235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122235)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_25e3ec6c863ae240).

  <a id="reading-method-capi_25e3ec6c863ae240"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNodeEval`](../../docs/core_catalog/bindings/document.lm2#L122373)

  Evaluate the XPath Location Path in the given context. The node 'node' is set as the context node. The context node is not restored.

  **Result:** the xmlXPathObject resulting from the evaluation or NULL.
  the caller has to free the object.

  **Call shape [`xmlXPathNodeEval`](../../docs/core_catalog/bindings/document.lm2#L122373):**

  ```lm2
  document.xpath\libxml2\xmlXPathNodeEval(input_node input_str input_ctx)
  ```

  **C implementation:** [xpath.c:12120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-12120)

  Source: [xpath.c:12109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-12109) · [xpath.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-530) · [LMX adapter: document.lm2:122361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122361)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_06f4053e27efa3fa).

  <a id="reading-method-capi_06f4053e27efa3fa"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathParseNCName`](../../docs/core_catalog/bindings/document.lm2#L123663)

  Parse an XML non-colonized name.

  **Result:** the nc name or NULL

  **Call shape [`xmlXPathParseNCName`](../../docs/core_catalog/bindings/document.lm2#L123663):**

  ```lm2
  document.xpath\libxml2\xmlXPathParseNCName(input_ctxt)
  ```

  **C implementation:** [xpath.c:8147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-8147)

  Source: [xpath.c:8139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-8139) · [xpathInternals.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-500) · [LMX adapter: document.lm2:123656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123656)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3e63b02e20dce665).

  <a id="reading-method-capi_3e63b02e20dce665"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathParseName`](../../docs/core_catalog/bindings/document.lm2#L123670)

  parse an XML name

  **Result:** the name or NULL

  **Call shape [`xmlXPathParseName`](../../docs/core_catalog/bindings/document.lm2#L123670):**

  ```lm2
  document.xpath\libxml2\xmlXPathParseName(input_ctxt)
  ```

  **C implementation:** [xpath.c:8199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-8199)

  Source: [xpath.c:8191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-8191) · [xpathInternals.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-498) · [LMX adapter: document.lm2:123656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123656)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d8ec8d917df5d928).

  <a id="reading-method-capi_d8ec8d917df5d928"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathStringEvalNumber`](../../docs/core_catalog/bindings/document.lm2#L123143)

  Existing functions.

  **Result:** the double value.

  **Call shape [`xmlXPathStringEvalNumber`](../../docs/core_catalog/bindings/document.lm2#L123143):**

  ```lm2
  document.xpath\libxml2\xmlXPathStringEvalNumber(input_str)
  ```

  <a id="worked-capi_e6d7391c12d93fb8"></a>
  **LMX example · `xmlXPathStringEvalNumber`**

  Measure how far the result of `xmlXPathStringEvalNumber` lies from `reference`.

  ```lm2
  double:
      observed := document.xpath\libxml2\xmlXPathStringEvalNumber(str)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  <details>
  <summary>Details from the library documentation</summary>

  [30a]  Float  ::= Number ('e' Digits?)?

  [30]   Number ::=   Digits ('.' Digits?)?
  | '.' Digits
  [31]   Digits ::=   [0-9]+

  Compile a Number in the string
  In complement of the Number expression, this function also handles
  negative values : '-' Number.

  </details>

  **C implementation:** [xpath.c:8236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-8236)

  Source: [xpath.c:8221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-8221) · [xpathInternals.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-502) · [LMX adapter: document.lm2:123136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123136)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e6d7391c12d93fb8).

  <a id="reading-method-capi_e6d7391c12d93fb8"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

<a id="purpose-nodes"></a>
## Node sets and traversal

A node set stores selection results and supports combination, comparison and traversal. Converting a set to a string, number or boolean follows XPath rules.

| Arguments | Meaning and use |
| --- | --- |
| `cur`, `ctxt`, `node`, `ctx` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `val`, `ns`, `nodes`, `obj`, `nodes1`, `nodes2`, `node1`, `node2` | A node set, individual node or two sets to compare/combine. Namespace nodes retain their association with their owning element. |

- [`document.xpath\xmlXPathCastNodeSetToBoolean`](../../docs/core_catalog/bindings/document.lm2#L123398)

  Converts a node-set to its boolean value

  **Result:** the boolean value

  **Call shape [`xmlXPathCastNodeSetToBoolean`](../../docs/core_catalog/bindings/document.lm2#L123398):**

  ```lm2
  document.xpath\libxml2\xmlXPathCastNodeSetToBoolean(input_ns)
  ```

  **C implementation:** [xpath.c:4643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4643)

  Source: [xpath.c:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4636) · [xpath.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-472) · [LMX adapter: document.lm2:123391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123391)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f3ed04a706cc6cd7).

  <a id="reading-method-capi_f3ed04a706cc6cd7"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathCastNodeSetToNumber`](../../docs/core_catalog/bindings/document.lm2#L123387)

  Converts a node-set to its number value

  **Result:** the number value

  **Call shape [`xmlXPathCastNodeSetToNumber`](../../docs/core_catalog/bindings/document.lm2#L123387):**

  ```lm2
  document.xpath\libxml2\xmlXPathCastNodeSetToNumber(input_ns)
  ```

  **C implementation:** [xpath.c:4567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4567)

  Source: [xpath.c:4560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4560) · [xpath.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-483) · [LMX adapter: document.lm2:123380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123380)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_25b561b39584d0f0).

  <a id="reading-method-capi_25b561b39584d0f0"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathCastNodeSetToString`](../../docs/core_catalog/bindings/document.lm2#L123409)

  Converts a node-set to its string value.

  **Result:** a newly allocated string.

  **Call shape [`xmlXPathCastNodeSetToString`](../../docs/core_catalog/bindings/document.lm2#L123409):**

  ```lm2
  document.xpath\libxml2\xmlXPathCastNodeSetToString(input_ns)
  ```

  **C implementation:** [xpath.c:4414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4414)

  Source: [xpath.c:4407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4407) · [xpath.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-494) · [LMX adapter: document.lm2:123402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123402)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fd6b329b6a767b3c).

  <a id="reading-method-capi_fd6b329b6a767b3c"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathCastNodeToNumber`](../../docs/core_catalog/bindings/document.lm2#L123246)

  Converts a node to its number value

  **Result:** the number value

  **Call shape [`xmlXPathCastNodeToNumber`](../../docs/core_catalog/bindings/document.lm2#L123246):**

  ```lm2
  document.xpath\libxml2\xmlXPathCastNodeToNumber(input_node)
  ```

  <a id="worked-capi_a106e1bdb5922f71"></a>
  **LMX example · `xmlXPathCastNodeToNumber`**

  Measure how far the result of `xmlXPathCastNodeToNumber` lies from `reference`.

  ```lm2
  double:
      observed := document.xpath\libxml2\xmlXPathCastNodeToNumber(givenNode)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [xpath.c:4556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4556)

  Source: [xpath.c:4549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4549) · [xpath.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-481) · [LMX adapter: document.lm2:123239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123239)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a106e1bdb5922f71).

  <a id="reading-method-capi_a106e1bdb5922f71"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathCastNodeToString`](../../docs/core_catalog/bindings/document.lm2#L123257)

  Converts a node to its string value.

  **Result:** a newly allocated string.

  **Call shape [`xmlXPathCastNodeToString`](../../docs/core_catalog/bindings/document.lm2#L123257):**

  ```lm2
  document.xpath\libxml2\xmlXPathCastNodeToString(input_node)
  ```

  **C implementation:** [xpath.c:4403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4403)

  Source: [xpath.c:4396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4396) · [xpath.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-492) · [LMX adapter: document.lm2:123250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123250)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_116b5d79e91d9071).

  <a id="reading-method-capi_116b5d79e91d9071"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathCmpNodes`](../../docs/core_catalog/bindings/document.lm2#L123235)

  Compare two nodes w.r.t document order

  **Result:** -2 in case of error 1 if first point < second point, 0 if
  it's the same node, -1 otherwise

  **Call shape [`xmlXPathCmpNodes`](../../docs/core_catalog/bindings/document.lm2#L123235):**

  ```lm2
  document.xpath\libxml2\xmlXPathCmpNodes(input_node1 input_node2)
  ```

  **C implementation:** [xpath.c:2410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2410)

  Source: [xpath.c:2401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2401) · [xpath.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-462) · [LMX adapter: document.lm2:123227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123227)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_56129da47233a563).

  <a id="reading-method-capi_56129da47233a563"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathFreeNodeSet`](../../docs/core_catalog/bindings/document.lm2#L123418)

  Free the NodeSet compound (not the actual nodes !).

  **Call shape [`xmlXPathFreeNodeSet`](../../docs/core_catalog/bindings/document.lm2#L123418):**

  ```lm2
  document.xpath\libxml2\xmlXPathFreeNodeSet(input_obj)
  ```

  **C implementation:** [xpath.c:3101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3101)

  Source: [xpath.c:3095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3095) · [xpath.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-458) · [LMX adapter: document.lm2:123413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123413)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_acb145861f2a8318).

  <a id="reading-method-capi_acb145861f2a8318"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathFreeNodeSetList`](../../docs/core_catalog/bindings/document.lm2#L123522)

  Free up the xmlXPathObject `obj` but don't deallocate the objects in the list contrary to #xmlXPathFreeObject.

  **Call shape [`xmlXPathFreeNodeSetList`](../../docs/core_catalog/bindings/document.lm2#L123522):**

  ```lm2
  document.xpath\libxml2\xmlXPathFreeNodeSetList(input_obj)
  ```

  **C implementation:** [xpath.c:3288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3288)

  Source: [xpath.c:3281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3281) · [xpath.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-456) · [LMX adapter: document.lm2:123517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123517)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ff00d1e738ce1b1a).

  <a id="reading-method-capi_ff00d1e738ce1b1a"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathHasSameNodes`](../../docs/core_catalog/bindings/document.lm2#L123376)

  Implements the EXSLT - Sets has-same-nodes function: boolean set:has-same-node(node-set, node-set)

  **Result:** true (1) if `nodes1` shares any node with `nodes2`, false (0)
  otherwise

  **Call shape [`xmlXPathHasSameNodes`](../../docs/core_catalog/bindings/document.lm2#L123376):**

  ```lm2
  document.xpath\libxml2\xmlXPathHasSameNodes(input_nodes1 input_nodes2)
  ```

  **C implementation:** [xpath.c:3443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3443)

  Source: [xpath.c:3433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3433) · [xpathInternals.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-367) · [LMX adapter: document.lm2:123368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123368)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4f6bdd608ed8ea6f).

  <a id="reading-method-capi_4f6bdd608ed8ea6f"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathIsNodeType`](../../docs/core_catalog/bindings/document.lm2#L123132)

  Is the name given a NodeType one.

  **Result:** 1 if true 0 otherwise

  **Call shape [`xmlXPathIsNodeType`](../../docs/core_catalog/bindings/document.lm2#L123132):**

  ```lm2
  document.xpath\libxml2\xmlXPathIsNodeType(input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  [38]   NodeType ::=   'comment'
  | 'text'
  | 'processing-instruction'
  | 'node'

  </details>

  **C implementation:** [xpath.c:8548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-8548)

  Source: [xpath.c:8536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-8536) · [xpathInternals.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-538) · [LMX adapter: document.lm2:123125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123125)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2e9f22d3a65b966a).

  <a id="reading-method-capi_2e9f22d3a65b966a"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNewNodeSet`](../../docs/core_catalog/bindings/document.lm2#L123279)

  Create a new xmlXPathObject of type NodeSet and initialize it with the single Node `val`

  **Result:** the newly created object.

  **Call shape [`xmlXPathNewNodeSet`](../../docs/core_catalog/bindings/document.lm2#L123279):**

  ```lm2
  document.xpath\libxml2\xmlXPathNewNodeSet(input_val)
  ```

  **C implementation:** [xpath.c:3191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3191)

  Source: [xpath.c:3183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3183) · [xpathInternals.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-476) · [LMX adapter: document.lm2:123272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123272)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_acd886ae37d91a79).

  <a id="reading-method-capi_acd886ae37d91a79"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNewNodeSetList`](../../docs/core_catalog/bindings/document.lm2#L123451)

  Create a new xmlXPathObject of type NodeSet and initialize it with the Nodeset `val`

  **Result:** the newly created object.

  **Call shape [`xmlXPathNewNodeSetList`](../../docs/core_catalog/bindings/document.lm2#L123451):**

  ```lm2
  document.xpath\libxml2\xmlXPathNewNodeSetList(input_val)
  ```

  **C implementation:** [xpath.c:3236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3236)

  Source: [xpath.c:3228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3228) · [xpathInternals.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-522) · [LMX adapter: document.lm2:123444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123444)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e6655b0ffa4d6089).

  <a id="reading-method-capi_e6655b0ffa4d6089"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNextAncestor`](../../docs/core_catalog/bindings/document.lm2#L122944)

  Traversal function for the "ancestor" direction the ancestor axis contains the ancestors of the context node; the ancestors of the context node consist of the parent of context node and the parent's parent and so on; the nodes are ordered in reverse document order; thus the parent is the first node on the axis, and the parent's parent is the second node on the axis

  **Result:** the next element following that axis

  **Call shape [`xmlXPathNextAncestor`](../../docs/core_catalog/bindings/document.lm2#L122944):**

  ```lm2
  document.xpath\libxml2\xmlXPathNextAncestor(input_ctxt input_cur)
  ```

  **C implementation:** [xpath.c:6425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6425)

  Source: [xpath.c:6412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6412) · [xpathInternals.h:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-565) · [LMX adapter: document.lm2:122932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122932)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2331c8f066389730).

  <a id="reading-method-capi_2331c8f066389730"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNextAncestorOrSelf`](../../docs/core_catalog/bindings/document.lm2#L122954)

  Traversal function for the "ancestor-or-self" direction he ancestor-or-self axis contains the context node and ancestors of the context node in reverse document order; thus the context node is the first node on the axis, and the context node's parent the second; parent here is defined the same as with the parent axis.

  **Result:** the next element following that axis

  **Call shape [`xmlXPathNextAncestorOrSelf`](../../docs/core_catalog/bindings/document.lm2#L122954):**

  ```lm2
  document.xpath\libxml2\xmlXPathNextAncestorOrSelf(input_ctxt input_cur)
  ```

  **C implementation:** [xpath.c:6541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6541)

  Source: [xpath.c:6529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6529) · [xpathInternals.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-553) · [LMX adapter: document.lm2:122932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122932)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_136db254f5501e96).

  <a id="reading-method-capi_136db254f5501e96"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNextAttribute`](../../docs/core_catalog/bindings/document.lm2#L122962)

  Traversal function for the "attribute" direction TODO: support DTD inherited default attributes

  **Result:** the next element following that axis

  **Call shape [`xmlXPathNextAttribute`](../../docs/core_catalog/bindings/document.lm2#L122962):**

  ```lm2
  document.xpath\libxml2\xmlXPathNextAttribute(input_ctxt input_cur)
  ```

  **C implementation:** [xpath.c:6852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6852)

  Source: [xpath.c:6843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6843) · [xpathInternals.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-561) · [LMX adapter: document.lm2:122932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122932)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_dd9a70a3927f7735).

  <a id="reading-method-capi_dd9a70a3927f7735"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNextChild`](../../docs/core_catalog/bindings/document.lm2#L122971)

  Traversal function for the "child" direction The child axis contains the children of the context node in document order.

  **Result:** the next element following that axis

  **Call shape [`xmlXPathNextChild`](../../docs/core_catalog/bindings/document.lm2#L122971):**

  ```lm2
  document.xpath\libxml2\xmlXPathNextChild(input_ctxt input_cur)
  ```

  **C implementation:** [xpath.c:6154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6154)

  Source: [xpath.c:6145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6145) · [xpathInternals.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-545) · [LMX adapter: document.lm2:122932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122932)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f1dccd4e627be737).

  <a id="reading-method-capi_f1dccd4e627be737"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNextDescendant`](../../docs/core_catalog/bindings/document.lm2#L122980)

  Traversal function for the "descendant" direction the descendant axis contains the descendants of the context node in document order; a descendant is a child or a child of a child and so on.

  **Result:** the next element following that axis

  **Call shape [`xmlXPathNextDescendant`](../../docs/core_catalog/bindings/document.lm2#L122980):**

  ```lm2
  document.xpath\libxml2\xmlXPathNextDescendant(input_ctxt input_cur)
  ```

  **C implementation:** [xpath.c:6271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6271)

  Source: [xpath.c:6261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6261) · [xpathInternals.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-547) · [LMX adapter: document.lm2:122932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122932)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6c2406e78c225d37).

  <a id="reading-method-capi_6c2406e78c225d37"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNextDescendantOrSelf`](../../docs/core_catalog/bindings/document.lm2#L122990)

  Traversal function for the "descendant-or-self" direction the descendant-or-self axis contains the context node and the descendants of the context node in document order; thus the context node is the first node on the axis, and the first child of the context node is the second node on the axis

  **Result:** the next element following that axis

  **Call shape [`xmlXPathNextDescendantOrSelf`](../../docs/core_catalog/bindings/document.lm2#L122990):**

  ```lm2
  document.xpath\libxml2\xmlXPathNextDescendantOrSelf(input_ctxt input_cur)
  ```

  **C implementation:** [xpath.c:6334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6334)

  Source: [xpath.c:6322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6322) · [xpathInternals.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-549) · [LMX adapter: document.lm2:122932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122932)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6e55cd2b621363fb).

  <a id="reading-method-capi_6e55cd2b621363fb"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNextFollowing`](../../docs/core_catalog/bindings/document.lm2#L123000)

  Traversal function for the "following" direction The following axis contains all nodes in the same document as the context node that are after the context node in document order, excluding any descendants and excluding attribute nodes and namespace nodes; the nodes are ordered in document order

  **Result:** the next element following that axis

  **Call shape [`xmlXPathNextFollowing`](../../docs/core_catalog/bindings/document.lm2#L123000):**

  ```lm2
  document.xpath\libxml2\xmlXPathNextFollowing(input_ctxt input_cur)
  ```

  **C implementation:** [xpath.c:6622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6622)

  Source: [xpath.c:6610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6610) · [xpathInternals.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-557) · [LMX adapter: document.lm2:122932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122932)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a473f1ba26ce3eb4).

  <a id="reading-method-capi_a473f1ba26ce3eb4"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNextFollowingSibling`](../../docs/core_catalog/bindings/document.lm2#L123009)

  Traversal function for the "following-sibling" direction The following-sibling axis contains the following siblings of the context node in document order.

  **Result:** the next element following that axis

  **Call shape [`xmlXPathNextFollowingSibling`](../../docs/core_catalog/bindings/document.lm2#L123009):**

  ```lm2
  document.xpath\libxml2\xmlXPathNextFollowingSibling(input_ctxt input_cur)
  ```

  **C implementation:** [xpath.c:6558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6558)

  Source: [xpath.c:6548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6548) · [xpathInternals.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-555) · [LMX adapter: document.lm2:122932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122932)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ce6af3d7716ad6c0).

  <a id="reading-method-capi_ce6af3d7716ad6c0"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNextNamespace`](../../docs/core_catalog/bindings/document.lm2#L123019)

  Traversal function for the "namespace" direction the namespace axis contains the namespace nodes of the context node; the order of nodes on this axis is implementation-defined; the axis will be empty unless the context node is an element

  **Result:** the next element following that axis

  **Call shape [`xmlXPathNextNamespace`](../../docs/core_catalog/bindings/document.lm2#L123019):**

  ```lm2
  document.xpath\libxml2\xmlXPathNextNamespace(input_ctxt input_cur)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  We keep the XML namespace node at the end of the list.

  </details>

  **C implementation:** [xpath.c:6814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6814)

  Source: [xpath.c:6801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6801) · [xpathInternals.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-559) · [LMX adapter: document.lm2:122932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122932)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4c0179b31e930ceb).

  <a id="reading-method-capi_4c0179b31e930ceb"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNextParent`](../../docs/core_catalog/bindings/document.lm2#L123028)

  Traversal function for the "parent" direction The parent axis contains the parent of the context node, if there is one.

  **Result:** the next element following that axis

  **Call shape [`xmlXPathNextParent`](../../docs/core_catalog/bindings/document.lm2#L123028):**

  ```lm2
  document.xpath\libxml2\xmlXPathNextParent(input_ctxt input_cur)
  ```

  **C implementation:** [xpath.c:6357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6357)

  Source: [xpath.c:6348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6348) · [xpathInternals.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-551) · [LMX adapter: document.lm2:122932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122932)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b18b68d3c34a7b6e).

  <a id="reading-method-capi_b18b68d3c34a7b6e"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNextPreceding`](../../docs/core_catalog/bindings/document.lm2#L123038)

  Traversal function for the "preceding" direction the preceding axis contains all nodes in the same document as the context node that are before the context node in document order, excluding any ancestors and excluding attribute nodes and namespace nodes; the nodes are ordered in reverse document order

  **Result:** the next element following that axis

  **Call shape [`xmlXPathNextPreceding`](../../docs/core_catalog/bindings/document.lm2#L123038):**

  ```lm2
  document.xpath\libxml2\xmlXPathNextPreceding(input_ctxt input_cur)
  ```

  **C implementation:** [xpath.c:6705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6705)

  Source: [xpath.c:6693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6693) · [xpathInternals.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-563) · [LMX adapter: document.lm2:122932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122932)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9e53e7962b56187d).

  <a id="reading-method-capi_9e53e7962b56187d"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNextPrecedingSibling`](../../docs/core_catalog/bindings/document.lm2#L123048)

  Traversal function for the "preceding-sibling" direction The preceding-sibling axis contains the preceding siblings of the context node in reverse document order; the first preceding sibling is first on the axis; the sibling preceding that node is the second on the axis and so on.

  **Result:** the next element following that axis

  **Call shape [`xmlXPathNextPrecedingSibling`](../../docs/core_catalog/bindings/document.lm2#L123048):**

  ```lm2
  document.xpath\libxml2\xmlXPathNextPrecedingSibling(input_ctxt input_cur)
  ```

  **C implementation:** [xpath.c:6587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6587)

  Source: [xpath.c:6576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6576) · [xpathInternals.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-567) · [LMX adapter: document.lm2:122932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122932)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_13da1c9cc7da54f3).

  <a id="reading-method-capi_13da1c9cc7da54f3"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNextSelf`](../../docs/core_catalog/bindings/document.lm2#L123056)

  Some of the axis navigation routines.

  **Result:** the next element following that axis

  **Call shape [`xmlXPathNextSelf`](../../docs/core_catalog/bindings/document.lm2#L123056):**

  ```lm2
  document.xpath\libxml2\xmlXPathNextSelf(input_ctxt input_cur)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Traversal function for the "self" direction
  The self axis contains just the context node itself

  </details>

  **C implementation:** [xpath.c:6138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6138)

  Source: [xpath.c:6129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6129) · [xpathInternals.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-540) · [LMX adapter: document.lm2:122932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122932)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bbe4a51e2831d3f2).

  <a id="reading-method-capi_bbe4a51e2831d3f2"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNodeLeading`](../../docs/core_catalog/bindings/document.lm2#L122312)

  Implements the EXSLT - Sets leading() function: node-set set:leading (node-set, node-set) `nodes` is sorted by document order, then exslSetsNodeLeadingSorted is called.

  **Result:** the nodes in `nodes` that precede `node` in document order,
  `nodes` if `node` is NULL or an empty node-set if `nodes`
  doesn't contain `node`

  **Call shape [`xmlXPathNodeLeading`](../../docs/core_catalog/bindings/document.lm2#L122312):**

  ```lm2
  document.xpath\libxml2\xmlXPathNodeLeading(input_nodes input_node)
  ```

  **C implementation:** [xpath.c:3512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3512)

  Source: [xpath.c:3499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3499) · [xpathInternals.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-377) · [LMX adapter: document.lm2:122301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122301)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_39110766223f5863).

  <a id="reading-method-capi_39110766223f5863"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNodeLeadingSorted`](../../docs/core_catalog/bindings/document.lm2#L122321)

  Implements the EXSLT - Sets leading() function: node-set set:leading (node-set, node-set)

  **Result:** the nodes in `nodes` that precede `node` in document order,
  `nodes` if `node` is NULL or an empty node-set if `nodes`
  doesn't contain `node`

  **Call shape [`xmlXPathNodeLeadingSorted`](../../docs/core_catalog/bindings/document.lm2#L122321):**

  ```lm2
  document.xpath\libxml2\xmlXPathNodeLeadingSorted(input_nodes input_node)
  ```

  **C implementation:** [xpath.c:3471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3471)

  Source: [xpath.c:3460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3460) · [xpathInternals.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-371) · [LMX adapter: document.lm2:122301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122301)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_be4688766d06f67c).

  <a id="reading-method-capi_be4688766d06f67c"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNodeSetAdd`](../../docs/core_catalog/bindings/document.lm2#L122270)

  add a new xmlNode to an existing NodeSet

  **Result:** 0 in case of success, and -1 in case of error

  **Call shape [`xmlXPathNodeSetAdd`](../../docs/core_catalog/bindings/document.lm2#L122270):**

  ```lm2
  document.xpath\libxml2\xmlXPathNodeSetAdd(input_cur input_val)
  ```

  **C implementation:** [xpath.c:2804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2804)

  Source: [xpath.c:2796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2796) · [xpathInternals.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-480) · [LMX adapter: document.lm2:122261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122261)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_be79368613a74724).

  <a id="reading-method-capi_be79368613a74724"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNodeSetAddNs`](../../docs/core_catalog/bindings/document.lm2#L122356)

  add a new namespace node to an existing NodeSet

  **Result:** 0 in case of success and -1 in case of error

  **Call shape [`xmlXPathNodeSetAddNs`](../../docs/core_catalog/bindings/document.lm2#L122356):**

  ```lm2
  document.xpath\libxml2\xmlXPathNodeSetAddNs(input_cur input_node input_ns)
  ```

  **C implementation:** [xpath.c:2761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2761)

  Source: [xpath.c:2752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2752) · [xpathInternals.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-486) · [LMX adapter: document.lm2:122345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122345)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7f45c6352b08c814).

  <a id="reading-method-capi_7f45c6352b08c814"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNodeSetAddUnique`](../../docs/core_catalog/bindings/document.lm2#L122278)

  add a new xmlNode to an existing NodeSet, optimized version when we are sure the node is not already in the set.

  **Result:** 0 in case of success and -1 in case of failure

  **Call shape [`xmlXPathNodeSetAddUnique`](../../docs/core_catalog/bindings/document.lm2#L122278):**

  ```lm2
  document.xpath\libxml2\xmlXPathNodeSetAddUnique(input_cur input_val)
  ```

  **C implementation:** [xpath.c:2845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2845)

  Source: [xpath.c:2836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2836) · [xpathInternals.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-483) · [LMX adapter: document.lm2:122261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122261)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_df0d656c26476ca5).

  <a id="reading-method-capi_df0d656c26476ca5"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNodeSetContains`](../../docs/core_catalog/bindings/document.lm2#L122286)

  NodeSet handling.

  **Result:** true (1) if `cur` contains `val`, false (0) otherwise

  **Call shape [`xmlXPathNodeSetContains`](../../docs/core_catalog/bindings/document.lm2#L122286):**

  ```lm2
  document.xpath\libxml2\xmlXPathNodeSetContains(input_cur input_val)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  checks whether `cur` contains `val`

  </details>

  **C implementation:** [xpath.c:2707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2707)

  Source: [xpath.c:2699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2699) · [xpathInternals.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-348) · [LMX adapter: document.lm2:122261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122261)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_37a92dca2c59c8d2).

  <a id="reading-method-capi_37a92dca2c59c8d2"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNodeSetCreate`](../../docs/core_catalog/bindings/document.lm2#L123268)

  Create a new xmlNodeSet of type double and of value `val`

  **Result:** the newly created object.

  **Call shape [`xmlXPathNodeSetCreate`](../../docs/core_catalog/bindings/document.lm2#L123268):**

  ```lm2
  document.xpath\libxml2\xmlXPathNodeSetCreate(input_val)
  ```

  **C implementation:** [xpath.c:2667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2667)

  Source: [xpath.c:2660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2660) · [xpath.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-454) · [LMX adapter: document.lm2:123261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123261)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0b55797bd5a7bccb).

  <a id="reading-method-capi_0b55797bd5a7bccb"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNodeSetDel`](../../docs/core_catalog/bindings/document.lm2#L122297)

  Removes an xmlNode from an existing NodeSet

  **Call shape [`xmlXPathNodeSetDel`](../../docs/core_catalog/bindings/document.lm2#L122297):**

  ```lm2
  document.xpath\libxml2\xmlXPathNodeSetDel(input_cur input_val)
  ```

  **C implementation:** [xpath.c:3052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3052)

  Source: [xpath.c:3045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3045) · [xpathInternals.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-516) · [LMX adapter: document.lm2:122290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122290)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_986eea66308cb631).

  <a id="reading-method-capi_986eea66308cb631"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNodeSetFreeNs`](../../docs/core_catalog/bindings/document.lm2#L123468)

  Really internal functions

  **Call shape [`xmlXPathNodeSetFreeNs`](../../docs/core_catalog/bindings/document.lm2#L123468):**

  ```lm2
  document.xpath\libxml2\xmlXPathNodeSetFreeNs(input_ns)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Namespace nodes in libxml don't match the XPath semantic. In a node set
  the namespace nodes are duplicated and the next pointer is set to the
  parent node in the XPath semantic. Check if such a node needs to be freed

  </details>

  **C implementation:** [xpath.c:2647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2647)

  Source: [xpath.c:2639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2639) · [xpathInternals.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-599) · [LMX adapter: document.lm2:123463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123463)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_461a7a5a5683b0ba).

  <a id="reading-method-capi_461a7a5a5683b0ba"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNodeSetMerge`](../../docs/core_catalog/bindings/document.lm2#L123440)

  Merges two nodesets, all nodes from `val2` are added to `val1` if `val1` is NULL, a new set is created and copied from `val2`

  **Result:** `val1` once extended or NULL in case of error.

  **Call shape [`xmlXPathNodeSetMerge`](../../docs/core_catalog/bindings/document.lm2#L123440):**

  ```lm2
  document.xpath\libxml2\xmlXPathNodeSetMerge(input_val1 input_val2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Frees `val1` in case of error.

  </details>

  **C implementation:** [xpath.c:2880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2880)

  Source: [xpath.c:2869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2869) · [xpathInternals.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-513) · [LMX adapter: document.lm2:123431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123431)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_24d6dd3e31fdba9b).

  <a id="reading-method-capi_24d6dd3e31fdba9b"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNodeSetRemove`](../../docs/core_catalog/bindings/document.lm2#L122256)

  Removes an entry from an existing NodeSet list.

  **Call shape [`xmlXPathNodeSetRemove`](../../docs/core_catalog/bindings/document.lm2#L122256):**

  ```lm2
  document.xpath\libxml2\xmlXPathNodeSetRemove(input_cur input_val)
  ```

  **C implementation:** [xpath.c:3083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3083)

  Source: [xpath.c:3076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3076) · [xpathInternals.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-519) · [LMX adapter: document.lm2:122249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122249)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_09695513173c5723).

  <a id="reading-method-capi_09695513173c5723"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNodeSetSort`](../../docs/core_catalog/bindings/document.lm2#L123427)

  Sort the node set in document order

  **Call shape [`xmlXPathNodeSetSort`](../../docs/core_catalog/bindings/document.lm2#L123427):**

  ```lm2
  document.xpath\libxml2\xmlXPathNodeSetSort(input_set)
  ```

  **C implementation:** [xpath.c:2552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2552)

  Source: [xpath.c:2546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2546) · [xpathInternals.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-490) · [LMX adapter: document.lm2:123422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123422)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_886b5f1e3dfb4eff).

  <a id="reading-method-capi_886b5f1e3dfb4eff"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNodeTrailing`](../../docs/core_catalog/bindings/document.lm2#L122331)

  Implements the EXSLT - Sets trailing() function: node-set set:trailing (node-set, node-set) `nodes` is sorted by document order, then #xmlXPathNodeTrailingSorted is called.

  **Result:** the nodes in `nodes` that follow `node` in document order,
  `nodes` if `node` is NULL or an empty node-set if `nodes`
  doesn't contain `node`

  **Call shape [`xmlXPathNodeTrailing`](../../docs/core_catalog/bindings/document.lm2#L122331):**

  ```lm2
  document.xpath\libxml2\xmlXPathNodeTrailing(input_nodes input_node)
  ```

  **C implementation:** [xpath.c:3612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3612)

  Source: [xpath.c:3599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3599) · [xpathInternals.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-390) · [LMX adapter: document.lm2:122301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122301)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b767a34a8dcc5104).

  <a id="reading-method-capi_b767a34a8dcc5104"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNodeTrailingSorted`](../../docs/core_catalog/bindings/document.lm2#L122340)

  Implements the EXSLT - Sets trailing() function: node-set set:trailing (node-set, node-set)

  **Result:** the nodes in `nodes` that follow `node` in document order,
  `nodes` if `node` is NULL or an empty node-set if `nodes`
  doesn't contain `node`

  **Call shape [`xmlXPathNodeTrailingSorted`](../../docs/core_catalog/bindings/document.lm2#L122340):**

  ```lm2
  document.xpath\libxml2\xmlXPathNodeTrailingSorted(input_nodes input_node)
  ```

  **C implementation:** [xpath.c:3570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3570)

  Source: [xpath.c:3559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3559) · [xpathInternals.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-384) · [LMX adapter: document.lm2:122301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122301)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ee19794d50863a75).

  <a id="reading-method-capi_ee19794d50863a75"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathPopNodeSet`](../../docs/core_catalog/bindings/document.lm2#L123688)

  Pops a node-set from the stack, handling conversion if needed. Check error with xmlXPathCheckError.

  **Result:** the node-set

  **Call shape [`xmlXPathPopNodeSet`](../../docs/core_catalog/bindings/document.lm2#L123688):**

  ```lm2
  document.xpath\libxml2\xmlXPathPopNodeSet(input_ctxt)
  ```

  **C implementation:** [xpath.c:2123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2123)

  Source: [xpath.c:2115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2115) · [xpathInternals.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-116) · [LMX adapter: document.lm2:123681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123681)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_61bb15b5aec05125).

  <a id="reading-method-capi_61bb15b5aec05125"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathRoot`](../../docs/core_catalog/bindings/document.lm2#L123740)

  Initialize the context to the root of the document

  **Call shape [`xmlXPathRoot`](../../docs/core_catalog/bindings/document.lm2#L123740):**

  ```lm2
  document.xpath\libxml2\xmlXPathRoot(input_ctxt)
  ```

  **C implementation:** [xpath.c:6887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6887)

  Source: [xpath.c:6881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6881) · [xpathInternals.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-493) · [LMX adapter: document.lm2:123703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123703)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_aa50f9986cec588a).

  <a id="reading-method-capi_aa50f9986cec588a"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathSetContextNode`](../../docs/core_catalog/bindings/document.lm2#L122387)

  Sets 'node' as the context node. The node must be in the same document as that associated with the context.

  **Result:** -1 in case of error or 0 if successful

  **Call shape [`xmlXPathSetContextNode`](../../docs/core_catalog/bindings/document.lm2#L122387):**

  ```lm2
  document.xpath\libxml2\xmlXPathSetContextNode(input_node input_ctx)
  ```

  **C implementation:** [xpath.c:12098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-12098)

  Source: [xpath.c:12089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-12089) · [xpath.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-527) · [LMX adapter: document.lm2:122378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122378)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_da87d1812cc2e5eb).

  <a id="reading-method-capi_da87d1812cc2e5eb"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathWrapNodeSet`](../../docs/core_catalog/bindings/document.lm2#L123458)

  Wrap the Nodeset `val` in a new xmlXPathObject

  **Result:** the newly created object.

  **Call shape [`xmlXPathWrapNodeSet`](../../docs/core_catalog/bindings/document.lm2#L123458):**

  ```lm2
  document.xpath\libxml2\xmlXPathWrapNodeSet(input_val)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  In case of error the node set is destroyed and NULL is returned.

  </details>

  **C implementation:** [xpath.c:3267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3267)

  Source: [xpath.c:3258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3258) · [xpathInternals.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-524) · [LMX adapter: document.lm2:123444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123444)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e83a8c141f9ccb94).

  <a id="reading-method-capi_e83a8c141f9ccb94"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

<a id="purpose-values"></a>
## Values, conversions and functions

XPath uses booleans, numbers, strings and node sets. Built-in functions consume arguments from evaluation context; Cast functions convert existing values.

### Creating and converting values

| Arguments | Meaning and use |
| --- | --- |
| `doc` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `val`, `obj`, `doc` | An input scalar or XPath object for value creation, conversion, copying or cleanup. |

- [`document.xpath\xmlXPathCastBooleanToNumber`](../../docs/core_catalog/bindings/document.lm2#L122154)

  Converts a boolean to its number value

  **Result:** the number value

  **Call shape [`xmlXPathCastBooleanToNumber`](../../docs/core_catalog/bindings/document.lm2#L122154):**

  ```lm2
  document.xpath\libxml2\xmlXPathCastBooleanToNumber(input_val)
  ```

  **C implementation:** [xpath.c:4507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4507)

  Source: [xpath.c:4500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4500) · [xpath.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-477) · [LMX adapter: document.lm2:122147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122147)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a05f83467d7971d8).

  <a id="reading-method-capi_a05f83467d7971d8"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathCastBooleanToString`](../../docs/core_catalog/bindings/document.lm2#L122165)

  Converts a boolean to its string value.

  **Result:** a newly allocated string.

  **Call shape [`xmlXPathCastBooleanToString`](../../docs/core_catalog/bindings/document.lm2#L122165):**

  ```lm2
  document.xpath\libxml2\xmlXPathCastBooleanToString(input_val)
  ```

  **C implementation:** [xpath.c:4354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4354)

  Source: [xpath.c:4347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4347) · [xpath.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-488) · [LMX adapter: document.lm2:122158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122158)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b5ae4b443fec12b4).

  <a id="reading-method-capi_b5ae4b443fec12b4"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathCastNumberToBoolean`](../../docs/core_catalog/bindings/document.lm2#L122106)

  Conversion functions to basic types.

  **Result:** the boolean value

  **Call shape [`xmlXPathCastNumberToBoolean`](../../docs/core_catalog/bindings/document.lm2#L122106):**

  ```lm2
  document.xpath\libxml2\xmlXPathCastNumberToBoolean(input_val)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Converts a number to its boolean value

  </details>

  **C implementation:** [xpath.c:4617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4617)

  Source: [xpath.c:4610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4610) · [xpath.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-464) · [LMX adapter: document.lm2:122099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_10e4a52b4b19d563).

  <a id="reading-method-capi_10e4a52b4b19d563"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathCastNumberToString`](../../docs/core_catalog/bindings/document.lm2#L122131)

  Converts a number to its string value.

  **Result:** a newly allocated string.

  **Call shape [`xmlXPathCastNumberToString`](../../docs/core_catalog/bindings/document.lm2#L122131):**

  ```lm2
  document.xpath\libxml2\xmlXPathCastNumberToString(input_val)
  ```

  <a id="worked-capi_195a69b43767252b"></a>
  **LMX example · `xmlXPathCastNumberToString`**

  Save the address returned by `xmlXPathCastNumberToString` and check it before accessing the data.

  ```lm2
  address :@document.xpath\libxml2\xmlChar document.xpath\libxml2\xmlXPathCastNumberToString(val)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [xpath.c:4370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4370)

  Source: [xpath.c:4363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4363) · [xpath.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-490) · [LMX adapter: document.lm2:122124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122124)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_195a69b43767252b).

  <a id="reading-method-capi_195a69b43767252b"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathCastStringToBoolean`](../../docs/core_catalog/bindings/document.lm2#L123176)

  Converts a string to its boolean value

  **Result:** the boolean value

  **Call shape [`xmlXPathCastStringToBoolean`](../../docs/core_catalog/bindings/document.lm2#L123176):**

  ```lm2
  document.xpath\libxml2\xmlXPathCastStringToBoolean(input_val)
  ```

  **C implementation:** [xpath.c:4630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4630)

  Source: [xpath.c:4623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4623) · [xpath.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-470) · [LMX adapter: document.lm2:123169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123169)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4667d218bb4e32c5).

  <a id="reading-method-capi_4667d218bb4e32c5"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathCastStringToNumber`](../../docs/core_catalog/bindings/document.lm2#L123165)

  Converts a string to its number value

  **Result:** the number value

  **Call shape [`xmlXPathCastStringToNumber`](../../docs/core_catalog/bindings/document.lm2#L123165):**

  ```lm2
  document.xpath\libxml2\xmlXPathCastStringToNumber(input_val)
  ```

  **C implementation:** [xpath.c:4520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4520)

  Source: [xpath.c:4513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4513) · [xpath.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-479) · [LMX adapter: document.lm2:123158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123158)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8fe9af47c9ddcbb9).

  <a id="reading-method-capi_8fe9af47c9ddcbb9"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathCastToBoolean`](../../docs/core_catalog/bindings/document.lm2#L123582)

  Converts an XPath object to its boolean value

  **Result:** the boolean value

  **Call shape [`xmlXPathCastToBoolean`](../../docs/core_catalog/bindings/document.lm2#L123582):**

  ```lm2
  document.xpath\libxml2\xmlXPathCastToBoolean(input_val)
  ```

  **C implementation:** [xpath.c:4656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4656)

  Source: [xpath.c:4649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4649) · [xpath.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-474) · [LMX adapter: document.lm2:123575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123575)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f6870f8a049d661b).

  <a id="reading-method-capi_f6870f8a049d661b"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathCastToNumber`](../../docs/core_catalog/bindings/document.lm2#L123571)

  Converts an XPath object to its number value

  **Result:** the number value

  **Call shape [`xmlXPathCastToNumber`](../../docs/core_catalog/bindings/document.lm2#L123571):**

  ```lm2
  document.xpath\libxml2\xmlXPathCastToNumber(input_val)
  ```

  **C implementation:** [xpath.c:4586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4586)

  Source: [xpath.c:4579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4579) · [xpath.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-485) · [LMX adapter: document.lm2:123564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123564)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e26ae488f0bc4148).

  <a id="reading-method-capi_e26ae488f0bc4148"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathCastToString`](../../docs/core_catalog/bindings/document.lm2#L123594)

  Converts an existing object to its string() equivalent

  **Result:** the allocated string value of the object, NULL in case of error.
  It's up to the caller to free the string memory with #xmlFree.

  **Call shape [`xmlXPathCastToString`](../../docs/core_catalog/bindings/document.lm2#L123594):**

  ```lm2
  document.xpath\libxml2\xmlXPathCastToString(input_val)
  ```

  **C implementation:** [xpath.c:4431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4431)

  Source: [xpath.c:4423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4423) · [xpath.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-496) · [LMX adapter: document.lm2:123586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123586)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_00236b0e20cce53d).

  <a id="reading-method-capi_00236b0e20cce53d"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathConvertBoolean`](../../docs/core_catalog/bindings/document.lm2#L123539)

  Converts an existing object to its boolean() equivalent

  **Result:** the new object, the old one is freed (or the operation
  is done directly on `val`)

  **Call shape [`xmlXPathConvertBoolean`](../../docs/core_catalog/bindings/document.lm2#L123539):**

  ```lm2
  document.xpath\libxml2\xmlXPathConvertBoolean(input_val)
  ```

  **C implementation:** [xpath.c:4695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4695)

  Source: [xpath.c:4687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4687) · [xpath.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-499) · [LMX adapter: document.lm2:123532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123532)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2acaa376cfcc080d).

  <a id="reading-method-capi_2acaa376cfcc080d"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathConvertNumber`](../../docs/core_catalog/bindings/document.lm2#L123546)

  Converts an existing object to its number() equivalent

  **Result:** the new object, the old one is freed (or the operation
  is done directly on `val`)

  **Call shape [`xmlXPathConvertNumber`](../../docs/core_catalog/bindings/document.lm2#L123546):**

  ```lm2
  document.xpath\libxml2\xmlXPathConvertNumber(input_val)
  ```

  **C implementation:** [xpath.c:4598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4598)

  Source: [xpath.c:4590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4590) · [xpath.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-501) · [LMX adapter: document.lm2:123532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123532)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_df3bff6e94cb740c).

  <a id="reading-method-capi_df3bff6e94cb740c"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathConvertString`](../../docs/core_catalog/bindings/document.lm2#L123553)

  Converts an existing object to its string() equivalent

  **Result:** the new object, the old one is freed (or the operation
  is done directly on `val`)

  **Call shape [`xmlXPathConvertString`](../../docs/core_catalog/bindings/document.lm2#L123553):**

  ```lm2
  document.xpath\libxml2\xmlXPathConvertString(input_val)
  ```

  **C implementation:** [xpath.c:4469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4469)

  Source: [xpath.c:4461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4461) · [xpath.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-503) · [LMX adapter: document.lm2:123532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123532)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_52745d11ac5d3f19).

  <a id="reading-method-capi_52745d11ac5d3f19"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathFreeObject`](../../docs/core_catalog/bindings/document.lm2#L123528)

  Free up an xmlXPathObject object.

  **Call shape [`xmlXPathFreeObject`](../../docs/core_catalog/bindings/document.lm2#L123528):**

  ```lm2
  document.xpath\libxml2\xmlXPathFreeObject(input_obj)
  ```

  **C implementation:** [xpath.c:4231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4231)

  Source: [xpath.c:4225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4225) · [xpath.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-449) · [LMX adapter: document.lm2:123517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123517)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_08781d7b1eb50e03).

  <a id="reading-method-capi_08781d7b1eb50e03"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNewBoolean`](../../docs/core_catalog/bindings/document.lm2#L122176)

  Create a new xmlXPathObject of type boolean and of value `val`

  **Result:** the newly created object.

  **Call shape [`xmlXPathNewBoolean`](../../docs/core_catalog/bindings/document.lm2#L122176):**

  ```lm2
  document.xpath\libxml2\xmlXPathNewBoolean(input_val)
  ```

  **C implementation:** [xpath.c:4075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4075)

  Source: [xpath.c:4068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4068) · [xpathInternals.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-474) · [LMX adapter: document.lm2:122169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122169)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ddaa744c9a8c0bbc).

  <a id="reading-method-capi_ddaa744c9a8c0bbc"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNewCString`](../../docs/core_catalog/bindings/document.lm2#L122094)

  Create a new xmlXPathObject of type string and of value `val`

  **Result:** the newly created object.

  **Call shape [`xmlXPathNewCString`](../../docs/core_catalog/bindings/document.lm2#L122094):**

  ```lm2
  document.xpath\libxml2\xmlXPathNewCString(input_val)
  ```

  **C implementation:** [xpath.c:4142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4142)

  Source: [xpath.c:4135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4135) · [xpathInternals.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-466) · [LMX adapter: document.lm2:122087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122087)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_970e87f2db9a8ee6).

  <a id="reading-method-capi_970e87f2db9a8ee6"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNewContext`](../../docs/core_catalog/bindings/document.lm2#L123222)

  Context handling.

  **Result:** the xmlXPathContext just allocated. The caller will need to free it.

  **Call shape [`xmlXPathNewContext`](../../docs/core_catalog/bindings/document.lm2#L123222):**

  ```lm2
  document.xpath\libxml2\xmlXPathNewContext(input_doc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create a new xmlXPathContext

  </details>

  **C implementation:** [xpath.c:4720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4720)

  Source: [xpath.c:4713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4713) · [xpath.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-505) · [LMX adapter: document.lm2:123215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123215)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_62e510159010a5a5).

  <a id="reading-method-capi_62e510159010a5a5"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNewFloat`](../../docs/core_catalog/bindings/document.lm2#L122142)

  Create a new xmlXPathObject of type double and of value `val`

  **Result:** the newly created object.

  **Call shape [`xmlXPathNewFloat`](../../docs/core_catalog/bindings/document.lm2#L122142):**

  ```lm2
  document.xpath\libxml2\xmlXPathNewFloat(input_val)
  ```

  **C implementation:** [xpath.c:4056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4056)

  Source: [xpath.c:4049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4049) · [xpathInternals.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-472) · [LMX adapter: document.lm2:122135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122135)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c8ca06727aabc0a7).

  <a id="reading-method-capi_c8ca06727aabc0a7"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNewString`](../../docs/core_catalog/bindings/document.lm2#L123187)

  Create a new xmlXPathObject of type string and of value `val`

  **Result:** the newly created object.

  **Call shape [`xmlXPathNewString`](../../docs/core_catalog/bindings/document.lm2#L123187):**

  ```lm2
  document.xpath\libxml2\xmlXPathNewString(input_val)
  ```

  **C implementation:** [xpath.c:4094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4094)

  Source: [xpath.c:4087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4087) · [xpathInternals.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-464) · [LMX adapter: document.lm2:123180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123180)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_69c5a9b02645e019).

  <a id="reading-method-capi_69c5a9b02645e019"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNewValueTree`](../../docs/core_catalog/bindings/document.lm2#L123286)

  Create a new xmlXPathObject of type Value Tree (XSLT) and initialize it with the tree root `val`

  **Result:** the newly created object.

  **Call shape [`xmlXPathNewValueTree`](../../docs/core_catalog/bindings/document.lm2#L123286):**

  ```lm2
  document.xpath\libxml2\xmlXPathNewValueTree(input_val)
  ```

  **C implementation:** [xpath.c:3217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3217)

  Source: [xpath.c:3209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3209) · [xpathInternals.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-478) · [LMX adapter: document.lm2:123272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123272)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_916be68c045dea84).

  <a id="reading-method-capi_916be68c045dea84"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathObjectCopy`](../../docs/core_catalog/bindings/document.lm2#L123560)

  allocate a new copy of a given object

  **Result:** the newly created object.

  **Call shape [`xmlXPathObjectCopy`](../../docs/core_catalog/bindings/document.lm2#L123560):**

  ```lm2
  document.xpath\libxml2\xmlXPathObjectCopy(input_val)
  ```

  **C implementation:** [xpath.c:4183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4183)

  Source: [xpath.c:4176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4176) · [xpath.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-460) · [LMX adapter: document.lm2:123532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123532)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7f2f6f65f4a9fc94).

  <a id="reading-method-capi_7f2f6f65f4a9fc94"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathWrapCString`](../../docs/core_catalog/bindings/document.lm2#L123120)

  Wraps a string into an XPath object.

  **Result:** the newly created object.

  **Call shape [`xmlXPathWrapCString`](../../docs/core_catalog/bindings/document.lm2#L123120):**

  ```lm2
  document.xpath\libxml2\xmlXPathWrapCString(input_val)
  ```

  **C implementation:** [xpath.c:4153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4153)

  Source: [xpath.c:4146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4146) · [xpathInternals.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-470) · [LMX adapter: document.lm2:123113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123113)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6d630772d77ab21b).

  <a id="reading-method-capi_6d630772d77ab21b"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathWrapExternal`](../../docs/core_catalog/bindings/document.lm2#L123108)

  Wraps the `val` data into an XPath object.

  **Result:** the newly created object.

  **Call shape [`xmlXPathWrapExternal`](../../docs/core_catalog/bindings/document.lm2#L123108):**

  ```lm2
  document.xpath\libxml2\xmlXPathWrapExternal(input_val)
  ```

  **C implementation:** [xpath.c:4164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4164)

  Source: [xpath.c:4157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4157) · [xpathInternals.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-526) · [LMX adapter: document.lm2:123101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123101)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_438112e64db2329e).

  <a id="reading-method-capi_438112e64db2329e"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathWrapString`](../../docs/core_catalog/bindings/document.lm2#L123199)

  Wraps the `val` string into an XPath object.

  **Result:** the newly created object.

  **Call shape [`xmlXPathWrapString`](../../docs/core_catalog/bindings/document.lm2#L123199):**

  ```lm2
  document.xpath\libxml2\xmlXPathWrapString(input_val)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Frees `val` in case of error.

  </details>

  **C implementation:** [xpath.c:4121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4121)

  Source: [xpath.c:4112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4112) · [xpathInternals.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-468) · [LMX adapter: document.lm2:123192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123192)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3acd304bbad02261).

  <a id="reading-method-capi_3acd304bbad02261"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

### String functions

| Arguments | Meaning and use |
| --- | --- |
| `ctxt` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `ctxt`, `nargs` | The XPath evaluation context and built-in function argument count. Actual values are taken from that context’s stack. |

- [`document.xpath\xmlXPathConcatFunction`](../../docs/core_catalog/bindings/document.lm2#L122711)

  Implement the concat() XPath function string concat(string, string, string*) The concat function returns the concatenation of its arguments.

  **Call shape [`xmlXPathConcatFunction`](../../docs/core_catalog/bindings/document.lm2#L122711):**

  ```lm2
  document.xpath\libxml2\xmlXPathConcatFunction(input_ctxt input_nargs)
  ```

  **C implementation:** [xpath.c:7388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7388)

  Source: [xpath.c:7379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7379) · [xpathInternals.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-580) · [LMX adapter: document.lm2:122686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122686)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_49ff79a23fcc23f2).

  <a id="reading-method-capi_49ff79a23fcc23f2"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathContainsFunction`](../../docs/core_catalog/bindings/document.lm2#L122719)

  Implement the contains() XPath function boolean contains(string, string) The contains function returns true if the first argument string contains the second argument string, and otherwise returns false.

  **Call shape [`xmlXPathContainsFunction`](../../docs/core_catalog/bindings/document.lm2#L122719):**

  ```lm2
  document.xpath\libxml2\xmlXPathContainsFunction(input_ctxt input_nargs)
  ```

  **C implementation:** [xpath.c:7434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7434)

  Source: [xpath.c:7424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7424) · [xpathInternals.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-581) · [LMX adapter: document.lm2:122686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122686)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2f64303b40b0e401).

  <a id="reading-method-capi_2f64303b40b0e401"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNormalizeFunction`](../../docs/core_catalog/bindings/document.lm2#L122797)

  Implement the normalize-space() XPath function string normalize-space(string?) The normalize-space function returns the argument string with white space normalized by stripping leading and trailing whitespace and replacing sequences of whitespace characters by a single space. Whitespace characters are the same allowed by the S production in XML. If the argument is omitted, it defaults to the context node converted to a string, in other words the value of the context node.

  **Call shape [`xmlXPathNormalizeFunction`](../../docs/core_catalog/bindings/document.lm2#L122797):**

  ```lm2
  document.xpath\libxml2\xmlXPathNormalizeFunction(input_ctxt input_nargs)
  ```

  **C implementation:** [xpath.c:7697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7697)

  Source: [xpath.c:7683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7683) · [xpathInternals.h:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-586) · [LMX adapter: document.lm2:122686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122686)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2cc126567ad30170).

  <a id="reading-method-capi_2cc126567ad30170"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathPopString`](../../docs/core_catalog/bindings/document.lm2#L123677)

  Pops a string from the stack, handling conversion if needed. Check error with xmlXPathCheckError.

  **Result:** the string

  **Call shape [`xmlXPathPopString`](../../docs/core_catalog/bindings/document.lm2#L123677):**

  ```lm2
  document.xpath\libxml2\xmlXPathPopString(input_ctxt)
  ```

  <a id="worked-capi_81f9709d689c93e5"></a>
  **LMX example · `xmlXPathPopString`**

  Save the address returned by `xmlXPathPopString` and check it before accessing the data.

  ```lm2
  address :@document.xpath\libxml2\xmlChar document.xpath\libxml2\xmlXPathPopString(ctxt)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [xpath.c:2099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2099)

  Source: [xpath.c:2091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2091) · [xpathInternals.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-114) · [LMX adapter: document.lm2:123656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123656)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_81f9709d689c93e5).

  <a id="reading-method-capi_81f9709d689c93e5"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathStartsWithFunction`](../../docs/core_catalog/bindings/document.lm2#L122838)

  Implement the starts-with() XPath function boolean starts-with(string, string) The starts-with function returns true if the first argument string starts with the second argument string, and otherwise returns false.

  **Call shape [`xmlXPathStartsWithFunction`](../../docs/core_catalog/bindings/document.lm2#L122838):**

  ```lm2
  document.xpath\libxml2\xmlXPathStartsWithFunction(input_ctxt input_nargs)
  ```

  **C implementation:** [xpath.c:7467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7467)

  Source: [xpath.c:7457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7457) · [xpathInternals.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-582) · [LMX adapter: document.lm2:122686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122686)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3eacab7ca5a47cf6).

  <a id="reading-method-capi_3eacab7ca5a47cf6"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathStringFunction`](../../docs/core_catalog/bindings/document.lm2#L122848)

  Implement the string() XPath function string string(object?) The string function converts an object to a string as follows: - A node-set is converted to a string by returning the value of the node in the node-set that is first in document order.

  **Call shape [`xmlXPathStringFunction`](../../docs/core_catalog/bindings/document.lm2#L122848):**

  ```lm2
  document.xpath\libxml2\xmlXPathStringFunction(input_ctxt input_nargs)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Implement the string() XPath function string string(object?) The string function converts an object to a string as follows: - A node-set is converted to a string by returning the value of the node in the node-set that is first in document order.

  If the node-set is empty, an empty string is returned. - A number is converted to a string as follows + NaN is converted to the string NaN + positive zero is converted to the string 0 + negative zero is converted to the string 0 + positive infinity is converted to the string Infinity + negative infinity is converted to the string -Infinity + if the number is an integer, the number is represented in decimal form as a Number with no decimal point and no leading zeros, preceded by a minus sign (-) if the number is negative + otherwise, the number is represented in decimal form as a Number including a decimal point with at least one digit before the decimal point and at least one digit after the decimal point, preceded by a minus sign (-) if the number is negative; there must be no leading zeros before the decimal point apart possibly from the one required digit immediately before the decimal point; beyond the one required digit after the decimal point there must be as many, but only as many, more digits as are needed to uniquely distinguish the number from all other IEEE 754 numeric values. - The boolean false value is converted to the string false.

  The boolean true value is converted to the string true.

  If the argument is omitted, it defaults to a node-set with the
  context node as its only member.

  </details>

  **C implementation:** [xpath.c:7312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7312)

  Source: [xpath.c:7276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7276) · [xpathInternals.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-578) · [LMX adapter: document.lm2:122686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122686)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d168a95d067ec269).

  <a id="reading-method-capi_d168a95d067ec269"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathStringLengthFunction`](../../docs/core_catalog/bindings/document.lm2#L122857)

  Implement the string-length() XPath function number string-length(string?) The string-length returns the number of characters in the string (see [3.6 Strings]). If the argument is omitted, it defaults to the context node converted to a string, in other words the value of the context node.

  **Call shape [`xmlXPathStringLengthFunction`](../../docs/core_catalog/bindings/document.lm2#L122857):**

  ```lm2
  document.xpath\libxml2\xmlXPathStringLengthFunction(input_ctxt input_nargs)
  ```

  **C implementation:** [xpath.c:7350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7350)

  Source: [xpath.c:7338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7338) · [xpathInternals.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-579) · [LMX adapter: document.lm2:122686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122686)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_77616555082f0edb).

  <a id="reading-method-capi_77616555082f0edb"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathSubstringAfterFunction`](../../docs/core_catalog/bindings/document.lm2#L122867)

  Implement the substring-after() XPath function string substring-after(string, string) The substring-after function returns the substring of the first argument string that follows the first occurrence of the second argument string in the first argument string, or the empty string if the first argument string does not contain the second argument string. For example, substring-after("1999/04/01","/") returns 04/01, and substring-after("1999/04/01","19") returns 99/04/01.

  **Call shape [`xmlXPathSubstringAfterFunction`](../../docs/core_catalog/bindings/document.lm2#L122867):**

  ```lm2
  document.xpath\libxml2\xmlXPathSubstringAfterFunction(input_ctxt input_nargs)
  ```

  **C implementation:** [xpath.c:7652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7652)

  Source: [xpath.c:7638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7638) · [xpathInternals.h:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-585) · [LMX adapter: document.lm2:122686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122686)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_244a98e0817d89e9).

  <a id="reading-method-capi_244a98e0817d89e9"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathSubstringBeforeFunction`](../../docs/core_catalog/bindings/document.lm2#L122877)

  Implement the substring-before() XPath function string substring-before(string, string) The substring-before function returns the substring of the first argument string that precedes the first occurrence of the second argument string in the first argument string, or the empty string if the first argument string does not contain the second argument string. For example, substring-before("1999/04/01","/") returns 1999.

  **Call shape [`xmlXPathSubstringBeforeFunction`](../../docs/core_catalog/bindings/document.lm2#L122877):**

  ```lm2
  document.xpath\libxml2\xmlXPathSubstringBeforeFunction(input_ctxt input_nargs)
  ```

  **C implementation:** [xpath.c:7607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7607)

  Source: [xpath.c:7594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7594) · [xpathInternals.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-584) · [LMX adapter: document.lm2:122686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122686)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0a58b934577d8299).

  <a id="reading-method-capi_0a58b934577d8299"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathSubstringFunction`](../../docs/core_catalog/bindings/document.lm2#L122887)

  Implement the substring() XPath function string substring(string, number, number?) The substring function returns the substring of the first argument starting at the position specified in the second argument with length specified in the third argument. For example, substring("12345",2,3) returns "234". If the third argument is not specified, it returns the substring starting at the position specified in the second argument and continuing to the end of the string.

  **Call shape [`xmlXPathSubstringFunction`](../../docs/core_catalog/bindings/document.lm2#L122887):**

  ```lm2
  document.xpath\libxml2\xmlXPathSubstringFunction(input_ctxt input_nargs)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Implement the substring() XPath function string substring(string, number, number?) The substring function returns the substring of the first argument starting at the position specified in the second argument with length specified in the third argument. For example, substring("12345",2,3) returns "234". If the third argument is not specified, it returns the substring starting at the position specified in the second argument and continuing to the end of the string.

  For example, substring("12345",2) returns "2345". More precisely, each character in the string (see [3.6 Strings]) is considered to have a numeric position: the position of the first character is 1, the position of the second character is 2 and so on. The returned substring contains those characters for which the position of the character is greater than or equal to the second argument and, if the third argument is specified, less than the sum of the second and third arguments; the comparisons and addition used for the above follow the standard IEEE 754 rules.

  Thus: - substring("12345", 1.5, 2.6) returns "234" - substring("12345", 0, 3) returns "12" - substring("12345", 0 div 0, 3) returns "" - substring("12345", 1, 0 div 0) returns "" - substring("12345", -42, 1 div 0) returns "12345" - substring("12345", -1 div 0, 1 div 0) returns ""

  </details>

  **C implementation:** [xpath.c:7520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7520)

  Source: [xpath.c:7492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7492) · [xpathInternals.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-583) · [LMX adapter: document.lm2:122686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122686)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_05d0c3bfdc5a6f6c).

  <a id="reading-method-capi_05d0c3bfdc5a6f6c"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathTranslateFunction`](../../docs/core_catalog/bindings/document.lm2#L122904)

  Implement the translate() XPath function string translate(string, string, string) The translate function returns the first argument string with occurrences of characters in the second argument string replaced by the character at the corresponding position in the third argument string. For example, translate("bar","abc","ABC") returns the string BAr.

  **Call shape [`xmlXPathTranslateFunction`](../../docs/core_catalog/bindings/document.lm2#L122904):**

  ```lm2
  document.xpath\libxml2\xmlXPathTranslateFunction(input_ctxt input_nargs)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Implement the translate() XPath function string translate(string, string, string) The translate function returns the first argument string with occurrences of characters in the second argument string replaced by the character at the corresponding position in the third argument string. For example, translate("bar","abc","ABC") returns the string BAr.

  If there is a character in the second argument string with no character at a corresponding position in the third argument string (because the second argument string is longer than the third argument string), then occurrences of that character in the first argument string are removed. For example, translate("--aaa--","abc-","ABC") returns "AAA". If a character occurs more than once in second argument string, then the first occurrence determines the replacement character.

  If the third argument string is longer than the second argument string, then excess characters are ignored.

  </details>

  **C implementation:** [xpath.c:7762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7762)

  Source: [xpath.c:7740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7740) · [xpathInternals.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-587) · [LMX adapter: document.lm2:122686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122686)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cedc6b4dcf9c18ca).

  <a id="reading-method-capi_cedc6b4dcf9c18ca"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

### Numeric and boolean functions

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `cur` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `ctxt`, `nargs` | The XPath evaluation context and built-in function argument count. Actual values are taken from that context’s stack. |
| `name`, `f`, `ns_uri`, `funcCtxt`, `output`, `depth` | A namespace-qualified function/variable name and its value or callback. Prefix registers a namespace, options configures the context, and output/depth controls diagnostic output. |

- [`document.xpath\xmlXPathBooleanFunction`](../../docs/core_catalog/bindings/document.lm2#L122695)

  Implement the boolean() XPath function boolean boolean(object) The boolean function converts its argument to a boolean as follows: - a number is true if and only if it is neither positive or negative zero nor NaN - a node-set is true if and only if it is non-empty - a string is true if and only if its length is non-zero

  **Call shape [`xmlXPathBooleanFunction`](../../docs/core_catalog/bindings/document.lm2#L122695):**

  ```lm2
  document.xpath\libxml2\xmlXPathBooleanFunction(input_ctxt input_nargs)
  ```

  **C implementation:** [xpath.c:7863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7863)

  Source: [xpath.c:7850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7850) · [xpathInternals.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-597) · [LMX adapter: document.lm2:122686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122686)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8f7f00ae00512800).

  <a id="reading-method-capi_8f7f00ae00512800"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathCeilingFunction`](../../docs/core_catalog/bindings/document.lm2#L122703)

  Implement the ceiling() XPath function number ceiling(number) The ceiling function returns the smallest (closest to negative infinity) number that is not less than the argument and that is an integer.

  **Call shape [`xmlXPathCeilingFunction`](../../docs/core_catalog/bindings/document.lm2#L122703):**

  ```lm2
  document.xpath\libxml2\xmlXPathCeilingFunction(input_ctxt input_nargs)
  ```

  **C implementation:** [xpath.c:8079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-8079)

  Source: [xpath.c:8069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-8069) · [xpathInternals.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-595) · [LMX adapter: document.lm2:122686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122686)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_daa165285cffb5b4).

  <a id="reading-method-capi_daa165285cffb5b4"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathCountFunction`](../../docs/core_catalog/bindings/document.lm2#L122726)

  Implement the count() XPath function number count(node-set)

  **Call shape [`xmlXPathCountFunction`](../../docs/core_catalog/bindings/document.lm2#L122726):**

  ```lm2
  document.xpath\libxml2\xmlXPathCountFunction(input_ctxt input_nargs)
  ```

  **C implementation:** [xpath.c:6950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6950)

  Source: [xpath.c:6942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6942) · [xpathInternals.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-574) · [LMX adapter: document.lm2:122686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122686)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_834d9d0809ec9251).

  <a id="reading-method-capi_834d9d0809ec9251"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathDebugDumpObject`](../../docs/core_catalog/bindings/document.lm2#L122204)

  Dump the content of the object for debugging purposes

  **Call shape [`xmlXPathDebugDumpObject`](../../docs/core_catalog/bindings/document.lm2#L122204):**

  ```lm2
  document.xpath\libxml2\xmlXPathDebugDumpObject(input_output input_cur input_depth)
  ```

  **C implementation:** [xpath.c:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-1226)

  Source: [xpath.c:1218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-1218) · [xpathInternals.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-340) · [LMX adapter: document.lm2:122195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a0750809b71b23cd).

  <a id="reading-method-capi_a0750809b71b23cd"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathFalseFunction`](../../docs/core_catalog/bindings/document.lm2#L122733)

  Implement the false() XPath function boolean false()

  **Call shape [`xmlXPathFalseFunction`](../../docs/core_catalog/bindings/document.lm2#L122733):**

  ```lm2
  document.xpath\libxml2\xmlXPathFalseFunction(input_ctxt input_nargs)
  ```

  **C implementation:** [xpath.c:7916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7916)

  Source: [xpath.c:7908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7908) · [xpathInternals.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-590) · [LMX adapter: document.lm2:122686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122686)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4ba0554ab5bdf235).

  <a id="reading-method-capi_4ba0554ab5bdf235"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathFloorFunction`](../../docs/core_catalog/bindings/document.lm2#L122741)

  Implement the floor() XPath function number floor(number) The floor function returns the largest (closest to positive infinity) number that is not greater than the argument and that is an integer.

  **Call shape [`xmlXPathFloorFunction`](../../docs/core_catalog/bindings/document.lm2#L122741):**

  ```lm2
  document.xpath\libxml2\xmlXPathFloorFunction(input_ctxt input_nargs)
  ```

  **C implementation:** [xpath.c:8061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-8061)

  Source: [xpath.c:8051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-8051) · [xpathInternals.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-594) · [LMX adapter: document.lm2:122686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122686)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c3165c93a8a12102).

  <a id="reading-method-capi_c3165c93a8a12102"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathFunctionLookup`](../../docs/core_catalog/bindings/document.lm2#L122458)

  Search in the Function array of the context for the given function.

  **Result:** the xmlXPathFunction or NULL if not found

  **Call shape [`xmlXPathFunctionLookup`](../../docs/core_catalog/bindings/document.lm2#L122458):**

  ```lm2
  document.xpath\libxml2\xmlXPathFunctionLookup(input_ctxt input_name)
  ```

  **C implementation:** [xpath.c:3743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3743)

  Source: [xpath.c:3734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3734) · [xpathInternals.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-430) · [LMX adapter: document.lm2:122449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122449)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fd9ec30bb864cc57).

  <a id="reading-method-capi_fd9ec30bb864cc57"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathFunctionLookupNS`](../../docs/core_catalog/bindings/document.lm2#L122514)

  Search in the Function array of the context for the given function.

  **Result:** the xmlXPathFunction or NULL if not found

  **Call shape [`xmlXPathFunctionLookupNS`](../../docs/core_catalog/bindings/document.lm2#L122514):**

  ```lm2
  document.xpath\libxml2\xmlXPathFunctionLookupNS(input_ctxt input_name input_ns_uri)
  ```

  **C implementation:** [xpath.c:3757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3757)

  Source: [xpath.c:3747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3747) · [xpathInternals.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-433) · [LMX adapter: document.lm2:122504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122504)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0d0de7de8028571b).

  <a id="reading-method-capi_0d0de7de8028571b"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathIdFunction`](../../docs/core_catalog/bindings/document.lm2#L122751)

  Implement the id() XPath function node-set id(object) The id function selects elements by their unique ID (see [5.2.1 Unique IDs]). When the argument to id is of type node-set, then the result is the union of the result of applying id to the string value of each of the nodes in the argument node-set.

  **Call shape [`xmlXPathIdFunction`](../../docs/core_catalog/bindings/document.lm2#L122751):**

  ```lm2
  document.xpath\libxml2\xmlXPathIdFunction(input_ctxt input_nargs)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Implement the id() XPath function node-set id(object) The id function selects elements by their unique ID (see [5.2.1 Unique IDs]). When the argument to id is of type node-set, then the result is the union of the result of applying id to the string value of each of the nodes in the argument node-set.

  When the argument to id is of any other type, the argument is converted to a string as if by a call to the string function; the string is split into a whitespace-separated list of tokens (whitespace is any sequence of characters matching the production S); the result is a node-set containing the elements in the same document as the context node that have a unique ID equal to any of the tokens in the list.

  </details>

  **C implementation:** [xpath.c:7047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7047)

  Source: [xpath.c:7029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7029) · [xpathInternals.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-575) · [LMX adapter: document.lm2:122686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122686)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4fb4df294a906b5f).

  <a id="reading-method-capi_4fb4df294a906b5f"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathLangFunction`](../../docs/core_catalog/bindings/document.lm2#L122761)

  Implement the lang() XPath function boolean lang(string) The lang function returns true or false depending on whether the language of the context node as specified by xml:lang attributes is the same as or is a sublanguage of the language specified by the argument string. The language of the context node is determined by the value of the xml:lang attribute on the context node, or, if the context node has no xml:lang attribute, by the value of the xml:lang attribute on the nearest ancestor of the context node that has an xml:lang attribute. If there is no such attribute, then lang returns false.

  **Call shape [`xmlXPathLangFunction`](../../docs/core_catalog/bindings/document.lm2#L122761):**

  ```lm2
  document.xpath\libxml2\xmlXPathLangFunction(input_ctxt input_nargs)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Implement the lang() XPath function boolean lang(string) The lang function returns true or false depending on whether the language of the context node as specified by xml:lang attributes is the same as or is a sublanguage of the language specified by the argument string. The language of the context node is determined by the value of the xml:lang attribute on the context node, or, if the context node has no xml:lang attribute, by the value of the xml:lang attribute on the nearest ancestor of the context node that has an xml:lang attribute. If there is no such attribute, then lang returns false.

  If there is such an attribute, then lang returns true if the attribute value is equal to the argument ignoring case, or if there is some suffix starting with - such that the attribute value is equal to the argument ignoring that suffix of the attribute value and ignoring case.

  </details>

  **C implementation:** [xpath.c:7942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7942)

  Source: [xpath.c:7921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7921) · [xpathInternals.h:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-591) · [LMX adapter: document.lm2:122686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122686)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fa608e8d0606b372).

  <a id="reading-method-capi_fa608e8d0606b372"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathLastFunction`](../../docs/core_catalog/bindings/document.lm2#L122768)

  The official core of XPath functions.

  **Call shape [`xmlXPathLastFunction`](../../docs/core_catalog/bindings/document.lm2#L122768):**

  ```lm2
  document.xpath\libxml2\xmlXPathLastFunction(input_ctxt input_nargs)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Implement the last() XPath function
  number last()
  The last function returns the number of nodes in the context node list.

  </details>

  **C implementation:** [xpath.c:6911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6911)

  Source: [xpath.c:6902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6902) · [xpathInternals.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-569) · [LMX adapter: document.lm2:122686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122686)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_76aeed998620556b).

  <a id="reading-method-capi_76aeed998620556b"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathLocalNameFunction`](../../docs/core_catalog/bindings/document.lm2#L122778)

  Implement the local-name() XPath function string local-name(node-set?) The local-name function returns a string containing the local part of the name of the node in the argument node-set that is first in document order. If the node-set is empty or the first node has no name, an empty string is returned. If the argument is omitted it defaults to the context node.

  **Call shape [`xmlXPathLocalNameFunction`](../../docs/core_catalog/bindings/document.lm2#L122778):**

  ```lm2
  document.xpath\libxml2\xmlXPathLocalNameFunction(input_ctxt input_nargs)
  ```

  **C implementation:** [xpath.c:7108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7108)

  Source: [xpath.c:7095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7095) · [xpathInternals.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-576) · [LMX adapter: document.lm2:122686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122686)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b2b0d15d8f6776da).

  <a id="reading-method-capi_b2b0d15d8f6776da"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNamespaceURIFunction`](../../docs/core_catalog/bindings/document.lm2#L122787)

  Implement the namespace-uri() XPath function string namespace-uri(node-set?) The namespace-uri function returns a string containing the namespace URI of the expanded name of the node in the argument node-set that is first in document order. If the node-set is empty, the first node has no name, or the expanded name has no namespace URI, an empty string is returned. If the argument is omitted it defaults to the context node.

  **Call shape [`xmlXPathNamespaceURIFunction`](../../docs/core_catalog/bindings/document.lm2#L122787):**

  ```lm2
  document.xpath\libxml2\xmlXPathNamespaceURIFunction(input_ctxt input_nargs)
  ```

  **C implementation:** [xpath.c:7164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7164)

  Source: [xpath.c:7150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7150) · [xpathInternals.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-577) · [LMX adapter: document.lm2:122686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122686)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1661075d068378ba).

  <a id="reading-method-capi_1661075d068378ba"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNotFunction`](../../docs/core_catalog/bindings/document.lm2#L122805)

  Implement the not() XPath function boolean not(boolean) The not function returns true if its argument is false, and false otherwise.

  **Call shape [`xmlXPathNotFunction`](../../docs/core_catalog/bindings/document.lm2#L122805):**

  ```lm2
  document.xpath\libxml2\xmlXPathNotFunction(input_ctxt input_nargs)
  ```

  **C implementation:** [xpath.c:7888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7888)

  Source: [xpath.c:7878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7878) · [xpathInternals.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-588) · [LMX adapter: document.lm2:122686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122686)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9d29b9e7ef9c3202).

  <a id="reading-method-capi_9d29b9e7ef9c3202"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNumberFunction`](../../docs/core_catalog/bindings/document.lm2#L122812)

  Implement the number() XPath function number number(object?)

  **Call shape [`xmlXPathNumberFunction`](../../docs/core_catalog/bindings/document.lm2#L122812):**

  ```lm2
  document.xpath\libxml2\xmlXPathNumberFunction(input_ctxt input_nargs)
  ```

  **C implementation:** [xpath.c:7987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7987)

  Source: [xpath.c:7979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7979) · [xpathInternals.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-592) · [LMX adapter: document.lm2:122686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122686)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fbcb0dbcee036416).

  <a id="reading-method-capi_fbcb0dbcee036416"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathPopBoolean`](../../docs/core_catalog/bindings/document.lm2#L123641)

  Get the context node of an XPath context.

  **Result:** the context node.

  the boolean

  **Call shape [`xmlXPathPopBoolean`](../../docs/core_catalog/bindings/document.lm2#L123641):**

  ```lm2
  document.xpath\libxml2\xmlXPathPopBoolean(input_ctxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Pops a boolean from the stack, handling conversion if needed.
  Check error with xmlXPathCheckError.

  </details>

  **C implementation:** [xpath.c:2049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2049)

  Source: [xpath.c:2041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2041) · [xpathInternals.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-101) · [LMX adapter: document.lm2:123620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123620)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1e3725aded023d02).

  <a id="reading-method-capi_1e3725aded023d02"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathPopExternal`](../../docs/core_catalog/bindings/document.lm2#L123652)

  Pops an external object from the stack, handling conversion if needed. Check error with xmlXPathCheckError.

  **Result:** the object

  **Call shape [`xmlXPathPopExternal`](../../docs/core_catalog/bindings/document.lm2#L123652):**

  ```lm2
  document.xpath\libxml2\xmlXPathPopExternal(input_ctxt)
  ```

  **C implementation:** [xpath.c:2151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2151)

  Source: [xpath.c:2143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2143) · [xpathInternals.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-118) · [LMX adapter: document.lm2:123645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123645)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_26b350dd73930988).

  <a id="reading-method-capi_26b350dd73930988"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathPopNumber`](../../docs/core_catalog/bindings/document.lm2#L123616)

  Pops a number from the stack, handling conversion if needed. Check error with xmlXPathCheckError.

  **Result:** the number

  **Call shape [`xmlXPathPopNumber`](../../docs/core_catalog/bindings/document.lm2#L123616):**

  ```lm2
  document.xpath\libxml2\xmlXPathPopNumber(input_ctxt)
  ```

  <a id="worked-capi_52e00a71d1694920"></a>
  **LMX example · `xmlXPathPopNumber`**

  Measure how far the result of `xmlXPathPopNumber` lies from `reference`.

  ```lm2
  double:
      observed := document.xpath\libxml2\xmlXPathPopNumber(ctxt)
      difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [xpath.c:2074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2074)

  Source: [xpath.c:2066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2066) · [xpathInternals.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-112) · [LMX adapter: document.lm2:123609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123609)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_52e00a71d1694920).

  <a id="reading-method-capi_52e00a71d1694920"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathPositionFunction`](../../docs/core_catalog/bindings/document.lm2#L122821)

  Implement the position() XPath function number position() The position function returns the position of the context node in the context node list. The first position is 1, and so the last position will be equal to last().

  **Call shape [`xmlXPathPositionFunction`](../../docs/core_catalog/bindings/document.lm2#L122821):**

  ```lm2
  document.xpath\libxml2\xmlXPathPositionFunction(input_ctxt input_nargs)
  ```

  **C implementation:** [xpath.c:6932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6932)

  Source: [xpath.c:6921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6921) · [xpathInternals.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-573) · [LMX adapter: document.lm2:122686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122686)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5a6efa668ae9d674).

  <a id="reading-method-capi_5a6efa668ae9d674"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathRegisterAllFunctions`](../../docs/core_catalog/bindings/document.lm2#L123494)

  **Call shape [`xmlXPathRegisterAllFunctions`](../../docs/core_catalog/bindings/document.lm2#L123494):**

  ```lm2
  document.xpath\libxml2\xmlXPathRegisterAllFunctions(input_ctxt)
  ```

  **C implementation:** [xpath.c:12149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-12149)

  Source: [xpathInternals.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-511) · [LMX adapter: document.lm2:123483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123483)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c14c33b83b1bf2c8).

  <a id="reading-method-capi_c14c33b83b1bf2c8"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathRegisterFunc`](../../docs/core_catalog/bindings/document.lm2#L122594)

  Register a new function. If `f` is NULL it unregisters the function

  **Result:** 0 in case of success, -1 in case of error

  **Call shape [`xmlXPathRegisterFunc`](../../docs/core_catalog/bindings/document.lm2#L122594):**

  ```lm2
  document.xpath\libxml2\xmlXPathRegisterFunc(input_ctxt input_name input_f)
  ```

  **C implementation:** [xpath.c:3674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3674)

  Source: [xpath.c:3665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3665) · [xpathInternals.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-412) · [LMX adapter: document.lm2:122583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122583)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_288cdb32cc5dcebd).

  <a id="reading-method-capi_288cdb32cc5dcebd"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathRegisterFuncLookup`](../../docs/core_catalog/bindings/document.lm2#L122640)

  Function Lookup forwarding.

  **Call shape [`xmlXPathRegisterFuncLookup`](../../docs/core_catalog/bindings/document.lm2#L122640):**

  ```lm2
  document.xpath\libxml2\xmlXPathRegisterFuncLookup(input_ctxt input_f input_funcCtxt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Registers an external mechanism to do function lookup.

  </details>

  **C implementation:** [xpath.c:3725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3725)

  Source: [xpath.c:3717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3717) · [xpathInternals.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-316) · [LMX adapter: document.lm2:122631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122631)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_603fcd6b59623764).

  <a id="reading-method-capi_603fcd6b59623764"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathRegisterFuncNS`](../../docs/core_catalog/bindings/document.lm2#L122562)

  Register a new function. If `f` is NULL it unregisters the function

  **Result:** 0 in case of success, -1 in case of error

  **Call shape [`xmlXPathRegisterFuncNS`](../../docs/core_catalog/bindings/document.lm2#L122562):**

  ```lm2
  document.xpath\libxml2\xmlXPathRegisterFuncNS(input_ctxt input_name input_ns_uri input_f)
  ```

  **C implementation:** [xpath.c:3689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3689)

  Source: [xpath.c:3679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3679) · [xpathInternals.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-416) · [LMX adapter: document.lm2:122550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122550)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7bedef9adde3b3ba).

  <a id="reading-method-capi_7bedef9adde3b3ba"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathRegisteredFuncsCleanup`](../../docs/core_catalog/bindings/document.lm2#L123500)

  Cleanup the XPath context data associated to registered functions

  **Call shape [`xmlXPathRegisteredFuncsCleanup`](../../docs/core_catalog/bindings/document.lm2#L123500):**

  ```lm2
  document.xpath\libxml2\xmlXPathRegisteredFuncsCleanup(input_ctxt)
  ```

  **C implementation:** [xpath.c:3807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3807)

  Source: [xpath.c:3801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3801) · [xpathInternals.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-437) · [LMX adapter: document.lm2:123483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123483)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bd1ac4478c72dc6c).

  <a id="reading-method-capi_bd1ac4478c72dc6c"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathRoundFunction`](../../docs/core_catalog/bindings/document.lm2#L122830)

  Implement the round() XPath function number round(number) The round function returns the number that is closest to the argument and that is an integer. If there are two such numbers, then the one that is closest to positive infinity is returned.

  **Call shape [`xmlXPathRoundFunction`](../../docs/core_catalog/bindings/document.lm2#L122830):**

  ```lm2
  document.xpath\libxml2\xmlXPathRoundFunction(input_ctxt input_nargs)
  ```

  **C implementation:** [xpath.c:8103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-8103)

  Source: [xpath.c:8092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-8092) · [xpathInternals.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-596) · [LMX adapter: document.lm2:122686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122686)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_07551d2f160be7ae).

  <a id="reading-method-capi_07551d2f160be7ae"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathSumFunction`](../../docs/core_catalog/bindings/document.lm2#L122895)

  Implement the sum() XPath function number sum(node-set) The sum function returns the sum of the values of the nodes in the argument node-set.

  **Call shape [`xmlXPathSumFunction`](../../docs/core_catalog/bindings/document.lm2#L122895):**

  ```lm2
  document.xpath\libxml2\xmlXPathSumFunction(input_ctxt input_nargs)
  ```

  **C implementation:** [xpath.c:8029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-8029)

  Source: [xpath.c:8019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-8019) · [xpathInternals.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-593) · [LMX adapter: document.lm2:122686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122686)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e397fa5142837424).

  <a id="reading-method-capi_e397fa5142837424"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathTrueFunction`](../../docs/core_catalog/bindings/document.lm2#L122911)

  Implement the true() XPath function boolean true()

  **Call shape [`xmlXPathTrueFunction`](../../docs/core_catalog/bindings/document.lm2#L122911):**

  ```lm2
  document.xpath\libxml2\xmlXPathTrueFunction(input_ctxt input_nargs)
  ```

  **C implementation:** [xpath.c:7903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7903)

  Source: [xpath.c:7895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7895) · [xpathInternals.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-589) · [LMX adapter: document.lm2:122686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122686)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2a0cdf6e15c96faf).

  <a id="reading-method-capi_2a0cdf6e15c96faf"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathValuePop`](../../docs/core_catalog/bindings/document.lm2#L123699)

  Pops the top XPath object from the value stack

  **Result:** the XPath object just removed

  **Call shape [`xmlXPathValuePop`](../../docs/core_catalog/bindings/document.lm2#L123699):**

  ```lm2
  document.xpath\libxml2\xmlXPathValuePop(input_ctxt)
  ```

  **C implementation:** [xpath.c:1978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-1978)

  Source: [xpath.c:1971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-1971) · [xpathInternals.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-458) · [LMX adapter: document.lm2:123692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123692)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_131c8804fa60f879).

  <a id="reading-method-capi_131c8804fa60f879"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

<a id="purpose-context"></a>
## Contexts, namespaces and variables

A context holds the current node, namespaces, variables and available functions. Internal stack operations support the evaluator; context settings define the environment of a user expression.

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `doc` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `name`, `value`, `ns_uri`, `prefix`, `f`, `data`, `handler`, `error` | A namespace-qualified function/variable name and its value or callback. Prefix registers a namespace, options configures the context, and output/depth controls diagnostic output. |

- [`document.xpath\xmlXPathAddValues`](../../docs/core_catalog/bindings/document.lm2#L123709)

  Implement the add operation on XPath objects: The numeric operators convert their operands to numbers as if by calling the number function.

  **Call shape [`xmlXPathAddValues`](../../docs/core_catalog/bindings/document.lm2#L123709):**

  ```lm2
  document.xpath\libxml2\xmlXPathAddValues(input_ctxt)
  ```

  **C implementation:** [xpath.c:5991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-5991)

  Source: [xpath.c:5983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-5983) · [xpathInternals.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-532) · [LMX adapter: document.lm2:123703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123703)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ded10846348ea894).

  <a id="reading-method-capi_ded10846348ea894"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathCompareValues`](../../docs/core_catalog/bindings/document.lm2#L122927)

  Implement the compare operation on XPath objects: `arg1` < `arg2` (1, 1, ... `arg1` <= `arg2` (1, 0, ... `arg1` > `arg2` (0, 1, ... `arg1` >= `arg2` (0, 0, ...

  **Result:** 1 if the comparison succeeded, 0 if it failed

  **Call shape [`xmlXPathCompareValues`](../../docs/core_catalog/bindings/document.lm2#L122927):**

  ```lm2
  document.xpath\libxml2\xmlXPathCompareValues(input_ctxt input_inf input_strict)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  When neither object to be compared is a node-set and the operator is
  <=, <, >=, >, then the objects are compared by converted both objects
  to numbers and comparing the numbers according to IEEE 754. The <
  comparison will be true if and only if the first number is less than the
  second number. The <= comparison will be true if and only if the first
  number is less than or equal to the second number. The > comparison
  will be true if and only if the first number is greater than the second
  number. The >= comparison will be true if and only if the first number
  is greater than or equal to the second number.

  </details>

  **C implementation:** [xpath.c:5864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-5864)

  Source: [xpath.c:5841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-5841) · [xpathInternals.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-530) · [LMX adapter: document.lm2:122916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122916)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e887f11e6c38c685).

  <a id="reading-method-capi_e887f11e6c38c685"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathContextSetCache`](../../docs/core_catalog/bindings/document.lm2#L122431)

  Creates/frees an object cache on the XPath context. If activates XPath objects (xmlXPathObject) will be cached internally to be reused.

  **Result:** 0 if the setting succeeded, and -1 on API or internal errors.

  **Call shape [`xmlXPathContextSetCache`](../../docs/core_catalog/bindings/document.lm2#L122431):**

  ```lm2
  document.xpath\libxml2\xmlXPathContextSetCache(input_ctxt input_active input_value input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  `options` must be set to 0 to enable XPath object caching.
  Other values for `options` have currently no effect.

  `value` sets the maximum number of XPath objects to be cached per slot.
  There are two slots for node-set and misc objects.
  Use <0 for the default number (100).

  </details>

  **C implementation:** [xpath.c:1577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-1577)

  Source: [xpath.c:1558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-1558) · [xpath.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-517) · [LMX adapter: document.lm2:122419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122419)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c73836ce5842dab2).

  <a id="reading-method-capi_c73836ce5842dab2"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathDebugDumpCompExpr`](../../docs/core_catalog/bindings/document.lm2#L122190)

  Dumps the tree of the compiled XPath expression.

  **Call shape [`xmlXPathDebugDumpCompExpr`](../../docs/core_catalog/bindings/document.lm2#L122190):**

  ```lm2
  document.xpath\libxml2\xmlXPathDebugDumpCompExpr(input_output input_comp input_depth)
  ```

  **C implementation:** [xpath.c:1474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-1474)

  Source: [xpath.c:1466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-1466) · [xpathInternals.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-344) · [LMX adapter: document.lm2:122181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122181)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_62dd17ecd545ce16).

  <a id="reading-method-capi_62dd17ecd545ce16"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathDifference`](../../docs/core_catalog/bindings/document.lm2#L123318)

  Implements the EXSLT - Sets difference() function: node-set set:difference (node-set, node-set)

  **Result:** the difference between the two node sets, or nodes1 if
  nodes2 is empty

  **Call shape [`xmlXPathDifference`](../../docs/core_catalog/bindings/document.lm2#L123318):**

  ```lm2
  document.xpath\libxml2\xmlXPathDifference(input_nodes1 input_nodes2)
  ```

  **C implementation:** [xpath.c:3303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3303)

  Source: [xpath.c:3293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3293) · [xpathInternals.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-355) · [LMX adapter: document.lm2:123310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123310)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_550cbb81c199965c).

  <a id="reading-method-capi_550cbb81c199965c"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathDistinct`](../../docs/core_catalog/bindings/document.lm2#L123299)

  Implements the EXSLT - Sets distinct() function: node-set set:distinct (node-set) `nodes` is sorted by document order, then exslSetsDistinctSorted is called with the sorted node-set

  **Result:** a subset of the nodes contained in `nodes`, or `nodes` if
  it is empty

  **Call shape [`xmlXPathDistinct`](../../docs/core_catalog/bindings/document.lm2#L123299):**

  ```lm2
  document.xpath\libxml2\xmlXPathDistinct(input_nodes)
  ```

  **C implementation:** [xpath.c:3425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3425)

  Source: [xpath.c:3414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3414) · [xpathInternals.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-364) · [LMX adapter: document.lm2:123291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123291)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_26530c2bc76e724a).

  <a id="reading-method-capi_26530c2bc76e724a"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathDistinctSorted`](../../docs/core_catalog/bindings/document.lm2#L123306)

  Implements the EXSLT - Sets distinct() function: node-set set:distinct (node-set)

  **Result:** a subset of the nodes contained in `nodes`, or `nodes` if
  it is empty

  **Call shape [`xmlXPathDistinctSorted`](../../docs/core_catalog/bindings/document.lm2#L123306):**

  ```lm2
  document.xpath\libxml2\xmlXPathDistinctSorted(input_nodes)
  ```

  **C implementation:** [xpath.c:3376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3376)

  Source: [xpath.c:3367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3367) · [xpathInternals.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-362) · [LMX adapter: document.lm2:123291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123291)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8192329edc072cfb).

  <a id="reading-method-capi_8192329edc072cfb"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathDivValues`](../../docs/core_catalog/bindings/document.lm2#L123714)

  **Call shape [`xmlXPathDivValues`](../../docs/core_catalog/bindings/document.lm2#L123714):**

  ```lm2
  document.xpath\libxml2\xmlXPathDivValues(input_ctxt)
  ```

  **C implementation:** [xpath.c:6058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6058)

  Source: [xpathInternals.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-535) · [LMX adapter: document.lm2:123703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123703) · [xpath.c:6054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6054)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_43583401e61216e3).

  <a id="reading-method-capi_43583401e61216e3"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathEqualValues`](../../docs/core_catalog/bindings/document.lm2#L123627)

  Implement the equal operation on XPath objects content: `arg1` == `arg2`

  **Result:** 0 or 1 depending on the results of the test.

  **Call shape [`xmlXPathEqualValues`](../../docs/core_catalog/bindings/document.lm2#L123627):**

  ```lm2
  document.xpath\libxml2\xmlXPathEqualValues(input_ctxt)
  ```

  **C implementation:** [xpath.c:5702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-5702)

  Source: [xpath.c:5695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-5695) · [xpathInternals.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-528) · [LMX adapter: document.lm2:123620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123620)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_de6fbfff926eb799).

  <a id="reading-method-capi_de6fbfff926eb799"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathErr`](../../docs/core_catalog/bindings/document.lm2#L122682)

  Handle an XPath error

  **Call shape [`xmlXPathErr`](../../docs/core_catalog/bindings/document.lm2#L122682):**

  ```lm2
  document.xpath\libxml2\xmlXPathErr(input_ctxt input_error)
  ```

  **C implementation:** [xpath.c:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-777)

  Source: [xpath.c:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-770) · [xpathInternals.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-335) · [LMX adapter: document.lm2:122675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122675)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_67d6d0623580e8e8).

  <a id="reading-method-capi_67d6d0623580e8e8"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathFreeCompExpr`](../../docs/core_catalog/bindings/document.lm2#L123478)

  Free up the memory allocated by `comp`

  **Call shape [`xmlXPathFreeCompExpr`](../../docs/core_catalog/bindings/document.lm2#L123478):**

  ```lm2
  document.xpath\libxml2\xmlXPathFreeCompExpr(input_comp)
  ```

  **C implementation:** [xpath.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-970)

  Source: [xpath.c:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-964) · [xpath.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-557) · [LMX adapter: document.lm2:123473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123473)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9ca042a9f564b60e).

  <a id="reading-method-capi_9ca042a9f564b60e"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathFreeContext`](../../docs/core_catalog/bindings/document.lm2#L123488)

  Free up an xmlXPathContext

  **Call shape [`xmlXPathFreeContext`](../../docs/core_catalog/bindings/document.lm2#L123488):**

  ```lm2
  document.xpath\libxml2\xmlXPathFreeContext(input_ctxt)
  ```

  **C implementation:** [xpath.c:4762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4762)

  Source: [xpath.c:4756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4756) · [xpath.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-511) · [LMX adapter: document.lm2:123483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123483)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d93add72941a46ab).

  <a id="reading-method-capi_d93add72941a46ab"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathInit`](../../docs/core_catalog/bindings/document.lm2#L123096)

  **Call shape [`xmlXPathInit`](../../docs/core_catalog/bindings/document.lm2#L123096):**

  ```lm2
  document.xpath\libxml2\xmlXPathInit()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Alias for #xmlInitParser.

  </details>

  **C implementation:** [xpath.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-180)

  Source: [xpath.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-176) · [xpath.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-561) · [LMX adapter: document.lm2:123091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123091)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0e43873c1d780808).

  <a id="reading-method-capi_0e43873c1d780808"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathIntersection`](../../docs/core_catalog/bindings/document.lm2#L123326)

  Implements the EXSLT - Sets intersection() function: node-set set:intersection (node-set, node-set)

  **Result:** a node set comprising the nodes that are within both the
  node sets passed as arguments

  **Call shape [`xmlXPathIntersection`](../../docs/core_catalog/bindings/document.lm2#L123326):**

  ```lm2
  document.xpath\libxml2\xmlXPathIntersection(input_nodes1 input_nodes2)
  ```

  **C implementation:** [xpath.c:3341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3341)

  Source: [xpath.c:3331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3331) · [xpathInternals.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-358) · [LMX adapter: document.lm2:123310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123310)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e2fb9f199c992a2c).

  <a id="reading-method-capi_e2fb9f199c992a2c"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathIsInf`](../../docs/core_catalog/bindings/document.lm2#L122113)

  Checks whether a double is an infinity.

  **Result:** 1 if the value is +Infinite, -1 if -Infinite, 0 otherwise

  **Call shape [`xmlXPathIsInf`](../../docs/core_catalog/bindings/document.lm2#L122113):**

  ```lm2
  document.xpath\libxml2\xmlXPathIsInf(input_val)
  ```

  <a id="worked-capi_650358de62fd89d5"></a>
  **LMX example · `xmlXPathIsInf`**

  Record the answer from `xmlXPathIsInf` and count true results.

  ```lm2
  int:
      matches := 0, flag := document.xpath\libxml2\xmlXPathIsInf(val)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [xpath.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-265)

  Source: [xpath.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-258) · [xpath.h:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-565) · [LMX adapter: document.lm2:122099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_650358de62fd89d5).

  <a id="reading-method-capi_650358de62fd89d5"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathIsNaN`](../../docs/core_catalog/bindings/document.lm2#L122120)

  Checks whether a double is a NaN.

  **Result:** 1 if the value is a NaN, 0 otherwise

  **Call shape [`xmlXPathIsNaN`](../../docs/core_catalog/bindings/document.lm2#L122120):**

  ```lm2
  document.xpath\libxml2\xmlXPathIsNaN(input_val)
  ```

  **C implementation:** [xpath.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-250)

  Source: [xpath.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-243) · [xpath.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-563) · [LMX adapter: document.lm2:122099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1e13cd6aad20c374).

  <a id="reading-method-capi_1e13cd6aad20c374"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathLeading`](../../docs/core_catalog/bindings/document.lm2#L123336)

  Implements the EXSLT - Sets leading() function: node-set set:leading (node-set, node-set) `nodes1` and `nodes2` are sorted by document order, then exslSetsLeadingSorted is called.

  **Result:** the nodes in `nodes1` that precede the first node in `nodes2`
  in document order, `nodes1` if `nodes2` is NULL or empty or
  an empty node-set if `nodes1` doesn't contain `nodes2`

  **Call shape [`xmlXPathLeading`](../../docs/core_catalog/bindings/document.lm2#L123336):**

  ```lm2
  document.xpath\libxml2\xmlXPathLeading(input_nodes1 input_nodes2)
  ```

  **C implementation:** [xpath.c:3548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3548)

  Source: [xpath.c:3535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3535) · [xpathInternals.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-380) · [LMX adapter: document.lm2:123310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123310)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_29a54e3673adfec0).

  <a id="reading-method-capi_29a54e3673adfec0"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathLeadingSorted`](../../docs/core_catalog/bindings/document.lm2#L123345)

  Implements the EXSLT - Sets leading() function: node-set set:leading (node-set, node-set)

  **Result:** the nodes in `nodes1` that precede the first node in `nodes2`
  in document order, `nodes1` if `nodes2` is NULL or empty or
  an empty node-set if `nodes1` doesn't contain `nodes2`

  **Call shape [`xmlXPathLeadingSorted`](../../docs/core_catalog/bindings/document.lm2#L123345):**

  ```lm2
  document.xpath\libxml2\xmlXPathLeadingSorted(input_nodes1 input_nodes2)
  ```

  **C implementation:** [xpath.c:3528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3528)

  Source: [xpath.c:3517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3517) · [xpathInternals.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-374) · [LMX adapter: document.lm2:123310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123310)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_815755c60c10519c).

  <a id="reading-method-capi_815755c60c10519c"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathModValues`](../../docs/core_catalog/bindings/document.lm2#L123727)

  Implement the mod operation on XPath objects: `arg1` / `arg2` The numeric operators convert their operands to numbers as if by calling the number function.

  **Call shape [`xmlXPathModValues`](../../docs/core_catalog/bindings/document.lm2#L123727):**

  ```lm2
  document.xpath\libxml2\xmlXPathModValues(input_ctxt)
  ```

  **C implementation:** [xpath.c:6080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6080)

  Source: [xpath.c:6072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6072) · [xpathInternals.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-536) · [LMX adapter: document.lm2:123703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123703)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_68d8053e4fd5bed2).

  <a id="reading-method-capi_68d8053e4fd5bed2"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathMultValues`](../../docs/core_catalog/bindings/document.lm2#L123734)

  Implement the multiply operation on XPath objects: The numeric operators convert their operands to numbers as if by calling the number function.

  **Call shape [`xmlXPathMultValues`](../../docs/core_catalog/bindings/document.lm2#L123734):**

  ```lm2
  document.xpath\libxml2\xmlXPathMultValues(input_ctxt)
  ```

  **C implementation:** [xpath.c:6035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6035)

  Source: [xpath.c:6027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6027) · [xpathInternals.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-534) · [LMX adapter: document.lm2:123703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123703)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6defbb6bce188531).

  <a id="reading-method-capi_6defbb6bce188531"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNotEqualValues`](../../docs/core_catalog/bindings/document.lm2#L123634)

  Implement the equal operation on XPath objects content: `arg1` == `arg2`

  **Result:** 0 or 1 depending on the results of the test.

  **Call shape [`xmlXPathNotEqualValues`](../../docs/core_catalog/bindings/document.lm2#L123634):**

  ```lm2
  document.xpath\libxml2\xmlXPathNotEqualValues(input_ctxt)
  ```

  **C implementation:** [xpath.c:5775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-5775)

  Source: [xpath.c:5768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-5768) · [xpathInternals.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-529) · [LMX adapter: document.lm2:123620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123620)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8dc1073419b8f99c).

  <a id="reading-method-capi_8dc1073419b8f99c"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathNsLookup`](../../docs/core_catalog/bindings/document.lm2#L122472)

  Search in the namespace declaration array of the context for the given namespace name associated to the given prefix

  **Result:** the value or NULL if not found

  **Call shape [`xmlXPathNsLookup`](../../docs/core_catalog/bindings/document.lm2#L122472):**

  ```lm2
  document.xpath\libxml2\xmlXPathNsLookup(input_ctxt input_prefix)
  ```

  **C implementation:** [xpath.c:4005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4005)

  Source: [xpath.c:3996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3996) · [xpathInternals.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-406) · [LMX adapter: document.lm2:122462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122462)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f102ce203be0b41a).

  <a id="reading-method-capi_f102ce203be0b41a"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathOrderDocElems`](../../docs/core_catalog/bindings/document.lm2#L123211)

  Evaluation functions.

  **Result:** the number of elements found in the document or -1 in case
  of error.

  **Call shape [`xmlXPathOrderDocElems`](../../docs/core_catalog/bindings/document.lm2#L123211):**

  ```lm2
  document.xpath\libxml2\xmlXPathOrderDocElems(input_doc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Call this routine to speed up XPath computation on static documents.
  This stamps all the element nodes with the document order
  Like for line information, the order is kept in the element->content
  field, the value stored is actually - the node number (starting at -1)
  to be able to differentiate from line numbers.

  </details>

  **C implementation:** [xpath.c:2364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2364)

  Source: [xpath.c:2352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2352) · [xpath.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-521) · [LMX adapter: document.lm2:123204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123204)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_64a73dd20392b66f).

  <a id="reading-method-capi_64a73dd20392b66f"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathRegisterNs`](../../docs/core_catalog/bindings/document.lm2#L122528)

  Extending a context.

  **Result:** 0 in case of success, -1 in case of error

  **Call shape [`xmlXPathRegisterNs`](../../docs/core_catalog/bindings/document.lm2#L122528):**

  ```lm2
  document.xpath\libxml2\xmlXPathRegisterNs(input_ctxt input_prefix input_ns_uri)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Register a new namespace. If `ns_uri` is NULL it unregisters
  the namespace

  </details>

  **C implementation:** [xpath.c:3960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3960)

  Source: [xpath.c:3950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3950) · [xpathInternals.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-397) · [LMX adapter: document.lm2:122518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122518)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d7fc1fa7caf3eddc).

  <a id="reading-method-capi_d7fc1fa7caf3eddc"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathRegisterVariable`](../../docs/core_catalog/bindings/document.lm2#L122578)

  Register a new variable value. If `value` is NULL it unregisters the variable

  **Result:** 0 in case of success, -1 in case of error

  **Call shape [`xmlXPathRegisterVariable`](../../docs/core_catalog/bindings/document.lm2#L122578):**

  ```lm2
  document.xpath\libxml2\xmlXPathRegisterVariable(input_ctxt input_name input_value)
  ```

  **C implementation:** [xpath.c:3831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3831)

  Source: [xpath.c:3821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3821) · [xpathInternals.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-421) · [LMX adapter: document.lm2:122567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122567)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0e48b195741ab30d).

  <a id="reading-method-capi_0e48b195741ab30d"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathRegisterVariableLookup`](../../docs/core_catalog/bindings/document.lm2#L122654)

  Variable Lookup forwarding.

  **Call shape [`xmlXPathRegisterVariableLookup`](../../docs/core_catalog/bindings/document.lm2#L122654):**

  ```lm2
  document.xpath\libxml2\xmlXPathRegisterVariableLookup(input_ctxt input_f input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  register an external mechanism to do variable lookup

  </details>

  **C implementation:** [xpath.c:3874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3874)

  Source: [xpath.c:3866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3866) · [xpathInternals.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-307) · [LMX adapter: document.lm2:122645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122645)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d209e18a4ff2d866).

  <a id="reading-method-capi_d209e18a4ff2d866"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathRegisterVariableNS`](../../docs/core_catalog/bindings/document.lm2#L122545)

  Register a new variable value. If `value` is NULL it unregisters the variable

  **Result:** 0 in case of success, -1 in case of error

  **Call shape [`xmlXPathRegisterVariableNS`](../../docs/core_catalog/bindings/document.lm2#L122545):**

  ```lm2
  document.xpath\libxml2\xmlXPathRegisterVariableNS(input_ctxt input_name input_ns_uri input_value)
  ```

  **C implementation:** [xpath.c:3847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3847)

  Source: [xpath.c:3836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3836) · [xpathInternals.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-425) · [LMX adapter: document.lm2:122533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122533)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_efa0efbdce6428ac).

  <a id="reading-method-capi_efa0efbdce6428ac"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathRegisteredNsCleanup`](../../docs/core_catalog/bindings/document.lm2#L123506)

  Cleanup the XPath context data associated to registered variables

  **Call shape [`xmlXPathRegisteredNsCleanup`](../../docs/core_catalog/bindings/document.lm2#L123506):**

  ```lm2
  document.xpath\libxml2\xmlXPathRegisteredNsCleanup(input_ctxt)
  ```

  **C implementation:** [xpath.c:4033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4033)

  Source: [xpath.c:4027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4027) · [xpathInternals.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-409) · [LMX adapter: document.lm2:123483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123483)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0ddd0d2ca819af21).

  <a id="reading-method-capi_0ddd0d2ca819af21"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathRegisteredVariablesCleanup`](../../docs/core_catalog/bindings/document.lm2#L123512)

  Cleanup the XPath context data associated to registered variables

  **Call shape [`xmlXPathRegisteredVariablesCleanup`](../../docs/core_catalog/bindings/document.lm2#L123512):**

  ```lm2
  document.xpath\libxml2\xmlXPathRegisteredVariablesCleanup(input_ctxt)
  ```

  **C implementation:** [xpath.c:3942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3942)

  Source: [xpath.c:3936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3936) · [xpathInternals.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-446) · [LMX adapter: document.lm2:123483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123483)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4d74acf28d9180dd).

  <a id="reading-method-capi_4d74acf28d9180dd"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathSetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L122626)

  Register a callback function that will be called on errors and warnings. If handler is NULL, the error handler will be deactivated.

  **Call shape [`xmlXPathSetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L122626):**

  ```lm2
  document.xpath\libxml2\xmlXPathSetErrorHandler(input_ctxt input_handler input_context)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.13.0

  </details>

  **C implementation:** [xpath.c:4784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4784)

  Source: [xpath.c:4774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4774) · [xpath.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Fxpath.h&lang=en#line-513) · [LMX adapter: document.lm2:122616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122616)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_96c765bb57883456).

  <a id="reading-method-capi_96c765bb57883456"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathSubValues`](../../docs/core_catalog/bindings/document.lm2#L123747)

  Implement the subtraction operation on XPath objects: The numeric operators convert their operands to numbers as if by calling the number function.

  **Call shape [`xmlXPathSubValues`](../../docs/core_catalog/bindings/document.lm2#L123747):**

  ```lm2
  document.xpath\libxml2\xmlXPathSubValues(input_ctxt)
  ```

  **C implementation:** [xpath.c:6013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6013)

  Source: [xpath.c:6005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6005) · [xpathInternals.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-533) · [LMX adapter: document.lm2:123703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123703)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_838bd8628e29306d).

  <a id="reading-method-capi_838bd8628e29306d"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathTrailing`](../../docs/core_catalog/bindings/document.lm2#L123355)

  Implements the EXSLT - Sets trailing() function: node-set set:trailing (node-set, node-set) `nodes1` and `nodes2` are sorted by document order, then #xmlXPathTrailingSorted is called.

  **Result:** the nodes in `nodes1` that follow the first node in `nodes2`
  in document order, `nodes1` if `nodes2` is NULL or empty or
  an empty node-set if `nodes1` doesn't contain `nodes2`

  **Call shape [`xmlXPathTrailing`](../../docs/core_catalog/bindings/document.lm2#L123355):**

  ```lm2
  document.xpath\libxml2\xmlXPathTrailing(input_nodes1 input_nodes2)
  ```

  **C implementation:** [xpath.c:3648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3648)

  Source: [xpath.c:3635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3635) · [xpathInternals.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-393) · [LMX adapter: document.lm2:123310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123310)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6f8da4bbd83f6f52).

  <a id="reading-method-capi_6f8da4bbd83f6f52"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathTrailingSorted`](../../docs/core_catalog/bindings/document.lm2#L123364)

  Implements the EXSLT - Sets trailing() function: node-set set:trailing (node-set, node-set)

  **Result:** the nodes in `nodes1` that follow the first node in `nodes2`
  in document order, `nodes1` if `nodes2` is NULL or empty or
  an empty node-set if `nodes1` doesn't contain `nodes2`

  **Call shape [`xmlXPathTrailingSorted`](../../docs/core_catalog/bindings/document.lm2#L123364):**

  ```lm2
  document.xpath\libxml2\xmlXPathTrailingSorted(input_nodes1 input_nodes2)
  ```

  **C implementation:** [xpath.c:3628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3628)

  Source: [xpath.c:3617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3617) · [xpathInternals.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-387) · [LMX adapter: document.lm2:123310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123310)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_68884cd86137e08f).

  <a id="reading-method-capi_68884cd86137e08f"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathValueFlipSign`](../../docs/core_catalog/bindings/document.lm2#L123754)

  Implement the unary - operation on an XPath object The numeric operators convert their operands to numbers as if by calling the number function.

  **Call shape [`xmlXPathValueFlipSign`](../../docs/core_catalog/bindings/document.lm2#L123754):**

  ```lm2
  document.xpath\libxml2\xmlXPathValueFlipSign(input_ctxt)
  ```

  **C implementation:** [xpath.c:5976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-5976)

  Source: [xpath.c:5968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-5968) · [xpathInternals.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-531) · [LMX adapter: document.lm2:123703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123703)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2f589ce2097a734f).

  <a id="reading-method-capi_2f589ce2097a734f"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathValuePush`](../../docs/core_catalog/bindings/document.lm2#L123087)

  Pushes a new XPath object on top of the value stack. If value is NULL, a memory error is recorded in the parser context.

  **Result:** the number of items on the value stack, or -1 in case of error.

  **Call shape [`xmlXPathValuePush`](../../docs/core_catalog/bindings/document.lm2#L123087):**

  ```lm2
  document.xpath\libxml2\xmlXPathValuePush(input_ctxt input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The object is destroyed in case of error.

  </details>

  **C implementation:** [xpath.c:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2006)

  Source: [xpath.c:1995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-1995) · [xpathInternals.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-460) · [LMX adapter: document.lm2:123077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-123077)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0142487b05107d3c).

  <a id="reading-method-capi_0142487b05107d3c"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathVariableLookup`](../../docs/core_catalog/bindings/document.lm2#L122445)

  Search in the Variable array of the context for the given variable value.

  **Result:** a copy of the value or NULL if not found

  **Call shape [`xmlXPathVariableLookup`](../../docs/core_catalog/bindings/document.lm2#L122445):**

  ```lm2
  document.xpath\libxml2\xmlXPathVariableLookup(input_ctxt input_name)
  ```

  **C implementation:** [xpath.c:3891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3891)

  Source: [xpath.c:3882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3882) · [xpathInternals.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-439) · [LMX adapter: document.lm2:122436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122436)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d861b445713c5c93).

  <a id="reading-method-capi_d861b445713c5c93"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPathVariableLookupNS`](../../docs/core_catalog/bindings/document.lm2#L122500)

  Search in the Variable array of the context for the given variable value.

  **Result:** the a copy of the value or NULL if not found

  **Call shape [`xmlXPathVariableLookupNS`](../../docs/core_catalog/bindings/document.lm2#L122500):**

  ```lm2
  document.xpath\libxml2\xmlXPathVariableLookupNS(input_ctxt input_name input_ns_uri)
  ```

  **C implementation:** [xpath.c:3915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3915)

  Source: [xpath.c:3905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3905) · [xpathInternals.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-442) · [LMX adapter: document.lm2:122490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122490)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_001a0653d1d3ad11).

  <a id="reading-method-capi_001a0653d1d3ad11"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

- [`document.xpath\xmlXPatherror`](../../docs/core_catalog/bindings/document.lm2#L122670)

  Error reporting.

  **Call shape [`xmlXPatherror`](../../docs/core_catalog/bindings/document.lm2#L122670):**

  ```lm2
  document.xpath\libxml2\xmlXPatherror(input_ctxt input_file input_line input_no)
  ```

  **C implementation:** [xpath.c:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-790)

  Source: [xpathInternals.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-325) · [LMX adapter: document.lm2:122659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122659) · [xpathInternals.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxpathInternals.h&lang=en#line-329) · [LMX adapter: document.lm2:122659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-122659)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_daa59cc0f13ed8c5).

  <a id="reading-method-capi_daa59cc0f13ed8c5"></a>

  [Explore: How XML stores a document tree and lets you select its parts](../read.html?doc=html/reading/xml.en.md&lang=en)

[All operator groups](../operators.en.md)
