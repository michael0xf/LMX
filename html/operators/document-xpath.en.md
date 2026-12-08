# XPath queries

XPath queries — the libxml2 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\xpath`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L124719) | XML parsing, creation and editing, XPath queries and document validation. |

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

- [`document\xpath\xmlXPathCompile`](../../docs/core_catalog/bindings/document.lm2#L125817)

  Separate compilation/evaluation entry points.

  **Result:** the xmlXPathCompExpr resulting from the compilation or NULL.
  the caller has to free the object.

  **Call shape [`xmlXPathCompile`](../../docs/core_catalog/bindings/document.lm2#L125817):**

  ```lm2
  document\xpath\libxml2\xmlXPathCompile(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:11906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-11906)

  Source: [xpath.c:11898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L11898) · [xpath.h:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L542)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cdde3f736adcc364).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCompiledEval`](../../docs/core_catalog/bindings/document.lm2#L125056)

  Evaluate the Precompiled XPath expression in the given context.

  **Result:** the xmlXPathObject resulting from the evaluation or NULL.
  the caller has to free the object.

  **Call shape [`xmlXPathCompiledEval`](../../docs/core_catalog/bindings/document.lm2#L125056):**

  ```lm2
  document\xpath\libxml2\xmlXPathCompiledEval(input_comp input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:11969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-11969)

  Source: [xpath.c:11960](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L11960) · [xpath.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L551)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9a911a2a16af39d4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCompiledEvalToBoolean`](../../docs/core_catalog/bindings/document.lm2#L125069)

  Applies the XPath boolean() function on the result of the given compiled expression.

  **Result:** 1 if the expression evaluated to true, 0 if to false and
  -1 in API and internal errors.

  **Call shape [`xmlXPathCompiledEvalToBoolean`](../../docs/core_catalog/bindings/document.lm2#L125069):**

  ```lm2
  document\xpath\libxml2\xmlXPathCompiledEvalToBoolean(input_comp input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:11987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-11987)

  Source: [xpath.c:11977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L11977) · [xpath.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L554)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b6beadce387b8b16).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCtxtCompile`](../../docs/core_catalog/bindings/document.lm2#L125142)

  Compile an XPath expression

  **Result:** the xmlXPathCompExpr resulting from the compilation or NULL.
  the caller has to free the object.

  **Call shape [`xmlXPathCtxtCompile`](../../docs/core_catalog/bindings/document.lm2#L125142):**

  ```lm2
  document\xpath\libxml2\xmlXPathCtxtCompile(input_ctxt input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:11822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-11822)

  Source: [xpath.c:11813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L11813) · [xpath.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L548)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1cde4a4f540369a4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathEval`](../../docs/core_catalog/bindings/document.lm2#L124873)

  Evaluate the XPath Location Path in the given context.

  **Result:** the xmlXPathObject resulting from the evaluation or NULL.
  the caller has to free the object.

  **Call shape [`xmlXPathEval`](../../docs/core_catalog/bindings/document.lm2#L124873):**

  ```lm2
  document\xpath\libxml2\xmlXPathEval(input_str input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:12060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-12060)

  Source: [xpath.c:12051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L12051) · [xpath.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L534)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_05f04405e4ef547e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathEvalExpr`](../../docs/core_catalog/bindings/document.lm2#L126271)

  Parse and evaluate an XPath expression in the given context, then push the result on the context stack

  **Call shape [`xmlXPathEvalExpr`](../../docs/core_catalog/bindings/document.lm2#L126271):**

  ```lm2
  document\xpath\libxml2\xmlXPathEvalExpr(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:12002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-12002)

  Source: [xpath.c:11993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L11993) · [xpathInternals.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L496)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ccce85227b0a0dff).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathEvalExpression`](../../docs/core_catalog/bindings/document.lm2#L124886)

  Alias for #xmlXPathEval.

  **Result:** the xmlXPathObject resulting from the evaluation or NULL.
  the caller has to free the object.

  **Call shape [`xmlXPathEvalExpression`](../../docs/core_catalog/bindings/document.lm2#L124886):**

  ```lm2
  document\xpath\libxml2\xmlXPathEvalExpression(input_str input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:12137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-12137)

  Source: [xpath.c:12128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L12128) · [xpath.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L537)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f18f8f8f1b24992a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathEvalPredicate`](../../docs/core_catalog/bindings/document.lm2#L125273)

  Evaluate a predicate result for the current node. A PredicateExpr is evaluated by evaluating the Expr and converting the result to a boolean. If the result is a number, the result will be converted to true if the number is equal to the position of the context node in the context node list (as returned by the position function) and will be converted to false otherwise; if the result is not a number, then the result will be converted as if by a call to the boolean function.

  **Result:** 1 if predicate is true, 0 otherwise

  **Call shape [`xmlXPathEvalPredicate`](../../docs/core_catalog/bindings/document.lm2#L125273):**

  ```lm2
  document\xpath\libxml2\xmlXPathEvalPredicate(input_ctxt input_res)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:11589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-11589)

  Source: [xpath.c:11574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L11574) · [xpath.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L540)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_877716a89a8a41e1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathEvaluatePredicateResult`](../../docs/core_catalog/bindings/document.lm2#L125736)

  Evaluate a predicate result for the current node. A PredicateExpr is evaluated by evaluating the Expr and converting the result to a boolean. If the result is a number, the result will be converted to true if the number is equal to the position of the context node in the context node list (as returned by the position function) and will be converted to false otherwise; if the result is not a number, then the result will be converted as if by a call to the boolean function.

  **Result:** 1 if predicate is true, 0 otherwise

  **Call shape [`xmlXPathEvaluatePredicateResult`](../../docs/core_catalog/bindings/document.lm2#L125736):**

  ```lm2
  document\xpath\libxml2\xmlXPathEvaluatePredicateResult(input_ctxt input_res)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:11625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-11625)

  Source: [xpath.c:11610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L11610) · [xpathInternals.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L508)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ce46a79b1678cd8d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathFreeParserContext`](../../docs/core_catalog/bindings/document.lm2#L126386)

  Free up an xmlXPathParserContext

  **Call shape [`xmlXPathFreeParserContext`](../../docs/core_catalog/bindings/document.lm2#L126386):**

  ```lm2
  document\xpath\libxml2\xmlXPathFreeParserContext(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:4879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4879)

  Source: [xpath.c:4873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4873) · [xpathInternals.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L455)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f6ffa4c6534c95f1).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNewParserContext`](../../docs/core_catalog/bindings/document.lm2#L124899)

  Utilities to extend XPath.

  **Result:** the xmlXPathParserContext just allocated.

  **Call shape [`xmlXPathNewParserContext`](../../docs/core_catalog/bindings/document.lm2#L124899):**

  ```lm2
  document\xpath\libxml2\xmlXPathNewParserContext(input_str input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:4807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4807)

  Source: [xpath.c:4799](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4799) · [xpathInternals.h:448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L448)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_25e3ec6c863ae240).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNodeEval`](../../docs/core_catalog/bindings/document.lm2#L125028)

  Evaluate the XPath Location Path in the given context. The node 'node' is set as the context node. The context node is not restored.

  **Result:** the xmlXPathObject resulting from the evaluation or NULL.
  the caller has to free the object.

  **Call shape [`xmlXPathNodeEval`](../../docs/core_catalog/bindings/document.lm2#L125028):**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeEval(input_node input_str input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:12120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-12120)

  Source: [xpath.c:12109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L12109) · [xpath.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L530)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_06f4053e27efa3fa).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathParseNCName`](../../docs/core_catalog/bindings/document.lm2#L126329)

  Parse an XML non-colonized name.

  **Result:** the nc name or NULL

  **Call shape [`xmlXPathParseNCName`](../../docs/core_catalog/bindings/document.lm2#L126329):**

  ```lm2
  document\xpath\libxml2\xmlXPathParseNCName(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:8147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-8147)

  Source: [xpath.c:8139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L8139) · [xpathInternals.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L500)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3e63b02e20dce665).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathParseName`](../../docs/core_catalog/bindings/document.lm2#L126336)

  parse an XML name

  **Result:** the name or NULL

  **Call shape [`xmlXPathParseName`](../../docs/core_catalog/bindings/document.lm2#L126336):**

  ```lm2
  document\xpath\libxml2\xmlXPathParseName(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:8199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-8199)

  Source: [xpath.c:8191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L8191) · [xpathInternals.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L498)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d8ec8d917df5d928).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathStringEvalNumber`](../../docs/core_catalog/bindings/document.lm2#L125806)

  Existing functions.

  **Result:** the double value.

  **Call shape [`xmlXPathStringEvalNumber`](../../docs/core_catalog/bindings/document.lm2#L125806):**

  ```lm2
  document\xpath\libxml2\xmlXPathStringEvalNumber(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:8236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-8236)

  Source: [xpath.c:8221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L8221) · [xpathInternals.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L502)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e6d7391c12d93fb8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

<a id="purpose-nodes"></a>
## Node sets and traversal

A node set stores selection results and supports combination, comparison and traversal. Converting a set to a string, number or boolean follows XPath rules.

| Arguments | Meaning and use |
| --- | --- |
| `cur`, `ctxt`, `node`, `ctx` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `val`, `ns`, `nodes`, `obj`, `nodes1`, `nodes2`, `node1`, `node2` | A node set, individual node or two sets to compare/combine. Namespace nodes retain their association with their owning element. |

- [`document\xpath\xmlXPathCastNodeSetToBoolean`](../../docs/core_catalog/bindings/document.lm2#L126064)

  Converts a node-set to its boolean value

  **Result:** the boolean value

  **Call shape [`xmlXPathCastNodeSetToBoolean`](../../docs/core_catalog/bindings/document.lm2#L126064):**

  ```lm2
  document\xpath\libxml2\xmlXPathCastNodeSetToBoolean(input_ns)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:4643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4643)

  Source: [xpath.c:4636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4636) · [xpath.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L472)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f3ed04a706cc6cd7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCastNodeSetToNumber`](../../docs/core_catalog/bindings/document.lm2#L126053)

  Converts a node-set to its number value

  **Result:** the number value

  **Call shape [`xmlXPathCastNodeSetToNumber`](../../docs/core_catalog/bindings/document.lm2#L126053):**

  ```lm2
  document\xpath\libxml2\xmlXPathCastNodeSetToNumber(input_ns)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:4567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4567)

  Source: [xpath.c:4560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4560) · [xpath.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L483)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_25b561b39584d0f0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCastNodeSetToString`](../../docs/core_catalog/bindings/document.lm2#L126075)

  Converts a node-set to its string value.

  **Result:** a newly allocated string.

  **Call shape [`xmlXPathCastNodeSetToString`](../../docs/core_catalog/bindings/document.lm2#L126075):**

  ```lm2
  document\xpath\libxml2\xmlXPathCastNodeSetToString(input_ns)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:4414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4414)

  Source: [xpath.c:4407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4407) · [xpath.h:494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L494)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fd6b329b6a767b3c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCastNodeToNumber`](../../docs/core_catalog/bindings/document.lm2#L125910)

  Converts a node to its number value

  **Result:** the number value

  **Call shape [`xmlXPathCastNodeToNumber`](../../docs/core_catalog/bindings/document.lm2#L125910):**

  ```lm2
  document\xpath\libxml2\xmlXPathCastNodeToNumber(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:4556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4556)

  Source: [xpath.c:4549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4549) · [xpath.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L481)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a106e1bdb5922f71).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCastNodeToString`](../../docs/core_catalog/bindings/document.lm2#L125921)

  Converts a node to its string value.

  **Result:** a newly allocated string.

  **Call shape [`xmlXPathCastNodeToString`](../../docs/core_catalog/bindings/document.lm2#L125921):**

  ```lm2
  document\xpath\libxml2\xmlXPathCastNodeToString(input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:4403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4403)

  Source: [xpath.c:4396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4396) · [xpath.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L492)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_116b5d79e91d9071).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCmpNodes`](../../docs/core_catalog/bindings/document.lm2#L125899)

  Compare two nodes w.r.t document order

  **Result:** -2 in case of error 1 if first point < second point, 0 if
  it's the same node, -1 otherwise

  **Call shape [`xmlXPathCmpNodes`](../../docs/core_catalog/bindings/document.lm2#L125899):**

  ```lm2
  document\xpath\libxml2\xmlXPathCmpNodes(input_node1 input_node2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:2410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2410)

  Source: [xpath.c:2401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L2401) · [xpath.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L462)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_56129da47233a563).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathFreeNodeSet`](../../docs/core_catalog/bindings/document.lm2#L126084)

  Free the NodeSet compound (not the actual nodes !).

  **Call shape [`xmlXPathFreeNodeSet`](../../docs/core_catalog/bindings/document.lm2#L126084):**

  ```lm2
  document\xpath\libxml2\xmlXPathFreeNodeSet(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:3101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3101)

  Source: [xpath.c:3095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3095) · [xpath.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L458)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_acb145861f2a8318).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathFreeNodeSetList`](../../docs/core_catalog/bindings/document.lm2#L126188)

  Free up the xmlXPathObject `obj` but don't deallocate the objects in the list contrary to #xmlXPathFreeObject.

  **Call shape [`xmlXPathFreeNodeSetList`](../../docs/core_catalog/bindings/document.lm2#L126188):**

  ```lm2
  document\xpath\libxml2\xmlXPathFreeNodeSetList(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:3288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3288)

  Source: [xpath.c:3281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3281) · [xpath.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L456)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ff00d1e738ce1b1a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathHasSameNodes`](../../docs/core_catalog/bindings/document.lm2#L126042)

  Implements the EXSLT - Sets has-same-nodes function: boolean set:has-same-node(node-set, node-set)

  **Result:** true (1) if `nodes1` shares any node with `nodes2`, false (0)
  otherwise

  **Call shape [`xmlXPathHasSameNodes`](../../docs/core_catalog/bindings/document.lm2#L126042):**

  ```lm2
  document\xpath\libxml2\xmlXPathHasSameNodes(input_nodes1 input_nodes2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:3443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3443)

  Source: [xpath.c:3433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3433) · [xpathInternals.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L367)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4f6bdd608ed8ea6f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathIsNodeType`](../../docs/core_catalog/bindings/document.lm2#L125795)

  Is the name given a NodeType one.

  **Result:** 1 if true 0 otherwise

  **Call shape [`xmlXPathIsNodeType`](../../docs/core_catalog/bindings/document.lm2#L125795):**

  ```lm2
  document\xpath\libxml2\xmlXPathIsNodeType(input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:8548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-8548)

  Source: [xpath.c:8536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L8536) · [xpathInternals.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L538)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2e9f22d3a65b966a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNewNodeSet`](../../docs/core_catalog/bindings/document.lm2#L125943)

  Create a new xmlXPathObject of type NodeSet and initialize it with the single Node `val`

  **Result:** the newly created object.

  **Call shape [`xmlXPathNewNodeSet`](../../docs/core_catalog/bindings/document.lm2#L125943):**

  ```lm2
  document\xpath\libxml2\xmlXPathNewNodeSet(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:3191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3191)

  Source: [xpath.c:3183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3183) · [xpathInternals.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L476)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_acd886ae37d91a79).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNewNodeSetList`](../../docs/core_catalog/bindings/document.lm2#L126118)

  Create a new xmlXPathObject of type NodeSet and initialize it with the Nodeset `val`

  **Result:** the newly created object.

  **Call shape [`xmlXPathNewNodeSetList`](../../docs/core_catalog/bindings/document.lm2#L126118):**

  ```lm2
  document\xpath\libxml2\xmlXPathNewNodeSetList(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:3236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3236)

  Source: [xpath.c:3228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3228) · [xpathInternals.h:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L522)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e6655b0ffa4d6089).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNextAncestor`](../../docs/core_catalog/bindings/document.lm2#L125607)

  Traversal function for the "ancestor" direction the ancestor axis contains the ancestors of the context node; the ancestors of the context node consist of the parent of context node and the parent's parent and so on; the nodes are ordered in reverse document order; thus the parent is the first node on the axis, and the parent's parent is the second node on the axis

  **Result:** the next element following that axis

  **Call shape [`xmlXPathNextAncestor`](../../docs/core_catalog/bindings/document.lm2#L125607):**

  ```lm2
  document\xpath\libxml2\xmlXPathNextAncestor(input_ctxt input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:6425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6425)

  Source: [xpath.c:6412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6412) · [xpathInternals.h:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L565)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2331c8f066389730).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNextAncestorOrSelf`](../../docs/core_catalog/bindings/document.lm2#L125617)

  Traversal function for the "ancestor-or-self" direction he ancestor-or-self axis contains the context node and ancestors of the context node in reverse document order; thus the context node is the first node on the axis, and the context node's parent the second; parent here is defined the same as with the parent axis.

  **Result:** the next element following that axis

  **Call shape [`xmlXPathNextAncestorOrSelf`](../../docs/core_catalog/bindings/document.lm2#L125617):**

  ```lm2
  document\xpath\libxml2\xmlXPathNextAncestorOrSelf(input_ctxt input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:6541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6541)

  Source: [xpath.c:6529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6529) · [xpathInternals.h:553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L553)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_136db254f5501e96).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNextAttribute`](../../docs/core_catalog/bindings/document.lm2#L125625)

  Traversal function for the "attribute" direction TODO: support DTD inherited default attributes

  **Result:** the next element following that axis

  **Call shape [`xmlXPathNextAttribute`](../../docs/core_catalog/bindings/document.lm2#L125625):**

  ```lm2
  document\xpath\libxml2\xmlXPathNextAttribute(input_ctxt input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:6852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6852)

  Source: [xpath.c:6843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6843) · [xpathInternals.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L561)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_dd9a70a3927f7735).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNextChild`](../../docs/core_catalog/bindings/document.lm2#L125634)

  Traversal function for the "child" direction The child axis contains the children of the context node in document order.

  **Result:** the next element following that axis

  **Call shape [`xmlXPathNextChild`](../../docs/core_catalog/bindings/document.lm2#L125634):**

  ```lm2
  document\xpath\libxml2\xmlXPathNextChild(input_ctxt input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:6154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6154)

  Source: [xpath.c:6145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6145) · [xpathInternals.h:545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L545)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f1dccd4e627be737).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNextDescendant`](../../docs/core_catalog/bindings/document.lm2#L125643)

  Traversal function for the "descendant" direction the descendant axis contains the descendants of the context node in document order; a descendant is a child or a child of a child and so on.

  **Result:** the next element following that axis

  **Call shape [`xmlXPathNextDescendant`](../../docs/core_catalog/bindings/document.lm2#L125643):**

  ```lm2
  document\xpath\libxml2\xmlXPathNextDescendant(input_ctxt input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:6271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6271)

  Source: [xpath.c:6261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6261) · [xpathInternals.h:547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L547)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6c2406e78c225d37).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNextDescendantOrSelf`](../../docs/core_catalog/bindings/document.lm2#L125653)

  Traversal function for the "descendant-or-self" direction the descendant-or-self axis contains the context node and the descendants of the context node in document order; thus the context node is the first node on the axis, and the first child of the context node is the second node on the axis

  **Result:** the next element following that axis

  **Call shape [`xmlXPathNextDescendantOrSelf`](../../docs/core_catalog/bindings/document.lm2#L125653):**

  ```lm2
  document\xpath\libxml2\xmlXPathNextDescendantOrSelf(input_ctxt input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:6334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6334)

  Source: [xpath.c:6322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6322) · [xpathInternals.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6e55cd2b621363fb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNextFollowing`](../../docs/core_catalog/bindings/document.lm2#L125663)

  Traversal function for the "following" direction The following axis contains all nodes in the same document as the context node that are after the context node in document order, excluding any descendants and excluding attribute nodes and namespace nodes; the nodes are ordered in document order

  **Result:** the next element following that axis

  **Call shape [`xmlXPathNextFollowing`](../../docs/core_catalog/bindings/document.lm2#L125663):**

  ```lm2
  document\xpath\libxml2\xmlXPathNextFollowing(input_ctxt input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:6622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6622)

  Source: [xpath.c:6610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6610) · [xpathInternals.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L557)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a473f1ba26ce3eb4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNextFollowingSibling`](../../docs/core_catalog/bindings/document.lm2#L125672)

  Traversal function for the "following-sibling" direction The following-sibling axis contains the following siblings of the context node in document order.

  **Result:** the next element following that axis

  **Call shape [`xmlXPathNextFollowingSibling`](../../docs/core_catalog/bindings/document.lm2#L125672):**

  ```lm2
  document\xpath\libxml2\xmlXPathNextFollowingSibling(input_ctxt input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:6558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6558)

  Source: [xpath.c:6548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6548) · [xpathInternals.h:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L555)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ce6af3d7716ad6c0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNextNamespace`](../../docs/core_catalog/bindings/document.lm2#L125682)

  Traversal function for the "namespace" direction the namespace axis contains the namespace nodes of the context node; the order of nodes on this axis is implementation-defined; the axis will be empty unless the context node is an element

  **Result:** the next element following that axis

  **Call shape [`xmlXPathNextNamespace`](../../docs/core_catalog/bindings/document.lm2#L125682):**

  ```lm2
  document\xpath\libxml2\xmlXPathNextNamespace(input_ctxt input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:6814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6814)

  Source: [xpath.c:6801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6801) · [xpathInternals.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L559)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4c0179b31e930ceb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNextParent`](../../docs/core_catalog/bindings/document.lm2#L125691)

  Traversal function for the "parent" direction The parent axis contains the parent of the context node, if there is one.

  **Result:** the next element following that axis

  **Call shape [`xmlXPathNextParent`](../../docs/core_catalog/bindings/document.lm2#L125691):**

  ```lm2
  document\xpath\libxml2\xmlXPathNextParent(input_ctxt input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:6357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6357)

  Source: [xpath.c:6348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6348) · [xpathInternals.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L551)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b18b68d3c34a7b6e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNextPreceding`](../../docs/core_catalog/bindings/document.lm2#L125701)

  Traversal function for the "preceding" direction the preceding axis contains all nodes in the same document as the context node that are before the context node in document order, excluding any ancestors and excluding attribute nodes and namespace nodes; the nodes are ordered in reverse document order

  **Result:** the next element following that axis

  **Call shape [`xmlXPathNextPreceding`](../../docs/core_catalog/bindings/document.lm2#L125701):**

  ```lm2
  document\xpath\libxml2\xmlXPathNextPreceding(input_ctxt input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:6705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6705)

  Source: [xpath.c:6693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6693) · [xpathInternals.h:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L563)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9e53e7962b56187d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNextPrecedingSibling`](../../docs/core_catalog/bindings/document.lm2#L125711)

  Traversal function for the "preceding-sibling" direction The preceding-sibling axis contains the preceding siblings of the context node in reverse document order; the first preceding sibling is first on the axis; the sibling preceding that node is the second on the axis and so on.

  **Result:** the next element following that axis

  **Call shape [`xmlXPathNextPrecedingSibling`](../../docs/core_catalog/bindings/document.lm2#L125711):**

  ```lm2
  document\xpath\libxml2\xmlXPathNextPrecedingSibling(input_ctxt input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:6587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6587)

  Source: [xpath.c:6576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6576) · [xpathInternals.h:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L567)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_13da1c9cc7da54f3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNextSelf`](../../docs/core_catalog/bindings/document.lm2#L125719)

  Some of the axis navigation routines.

  **Result:** the next element following that axis

  **Call shape [`xmlXPathNextSelf`](../../docs/core_catalog/bindings/document.lm2#L125719):**

  ```lm2
  document\xpath\libxml2\xmlXPathNextSelf(input_ctxt input_cur)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:6138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6138)

  Source: [xpath.c:6129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6129) · [xpathInternals.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L540)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bbe4a51e2831d3f2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNodeLeading`](../../docs/core_catalog/bindings/document.lm2#L124967)

  Implements the EXSLT - Sets leading() function: node-set set:leading (node-set, node-set) `nodes` is sorted by document order, then exslSetsNodeLeadingSorted is called.

  **Result:** the nodes in `nodes` that precede `node` in document order,
  `nodes` if `node` is NULL or an empty node-set if `nodes`
  doesn't contain `node`

  **Call shape [`xmlXPathNodeLeading`](../../docs/core_catalog/bindings/document.lm2#L124967):**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeLeading(input_nodes input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:3512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3512)

  Source: [xpath.c:3499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3499) · [xpathInternals.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L377)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_39110766223f5863).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNodeLeadingSorted`](../../docs/core_catalog/bindings/document.lm2#L124976)

  Implements the EXSLT - Sets leading() function: node-set set:leading (node-set, node-set)

  **Result:** the nodes in `nodes` that precede `node` in document order,
  `nodes` if `node` is NULL or an empty node-set if `nodes`
  doesn't contain `node`

  **Call shape [`xmlXPathNodeLeadingSorted`](../../docs/core_catalog/bindings/document.lm2#L124976):**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeLeadingSorted(input_nodes input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:3471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3471)

  Source: [xpath.c:3460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3460) · [xpathInternals.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L371)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_be4688766d06f67c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNodeSetAdd`](../../docs/core_catalog/bindings/document.lm2#L124925)

  add a new xmlNode to an existing NodeSet

  **Result:** 0 in case of success, and -1 in case of error

  **Call shape [`xmlXPathNodeSetAdd`](../../docs/core_catalog/bindings/document.lm2#L124925):**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeSetAdd(input_cur input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:2804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2804)

  Source: [xpath.c:2796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L2796) · [xpathInternals.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L480)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_be79368613a74724).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNodeSetAddNs`](../../docs/core_catalog/bindings/document.lm2#L125011)

  add a new namespace node to an existing NodeSet

  **Result:** 0 in case of success and -1 in case of error

  **Call shape [`xmlXPathNodeSetAddNs`](../../docs/core_catalog/bindings/document.lm2#L125011):**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeSetAddNs(input_cur input_node input_ns)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:2761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2761)

  Source: [xpath.c:2752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L2752) · [xpathInternals.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L486)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7f45c6352b08c814).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNodeSetAddUnique`](../../docs/core_catalog/bindings/document.lm2#L124933)

  add a new xmlNode to an existing NodeSet, optimized version when we are sure the node is not already in the set.

  **Result:** 0 in case of success and -1 in case of failure

  **Call shape [`xmlXPathNodeSetAddUnique`](../../docs/core_catalog/bindings/document.lm2#L124933):**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeSetAddUnique(input_cur input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:2845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2845)

  Source: [xpath.c:2836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L2836) · [xpathInternals.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L483)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_df0d656c26476ca5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNodeSetContains`](../../docs/core_catalog/bindings/document.lm2#L124941)

  NodeSet handling.

  **Result:** true (1) if `cur` contains `val`, false (0) otherwise

  **Call shape [`xmlXPathNodeSetContains`](../../docs/core_catalog/bindings/document.lm2#L124941):**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeSetContains(input_cur input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:2707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2707)

  Source: [xpath.c:2699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L2699) · [xpathInternals.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L348)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_37a92dca2c59c8d2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNodeSetCreate`](../../docs/core_catalog/bindings/document.lm2#L125932)

  Create a new xmlNodeSet of type double and of value `val`

  **Result:** the newly created object.

  **Call shape [`xmlXPathNodeSetCreate`](../../docs/core_catalog/bindings/document.lm2#L125932):**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeSetCreate(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:2667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2667)

  Source: [xpath.c:2660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L2660) · [xpath.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L454)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0b55797bd5a7bccb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNodeSetDel`](../../docs/core_catalog/bindings/document.lm2#L124952)

  Removes an xmlNode from an existing NodeSet

  **Call shape [`xmlXPathNodeSetDel`](../../docs/core_catalog/bindings/document.lm2#L124952):**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeSetDel(input_cur input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:3052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3052)

  Source: [xpath.c:3045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3045) · [xpathInternals.h:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L516)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_986eea66308cb631).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNodeSetFreeNs`](../../docs/core_catalog/bindings/document.lm2#L126135)

  Really internal functions

  **Call shape [`xmlXPathNodeSetFreeNs`](../../docs/core_catalog/bindings/document.lm2#L126135):**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeSetFreeNs(input_ns)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:2647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2647)

  Source: [xpath.c:2639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L2639) · [xpathInternals.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L599)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_461a7a5a5683b0ba).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNodeSetMerge`](../../docs/core_catalog/bindings/document.lm2#L126107)

  Merges two nodesets, all nodes from `val2` are added to `val1` if `val1` is NULL, a new set is created and copied from `val2`

  **Result:** `val1` once extended or NULL in case of error.

  **Call shape [`xmlXPathNodeSetMerge`](../../docs/core_catalog/bindings/document.lm2#L126107):**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeSetMerge(input_val1 input_val2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:2880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2880)

  Source: [xpath.c:2869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L2869) · [xpathInternals.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L513)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_24d6dd3e31fdba9b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNodeSetRemove`](../../docs/core_catalog/bindings/document.lm2#L124911)

  Removes an entry from an existing NodeSet list.

  **Call shape [`xmlXPathNodeSetRemove`](../../docs/core_catalog/bindings/document.lm2#L124911):**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeSetRemove(input_cur input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:3083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3083)

  Source: [xpath.c:3076](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3076) · [xpathInternals.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L519)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_09695513173c5723).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNodeSetSort`](../../docs/core_catalog/bindings/document.lm2#L126093)

  Sort the node set in document order

  **Call shape [`xmlXPathNodeSetSort`](../../docs/core_catalog/bindings/document.lm2#L126093):**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeSetSort(input_set)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:2552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2552)

  Source: [xpath.c:2546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L2546) · [xpathInternals.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L490)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_886b5f1e3dfb4eff).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNodeTrailing`](../../docs/core_catalog/bindings/document.lm2#L124986)

  Implements the EXSLT - Sets trailing() function: node-set set:trailing (node-set, node-set) `nodes` is sorted by document order, then #xmlXPathNodeTrailingSorted is called.

  **Result:** the nodes in `nodes` that follow `node` in document order,
  `nodes` if `node` is NULL or an empty node-set if `nodes`
  doesn't contain `node`

  **Call shape [`xmlXPathNodeTrailing`](../../docs/core_catalog/bindings/document.lm2#L124986):**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeTrailing(input_nodes input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:3612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3612)

  Source: [xpath.c:3599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3599) · [xpathInternals.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L390)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b767a34a8dcc5104).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNodeTrailingSorted`](../../docs/core_catalog/bindings/document.lm2#L124995)

  Implements the EXSLT - Sets trailing() function: node-set set:trailing (node-set, node-set)

  **Result:** the nodes in `nodes` that follow `node` in document order,
  `nodes` if `node` is NULL or an empty node-set if `nodes`
  doesn't contain `node`

  **Call shape [`xmlXPathNodeTrailingSorted`](../../docs/core_catalog/bindings/document.lm2#L124995):**

  ```lm2
  document\xpath\libxml2\xmlXPathNodeTrailingSorted(input_nodes input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:3570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3570)

  Source: [xpath.c:3559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3559) · [xpathInternals.h:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L384)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ee19794d50863a75).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathPopNodeSet`](../../docs/core_catalog/bindings/document.lm2#L126354)

  Pops a node-set from the stack, handling conversion if needed. Check error with xmlXPathCheckError.

  **Result:** the node-set

  **Call shape [`xmlXPathPopNodeSet`](../../docs/core_catalog/bindings/document.lm2#L126354):**

  ```lm2
  document\xpath\libxml2\xmlXPathPopNodeSet(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:2123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2123)

  Source: [xpath.c:2115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L2115) · [xpathInternals.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L116)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_61bb15b5aec05125).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathRoot`](../../docs/core_catalog/bindings/document.lm2#L126406)

  Initialize the context to the root of the document

  **Call shape [`xmlXPathRoot`](../../docs/core_catalog/bindings/document.lm2#L126406):**

  ```lm2
  document\xpath\libxml2\xmlXPathRoot(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:6887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6887)

  Source: [xpath.c:6881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6881) · [xpathInternals.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L493)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_aa50f9986cec588a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathSetContextNode`](../../docs/core_catalog/bindings/document.lm2#L125042)

  Sets 'node' as the context node. The node must be in the same document as that associated with the context.

  **Result:** -1 in case of error or 0 if successful

  **Call shape [`xmlXPathSetContextNode`](../../docs/core_catalog/bindings/document.lm2#L125042):**

  ```lm2
  document\xpath\libxml2\xmlXPathSetContextNode(input_node input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:12098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-12098)

  Source: [xpath.c:12089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L12089) · [xpath.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L527)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_da87d1812cc2e5eb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathWrapNodeSet`](../../docs/core_catalog/bindings/document.lm2#L126125)

  Wrap the Nodeset `val` in a new xmlXPathObject

  **Result:** the newly created object.

  **Call shape [`xmlXPathWrapNodeSet`](../../docs/core_catalog/bindings/document.lm2#L126125):**

  ```lm2
  document\xpath\libxml2\xmlXPathWrapNodeSet(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:3267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3267)

  Source: [xpath.c:3258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3258) · [xpathInternals.h:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L524)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e83a8c141f9ccb94).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

<a id="purpose-values"></a>
## Values, conversions and functions

XPath uses booleans, numbers, strings and node sets. Built-in functions consume arguments from evaluation context; Cast functions convert existing values.

### Creating and converting values

| Arguments | Meaning and use |
| --- | --- |
| `doc` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `val`, `obj`, `doc` | An input scalar or XPath object for value creation, conversion, copying or cleanup. |

- [`document\xpath\xmlXPathCastBooleanToNumber`](../../docs/core_catalog/bindings/document.lm2#L124809)

  Converts a boolean to its number value

  **Result:** the number value

  **Call shape [`xmlXPathCastBooleanToNumber`](../../docs/core_catalog/bindings/document.lm2#L124809):**

  ```lm2
  document\xpath\libxml2\xmlXPathCastBooleanToNumber(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:4507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4507)

  Source: [xpath.c:4500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4500) · [xpath.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L477)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a05f83467d7971d8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCastBooleanToString`](../../docs/core_catalog/bindings/document.lm2#L124820)

  Converts a boolean to its string value.

  **Result:** a newly allocated string.

  **Call shape [`xmlXPathCastBooleanToString`](../../docs/core_catalog/bindings/document.lm2#L124820):**

  ```lm2
  document\xpath\libxml2\xmlXPathCastBooleanToString(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:4354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4354)

  Source: [xpath.c:4347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4347) · [xpath.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L488)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b5ae4b443fec12b4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCastNumberToBoolean`](../../docs/core_catalog/bindings/document.lm2#L124761)

  Conversion functions to basic types.

  **Result:** the boolean value

  **Call shape [`xmlXPathCastNumberToBoolean`](../../docs/core_catalog/bindings/document.lm2#L124761):**

  ```lm2
  document\xpath\libxml2\xmlXPathCastNumberToBoolean(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:4617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4617)

  Source: [xpath.c:4610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4610) · [xpath.h:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L464)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_10e4a52b4b19d563).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCastNumberToString`](../../docs/core_catalog/bindings/document.lm2#L124786)

  Converts a number to its string value.

  **Result:** a newly allocated string.

  **Call shape [`xmlXPathCastNumberToString`](../../docs/core_catalog/bindings/document.lm2#L124786):**

  ```lm2
  document\xpath\libxml2\xmlXPathCastNumberToString(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:4370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4370)

  Source: [xpath.c:4363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4363) · [xpath.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L490)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_195a69b43767252b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCastStringToBoolean`](../../docs/core_catalog/bindings/document.lm2#L125839)

  Converts a string to its boolean value

  **Result:** the boolean value

  **Call shape [`xmlXPathCastStringToBoolean`](../../docs/core_catalog/bindings/document.lm2#L125839):**

  ```lm2
  document\xpath\libxml2\xmlXPathCastStringToBoolean(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:4630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4630)

  Source: [xpath.c:4623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4623) · [xpath.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L470)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4667d218bb4e32c5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCastStringToNumber`](../../docs/core_catalog/bindings/document.lm2#L125828)

  Converts a string to its number value

  **Result:** the number value

  **Call shape [`xmlXPathCastStringToNumber`](../../docs/core_catalog/bindings/document.lm2#L125828):**

  ```lm2
  document\xpath\libxml2\xmlXPathCastStringToNumber(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:4520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4520)

  Source: [xpath.c:4513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4513) · [xpath.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L479)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8fe9af47c9ddcbb9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCastToBoolean`](../../docs/core_catalog/bindings/document.lm2#L126248)

  Converts an XPath object to its boolean value

  **Result:** the boolean value

  **Call shape [`xmlXPathCastToBoolean`](../../docs/core_catalog/bindings/document.lm2#L126248):**

  ```lm2
  document\xpath\libxml2\xmlXPathCastToBoolean(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:4656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4656)

  Source: [xpath.c:4649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4649) · [xpath.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L474)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f6870f8a049d661b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCastToNumber`](../../docs/core_catalog/bindings/document.lm2#L126237)

  Converts an XPath object to its number value

  **Result:** the number value

  **Call shape [`xmlXPathCastToNumber`](../../docs/core_catalog/bindings/document.lm2#L126237):**

  ```lm2
  document\xpath\libxml2\xmlXPathCastToNumber(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:4586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4586)

  Source: [xpath.c:4579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4579) · [xpath.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L485)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e26ae488f0bc4148).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCastToString`](../../docs/core_catalog/bindings/document.lm2#L126260)

  Converts an existing object to its string() equivalent

  **Result:** the allocated string value of the object, NULL in case of error.
  It's up to the caller to free the string memory with #xmlFree.

  **Call shape [`xmlXPathCastToString`](../../docs/core_catalog/bindings/document.lm2#L126260):**

  ```lm2
  document\xpath\libxml2\xmlXPathCastToString(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:4431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4431)

  Source: [xpath.c:4423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4423) · [xpath.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L496)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_00236b0e20cce53d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathConvertBoolean`](../../docs/core_catalog/bindings/document.lm2#L126205)

  Converts an existing object to its boolean() equivalent

  **Result:** the new object, the old one is freed (or the operation
  is done directly on `val`)

  **Call shape [`xmlXPathConvertBoolean`](../../docs/core_catalog/bindings/document.lm2#L126205):**

  ```lm2
  document\xpath\libxml2\xmlXPathConvertBoolean(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:4695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4695)

  Source: [xpath.c:4687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4687) · [xpath.h:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L499)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2acaa376cfcc080d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathConvertNumber`](../../docs/core_catalog/bindings/document.lm2#L126212)

  Converts an existing object to its number() equivalent

  **Result:** the new object, the old one is freed (or the operation
  is done directly on `val`)

  **Call shape [`xmlXPathConvertNumber`](../../docs/core_catalog/bindings/document.lm2#L126212):**

  ```lm2
  document\xpath\libxml2\xmlXPathConvertNumber(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:4598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4598)

  Source: [xpath.c:4590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4590) · [xpath.h:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L501)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_df3bff6e94cb740c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathConvertString`](../../docs/core_catalog/bindings/document.lm2#L126219)

  Converts an existing object to its string() equivalent

  **Result:** the new object, the old one is freed (or the operation
  is done directly on `val`)

  **Call shape [`xmlXPathConvertString`](../../docs/core_catalog/bindings/document.lm2#L126219):**

  ```lm2
  document\xpath\libxml2\xmlXPathConvertString(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:4469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4469)

  Source: [xpath.c:4461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4461) · [xpath.h:503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L503)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_52745d11ac5d3f19).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathFreeObject`](../../docs/core_catalog/bindings/document.lm2#L126194)

  Free up an xmlXPathObject object.

  **Call shape [`xmlXPathFreeObject`](../../docs/core_catalog/bindings/document.lm2#L126194):**

  ```lm2
  document\xpath\libxml2\xmlXPathFreeObject(input_obj)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:4231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4231)

  Source: [xpath.c:4225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4225) · [xpath.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L449)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_08781d7b1eb50e03).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNewBoolean`](../../docs/core_catalog/bindings/document.lm2#L124831)

  Create a new xmlXPathObject of type boolean and of value `val`

  **Result:** the newly created object.

  **Call shape [`xmlXPathNewBoolean`](../../docs/core_catalog/bindings/document.lm2#L124831):**

  ```lm2
  document\xpath\libxml2\xmlXPathNewBoolean(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:4075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4075)

  Source: [xpath.c:4068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4068) · [xpathInternals.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L474)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ddaa744c9a8c0bbc).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNewCString`](../../docs/core_catalog/bindings/document.lm2#L124739)

  Create a new xmlXPathObject of type string and of value `val`

  **Result:** the newly created object.

  **Call shape [`xmlXPathNewCString`](../../docs/core_catalog/bindings/document.lm2#L124739):**

  ```lm2
  document\xpath\libxml2\xmlXPathNewCString(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:4142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4142)

  Source: [xpath.c:4135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4135) · [xpathInternals.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L466)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_970e87f2db9a8ee6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNewContext`](../../docs/core_catalog/bindings/document.lm2#L125885)

  Context handling.

  **Result:** the xmlXPathContext just allocated. The caller will need to free it.

  **Call shape [`xmlXPathNewContext`](../../docs/core_catalog/bindings/document.lm2#L125885):**

  ```lm2
  document\xpath\libxml2\xmlXPathNewContext(input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:4720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4720)

  Source: [xpath.c:4713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4713) · [xpath.h:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L505)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_62e510159010a5a5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNewFloat`](../../docs/core_catalog/bindings/document.lm2#L124797)

  Create a new xmlXPathObject of type double and of value `val`

  **Result:** the newly created object.

  **Call shape [`xmlXPathNewFloat`](../../docs/core_catalog/bindings/document.lm2#L124797):**

  ```lm2
  document\xpath\libxml2\xmlXPathNewFloat(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:4056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4056)

  Source: [xpath.c:4049](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4049) · [xpathInternals.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L472)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c8ca06727aabc0a7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNewString`](../../docs/core_catalog/bindings/document.lm2#L125850)

  Create a new xmlXPathObject of type string and of value `val`

  **Result:** the newly created object.

  **Call shape [`xmlXPathNewString`](../../docs/core_catalog/bindings/document.lm2#L125850):**

  ```lm2
  document\xpath\libxml2\xmlXPathNewString(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:4094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4094)

  Source: [xpath.c:4087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4087) · [xpathInternals.h:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L464)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_69c5a9b02645e019).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNewValueTree`](../../docs/core_catalog/bindings/document.lm2#L125950)

  Create a new xmlXPathObject of type Value Tree (XSLT) and initialize it with the tree root `val`

  **Result:** the newly created object.

  **Call shape [`xmlXPathNewValueTree`](../../docs/core_catalog/bindings/document.lm2#L125950):**

  ```lm2
  document\xpath\libxml2\xmlXPathNewValueTree(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:3217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3217)

  Source: [xpath.c:3209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3209) · [xpathInternals.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L478)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_916be68c045dea84).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathObjectCopy`](../../docs/core_catalog/bindings/document.lm2#L126226)

  allocate a new copy of a given object

  **Result:** the newly created object.

  **Call shape [`xmlXPathObjectCopy`](../../docs/core_catalog/bindings/document.lm2#L126226):**

  ```lm2
  document\xpath\libxml2\xmlXPathObjectCopy(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:4183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4183)

  Source: [xpath.c:4176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4176) · [xpath.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L460)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7f2f6f65f4a9fc94).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathWrapCString`](../../docs/core_catalog/bindings/document.lm2#L125783)

  Wraps a string into an XPath object.

  **Result:** the newly created object.

  **Call shape [`xmlXPathWrapCString`](../../docs/core_catalog/bindings/document.lm2#L125783):**

  ```lm2
  document\xpath\libxml2\xmlXPathWrapCString(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:4153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4153)

  Source: [xpath.c:4146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4146) · [xpathInternals.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L470)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6d630772d77ab21b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathWrapExternal`](../../docs/core_catalog/bindings/document.lm2#L125771)

  Wraps the `val` data into an XPath object.

  **Result:** the newly created object.

  **Call shape [`xmlXPathWrapExternal`](../../docs/core_catalog/bindings/document.lm2#L125771):**

  ```lm2
  document\xpath\libxml2\xmlXPathWrapExternal(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:4164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4164)

  Source: [xpath.c:4157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4157) · [xpathInternals.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L526)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_438112e64db2329e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathWrapString`](../../docs/core_catalog/bindings/document.lm2#L125862)

  Wraps the `val` string into an XPath object.

  **Result:** the newly created object.

  **Call shape [`xmlXPathWrapString`](../../docs/core_catalog/bindings/document.lm2#L125862):**

  ```lm2
  document\xpath\libxml2\xmlXPathWrapString(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:4121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4121)

  Source: [xpath.c:4112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4112) · [xpathInternals.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L468)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3acd304bbad02261).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### String functions

