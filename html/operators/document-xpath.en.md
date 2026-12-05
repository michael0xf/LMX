# XPath queries

XPath queries — the libxml2 library.

[All operator groups](../operators.en.md)

Group: `document\xpath`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) | XML parsing, creation and editing, XPath queries and document validation. |

## Contents

- [XPath compilation and evaluation](#purpose-expressions)
- [Node sets and traversal](#purpose-nodes)
- [Values, conversions and functions](#purpose-values)
- [Contexts, namespaces and variables](#purpose-context)

<a id="purpose-expressions"></a>
## XPath compilation and evaluation

XPath evaluates against a document context and current node. Execute an expression directly or compile it for reuse; the result has its own type and lifetime.

- `document\xpath\xmlXPathCompile` — Compile an XPath expression.
- `document\xpath\xmlXPathCompiledEval`
- `document\xpath\xmlXPathCompiledEvalToBoolean`
- `document\xpath\xmlXPathCtxtCompile`
- `document\xpath\xmlXPathEval`
- `document\xpath\xmlXPathEvalExpr`
- `document\xpath\xmlXPathEvalExpression`
- `document\xpath\xmlXPathEvalPredicate`
- `document\xpath\xmlXPathEvaluatePredicateResult`
- `document\xpath\xmlXPathFreeParserContext`
- `document\xpath\xmlXPathNewParserContext` — Create a parser context for an expression in the given XPath context.
- `document\xpath\xmlXPathNodeEval`
- `document\xpath\xmlXPathParseNCName`
- `document\xpath\xmlXPathParseName`
- `document\xpath\xmlXPathStringEvalNumber`

<a id="purpose-nodes"></a>
## Node sets and traversal

A node set stores selection results and supports combination, comparison and traversal. Converting a set to a string, number or boolean follows XPath rules.

- `document\xpath\xmlXPathCastNodeSetToBoolean`
- `document\xpath\xmlXPathCastNodeSetToNumber`
- `document\xpath\xmlXPathCastNodeSetToString`
- `document\xpath\xmlXPathCastNodeToNumber`
- `document\xpath\xmlXPathCastNodeToString`
- `document\xpath\xmlXPathCmpNodes`
- `document\xpath\xmlXPathFreeNodeSet`
- `document\xpath\xmlXPathFreeNodeSetList`
- `document\xpath\xmlXPathHasSameNodes`
- `document\xpath\xmlXPathIsNodeType`
- `document\xpath\xmlXPathNewNodeSet`
- `document\xpath\xmlXPathNewNodeSetList`
- `document\xpath\xmlXPathNextAncestor`
- `document\xpath\xmlXPathNextAncestorOrSelf`
- `document\xpath\xmlXPathNextAttribute`
- `document\xpath\xmlXPathNextChild`
- `document\xpath\xmlXPathNextDescendant`
- `document\xpath\xmlXPathNextDescendantOrSelf`
- `document\xpath\xmlXPathNextFollowing`
- `document\xpath\xmlXPathNextFollowingSibling`
- `document\xpath\xmlXPathNextNamespace`
- `document\xpath\xmlXPathNextParent`
- `document\xpath\xmlXPathNextPreceding`
- `document\xpath\xmlXPathNextPrecedingSibling`
- `document\xpath\xmlXPathNextSelf`
- `document\xpath\xmlXPathNodeLeading`
- `document\xpath\xmlXPathNodeLeadingSorted`
- `document\xpath\xmlXPathNodeSetAdd`
- `document\xpath\xmlXPathNodeSetAddNs`
- `document\xpath\xmlXPathNodeSetAddUnique`
- `document\xpath\xmlXPathNodeSetContains`
- `document\xpath\xmlXPathNodeSetCreate`
- `document\xpath\xmlXPathNodeSetDel`
- `document\xpath\xmlXPathNodeSetFreeNs`
- `document\xpath\xmlXPathNodeSetMerge`
- `document\xpath\xmlXPathNodeSetRemove`
- `document\xpath\xmlXPathNodeSetSort`
- `document\xpath\xmlXPathNodeTrailing`
- `document\xpath\xmlXPathNodeTrailingSorted`
- `document\xpath\xmlXPathPopNodeSet`
- `document\xpath\xmlXPathRoot`
- `document\xpath\xmlXPathSetContextNode`
- `document\xpath\xmlXPathWrapNodeSet`

<a id="purpose-values"></a>
## Values, conversions and functions

XPath uses booleans, numbers, strings and node sets. Built-in functions consume arguments from evaluation context; Cast functions convert existing values.

### Creating and converting values

- `document\xpath\xmlXPathCastBooleanToNumber`
- `document\xpath\xmlXPathCastBooleanToString`
- `document\xpath\xmlXPathCastNumberToBoolean` — Conversion functions to basic types.
- `document\xpath\xmlXPathCastNumberToString`
- `document\xpath\xmlXPathCastStringToBoolean`
- `document\xpath\xmlXPathCastStringToNumber`
- `document\xpath\xmlXPathCastToBoolean`
- `document\xpath\xmlXPathCastToNumber`
- `document\xpath\xmlXPathCastToString`
- `document\xpath\xmlXPathConvertBoolean`
- `document\xpath\xmlXPathConvertNumber`
- `document\xpath\xmlXPathConvertString`
- `document\xpath\xmlXPathFreeObject`
- `document\xpath\xmlXPathNewBoolean`
- `document\xpath\xmlXPathNewCString`
- `document\xpath\xmlXPathNewContext`
- `document\xpath\xmlXPathNewFloat`
- `document\xpath\xmlXPathNewString`
- `document\xpath\xmlXPathNewValueTree`
- `document\xpath\xmlXPathObjectCopy`
- `document\xpath\xmlXPathWrapCString`
- `document\xpath\xmlXPathWrapExternal`
- `document\xpath\xmlXPathWrapString`

### String functions

- `document\xpath\xmlXPathConcatFunction`
- `document\xpath\xmlXPathContainsFunction`
- `document\xpath\xmlXPathNormalizeFunction`
- `document\xpath\xmlXPathPopString`
- `document\xpath\xmlXPathStartsWithFunction`
- `document\xpath\xmlXPathStringFunction`
- `document\xpath\xmlXPathStringLengthFunction`
- `document\xpath\xmlXPathSubstringAfterFunction`
- `document\xpath\xmlXPathSubstringBeforeFunction`
- `document\xpath\xmlXPathSubstringFunction`
- `document\xpath\xmlXPathTranslateFunction`

### Numeric and boolean functions

- `document\xpath\xmlXPathBooleanFunction`
- `document\xpath\xmlXPathCeilingFunction`
- `document\xpath\xmlXPathCountFunction`
- `document\xpath\xmlXPathDebugDumpObject`
- `document\xpath\xmlXPathFalseFunction`
- `document\xpath\xmlXPathFloorFunction`
- `document\xpath\xmlXPathFunctionLookup`
- `document\xpath\xmlXPathFunctionLookupNS`
- `document\xpath\xmlXPathIdFunction`
- `document\xpath\xmlXPathLangFunction`
- `document\xpath\xmlXPathLastFunction`
- `document\xpath\xmlXPathLocalNameFunction`
- `document\xpath\xmlXPathNamespaceURIFunction`
- `document\xpath\xmlXPathNotFunction`
- `document\xpath\xmlXPathNumberFunction`
- `document\xpath\xmlXPathPopBoolean`
- `document\xpath\xmlXPathPopExternal`
- `document\xpath\xmlXPathPopNumber`
- `document\xpath\xmlXPathPositionFunction`
- `document\xpath\xmlXPathRegisterAllFunctions`
- `document\xpath\xmlXPathRegisterFunc`
- `document\xpath\xmlXPathRegisterFuncLookup`
- `document\xpath\xmlXPathRegisterFuncNS`
- `document\xpath\xmlXPathRegisteredFuncsCleanup`
- `document\xpath\xmlXPathRoundFunction`
- `document\xpath\xmlXPathSumFunction`
- `document\xpath\xmlXPathTrueFunction`
- `document\xpath\xmlXPathValuePop`

<a id="purpose-context"></a>
## Contexts, namespaces and variables

A context holds the current node, namespaces, variables and available functions. Internal stack operations support the evaluator; context settings define the environment of a user expression.

- `document\xpath\xmlXPathAddValues`
- `document\xpath\xmlXPathCompareValues`
- `document\xpath\xmlXPathContextSetCache`
- `document\xpath\xmlXPathDebugDumpCompExpr`
- `document\xpath\xmlXPathDifference`
- `document\xpath\xmlXPathDistinct`
- `document\xpath\xmlXPathDistinctSorted`
- `document\xpath\xmlXPathDivValues`
- `document\xpath\xmlXPathEqualValues`
- `document\xpath\xmlXPathErr`
- `document\xpath\xmlXPathFreeCompExpr`
- `document\xpath\xmlXPathFreeContext`
- `document\xpath\xmlXPathInit`
- `document\xpath\xmlXPathIntersection`
- `document\xpath\xmlXPathIsInf`
- `document\xpath\xmlXPathIsNaN`
- `document\xpath\xmlXPathLeading`
- `document\xpath\xmlXPathLeadingSorted`
- `document\xpath\xmlXPathModValues`
- `document\xpath\xmlXPathMultValues`
- `document\xpath\xmlXPathNotEqualValues`
- `document\xpath\xmlXPathNsLookup`
- `document\xpath\xmlXPathOrderDocElems`
- `document\xpath\xmlXPathRegisterNs`
- `document\xpath\xmlXPathRegisterVariable`
- `document\xpath\xmlXPathRegisterVariableLookup`
- `document\xpath\xmlXPathRegisterVariableNS`
- `document\xpath\xmlXPathRegisteredNsCleanup`
- `document\xpath\xmlXPathRegisteredVariablesCleanup`
- `document\xpath\xmlXPathSetErrorHandler`
- `document\xpath\xmlXPathSubValues`
- `document\xpath\xmlXPathTrailing`
- `document\xpath\xmlXPathTrailingSorted`
- `document\xpath\xmlXPathValueFlipSign`
- `document\xpath\xmlXPathValuePush`
- `document\xpath\xmlXPathVariableLookup`
- `document\xpath\xmlXPathVariableLookupNS`
- `document\xpath\xmlXPatherror`

[All operator groups](../operators.en.md)
