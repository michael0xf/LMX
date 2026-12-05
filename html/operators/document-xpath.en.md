# XPath queries

XPath queries — the libxml2 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\xpath`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L125862) | XML parsing, creation and editing, XPath queries and document validation. |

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

- [`document\xpath\xmlXPathCompile`](../../docs/core_catalog/bindings/document.lm2#L126785) — Compile an XPath expression.
- [`document\xpath\xmlXPathCompiledEval`](../../docs/core_catalog/bindings/document.lm2#L126200)
- [`document\xpath\xmlXPathCompiledEvalToBoolean`](../../docs/core_catalog/bindings/document.lm2#L126211)
- [`document\xpath\xmlXPathCtxtCompile`](../../docs/core_catalog/bindings/document.lm2#L126515)
- [`document\xpath\xmlXPathEval`](../../docs/core_catalog/bindings/document.lm2#L126801)
- [`document\xpath\xmlXPathEvalExpr`](../../docs/core_catalog/bindings/document.lm2#L126236)
- [`document\xpath\xmlXPathEvalExpression`](../../docs/core_catalog/bindings/document.lm2#L126812)
- [`document\xpath\xmlXPathEvalPredicate`](../../docs/core_catalog/bindings/document.lm2#L126499)
- [`document\xpath\xmlXPathEvaluatePredicateResult`](../../docs/core_catalog/bindings/document.lm2#L126504)
- [`document\xpath\xmlXPathFreeParserContext`](../../docs/core_catalog/bindings/document.lm2#L126246)
- [`document\xpath\xmlXPathNewParserContext`](../../docs/core_catalog/bindings/document.lm2#L126817) — Create a parser context for an expression in the given XPath context.
- [`document\xpath\xmlXPathNodeEval`](../../docs/core_catalog/bindings/document.lm2#L126638)
- [`document\xpath\xmlXPathParseNCName`](../../docs/core_catalog/bindings/document.lm2#L126266)
- [`document\xpath\xmlXPathParseName`](../../docs/core_catalog/bindings/document.lm2#L126271)
- [`document\xpath\xmlXPathStringEvalNumber`](../../docs/core_catalog/bindings/document.lm2#L126790)

<a id="purpose-nodes"></a>
## Node sets and traversal

A node set stores selection results and supports combination, comparison and traversal. Converting a set to a string, number or boolean follows XPath rules.

| Arguments | Meaning and use |
| --- | --- |
| `cur`, `ctxt`, `node`, `ctx` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `val`, `ns`, `nodes`, `obj`, `nodes1`, `nodes2`, `node1`, `node2` | A node set, individual node or two sets to compare/combine. Namespace nodes retain their association with their owning element. |

- [`document\xpath\xmlXPathCastNodeSetToBoolean`](../../docs/core_catalog/bindings/document.lm2#L126730)
- [`document\xpath\xmlXPathCastNodeSetToNumber`](../../docs/core_catalog/bindings/document.lm2#L126735)
- [`document\xpath\xmlXPathCastNodeSetToString`](../../docs/core_catalog/bindings/document.lm2#L126740)
- [`document\xpath\xmlXPathCastNodeToNumber`](../../docs/core_catalog/bindings/document.lm2#L126599)
- [`document\xpath\xmlXPathCastNodeToString`](../../docs/core_catalog/bindings/document.lm2#L126604)
- [`document\xpath\xmlXPathCmpNodes`](../../docs/core_catalog/bindings/document.lm2#L126615)
- [`document\xpath\xmlXPathFreeNodeSet`](../../docs/core_catalog/bindings/document.lm2#L126755)
- [`document\xpath\xmlXPathFreeNodeSetList`](../../docs/core_catalog/bindings/document.lm2#L126760)
- [`document\xpath\xmlXPathHasSameNodes`](../../docs/core_catalog/bindings/document.lm2#L126669)
- [`document\xpath\xmlXPathIsNodeType`](../../docs/core_catalog/bindings/document.lm2#L126589)
- [`document\xpath\xmlXPathNewNodeSet`](../../docs/core_catalog/bindings/document.lm2#L126872)
- [`document\xpath\xmlXPathNewNodeSetList`](../../docs/core_catalog/bindings/document.lm2#L126877)
- [`document\xpath\xmlXPathNextAncestor`](../../docs/core_catalog/bindings/document.lm2#L126347)
- [`document\xpath\xmlXPathNextAncestorOrSelf`](../../docs/core_catalog/bindings/document.lm2#L126352)
- [`document\xpath\xmlXPathNextAttribute`](../../docs/core_catalog/bindings/document.lm2#L126357)
- [`document\xpath\xmlXPathNextChild`](../../docs/core_catalog/bindings/document.lm2#L126362)
- [`document\xpath\xmlXPathNextDescendant`](../../docs/core_catalog/bindings/document.lm2#L126367)
- [`document\xpath\xmlXPathNextDescendantOrSelf`](../../docs/core_catalog/bindings/document.lm2#L126372)
- [`document\xpath\xmlXPathNextFollowing`](../../docs/core_catalog/bindings/document.lm2#L126377)
- [`document\xpath\xmlXPathNextFollowingSibling`](../../docs/core_catalog/bindings/document.lm2#L126382)
- [`document\xpath\xmlXPathNextNamespace`](../../docs/core_catalog/bindings/document.lm2#L126387)
- [`document\xpath\xmlXPathNextParent`](../../docs/core_catalog/bindings/document.lm2#L126392)
- [`document\xpath\xmlXPathNextPreceding`](../../docs/core_catalog/bindings/document.lm2#L126397)
- [`document\xpath\xmlXPathNextPrecedingSibling`](../../docs/core_catalog/bindings/document.lm2#L126402)
- [`document\xpath\xmlXPathNextSelf`](../../docs/core_catalog/bindings/document.lm2#L126407)
- [`document\xpath\xmlXPathNodeLeading`](../../docs/core_catalog/bindings/document.lm2#L126705)
- [`document\xpath\xmlXPathNodeLeadingSorted`](../../docs/core_catalog/bindings/document.lm2#L126710)
- [`document\xpath\xmlXPathNodeSetAdd`](../../docs/core_catalog/bindings/document.lm2#L126549)
- [`document\xpath\xmlXPathNodeSetAddNs`](../../docs/core_catalog/bindings/document.lm2#L126538)
- [`document\xpath\xmlXPathNodeSetAddUnique`](../../docs/core_catalog/bindings/document.lm2#L126554)
- [`document\xpath\xmlXPathNodeSetContains`](../../docs/core_catalog/bindings/document.lm2#L126559)
- [`document\xpath\xmlXPathNodeSetCreate`](../../docs/core_catalog/bindings/document.lm2#L126892)
- [`document\xpath\xmlXPathNodeSetDel`](../../docs/core_catalog/bindings/document.lm2#L126564)
- [`document\xpath\xmlXPathNodeSetFreeNs`](../../docs/core_catalog/bindings/document.lm2#L126745)
- [`document\xpath\xmlXPathNodeSetMerge`](../../docs/core_catalog/bindings/document.lm2#L126928)
- [`document\xpath\xmlXPathNodeSetRemove`](../../docs/core_catalog/bindings/document.lm2#L126048)
- [`document\xpath\xmlXPathNodeSetSort`](../../docs/core_catalog/bindings/document.lm2#L126775)
- [`document\xpath\xmlXPathNodeTrailing`](../../docs/core_catalog/bindings/document.lm2#L126715)
- [`document\xpath\xmlXPathNodeTrailingSorted`](../../docs/core_catalog/bindings/document.lm2#L126720)
- [`document\xpath\xmlXPathPopNodeSet`](../../docs/core_catalog/bindings/document.lm2#L126286)
- [`document\xpath\xmlXPathRoot`](../../docs/core_catalog/bindings/document.lm2#L126321)
- [`document\xpath\xmlXPathSetContextNode`](../../docs/core_catalog/bindings/document.lm2#L126626)
- [`document\xpath\xmlXPathWrapNodeSet`](../../docs/core_catalog/bindings/document.lm2#L126912)

<a id="purpose-values"></a>
## Values, conversions and functions

XPath uses booleans, numbers, strings and node sets. Built-in functions consume arguments from evaluation context; Cast functions convert existing values.

### Creating and converting values

| Arguments | Meaning and use |
| --- | --- |
| `doc` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `val`, `obj`, `doc` | An input scalar or XPath object for value creation, conversion, copying or cleanup. |

- [`document\xpath\xmlXPathCastBooleanToNumber`](../../docs/core_catalog/bindings/document.lm2#L126949)
- [`document\xpath\xmlXPathCastBooleanToString`](../../docs/core_catalog/bindings/document.lm2#L125884)
- [`document\xpath\xmlXPathCastNumberToBoolean`](../../docs/core_catalog/bindings/document.lm2#L126938) — Conversion functions to basic types.
- [`document\xpath\xmlXPathCastNumberToString`](../../docs/core_catalog/bindings/document.lm2#L125868)
- [`document\xpath\xmlXPathCastStringToBoolean`](../../docs/core_catalog/bindings/document.lm2#L126827)
- [`document\xpath\xmlXPathCastStringToNumber`](../../docs/core_catalog/bindings/document.lm2#L126832)
- [`document\xpath\xmlXPathCastToBoolean`](../../docs/core_catalog/bindings/document.lm2#L126837)
- [`document\xpath\xmlXPathCastToNumber`](../../docs/core_catalog/bindings/document.lm2#L126842)
- [`document\xpath\xmlXPathCastToString`](../../docs/core_catalog/bindings/document.lm2#L126847)
- [`document\xpath\xmlXPathConvertBoolean`](../../docs/core_catalog/bindings/document.lm2#L126852)
- [`document\xpath\xmlXPathConvertNumber`](../../docs/core_catalog/bindings/document.lm2#L126857)
- [`document\xpath\xmlXPathConvertString`](../../docs/core_catalog/bindings/document.lm2#L126862)
- [`document\xpath\xmlXPathFreeObject`](../../docs/core_catalog/bindings/document.lm2#L126765)
- [`document\xpath\xmlXPathNewBoolean`](../../docs/core_catalog/bindings/document.lm2#L125889)
- [`document\xpath\xmlXPathNewCString`](../../docs/core_catalog/bindings/document.lm2#L126867)
- [`document\xpath\xmlXPathNewContext`](../../docs/core_catalog/bindings/document.lm2#L126574)
- [`document\xpath\xmlXPathNewFloat`](../../docs/core_catalog/bindings/document.lm2#L125873)
- [`document\xpath\xmlXPathNewString`](../../docs/core_catalog/bindings/document.lm2#L126882)
- [`document\xpath\xmlXPathNewValueTree`](../../docs/core_catalog/bindings/document.lm2#L126887)
- [`document\xpath\xmlXPathObjectCopy`](../../docs/core_catalog/bindings/document.lm2#L126897)
- [`document\xpath\xmlXPathWrapCString`](../../docs/core_catalog/bindings/document.lm2#L126902)
- [`document\xpath\xmlXPathWrapExternal`](../../docs/core_catalog/bindings/document.lm2#L126907)
- [`document\xpath\xmlXPathWrapString`](../../docs/core_catalog/bindings/document.lm2#L126917)

### String functions

| Arguments | Meaning and use |
| --- | --- |
| `ctxt` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `ctxt`, `nargs` | The XPath evaluation context and built-in function argument count. Actual values are taken from that context’s stack. |

- [`document\xpath\xmlXPathConcatFunction`](../../docs/core_catalog/bindings/document.lm2#L125922)
- [`document\xpath\xmlXPathContainsFunction`](../../docs/core_catalog/bindings/document.lm2#L125927)
- [`document\xpath\xmlXPathNormalizeFunction`](../../docs/core_catalog/bindings/document.lm2#L125972)
- [`document\xpath\xmlXPathPopString`](../../docs/core_catalog/bindings/document.lm2#L126296)
- [`document\xpath\xmlXPathStartsWithFunction`](../../docs/core_catalog/bindings/document.lm2#L125997)
- [`document\xpath\xmlXPathStringFunction`](../../docs/core_catalog/bindings/document.lm2#L126002)
- [`document\xpath\xmlXPathStringLengthFunction`](../../docs/core_catalog/bindings/document.lm2#L126007)
- [`document\xpath\xmlXPathSubstringAfterFunction`](../../docs/core_catalog/bindings/document.lm2#L126012)
- [`document\xpath\xmlXPathSubstringBeforeFunction`](../../docs/core_catalog/bindings/document.lm2#L126017)
- [`document\xpath\xmlXPathSubstringFunction`](../../docs/core_catalog/bindings/document.lm2#L126022)
- [`document\xpath\xmlXPathTranslateFunction`](../../docs/core_catalog/bindings/document.lm2#L126032)

### Numeric and boolean functions

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `cur` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `ctxt`, `nargs` | The XPath evaluation context and built-in function argument count. Actual values are taken from that context’s stack. |
| `name`, `f`, `ns_uri`, `funcCtxt`, `output`, `depth` | A namespace-qualified function/variable name and its value or callback. Prefix registers a namespace, options configures the context, and output/depth controls diagnostic output. |

- [`document\xpath\xmlXPathBooleanFunction`](../../docs/core_catalog/bindings/document.lm2#L125912)
- [`document\xpath\xmlXPathCeilingFunction`](../../docs/core_catalog/bindings/document.lm2#L125917)
- [`document\xpath\xmlXPathCountFunction`](../../docs/core_catalog/bindings/document.lm2#L125932)
- [`document\xpath\xmlXPathDebugDumpObject`](../../docs/core_catalog/bindings/document.lm2#L126137)
- [`document\xpath\xmlXPathFalseFunction`](../../docs/core_catalog/bindings/document.lm2#L125937)
- [`document\xpath\xmlXPathFloorFunction`](../../docs/core_catalog/bindings/document.lm2#L125942)
- [`document\xpath\xmlXPathFunctionLookup`](../../docs/core_catalog/bindings/document.lm2#L126418)
- [`document\xpath\xmlXPathFunctionLookupNS`](../../docs/core_catalog/bindings/document.lm2#L126435)
- [`document\xpath\xmlXPathIdFunction`](../../docs/core_catalog/bindings/document.lm2#L125947)
- [`document\xpath\xmlXPathLangFunction`](../../docs/core_catalog/bindings/document.lm2#L125952)
- [`document\xpath\xmlXPathLastFunction`](../../docs/core_catalog/bindings/document.lm2#L125957)
- [`document\xpath\xmlXPathLocalNameFunction`](../../docs/core_catalog/bindings/document.lm2#L125962)
- [`document\xpath\xmlXPathNamespaceURIFunction`](../../docs/core_catalog/bindings/document.lm2#L125967)
- [`document\xpath\xmlXPathNotFunction`](../../docs/core_catalog/bindings/document.lm2#L125977)
- [`document\xpath\xmlXPathNumberFunction`](../../docs/core_catalog/bindings/document.lm2#L125982)
- [`document\xpath\xmlXPathPopBoolean`](../../docs/core_catalog/bindings/document.lm2#L126276)
- [`document\xpath\xmlXPathPopExternal`](../../docs/core_catalog/bindings/document.lm2#L126281)
- [`document\xpath\xmlXPathPopNumber`](../../docs/core_catalog/bindings/document.lm2#L126291)
- [`document\xpath\xmlXPathPositionFunction`](../../docs/core_catalog/bindings/document.lm2#L125987)
- [`document\xpath\xmlXPathRegisterAllFunctions`](../../docs/core_catalog/bindings/document.lm2#L126301)
- [`document\xpath\xmlXPathRegisterFunc`](../../docs/core_catalog/bindings/document.lm2#L126164)
- [`document\xpath\xmlXPathRegisterFuncLookup`](../../docs/core_catalog/bindings/document.lm2#L126100)
- [`document\xpath\xmlXPathRegisterFuncNS`](../../docs/core_catalog/bindings/document.lm2#L126178)
- [`document\xpath\xmlXPathRegisteredFuncsCleanup`](../../docs/core_catalog/bindings/document.lm2#L126306)
- [`document\xpath\xmlXPathRoundFunction`](../../docs/core_catalog/bindings/document.lm2#L125992)
- [`document\xpath\xmlXPathSumFunction`](../../docs/core_catalog/bindings/document.lm2#L126027)
- [`document\xpath\xmlXPathTrueFunction`](../../docs/core_catalog/bindings/document.lm2#L126037)
- [`document\xpath\xmlXPathValuePop`](../../docs/core_catalog/bindings/document.lm2#L126336)

<a id="purpose-context"></a>
## Contexts, namespaces and variables

A context holds the current node, namespaces, variables and available functions. Internal stack operations support the evaluator; context settings define the environment of a user expression.

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `doc` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `name`, `value`, `ns_uri`, `prefix`, `f`, `data`, `handler`, `error` | A namespace-qualified function/variable name and its value or callback. Prefix registers a namespace, options configures the context, and output/depth controls diagnostic output. |

- [`document\xpath\xmlXPathAddValues`](../../docs/core_catalog/bindings/document.lm2#L126221)
- [`document\xpath\xmlXPathCompareValues`](../../docs/core_catalog/bindings/document.lm2#L126061)
- [`document\xpath\xmlXPathContextSetCache`](../../docs/core_catalog/bindings/document.lm2#L126075)
- [`document\xpath\xmlXPathDebugDumpCompExpr`](../../docs/core_catalog/bindings/document.lm2#L126125)
- [`document\xpath\xmlXPathDifference`](../../docs/core_catalog/bindings/document.lm2#L126664)
- [`document\xpath\xmlXPathDistinct`](../../docs/core_catalog/bindings/document.lm2#L126648)
- [`document\xpath\xmlXPathDistinctSorted`](../../docs/core_catalog/bindings/document.lm2#L126653)
- [`document\xpath\xmlXPathDivValues`](../../docs/core_catalog/bindings/document.lm2#L126226)
- [`document\xpath\xmlXPathEqualValues`](../../docs/core_catalog/bindings/document.lm2#L126231)
- [`document\xpath\xmlXPathErr`](../../docs/core_catalog/bindings/document.lm2#L125901)
- [`document\xpath\xmlXPathFreeCompExpr`](../../docs/core_catalog/bindings/document.lm2#L126189)
- [`document\xpath\xmlXPathFreeContext`](../../docs/core_catalog/bindings/document.lm2#L126241)
- [`document\xpath\xmlXPathInit`](../../docs/core_catalog/bindings/document.lm2#L126954)
- [`document\xpath\xmlXPathIntersection`](../../docs/core_catalog/bindings/document.lm2#L126674)
- [`document\xpath\xmlXPathIsInf`](../../docs/core_catalog/bindings/document.lm2#L126940)
- [`document\xpath\xmlXPathIsNaN`](../../docs/core_catalog/bindings/document.lm2#L126942)
- [`document\xpath\xmlXPathLeading`](../../docs/core_catalog/bindings/document.lm2#L126679)
- [`document\xpath\xmlXPathLeadingSorted`](../../docs/core_catalog/bindings/document.lm2#L126684)
- [`document\xpath\xmlXPathModValues`](../../docs/core_catalog/bindings/document.lm2#L126251)
- [`document\xpath\xmlXPathMultValues`](../../docs/core_catalog/bindings/document.lm2#L126256)
- [`document\xpath\xmlXPathNotEqualValues`](../../docs/core_catalog/bindings/document.lm2#L126261)
- [`document\xpath\xmlXPathNsLookup`](../../docs/core_catalog/bindings/document.lm2#L126476)
- [`document\xpath\xmlXPathOrderDocElems`](../../docs/core_catalog/bindings/document.lm2#L126579)
- [`document\xpath\xmlXPathRegisterNs`](../../docs/core_catalog/bindings/document.lm2#L126488)
- [`document\xpath\xmlXPathRegisterVariable`](../../docs/core_catalog/bindings/document.lm2#L126465)
- [`document\xpath\xmlXPathRegisterVariableLookup`](../../docs/core_catalog/bindings/document.lm2#L126088)
- [`document\xpath\xmlXPathRegisterVariableNS`](../../docs/core_catalog/bindings/document.lm2#L126453)
- [`document\xpath\xmlXPathRegisteredNsCleanup`](../../docs/core_catalog/bindings/document.lm2#L126311)
- [`document\xpath\xmlXPathRegisteredVariablesCleanup`](../../docs/core_catalog/bindings/document.lm2#L126316)
- [`document\xpath\xmlXPathSetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L126112)
- [`document\xpath\xmlXPathSubValues`](../../docs/core_catalog/bindings/document.lm2#L126326)
- [`document\xpath\xmlXPathTrailing`](../../docs/core_catalog/bindings/document.lm2#L126689)
- [`document\xpath\xmlXPathTrailingSorted`](../../docs/core_catalog/bindings/document.lm2#L126694)
- [`document\xpath\xmlXPathValueFlipSign`](../../docs/core_catalog/bindings/document.lm2#L126331)
- [`document\xpath\xmlXPathValuePush`](../../docs/core_catalog/bindings/document.lm2#L126526)
- [`document\xpath\xmlXPathVariableLookup`](../../docs/core_catalog/bindings/document.lm2#L126423)
- [`document\xpath\xmlXPathVariableLookupNS`](../../docs/core_catalog/bindings/document.lm2#L126440)
- [`document\xpath\xmlXPatherror`](../../docs/core_catalog/bindings/document.lm2#L126151)

[All operator groups](../operators.en.md)