| Arguments | Meaning and use |
| --- | --- |
| `ctxt` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `ctxt`, `nargs` | The XPath evaluation context and built-in function argument count. Actual values are taken from that context’s stack. |

- [`document\xpath\xmlXPathConcatFunction`](../../docs/core_catalog/bindings/document.lm2#L125373)

  Implement the concat() XPath function string concat(string, string, string*) The concat function returns the concatenation of its arguments.

  **Call shape [`xmlXPathConcatFunction`](../../docs/core_catalog/bindings/document.lm2#L125373):**

  ```lm2
  document\xpath\libxml2\xmlXPathConcatFunction(input_ctxt input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:7388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7388)

  Source: [xpath.c:7379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7379) · [xpathInternals.h:580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L580)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_49ff79a23fcc23f2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathContainsFunction`](../../docs/core_catalog/bindings/document.lm2#L125381)

  Implement the contains() XPath function boolean contains(string, string) The contains function returns true if the first argument string contains the second argument string, and otherwise returns false.

  **Call shape [`xmlXPathContainsFunction`](../../docs/core_catalog/bindings/document.lm2#L125381):**

  ```lm2
  document\xpath\libxml2\xmlXPathContainsFunction(input_ctxt input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:7434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7434)

  Source: [xpath.c:7424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7424) · [xpathInternals.h:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L581)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2f64303b40b0e401).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNormalizeFunction`](../../docs/core_catalog/bindings/document.lm2#L125459)

  Implement the normalize-space() XPath function string normalize-space(string?) The normalize-space function returns the argument string with white space normalized by stripping leading and trailing whitespace and replacing sequences of whitespace characters by a single space. Whitespace characters are the same allowed by the S production in XML. If the argument is omitted, it defaults to the context node converted to a string, in other words the value of the context node.

  **Call shape [`xmlXPathNormalizeFunction`](../../docs/core_catalog/bindings/document.lm2#L125459):**

  ```lm2
  document\xpath\libxml2\xmlXPathNormalizeFunction(input_ctxt input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:7697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7697)

  Source: [xpath.c:7683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7683) · [xpathInternals.h:586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L586)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2cc126567ad30170).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathPopString`](../../docs/core_catalog/bindings/document.lm2#L126343)

  Pops a string from the stack, handling conversion if needed. Check error with xmlXPathCheckError.

  **Result:** the string

  **Call shape [`xmlXPathPopString`](../../docs/core_catalog/bindings/document.lm2#L126343):**

  ```lm2
  document\xpath\libxml2\xmlXPathPopString(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:2099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2099)

  Source: [xpath.c:2091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L2091) · [xpathInternals.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_81f9709d689c93e5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathStartsWithFunction`](../../docs/core_catalog/bindings/document.lm2#L125500)

  Implement the starts-with() XPath function boolean starts-with(string, string) The starts-with function returns true if the first argument string starts with the second argument string, and otherwise returns false.

  **Call shape [`xmlXPathStartsWithFunction`](../../docs/core_catalog/bindings/document.lm2#L125500):**

  ```lm2
  document\xpath\libxml2\xmlXPathStartsWithFunction(input_ctxt input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:7467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7467)

  Source: [xpath.c:7457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7457) · [xpathInternals.h:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L582)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3eacab7ca5a47cf6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathStringFunction`](../../docs/core_catalog/bindings/document.lm2#L125510)

  Implement the string() XPath function string string(object?) The string function converts an object to a string as follows: - A node-set is converted to a string by returning the value of the node in the node-set that is first in document order. If the node-set is empty, an empty string is returned. - A number is converted to a string as follows + NaN is converted to the string NaN + positive zero is converted to the string 0 + negative zero is converted to the string 0 + positive infinity is converted to the string Infinity + negative infinity is converted to the string -Infinity + if the number is an integer, the number is represented in decimal form as a Number with no decimal point and no leading zeros, preceded by a minus sign (-) if the number is negative + otherwise, the number is represented in decimal form as a Number including a decimal point with at least one digit before the decimal point and at least one digit after the decimal point, preceded by a minus sign (-) if the number is negative; there must be no leading zeros before the decimal point apart possibly from the one required digit immediately before the decimal point; beyond the one required digit after the decimal point there must be as many, but only as many, more digits as are needed to uniquely distinguish the number from all other IEEE 754 numeric values. - The boolean false value is converted to the string false. The boolean true value is converted to the string true.

  **Call shape [`xmlXPathStringFunction`](../../docs/core_catalog/bindings/document.lm2#L125510):**

  ```lm2
  document\xpath\libxml2\xmlXPathStringFunction(input_ctxt input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:7312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7312)

  Source: [xpath.c:7276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7276) · [xpathInternals.h:578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L578)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d168a95d067ec269).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathStringLengthFunction`](../../docs/core_catalog/bindings/document.lm2#L125519)

  Implement the string-length() XPath function number string-length(string?) The string-length returns the number of characters in the string (see [3.6 Strings]). If the argument is omitted, it defaults to the context node converted to a string, in other words the value of the context node.

  **Call shape [`xmlXPathStringLengthFunction`](../../docs/core_catalog/bindings/document.lm2#L125519):**

  ```lm2
  document\xpath\libxml2\xmlXPathStringLengthFunction(input_ctxt input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:7350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7350)

  Source: [xpath.c:7338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7338) · [xpathInternals.h:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L579)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_77616555082f0edb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathSubstringAfterFunction`](../../docs/core_catalog/bindings/document.lm2#L125529)

  Implement the substring-after() XPath function string substring-after(string, string) The substring-after function returns the substring of the first argument string that follows the first occurrence of the second argument string in the first argument string, or the empty string if the first argument string does not contain the second argument string. For example, substring-after("1999/04/01","/") returns 04/01, and substring-after("1999/04/01","19") returns 99/04/01.

  **Call shape [`xmlXPathSubstringAfterFunction`](../../docs/core_catalog/bindings/document.lm2#L125529):**

  ```lm2
  document\xpath\libxml2\xmlXPathSubstringAfterFunction(input_ctxt input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:7652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7652)

  Source: [xpath.c:7638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7638) · [xpathInternals.h:585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L585)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_244a98e0817d89e9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathSubstringBeforeFunction`](../../docs/core_catalog/bindings/document.lm2#L125539)

  Implement the substring-before() XPath function string substring-before(string, string) The substring-before function returns the substring of the first argument string that precedes the first occurrence of the second argument string in the first argument string, or the empty string if the first argument string does not contain the second argument string. For example, substring-before("1999/04/01","/") returns 1999.

  **Call shape [`xmlXPathSubstringBeforeFunction`](../../docs/core_catalog/bindings/document.lm2#L125539):**

  ```lm2
  document\xpath\libxml2\xmlXPathSubstringBeforeFunction(input_ctxt input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:7607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7607)

  Source: [xpath.c:7594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7594) · [xpathInternals.h:584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L584)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0a58b934577d8299).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathSubstringFunction`](../../docs/core_catalog/bindings/document.lm2#L125549)

  Implement the substring() XPath function string substring(string, number, number?) The substring function returns the substring of the first argument starting at the position specified in the second argument with length specified in the third argument. For example, substring("12345",2,3) returns "234". If the third argument is not specified, it returns the substring starting at the position specified in the second argument and continuing to the end of the string. For example, substring("12345",2) returns "2345". More precisely, each character in the string (see [3.6 Strings]) is considered to have a numeric position: the position of the first character is 1, the position of the second character is 2 and so on. The returned substring contains those characters for which the position of the character is greater than or equal to the second argument and, if the third argument is specified, less than the sum of the second and third arguments; the comparisons and addition used for the above follow the standard IEEE 754 rules. Thus: - substring("12345", 1.5, 2.6) returns "234" - substring("12345", 0, 3) returns "12" - substring("12345", 0 div 0, 3) returns "" - substring("12345", 1, 0 div 0) returns "" - substring("12345", -42, 1 div 0) returns "12345" - substring("12345", -1 div 0, 1 div 0) returns ""

  **Call shape [`xmlXPathSubstringFunction`](../../docs/core_catalog/bindings/document.lm2#L125549):**

  ```lm2
  document\xpath\libxml2\xmlXPathSubstringFunction(input_ctxt input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:7520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7520)

  Source: [xpath.c:7492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7492) · [xpathInternals.h:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L583)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_05d0c3bfdc5a6f6c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathTranslateFunction`](../../docs/core_catalog/bindings/document.lm2#L125566)

  Implement the translate() XPath function string translate(string, string, string) The translate function returns the first argument string with occurrences of characters in the second argument string replaced by the character at the corresponding position in the third argument string. For example, translate("bar","abc","ABC") returns the string BAr. If there is a character in the second argument string with no character at a corresponding position in the third argument string (because the second argument string is longer than the third argument string), then occurrences of that character in the first argument string are removed. For example, translate("--aaa--","abc-","ABC") returns "AAA". If a character occurs more than once in second argument string, then the first occurrence determines the replacement character. If the third argument string is longer than the second argument string, then excess characters are ignored.

  **Call shape [`xmlXPathTranslateFunction`](../../docs/core_catalog/bindings/document.lm2#L125566):**

  ```lm2
  document\xpath\libxml2\xmlXPathTranslateFunction(input_ctxt input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:7762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7762)

  Source: [xpath.c:7740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7740) · [xpathInternals.h:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L587)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cedc6b4dcf9c18ca).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Numeric and boolean functions

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `cur` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `ctxt`, `nargs` | The XPath evaluation context and built-in function argument count. Actual values are taken from that context’s stack. |
| `name`, `f`, `ns_uri`, `funcCtxt`, `output`, `depth` | A namespace-qualified function/variable name and its value or callback. Prefix registers a namespace, options configures the context, and output/depth controls diagnostic output. |

- [`document\xpath\xmlXPathBooleanFunction`](../../docs/core_catalog/bindings/document.lm2#L125357)

  Implement the boolean() XPath function boolean boolean(object) The boolean function converts its argument to a boolean as follows: - a number is true if and only if it is neither positive or negative zero nor NaN - a node-set is true if and only if it is non-empty - a string is true if and only if its length is non-zero

  **Call shape [`xmlXPathBooleanFunction`](../../docs/core_catalog/bindings/document.lm2#L125357):**

  ```lm2
  document\xpath\libxml2\xmlXPathBooleanFunction(input_ctxt input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:7863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7863)

  Source: [xpath.c:7850](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7850) · [xpathInternals.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L597)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8f7f00ae00512800).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCeilingFunction`](../../docs/core_catalog/bindings/document.lm2#L125365)

  Implement the ceiling() XPath function number ceiling(number) The ceiling function returns the smallest (closest to negative infinity) number that is not less than the argument and that is an integer.

  **Call shape [`xmlXPathCeilingFunction`](../../docs/core_catalog/bindings/document.lm2#L125365):**

  ```lm2
  document\xpath\libxml2\xmlXPathCeilingFunction(input_ctxt input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:8079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-8079)

  Source: [xpath.c:8069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L8069) · [xpathInternals.h:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L595)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_daa165285cffb5b4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCountFunction`](../../docs/core_catalog/bindings/document.lm2#L125388)

  Implement the count() XPath function number count(node-set)

  **Call shape [`xmlXPathCountFunction`](../../docs/core_catalog/bindings/document.lm2#L125388):**

  ```lm2
  document\xpath\libxml2\xmlXPathCountFunction(input_ctxt input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:6950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6950)

  Source: [xpath.c:6942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6942) · [xpathInternals.h:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L574)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_834d9d0809ec9251).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathDebugDumpObject`](../../docs/core_catalog/bindings/document.lm2#L124859)

  Dump the content of the object for debugging purposes

  **Call shape [`xmlXPathDebugDumpObject`](../../docs/core_catalog/bindings/document.lm2#L124859):**

  ```lm2
  document\xpath\libxml2\xmlXPathDebugDumpObject(input_output input_cur input_depth)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-1226)

  Source: [xpath.c:1218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L1218) · [xpathInternals.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L340)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a0750809b71b23cd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathFalseFunction`](../../docs/core_catalog/bindings/document.lm2#L125395)

  Implement the false() XPath function boolean false()

  **Call shape [`xmlXPathFalseFunction`](../../docs/core_catalog/bindings/document.lm2#L125395):**

  ```lm2
  document\xpath\libxml2\xmlXPathFalseFunction(input_ctxt input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:7916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7916)

  Source: [xpath.c:7908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7908) · [xpathInternals.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L590)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4ba0554ab5bdf235).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathFloorFunction`](../../docs/core_catalog/bindings/document.lm2#L125403)

  Implement the floor() XPath function number floor(number) The floor function returns the largest (closest to positive infinity) number that is not greater than the argument and that is an integer.

  **Call shape [`xmlXPathFloorFunction`](../../docs/core_catalog/bindings/document.lm2#L125403):**

  ```lm2
  document\xpath\libxml2\xmlXPathFloorFunction(input_ctxt input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:8061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-8061)

  Source: [xpath.c:8051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L8051) · [xpathInternals.h:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L594)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c3165c93a8a12102).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathFunctionLookup`](../../docs/core_catalog/bindings/document.lm2#L125115)

  Search in the Function array of the context for the given function.

  **Result:** the xmlXPathFunction or NULL if not found

  **Call shape [`xmlXPathFunctionLookup`](../../docs/core_catalog/bindings/document.lm2#L125115):**

  ```lm2
  document\xpath\libxml2\xmlXPathFunctionLookup(input_ctxt input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:3743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3743)

  Source: [xpath.c:3734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3734) · [xpathInternals.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L430)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fd9ec30bb864cc57).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathFunctionLookupNS`](../../docs/core_catalog/bindings/document.lm2#L125173)

  Search in the Function array of the context for the given function.

  **Result:** the xmlXPathFunction or NULL if not found

  **Call shape [`xmlXPathFunctionLookupNS`](../../docs/core_catalog/bindings/document.lm2#L125173):**

  ```lm2
  document\xpath\libxml2\xmlXPathFunctionLookupNS(input_ctxt input_name input_ns_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:3757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3757)

  Source: [xpath.c:3747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3747) · [xpathInternals.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L433)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0d0de7de8028571b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathIdFunction`](../../docs/core_catalog/bindings/document.lm2#L125413)

  Implement the id() XPath function node-set id(object) The id function selects elements by their unique ID (see [5.2.1 Unique IDs]). When the argument to id is of type node-set, then the result is the union of the result of applying id to the string value of each of the nodes in the argument node-set. When the argument to id is of any other type, the argument is converted to a string as if by a call to the string function; the string is split into a whitespace-separated list of tokens (whitespace is any sequence of characters matching the production S); the result is a node-set containing the elements in the same document as the context node that have a unique ID equal to any of the tokens in the list.

  **Call shape [`xmlXPathIdFunction`](../../docs/core_catalog/bindings/document.lm2#L125413):**

  ```lm2
  document\xpath\libxml2\xmlXPathIdFunction(input_ctxt input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:7047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7047)

  Source: [xpath.c:7029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7029) · [xpathInternals.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L575)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4fb4df294a906b5f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathLangFunction`](../../docs/core_catalog/bindings/document.lm2#L125423)

  Implement the lang() XPath function boolean lang(string) The lang function returns true or false depending on whether the language of the context node as specified by xml:lang attributes is the same as or is a sublanguage of the language specified by the argument string. The language of the context node is determined by the value of the xml:lang attribute on the context node, or, if the context node has no xml:lang attribute, by the value of the xml:lang attribute on the nearest ancestor of the context node that has an xml:lang attribute. If there is no such attribute, then lang returns false. If there is such an attribute, then lang returns true if the attribute value is equal to the argument ignoring case, or if there is some suffix starting with - such that the attribute value is equal to the argument ignoring that suffix of the attribute value and ignoring case.

  **Call shape [`xmlXPathLangFunction`](../../docs/core_catalog/bindings/document.lm2#L125423):**

  ```lm2
  document\xpath\libxml2\xmlXPathLangFunction(input_ctxt input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:7942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7942)

  Source: [xpath.c:7921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7921) · [xpathInternals.h:591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L591)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fa608e8d0606b372).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathLastFunction`](../../docs/core_catalog/bindings/document.lm2#L125430)

  The official core of XPath functions.

  **Call shape [`xmlXPathLastFunction`](../../docs/core_catalog/bindings/document.lm2#L125430):**

  ```lm2
  document\xpath\libxml2\xmlXPathLastFunction(input_ctxt input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:6911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6911)

  Source: [xpath.c:6902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6902) · [xpathInternals.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L569)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_76aeed998620556b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathLocalNameFunction`](../../docs/core_catalog/bindings/document.lm2#L125440)

  Implement the local-name() XPath function string local-name(node-set?) The local-name function returns a string containing the local part of the name of the node in the argument node-set that is first in document order. If the node-set is empty or the first node has no name, an empty string is returned. If the argument is omitted it defaults to the context node.

  **Call shape [`xmlXPathLocalNameFunction`](../../docs/core_catalog/bindings/document.lm2#L125440):**

  ```lm2
  document\xpath\libxml2\xmlXPathLocalNameFunction(input_ctxt input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:7108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7108)

  Source: [xpath.c:7095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7095) · [xpathInternals.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L576)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b2b0d15d8f6776da).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNamespaceURIFunction`](../../docs/core_catalog/bindings/document.lm2#L125449)

  Implement the namespace-uri() XPath function string namespace-uri(node-set?) The namespace-uri function returns a string containing the namespace URI of the expanded name of the node in the argument node-set that is first in document order. If the node-set is empty, the first node has no name, or the expanded name has no namespace URI, an empty string is returned. If the argument is omitted it defaults to the context node.

  **Call shape [`xmlXPathNamespaceURIFunction`](../../docs/core_catalog/bindings/document.lm2#L125449):**

  ```lm2
  document\xpath\libxml2\xmlXPathNamespaceURIFunction(input_ctxt input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:7164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7164)

  Source: [xpath.c:7150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7150) · [xpathInternals.h:577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L577)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1661075d068378ba).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNotFunction`](../../docs/core_catalog/bindings/document.lm2#L125467)

  Implement the not() XPath function boolean not(boolean) The not function returns true if its argument is false, and false otherwise.

  **Call shape [`xmlXPathNotFunction`](../../docs/core_catalog/bindings/document.lm2#L125467):**

  ```lm2
  document\xpath\libxml2\xmlXPathNotFunction(input_ctxt input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:7888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7888)

  Source: [xpath.c:7878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7878) · [xpathInternals.h:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L588)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9d29b9e7ef9c3202).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNumberFunction`](../../docs/core_catalog/bindings/document.lm2#L125474)

  Implement the number() XPath function number number(object?)

  **Call shape [`xmlXPathNumberFunction`](../../docs/core_catalog/bindings/document.lm2#L125474):**

  ```lm2
  document\xpath\libxml2\xmlXPathNumberFunction(input_ctxt input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:7987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7987)

  Source: [xpath.c:7979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7979) · [xpathInternals.h:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L592)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fbcb0dbcee036416).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathPopBoolean`](../../docs/core_catalog/bindings/document.lm2#L126307)

  Get the context node of an XPath context.

  **Result:** the context node.

  the boolean

  **Call shape [`xmlXPathPopBoolean`](../../docs/core_catalog/bindings/document.lm2#L126307):**

  ```lm2
  document\xpath\libxml2\xmlXPathPopBoolean(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:2049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2049)

  Source: [xpath.c:2041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L2041) · [xpathInternals.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1e3725aded023d02).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathPopExternal`](../../docs/core_catalog/bindings/document.lm2#L126318)

  Pops an external object from the stack, handling conversion if needed. Check error with xmlXPathCheckError.

  **Result:** the object

  **Call shape [`xmlXPathPopExternal`](../../docs/core_catalog/bindings/document.lm2#L126318):**

  ```lm2
  document\xpath\libxml2\xmlXPathPopExternal(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:2151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2151)

  Source: [xpath.c:2143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L2143) · [xpathInternals.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_26b350dd73930988).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathPopNumber`](../../docs/core_catalog/bindings/document.lm2#L126282)

  Pops a number from the stack, handling conversion if needed. Check error with xmlXPathCheckError.

  **Result:** the number

  **Call shape [`xmlXPathPopNumber`](../../docs/core_catalog/bindings/document.lm2#L126282):**

  ```lm2
  document\xpath\libxml2\xmlXPathPopNumber(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:2074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2074)

  Source: [xpath.c:2066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L2066) · [xpathInternals.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_52e00a71d1694920).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathPositionFunction`](../../docs/core_catalog/bindings/document.lm2#L125483)

  Implement the position() XPath function number position() The position function returns the position of the context node in the context node list. The first position is 1, and so the last position will be equal to last().

  **Call shape [`xmlXPathPositionFunction`](../../docs/core_catalog/bindings/document.lm2#L125483):**

  ```lm2
  document\xpath\libxml2\xmlXPathPositionFunction(input_ctxt input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:6932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6932)

  Source: [xpath.c:6921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6921) · [xpathInternals.h:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L573)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5a6efa668ae9d674).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathRegisterAllFunctions`](../../docs/core_catalog/bindings/document.lm2#L126160)

  **Call shape [`xmlXPathRegisterAllFunctions`](../../docs/core_catalog/bindings/document.lm2#L126160):**

  ```lm2
  document\xpath\libxml2\xmlXPathRegisterAllFunctions(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:12149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-12149)

  Source: [xpathInternals.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L511)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c14c33b83b1bf2c8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathRegisterFunc`](../../docs/core_catalog/bindings/document.lm2#L125256)

  Register a new function. If `f` is NULL it unregisters the function

  **Result:** 0 in case of success, -1 in case of error

  **Call shape [`xmlXPathRegisterFunc`](../../docs/core_catalog/bindings/document.lm2#L125256):**

  ```lm2
  document\xpath\libxml2\xmlXPathRegisterFunc(input_ctxt input_name input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:3674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3674)

  Source: [xpath.c:3665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3665) · [xpathInternals.h:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L412)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_288cdb32cc5dcebd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathRegisterFuncLookup`](../../docs/core_catalog/bindings/document.lm2#L125302)

  Function Lookup forwarding.

  **Call shape [`xmlXPathRegisterFuncLookup`](../../docs/core_catalog/bindings/document.lm2#L125302):**

  ```lm2
  document\xpath\libxml2\xmlXPathRegisterFuncLookup(input_ctxt input_f input_funcCtxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:3725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3725)

  Source: [xpath.c:3717](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3717) · [xpathInternals.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L316)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_603fcd6b59623764).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathRegisterFuncNS`](../../docs/core_catalog/bindings/document.lm2#L125224)

  Register a new function. If `f` is NULL it unregisters the function

  **Result:** 0 in case of success, -1 in case of error

  **Call shape [`xmlXPathRegisterFuncNS`](../../docs/core_catalog/bindings/document.lm2#L125224):**

  ```lm2
  document\xpath\libxml2\xmlXPathRegisterFuncNS(input_ctxt input_name input_ns_uri input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:3689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3689)

  Source: [xpath.c:3679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3679) · [xpathInternals.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L416)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7bedef9adde3b3ba).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathRegisteredFuncsCleanup`](../../docs/core_catalog/bindings/document.lm2#L126166)

  Cleanup the XPath context data associated to registered functions

  **Call shape [`xmlXPathRegisteredFuncsCleanup`](../../docs/core_catalog/bindings/document.lm2#L126166):**

  ```lm2
  document\xpath\libxml2\xmlXPathRegisteredFuncsCleanup(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:3807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3807)

  Source: [xpath.c:3801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3801) · [xpathInternals.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L437)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bd1ac4478c72dc6c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathRoundFunction`](../../docs/core_catalog/bindings/document.lm2#L125492)

  Implement the round() XPath function number round(number) The round function returns the number that is closest to the argument and that is an integer. If there are two such numbers, then the one that is closest to positive infinity is returned.

  **Call shape [`xmlXPathRoundFunction`](../../docs/core_catalog/bindings/document.lm2#L125492):**

  ```lm2
  document\xpath\libxml2\xmlXPathRoundFunction(input_ctxt input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:8103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-8103)

  Source: [xpath.c:8092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L8092) · [xpathInternals.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L596)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_07551d2f160be7ae).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathSumFunction`](../../docs/core_catalog/bindings/document.lm2#L125557)

  Implement the sum() XPath function number sum(node-set) The sum function returns the sum of the values of the nodes in the argument node-set.

  **Call shape [`xmlXPathSumFunction`](../../docs/core_catalog/bindings/document.lm2#L125557):**

  ```lm2
  document\xpath\libxml2\xmlXPathSumFunction(input_ctxt input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:8029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-8029)

  Source: [xpath.c:8019](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L8019) · [xpathInternals.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L593)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e397fa5142837424).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathTrueFunction`](../../docs/core_catalog/bindings/document.lm2#L125573)

  Implement the true() XPath function boolean true()

  **Call shape [`xmlXPathTrueFunction`](../../docs/core_catalog/bindings/document.lm2#L125573):**

  ```lm2
  document\xpath\libxml2\xmlXPathTrueFunction(input_ctxt input_nargs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:7903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-7903)

  Source: [xpath.c:7895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L7895) · [xpathInternals.h:589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L589)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2a0cdf6e15c96faf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathValuePop`](../../docs/core_catalog/bindings/document.lm2#L126365)

  Pops the top XPath object from the value stack

  **Result:** the XPath object just removed

  **Call shape [`xmlXPathValuePop`](../../docs/core_catalog/bindings/document.lm2#L126365):**

  ```lm2
  document\xpath\libxml2\xmlXPathValuePop(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:1978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-1978)

  Source: [xpath.c:1971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L1971) · [xpathInternals.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L458)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_131c8804fa60f879).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

<a id="purpose-context"></a>
## Contexts, namespaces and variables

A context holds the current node, namespaces, variables and available functions. Internal stack operations support the evaluator; context settings define the environment of a user expression.

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `doc` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `name`, `value`, `ns_uri`, `prefix`, `f`, `data`, `handler`, `error` | A namespace-qualified function/variable name and its value or callback. Prefix registers a namespace, options configures the context, and output/depth controls diagnostic output. |

- [`document\xpath\xmlXPathAddValues`](../../docs/core_catalog/bindings/document.lm2#L126375)

  Implement the add operation on XPath objects: The numeric operators convert their operands to numbers as if by calling the number function.

  **Call shape [`xmlXPathAddValues`](../../docs/core_catalog/bindings/document.lm2#L126375):**

  ```lm2
  document\xpath\libxml2\xmlXPathAddValues(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:5991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-5991)

  Source: [xpath.c:5983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L5983) · [xpathInternals.h:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L532)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ded10846348ea894).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathCompareValues`](../../docs/core_catalog/bindings/document.lm2#L125590)

  Implement the compare operation on XPath objects: `arg1` < `arg2` (1, 1, ... `arg1` <= `arg2` (1, 0, ... `arg1` > `arg2` (0, 1, ... `arg1` >= `arg2` (0, 0, ...

  **Result:** 1 if the comparison succeeded, 0 if it failed

  **Call shape [`xmlXPathCompareValues`](../../docs/core_catalog/bindings/document.lm2#L125590):**

  ```lm2
  document\xpath\libxml2\xmlXPathCompareValues(input_ctxt input_inf input_strict)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:5864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-5864)

  Source: [xpath.c:5841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L5841) · [xpathInternals.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L530)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e887f11e6c38c685).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathContextSetCache`](../../docs/core_catalog/bindings/document.lm2#L125088)

  Creates/frees an object cache on the XPath context. If activates XPath objects (xmlXPathObject) will be cached internally to be reused.

  **Result:** 0 if the setting succeeded, and -1 on API or internal errors.

  **Call shape [`xmlXPathContextSetCache`](../../docs/core_catalog/bindings/document.lm2#L125088):**

  ```lm2
  document\xpath\libxml2\xmlXPathContextSetCache(input_ctxt input_active input_value input_options)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:1577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-1577)

  Source: [xpath.c:1558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L1558) · [xpath.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L517)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c73836ce5842dab2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathDebugDumpCompExpr`](../../docs/core_catalog/bindings/document.lm2#L124845)

  Dumps the tree of the compiled XPath expression.

  **Call shape [`xmlXPathDebugDumpCompExpr`](../../docs/core_catalog/bindings/document.lm2#L124845):**

  ```lm2
  document\xpath\libxml2\xmlXPathDebugDumpCompExpr(input_output input_comp input_depth)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:1474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-1474)

  Source: [xpath.c:1466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L1466) · [xpathInternals.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L344)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_62dd17ecd545ce16).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathDifference`](../../docs/core_catalog/bindings/document.lm2#L125983)

  Implements the EXSLT - Sets difference() function: node-set set:difference (node-set, node-set)

  **Result:** the difference between the two node sets, or nodes1 if
  nodes2 is empty

  **Call shape [`xmlXPathDifference`](../../docs/core_catalog/bindings/document.lm2#L125983):**

  ```lm2
  document\xpath\libxml2\xmlXPathDifference(input_nodes1 input_nodes2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:3303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3303)

  Source: [xpath.c:3293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3293) · [xpathInternals.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L355)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_550cbb81c199965c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathDistinct`](../../docs/core_catalog/bindings/document.lm2#L125963)

  Implements the EXSLT - Sets distinct() function: node-set set:distinct (node-set) `nodes` is sorted by document order, then exslSetsDistinctSorted is called with the sorted node-set

  **Result:** a subset of the nodes contained in `nodes`, or `nodes` if
  it is empty

  **Call shape [`xmlXPathDistinct`](../../docs/core_catalog/bindings/document.lm2#L125963):**

  ```lm2
  document\xpath\libxml2\xmlXPathDistinct(input_nodes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:3425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3425)

  Source: [xpath.c:3414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3414) · [xpathInternals.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L364)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_26530c2bc76e724a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathDistinctSorted`](../../docs/core_catalog/bindings/document.lm2#L125970)

  Implements the EXSLT - Sets distinct() function: node-set set:distinct (node-set)

  **Result:** a subset of the nodes contained in `nodes`, or `nodes` if
  it is empty

  **Call shape [`xmlXPathDistinctSorted`](../../docs/core_catalog/bindings/document.lm2#L125970):**

  ```lm2
  document\xpath\libxml2\xmlXPathDistinctSorted(input_nodes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:3376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3376)

  Source: [xpath.c:3367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3367) · [xpathInternals.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L362)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8192329edc072cfb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathDivValues`](../../docs/core_catalog/bindings/document.lm2#L126380)

  **Call shape [`xmlXPathDivValues`](../../docs/core_catalog/bindings/document.lm2#L126380):**

  ```lm2
  document\xpath\libxml2\xmlXPathDivValues(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:6058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6058)

  Source: [xpathInternals.h:535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L535) · [xpath.c:6054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6054)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_43583401e61216e3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathEqualValues`](../../docs/core_catalog/bindings/document.lm2#L126293)

  Implement the equal operation on XPath objects content: `arg1` == `arg2`

  **Result:** 0 or 1 depending on the results of the test.

  **Call shape [`xmlXPathEqualValues`](../../docs/core_catalog/bindings/document.lm2#L126293):**

  ```lm2
  document\xpath\libxml2\xmlXPathEqualValues(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:5702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-5702)

  Source: [xpath.c:5695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L5695) · [xpathInternals.h:528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L528)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_de6fbfff926eb799).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathErr`](../../docs/core_catalog/bindings/document.lm2#L125344)

  Handle an XPath error

  **Call shape [`xmlXPathErr`](../../docs/core_catalog/bindings/document.lm2#L125344):**

  ```lm2
  document\xpath\libxml2\xmlXPathErr(input_ctxt input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-777)

  Source: [xpath.c:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L770) · [xpathInternals.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L335)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_67d6d0623580e8e8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathFreeCompExpr`](../../docs/core_catalog/bindings/document.lm2#L126145)

  Free up the memory allocated by `comp`

  **Call shape [`xmlXPathFreeCompExpr`](../../docs/core_catalog/bindings/document.lm2#L126145):**

  ```lm2
  document\xpath\libxml2\xmlXPathFreeCompExpr(input_comp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-970)

  Source: [xpath.c:964](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L964) · [xpath.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L557)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9ca042a9f564b60e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathFreeContext`](../../docs/core_catalog/bindings/document.lm2#L126155)

  Free up an xmlXPathContext

  **Call shape [`xmlXPathFreeContext`](../../docs/core_catalog/bindings/document.lm2#L126155):**

  ```lm2
  document\xpath\libxml2\xmlXPathFreeContext(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:4762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4762)

  Source: [xpath.c:4756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4756) · [xpath.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L511)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d93add72941a46ab).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathInit`](../../docs/core_catalog/bindings/document.lm2#L125759)

  **Call shape [`xmlXPathInit`](../../docs/core_catalog/bindings/document.lm2#L125759):**

  ```lm2
  document\xpath\libxml2\xmlXPathInit()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [xpath.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-180)

  Source: [xpath.c:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L176) · [xpath.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L561)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0e43873c1d780808).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathIntersection`](../../docs/core_catalog/bindings/document.lm2#L125991)

  Implements the EXSLT - Sets intersection() function: node-set set:intersection (node-set, node-set)

  **Result:** a node set comprising the nodes that are within both the
  node sets passed as arguments

  **Call shape [`xmlXPathIntersection`](../../docs/core_catalog/bindings/document.lm2#L125991):**

  ```lm2
  document\xpath\libxml2\xmlXPathIntersection(input_nodes1 input_nodes2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:3341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3341)

  Source: [xpath.c:3331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3331) · [xpathInternals.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L358)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e2fb9f199c992a2c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathIsInf`](../../docs/core_catalog/bindings/document.lm2#L124768)

  Checks whether a double is an infinity.

  **Result:** 1 if the value is +Infinite, -1 if -Infinite, 0 otherwise

  **Call shape [`xmlXPathIsInf`](../../docs/core_catalog/bindings/document.lm2#L124768):**

  ```lm2
  document\xpath\libxml2\xmlXPathIsInf(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-265)

  Source: [xpath.c:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L258) · [xpath.h:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L565)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_650358de62fd89d5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathIsNaN`](../../docs/core_catalog/bindings/document.lm2#L124775)

  Checks whether a double is a NaN.

  **Result:** 1 if the value is a NaN, 0 otherwise

  **Call shape [`xmlXPathIsNaN`](../../docs/core_catalog/bindings/document.lm2#L124775):**

  ```lm2
  document\xpath\libxml2\xmlXPathIsNaN(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-250)

  Source: [xpath.c:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L243) · [xpath.h:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L563)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1e13cd6aad20c374).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathLeading`](../../docs/core_catalog/bindings/document.lm2#L126001)

  Implements the EXSLT - Sets leading() function: node-set set:leading (node-set, node-set) `nodes1` and `nodes2` are sorted by document order, then exslSetsLeadingSorted is called.

  **Result:** the nodes in `nodes1` that precede the first node in `nodes2`
  in document order, `nodes1` if `nodes2` is NULL or empty or
  an empty node-set if `nodes1` doesn't contain `nodes2`

  **Call shape [`xmlXPathLeading`](../../docs/core_catalog/bindings/document.lm2#L126001):**

  ```lm2
  document\xpath\libxml2\xmlXPathLeading(input_nodes1 input_nodes2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:3548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3548)

  Source: [xpath.c:3535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3535) · [xpathInternals.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L380)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_29a54e3673adfec0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathLeadingSorted`](../../docs/core_catalog/bindings/document.lm2#L126010)

  Implements the EXSLT - Sets leading() function: node-set set:leading (node-set, node-set)

  **Result:** the nodes in `nodes1` that precede the first node in `nodes2`
  in document order, `nodes1` if `nodes2` is NULL or empty or
  an empty node-set if `nodes1` doesn't contain `nodes2`

  **Call shape [`xmlXPathLeadingSorted`](../../docs/core_catalog/bindings/document.lm2#L126010):**

  ```lm2
  document\xpath\libxml2\xmlXPathLeadingSorted(input_nodes1 input_nodes2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:3528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3528)

  Source: [xpath.c:3517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3517) · [xpathInternals.h:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L374)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_815755c60c10519c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathModValues`](../../docs/core_catalog/bindings/document.lm2#L126393)

  Implement the mod operation on XPath objects: `arg1` / `arg2` The numeric operators convert their operands to numbers as if by calling the number function.

  **Call shape [`xmlXPathModValues`](../../docs/core_catalog/bindings/document.lm2#L126393):**

  ```lm2
  document\xpath\libxml2\xmlXPathModValues(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:6080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6080)

  Source: [xpath.c:6072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6072) · [xpathInternals.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L536)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_68d8053e4fd5bed2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathMultValues`](../../docs/core_catalog/bindings/document.lm2#L126400)

  Implement the multiply operation on XPath objects: The numeric operators convert their operands to numbers as if by calling the number function.

  **Call shape [`xmlXPathMultValues`](../../docs/core_catalog/bindings/document.lm2#L126400):**

  ```lm2
  document\xpath\libxml2\xmlXPathMultValues(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:6035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6035)

  Source: [xpath.c:6027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6027) · [xpathInternals.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L534)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6defbb6bce188531).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNotEqualValues`](../../docs/core_catalog/bindings/document.lm2#L126300)

  Implement the equal operation on XPath objects content: `arg1` == `arg2`

  **Result:** 0 or 1 depending on the results of the test.

  **Call shape [`xmlXPathNotEqualValues`](../../docs/core_catalog/bindings/document.lm2#L126300):**

  ```lm2
  document\xpath\libxml2\xmlXPathNotEqualValues(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:5775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-5775)

  Source: [xpath.c:5768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L5768) · [xpathInternals.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L529)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8dc1073419b8f99c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathNsLookup`](../../docs/core_catalog/bindings/document.lm2#L125129)

  Search in the namespace declaration array of the context for the given namespace name associated to the given prefix

  **Result:** the value or NULL if not found

  **Call shape [`xmlXPathNsLookup`](../../docs/core_catalog/bindings/document.lm2#L125129):**

  ```lm2
  document\xpath\libxml2\xmlXPathNsLookup(input_ctxt input_prefix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:4005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4005)

  Source: [xpath.c:3996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3996) · [xpathInternals.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L406)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f102ce203be0b41a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathOrderDocElems`](../../docs/core_catalog/bindings/document.lm2#L125874)

  Evaluation functions.

  **Result:** the number of elements found in the document or -1 in case
  of error.

  **Call shape [`xmlXPathOrderDocElems`](../../docs/core_catalog/bindings/document.lm2#L125874):**

  ```lm2
  document\xpath\libxml2\xmlXPathOrderDocElems(input_doc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:2364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2364)

  Source: [xpath.c:2352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L2352) · [xpath.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L521)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_64a73dd20392b66f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathRegisterNs`](../../docs/core_catalog/bindings/document.lm2#L125188)

  Extending a context.

  **Result:** 0 in case of success, -1 in case of error

  **Call shape [`xmlXPathRegisterNs`](../../docs/core_catalog/bindings/document.lm2#L125188):**

  ```lm2
  document\xpath\libxml2\xmlXPathRegisterNs(input_ctxt input_prefix input_ns_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:3960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3960)

  Source: [xpath.c:3950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3950) · [xpathInternals.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L397)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d7fc1fa7caf3eddc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathRegisterVariable`](../../docs/core_catalog/bindings/document.lm2#L125240)

  Register a new variable value. If `value` is NULL it unregisters the variable

  **Result:** 0 in case of success, -1 in case of error

  **Call shape [`xmlXPathRegisterVariable`](../../docs/core_catalog/bindings/document.lm2#L125240):**

  ```lm2
  document\xpath\libxml2\xmlXPathRegisterVariable(input_ctxt input_name input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:3831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3831)

  Source: [xpath.c:3821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3821) · [xpathInternals.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L421)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0e48b195741ab30d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathRegisterVariableLookup`](../../docs/core_catalog/bindings/document.lm2#L125316)

  Variable Lookup forwarding.

  **Call shape [`xmlXPathRegisterVariableLookup`](../../docs/core_catalog/bindings/document.lm2#L125316):**

  ```lm2
  document\xpath\libxml2\xmlXPathRegisterVariableLookup(input_ctxt input_f input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:3874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3874)

  Source: [xpath.c:3866](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3866) · [xpathInternals.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L307)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d209e18a4ff2d866).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathRegisterVariableNS`](../../docs/core_catalog/bindings/document.lm2#L125206)

  Register a new variable value. If `value` is NULL it unregisters the variable

  **Result:** 0 in case of success, -1 in case of error

  **Call shape [`xmlXPathRegisterVariableNS`](../../docs/core_catalog/bindings/document.lm2#L125206):**

  ```lm2
  document\xpath\libxml2\xmlXPathRegisterVariableNS(input_ctxt input_name input_ns_uri input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:3847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3847)

  Source: [xpath.c:3836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3836) · [xpathInternals.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L425)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_efa0efbdce6428ac).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathRegisteredNsCleanup`](../../docs/core_catalog/bindings/document.lm2#L126172)

  Cleanup the XPath context data associated to registered variables

  **Call shape [`xmlXPathRegisteredNsCleanup`](../../docs/core_catalog/bindings/document.lm2#L126172):**

  ```lm2
  document\xpath\libxml2\xmlXPathRegisteredNsCleanup(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:4033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4033)

  Source: [xpath.c:4027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4027) · [xpathInternals.h:409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L409)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0ddd0d2ca819af21).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathRegisteredVariablesCleanup`](../../docs/core_catalog/bindings/document.lm2#L126178)

  Cleanup the XPath context data associated to registered variables

  **Call shape [`xmlXPathRegisteredVariablesCleanup`](../../docs/core_catalog/bindings/document.lm2#L126178):**

  ```lm2
  document\xpath\libxml2\xmlXPathRegisteredVariablesCleanup(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:3942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3942)

  Source: [xpath.c:3936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3936) · [xpathInternals.h:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L446)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4d74acf28d9180dd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathSetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L125288)

  Register a callback function that will be called on errors and warnings. If handler is NULL, the error handler will be deactivated.

  **Call shape [`xmlXPathSetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L125288):**

  ```lm2
  document\xpath\libxml2\xmlXPathSetErrorHandler(input_ctxt input_handler input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:4784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-4784)

  Source: [xpath.c:4774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L4774) · [xpath.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L513)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_96c765bb57883456).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathSubValues`](../../docs/core_catalog/bindings/document.lm2#L126413)

  Implement the subtraction operation on XPath objects: The numeric operators convert their operands to numbers as if by calling the number function.

  **Call shape [`xmlXPathSubValues`](../../docs/core_catalog/bindings/document.lm2#L126413):**

  ```lm2
  document\xpath\libxml2\xmlXPathSubValues(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:6013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-6013)

  Source: [xpath.c:6005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L6005) · [xpathInternals.h:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L533)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_838bd8628e29306d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathTrailing`](../../docs/core_catalog/bindings/document.lm2#L126020)

  Implements the EXSLT - Sets trailing() function: node-set set:trailing (node-set, node-set) `nodes1` and `nodes2` are sorted by document order, then #xmlXPathTrailingSorted is called.

  **Result:** the nodes in `nodes1` that follow the first node in `nodes2`
  in document order, `nodes1` if `nodes2` is NULL or empty or
  an empty node-set if `nodes1` doesn't contain `nodes2`

  **Call shape [`xmlXPathTrailing`](../../docs/core_catalog/bindings/document.lm2#L126020):**

  ```lm2
  document\xpath\libxml2\xmlXPathTrailing(input_nodes1 input_nodes2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:3648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3648)

  Source: [xpath.c:3635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3635) · [xpathInternals.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L393)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6f8da4bbd83f6f52).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathTrailingSorted`](../../docs/core_catalog/bindings/document.lm2#L126029)

  Implements the EXSLT - Sets trailing() function: node-set set:trailing (node-set, node-set)

  **Result:** the nodes in `nodes1` that follow the first node in `nodes2`
  in document order, `nodes1` if `nodes2` is NULL or empty or
  an empty node-set if `nodes1` doesn't contain `nodes2`

  **Call shape [`xmlXPathTrailingSorted`](../../docs/core_catalog/bindings/document.lm2#L126029):**

  ```lm2
  document\xpath\libxml2\xmlXPathTrailingSorted(input_nodes1 input_nodes2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:3628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3628)

  Source: [xpath.c:3617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3617) · [xpathInternals.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L387)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_68884cd86137e08f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathValueFlipSign`](../../docs/core_catalog/bindings/document.lm2#L126420)

  Implement the unary - operation on an XPath object The numeric operators convert their operands to numbers as if by calling the number function.

  **Call shape [`xmlXPathValueFlipSign`](../../docs/core_catalog/bindings/document.lm2#L126420):**

  ```lm2
  document\xpath\libxml2\xmlXPathValueFlipSign(input_ctxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:5976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-5976)

  Source: [xpath.c:5968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L5968) · [xpathInternals.h:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L531)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2f589ce2097a734f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathValuePush`](../../docs/core_catalog/bindings/document.lm2#L125750)

  Pushes a new XPath object on top of the value stack. If value is NULL, a memory error is recorded in the parser context.

  **Result:** the number of items on the value stack, or -1 in case of error.

  **Call shape [`xmlXPathValuePush`](../../docs/core_catalog/bindings/document.lm2#L125750):**

  ```lm2
  document\xpath\libxml2\xmlXPathValuePush(input_ctxt input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-2006)

  Source: [xpath.c:1995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L1995) · [xpathInternals.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L460)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0142487b05107d3c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathVariableLookup`](../../docs/core_catalog/bindings/document.lm2#L125102)

  Search in the Variable array of the context for the given variable value.

  **Result:** a copy of the value or NULL if not found

  **Call shape [`xmlXPathVariableLookup`](../../docs/core_catalog/bindings/document.lm2#L125102):**

  ```lm2
  document\xpath\libxml2\xmlXPathVariableLookup(input_ctxt input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:3891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3891)

  Source: [xpath.c:3882](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3882) · [xpathInternals.h:439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L439)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d861b445713c5c93).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPathVariableLookupNS`](../../docs/core_catalog/bindings/document.lm2#L125158)

  Search in the Variable array of the context for the given variable value.

  **Result:** the a copy of the value or NULL if not found

  **Call shape [`xmlXPathVariableLookupNS`](../../docs/core_catalog/bindings/document.lm2#L125158):**

  ```lm2
  document\xpath\libxml2\xmlXPathVariableLookupNS(input_ctxt input_name input_ns_uri)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:3915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-3915)

  Source: [xpath.c:3905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/xpath.c#L3905) · [xpathInternals.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L442)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_001a0653d1d3ad11).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xpath\xmlXPatherror`](../../docs/core_catalog/bindings/document.lm2#L125332)

  Error reporting.

  **Call shape [`xmlXPatherror`](../../docs/core_catalog/bindings/document.lm2#L125332):**

  ```lm2
  document\xpath\libxml2\xmlXPatherror(input_ctxt input_file input_line input_no)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [xpath.c:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxpath.c&lang=en#line-790)

  Source: [xpathInternals.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L325) · [xpathInternals.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L329)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_daa59cc0f13ed8c5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XPath](https://en.wikipedia.org/wiki/XPath) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

[All operator groups](../operators.en.md)
