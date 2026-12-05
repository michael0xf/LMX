# XPath

[Все группы операторов](../operators.ru.md)

Группа: `document\xpath`.

<a id="library-scientific-formats-libxml2"></a>
## libxml2

Разбор XML и изменение деревьев используют строки xmlChar, обычно с байтами UTF-8.

[Справка библиотеки](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) · [Каталог операций](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `libxml/xpath.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\xpath\xmlXPathCastBooleanToNumber`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L477) | `XMLPUBFUN double xmlXPathCastBooleanToNumber ( int val )` |
| [`document\xpath\xmlXPathCastBooleanToString`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L488) | `XMLPUBFUN xmlChar * xmlXPathCastBooleanToString ( int val )` |
| [`document\xpath\xmlXPathCastNodeSetToBoolean`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L472) | `XMLPUBFUN int xmlXPathCastNodeSetToBoolean ( xmlNodeSet * ns )` |
| [`document\xpath\xmlXPathCastNodeSetToNumber`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L483) | `XMLPUBFUN double xmlXPathCastNodeSetToNumber ( xmlNodeSet * ns )` |
| [`document\xpath\xmlXPathCastNodeSetToString`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L494) | `XMLPUBFUN xmlChar * xmlXPathCastNodeSetToString ( xmlNodeSet * ns )` |
| [`document\xpath\xmlXPathCastNodeToNumber`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L481) | `XMLPUBFUN double xmlXPathCastNodeToNumber ( xmlNode * node )` |
| [`document\xpath\xmlXPathCastNodeToString`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L492) | `XMLPUBFUN xmlChar * xmlXPathCastNodeToString ( xmlNode * node )` |
| [`document\xpath\xmlXPathCastNumberToBoolean`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L468) | Conversion functions to basic types. `XMLPUBFUN int xmlXPathCastNumberToBoolean ( double val )` |
| [`document\xpath\xmlXPathCastNumberToString`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L490) | `XMLPUBFUN xmlChar * xmlXPathCastNumberToString ( double val )` |
| [`document\xpath\xmlXPathCastStringToBoolean`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L470) | `XMLPUBFUN int xmlXPathCastStringToBoolean ( const xmlChar * val )` |
| [`document\xpath\xmlXPathCastStringToNumber`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L479) | `XMLPUBFUN double xmlXPathCastStringToNumber ( const xmlChar * val )` |
| [`document\xpath\xmlXPathCastToBoolean`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L474) | `XMLPUBFUN int xmlXPathCastToBoolean ( xmlXPathObject * val )` |
| [`document\xpath\xmlXPathCastToNumber`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L485) | `XMLPUBFUN double xmlXPathCastToNumber ( xmlXPathObject * val )` |
| [`document\xpath\xmlXPathCastToString`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L496) | `XMLPUBFUN xmlChar * xmlXPathCastToString ( xmlXPathObject * val )` |
| [`document\xpath\xmlXPathCmpNodes`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L462) | `XMLPUBFUN int xmlXPathCmpNodes ( xmlNode * node1 , xmlNode * node2 )` |
| [`document\xpath\xmlXPathCompile`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L546) | Separate compilation/evaluation entry points. `XMLPUBFUN xmlXPathCompExpr * xmlXPathCompile ( const xmlChar * str )` |
| [`document\xpath\xmlXPathCompiledEval`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L551) | `XMLPUBFUN xmlXPathObject * xmlXPathCompiledEval ( xmlXPathCompExpr * comp , xmlXPathContext * ctx )` |
| [`document\xpath\xmlXPathCompiledEvalToBoolean`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L554) | `XMLPUBFUN int xmlXPathCompiledEvalToBoolean ( xmlXPathCompExpr * comp , xmlXPathContext * ctxt )` |
| [`document\xpath\xmlXPathContextSetCache`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L517) | `XMLPUBFUN int xmlXPathContextSetCache ( xmlXPathContext * ctxt , int active , int value , int options )` |
| [`document\xpath\xmlXPathConvertBoolean`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L499) | `XMLPUBFUN xmlXPathObject * xmlXPathConvertBoolean ( xmlXPathObject * val )` |
| [`document\xpath\xmlXPathConvertNumber`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L501) | `XMLPUBFUN xmlXPathObject * xmlXPathConvertNumber ( xmlXPathObject * val )` |
| [`document\xpath\xmlXPathConvertString`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L503) | `XMLPUBFUN xmlXPathObject * xmlXPathConvertString ( xmlXPathObject * val )` |
| [`document\xpath\xmlXPathCtxtCompile`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L548) | `XMLPUBFUN xmlXPathCompExpr * xmlXPathCtxtCompile ( xmlXPathContext * ctxt , const xmlChar * str )` |
| [`document\xpath\xmlXPathEval`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L534) | `XMLPUBFUN xmlXPathObject * xmlXPathEval ( const xmlChar * str , xmlXPathContext * ctx )` |
| [`document\xpath\xmlXPathEvalExpression`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L537) | `XMLPUBFUN xmlXPathObject * xmlXPathEvalExpression ( const xmlChar * str , xmlXPathContext * ctxt )` |
| [`document\xpath\xmlXPathEvalPredicate`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L540) | `XMLPUBFUN int xmlXPathEvalPredicate ( xmlXPathContext * ctxt , xmlXPathObject * res )` |
| [`document\xpath\xmlXPathFreeCompExpr`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L557) | `XMLPUBFUN void xmlXPathFreeCompExpr ( xmlXPathCompExpr * comp )` |
| [`document\xpath\xmlXPathFreeContext`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L511) | `XMLPUBFUN void xmlXPathFreeContext ( xmlXPathContext * ctxt )` |
| [`document\xpath\xmlXPathFreeNodeSet`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L458) | `XMLPUBFUN void xmlXPathFreeNodeSet ( xmlNodeSet * obj )` |
| [`document\xpath\xmlXPathFreeNodeSetList`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L456) | `XMLPUBFUN void xmlXPathFreeNodeSetList ( xmlXPathObject * obj )` |
| [`document\xpath\xmlXPathFreeObject`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L452) | `XMLPUBFUN void xmlXPathFreeObject ( xmlXPathObject * obj )` |
| [`document\xpath\xmlXPathInit`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L561) | `XML_DEPRECATED XMLPUBFUN void xmlXPathInit ( void )` |
| [`document\xpath\xmlXPathIsInf`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L565) | `XMLPUBFUN int xmlXPathIsInf ( double val )` |
| [`document\xpath\xmlXPathIsNaN`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L563) | `XMLPUBFUN int xmlXPathIsNaN ( double val )` |
| [`document\xpath\xmlXPathNewContext`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L509) | `XMLPUBFUN xmlXPathContext * xmlXPathNewContext ( xmlDoc * doc )` |
| [`document\xpath\xmlXPathNodeEval`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L530) | `XMLPUBFUN xmlXPathObject * xmlXPathNodeEval ( xmlNode * node , const xmlChar * str , xmlXPathContext * ctx )` |
| [`document\xpath\xmlXPathNodeSetCreate`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L454) | `XMLPUBFUN xmlNodeSet * xmlXPathNodeSetCreate ( xmlNode * val )` |
| [`document\xpath\xmlXPathObjectCopy`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L460) | `XMLPUBFUN xmlXPathObject * xmlXPathObjectCopy ( xmlXPathObject * val )` |
| [`document\xpath\xmlXPathOrderDocElems`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L525) | `XMLPUBFUN long xmlXPathOrderDocElems ( xmlDoc * doc )` |
| [`document\xpath\xmlXPathSetContextNode`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L527) | `XMLPUBFUN int xmlXPathSetContextNode ( xmlNode * node , xmlXPathContext * ctx )` |
| [`document\xpath\xmlXPathSetErrorHandler`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpath.h#L513) | `XMLPUBFUN void xmlXPathSetErrorHandler ( xmlXPathContext * ctxt , xmlStructuredErrorFunc handler , void * context )` |

#### `libxml/xpathInternals.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\xpath\xmlXPathAddValues`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L532) | `XMLPUBFUN void xmlXPathAddValues ( xmlXPathParserContext * ctxt )` |
| [`document\xpath\xmlXPathBooleanFunction`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L597) | `XMLPUBFUN void xmlXPathBooleanFunction ( xmlXPathParserContext * ctxt , int nargs )` |
| [`document\xpath\xmlXPathCeilingFunction`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L595) | `XMLPUBFUN void xmlXPathCeilingFunction ( xmlXPathParserContext * ctxt , int nargs )` |
| [`document\xpath\xmlXPathCompareValues`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L530) | `XMLPUBFUN int xmlXPathCompareValues ( xmlXPathParserContext * ctxt , int inf , int strict )` |
| [`document\xpath\xmlXPathConcatFunction`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L580) | `XMLPUBFUN void xmlXPathConcatFunction ( xmlXPathParserContext * ctxt , int nargs )` |
| [`document\xpath\xmlXPathContainsFunction`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L581) | `XMLPUBFUN void xmlXPathContainsFunction ( xmlXPathParserContext * ctxt , int nargs )` |
| [`document\xpath\xmlXPathCountFunction`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L574) | `XMLPUBFUN void xmlXPathCountFunction ( xmlXPathParserContext * ctxt , int nargs )` |
| [`document\xpath\xmlXPathDebugDumpCompExpr`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L344) | `XMLPUBFUN void xmlXPathDebugDumpCompExpr ( FILE * output , xmlXPathCompExpr * comp , int depth )` |
| [`document\xpath\xmlXPathDebugDumpObject`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L340) | `XMLPUBFUN void xmlXPathDebugDumpObject ( FILE * output , xmlXPathObject * cur , int depth )` |
| [`document\xpath\xmlXPathDifference`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L355) | `XMLPUBFUN xmlNodeSet * xmlXPathDifference ( xmlNodeSet * nodes1 , xmlNodeSet * nodes2 )` |
| [`document\xpath\xmlXPathDistinct`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L364) | `XMLPUBFUN xmlNodeSet * xmlXPathDistinct ( xmlNodeSet * nodes )` |
| [`document\xpath\xmlXPathDistinctSorted`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L362) | `XMLPUBFUN xmlNodeSet * xmlXPathDistinctSorted ( xmlNodeSet * nodes )` |
| [`document\xpath\xmlXPathDivValues`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L535) | `XMLPUBFUN void xmlXPathDivValues ( xmlXPathParserContext * ctxt )` |
| [`document\xpath\xmlXPathEqualValues`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L528) | `XMLPUBFUN int xmlXPathEqualValues ( xmlXPathParserContext * ctxt )` |
| [`document\xpath\xmlXPathErr`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L335) | `XMLPUBFUN void xmlXPathErr ( xmlXPathParserContext * ctxt , int error )` |
| [`document\xpath\xmlXPathEvalExpr`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L496) | `XML_DEPRECATED XMLPUBFUN void xmlXPathEvalExpr ( xmlXPathParserContext * ctxt )` |
| [`document\xpath\xmlXPathEvaluatePredicateResult`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L508) | `XMLPUBFUN int xmlXPathEvaluatePredicateResult ( xmlXPathParserContext * ctxt , xmlXPathObject * res )` |
| [`document\xpath\xmlXPathFalseFunction`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L590) | `XMLPUBFUN void xmlXPathFalseFunction ( xmlXPathParserContext * ctxt , int nargs )` |
| [`document\xpath\xmlXPathFloorFunction`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L594) | `XMLPUBFUN void xmlXPathFloorFunction ( xmlXPathParserContext * ctxt , int nargs )` |
| [`document\xpath\xmlXPathFreeParserContext`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L455) | `XMLPUBFUN void xmlXPathFreeParserContext ( xmlXPathParserContext * ctxt )` |
| [`document\xpath\xmlXPathFunctionLookup`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L430) | `XMLPUBFUN xmlXPathFunction xmlXPathFunctionLookup ( xmlXPathContext * ctxt , const xmlChar * name )` |
| [`document\xpath\xmlXPathFunctionLookupNS`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L433) | `XMLPUBFUN xmlXPathFunction xmlXPathFunctionLookupNS ( xmlXPathContext * ctxt , const xmlChar * name , const xmlChar * ns_uri )` |
| [`document\xpath\xmlXPathHasSameNodes`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L367) | `XMLPUBFUN int xmlXPathHasSameNodes ( xmlNodeSet * nodes1 , xmlNodeSet * nodes2 )` |
| [`document\xpath\xmlXPathIdFunction`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L575) | `XMLPUBFUN void xmlXPathIdFunction ( xmlXPathParserContext * ctxt , int nargs )` |
| [`document\xpath\xmlXPathIntersection`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L358) | `XMLPUBFUN xmlNodeSet * xmlXPathIntersection ( xmlNodeSet * nodes1 , xmlNodeSet * nodes2 )` |
| [`document\xpath\xmlXPathIsNodeType`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L538) | `XMLPUBFUN int xmlXPathIsNodeType ( const xmlChar * name )` |
| [`document\xpath\xmlXPathLangFunction`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L591) | `XMLPUBFUN void xmlXPathLangFunction ( xmlXPathParserContext * ctxt , int nargs )` |
| [`document\xpath\xmlXPathLastFunction`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L572) | `XMLPUBFUN void xmlXPathLastFunction ( xmlXPathParserContext * ctxt , int nargs )` |
| [`document\xpath\xmlXPathLeading`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L380) | `XMLPUBFUN xmlNodeSet * xmlXPathLeading ( xmlNodeSet * nodes1 , xmlNodeSet * nodes2 )` |
| [`document\xpath\xmlXPathLeadingSorted`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L374) | `XMLPUBFUN xmlNodeSet * xmlXPathLeadingSorted ( xmlNodeSet * nodes1 , xmlNodeSet * nodes2 )` |
| [`document\xpath\xmlXPathLocalNameFunction`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L576) | `XMLPUBFUN void xmlXPathLocalNameFunction ( xmlXPathParserContext * ctxt , int nargs )` |
| [`document\xpath\xmlXPathModValues`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L536) | `XMLPUBFUN void xmlXPathModValues ( xmlXPathParserContext * ctxt )` |
| [`document\xpath\xmlXPathMultValues`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L534) | `XMLPUBFUN void xmlXPathMultValues ( xmlXPathParserContext * ctxt )` |
| [`document\xpath\xmlXPathNamespaceURIFunction`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L577) | `XMLPUBFUN void xmlXPathNamespaceURIFunction ( xmlXPathParserContext * ctxt , int nargs )` |
| [`document\xpath\xmlXPathNewBoolean`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L474) | `XMLPUBFUN xmlXPathObject * xmlXPathNewBoolean ( int val )` |
| [`document\xpath\xmlXPathNewCString`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L466) | `XMLPUBFUN xmlXPathObject * xmlXPathNewCString ( const char * val )` |
| [`document\xpath\xmlXPathNewFloat`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L472) | `XMLPUBFUN xmlXPathObject * xmlXPathNewFloat ( double val )` |
| [`document\xpath\xmlXPathNewNodeSet`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L476) | `XMLPUBFUN xmlXPathObject * xmlXPathNewNodeSet ( xmlNode * val )` |
| [`document\xpath\xmlXPathNewNodeSetList`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L522) | `XMLPUBFUN xmlXPathObject * xmlXPathNewNodeSetList ( xmlNodeSet * val )` |
| [`document\xpath\xmlXPathNewParserContext`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L452) | Utilities to extend XPath. `XMLPUBFUN xmlXPathParserContext * xmlXPathNewParserContext ( const xmlChar * str , xmlXPathContext * ctxt )` |
| [`document\xpath\xmlXPathNewString`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L464) | `XMLPUBFUN xmlXPathObject * xmlXPathNewString ( const xmlChar * val )` |
| [`document\xpath\xmlXPathNewValueTree`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L478) | `XMLPUBFUN xmlXPathObject * xmlXPathNewValueTree ( xmlNode * val )` |
| [`document\xpath\xmlXPathNextAncestor`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L565) | `XMLPUBFUN xmlNode * xmlXPathNextAncestor ( xmlXPathParserContext * ctxt , xmlNode * cur )` |
| [`document\xpath\xmlXPathNextAncestorOrSelf`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L553) | `XMLPUBFUN xmlNode * xmlXPathNextAncestorOrSelf ( xmlXPathParserContext * ctxt , xmlNode * cur )` |
| [`document\xpath\xmlXPathNextAttribute`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L561) | `XMLPUBFUN xmlNode * xmlXPathNextAttribute ( xmlXPathParserContext * ctxt , xmlNode * cur )` |
| [`document\xpath\xmlXPathNextChild`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L545) | `XMLPUBFUN xmlNode * xmlXPathNextChild ( xmlXPathParserContext * ctxt , xmlNode * cur )` |
| [`document\xpath\xmlXPathNextDescendant`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L547) | `XMLPUBFUN xmlNode * xmlXPathNextDescendant ( xmlXPathParserContext * ctxt , xmlNode * cur )` |
| [`document\xpath\xmlXPathNextDescendantOrSelf`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L549) | `XMLPUBFUN xmlNode * xmlXPathNextDescendantOrSelf ( xmlXPathParserContext * ctxt , xmlNode * cur )` |
| [`document\xpath\xmlXPathNextFollowing`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L557) | `XMLPUBFUN xmlNode * xmlXPathNextFollowing ( xmlXPathParserContext * ctxt , xmlNode * cur )` |
| [`document\xpath\xmlXPathNextFollowingSibling`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L555) | `XMLPUBFUN xmlNode * xmlXPathNextFollowingSibling ( xmlXPathParserContext * ctxt , xmlNode * cur )` |
| [`document\xpath\xmlXPathNextNamespace`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L559) | `XMLPUBFUN xmlNode * xmlXPathNextNamespace ( xmlXPathParserContext * ctxt , xmlNode * cur )` |
| [`document\xpath\xmlXPathNextParent`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L551) | `XMLPUBFUN xmlNode * xmlXPathNextParent ( xmlXPathParserContext * ctxt , xmlNode * cur )` |
| [`document\xpath\xmlXPathNextPreceding`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L563) | `XMLPUBFUN xmlNode * xmlXPathNextPreceding ( xmlXPathParserContext * ctxt , xmlNode * cur )` |
| [`document\xpath\xmlXPathNextPrecedingSibling`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L567) | `XMLPUBFUN xmlNode * xmlXPathNextPrecedingSibling ( xmlXPathParserContext * ctxt , xmlNode * cur )` |
| [`document\xpath\xmlXPathNextSelf`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L543) | `XMLPUBFUN xmlNode * xmlXPathNextSelf ( xmlXPathParserContext * ctxt , xmlNode * cur )` |
| [`document\xpath\xmlXPathNodeLeading`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L377) | `XMLPUBFUN xmlNodeSet * xmlXPathNodeLeading ( xmlNodeSet * nodes , xmlNode * node )` |
| [`document\xpath\xmlXPathNodeLeadingSorted`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L371) | `XMLPUBFUN xmlNodeSet * xmlXPathNodeLeadingSorted ( xmlNodeSet * nodes , xmlNode * node )` |
| [`document\xpath\xmlXPathNodeSetAdd`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L480) | `XMLPUBFUN int xmlXPathNodeSetAdd ( xmlNodeSet * cur , xmlNode * val )` |
| [`document\xpath\xmlXPathNodeSetAddNs`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L486) | `XMLPUBFUN int xmlXPathNodeSetAddNs ( xmlNodeSet * cur , xmlNode * node , xmlNs * ns )` |
| [`document\xpath\xmlXPathNodeSetAddUnique`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L483) | `XMLPUBFUN int xmlXPathNodeSetAddUnique ( xmlNodeSet * cur , xmlNode * val )` |
| [`document\xpath\xmlXPathNodeSetContains`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L352) | `XMLPUBFUN int xmlXPathNodeSetContains ( xmlNodeSet * cur , xmlNode * val )` |
| [`document\xpath\xmlXPathNodeSetDel`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L516) | `XMLPUBFUN void xmlXPathNodeSetDel ( xmlNodeSet * cur , xmlNode * val )` |
| [`document\xpath\xmlXPathNodeSetFreeNs`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L602) | `XMLPUBFUN void xmlXPathNodeSetFreeNs ( xmlNs * ns )` |
| [`document\xpath\xmlXPathNodeSetMerge`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L513) | `XMLPUBFUN xmlNodeSet * xmlXPathNodeSetMerge ( xmlNodeSet * val1 , xmlNodeSet * val2 )` |
| [`document\xpath\xmlXPathNodeSetRemove`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L519) | `XMLPUBFUN void xmlXPathNodeSetRemove ( xmlNodeSet * cur , int val )` |
| [`document\xpath\xmlXPathNodeSetSort`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L490) | `XMLPUBFUN void xmlXPathNodeSetSort ( xmlNodeSet * set )` |
| [`document\xpath\xmlXPathNodeTrailing`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L390) | `XMLPUBFUN xmlNodeSet * xmlXPathNodeTrailing ( xmlNodeSet * nodes , xmlNode * node )` |
| [`document\xpath\xmlXPathNodeTrailingSorted`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L384) | `XMLPUBFUN xmlNodeSet * xmlXPathNodeTrailingSorted ( xmlNodeSet * nodes , xmlNode * node )` |
| [`document\xpath\xmlXPathNormalizeFunction`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L586) | `XMLPUBFUN void xmlXPathNormalizeFunction ( xmlXPathParserContext * ctxt , int nargs )` |
| [`document\xpath\xmlXPathNotEqualValues`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L529) | `XMLPUBFUN int xmlXPathNotEqualValues ( xmlXPathParserContext * ctxt )` |
| [`document\xpath\xmlXPathNotFunction`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L588) | `XMLPUBFUN void xmlXPathNotFunction ( xmlXPathParserContext * ctxt , int nargs )` |
| [`document\xpath\xmlXPathNsLookup`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L406) | `XMLPUBFUN const xmlChar * xmlXPathNsLookup ( xmlXPathContext * ctxt , const xmlChar * prefix )` |
| [`document\xpath\xmlXPathNumberFunction`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L592) | `XMLPUBFUN void xmlXPathNumberFunction ( xmlXPathParserContext * ctxt , int nargs )` |
| [`document\xpath\xmlXPathParseNCName`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L500) | `XMLPUBFUN xmlChar * xmlXPathParseNCName ( xmlXPathParserContext * ctxt )` |
| [`document\xpath\xmlXPathParseName`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L498) | `XMLPUBFUN xmlChar * xmlXPathParseName ( xmlXPathParserContext * ctxt )` |
| [`document\xpath\xmlXPathPopBoolean`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L110) | `XMLPUBFUN int xmlXPathPopBoolean ( xmlXPathParserContext * ctxt )` |
| [`document\xpath\xmlXPathPopExternal`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L118) | `XMLPUBFUN void * xmlXPathPopExternal ( xmlXPathParserContext * ctxt )` |
| [`document\xpath\xmlXPathPopNodeSet`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L116) | `XMLPUBFUN xmlNodeSet * xmlXPathPopNodeSet ( xmlXPathParserContext * ctxt )` |
| [`document\xpath\xmlXPathPopNumber`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L112) | `XMLPUBFUN double xmlXPathPopNumber ( xmlXPathParserContext * ctxt )` |
| [`document\xpath\xmlXPathPopString`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L114) | `XMLPUBFUN xmlChar * xmlXPathPopString ( xmlXPathParserContext * ctxt )` |
| [`document\xpath\xmlXPathPositionFunction`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L573) | `XMLPUBFUN void xmlXPathPositionFunction ( xmlXPathParserContext * ctxt , int nargs )` |
| [`document\xpath\xmlXPathRegisterAllFunctions`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L511) | `XMLPUBFUN void xmlXPathRegisterAllFunctions ( xmlXPathContext * ctxt )` |
| [`document\xpath\xmlXPathRegisterFunc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L412) | `XMLPUBFUN int xmlXPathRegisterFunc ( xmlXPathContext * ctxt , const xmlChar * name , xmlXPathFunction f )` |
| [`document\xpath\xmlXPathRegisterFuncLookup`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L321) | `XMLPUBFUN void xmlXPathRegisterFuncLookup ( xmlXPathContext * ctxt , xmlXPathFuncLookupFunc f , void * funcCtxt )` |
| [`document\xpath\xmlXPathRegisterFuncNS`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L416) | `XMLPUBFUN int xmlXPathRegisterFuncNS ( xmlXPathContext * ctxt , const xmlChar * name , const xmlChar * ns_uri , xmlXPathFunction f )` |
| [`document\xpath\xmlXPathRegisterNs`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L402) | `XMLPUBFUN int xmlXPathRegisterNs ( xmlXPathContext * ctxt , const xmlChar * prefix , const xmlChar * ns_uri )` |
| [`document\xpath\xmlXPathRegisterVariable`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L421) | `XMLPUBFUN int xmlXPathRegisterVariable ( xmlXPathContext * ctxt , const xmlChar * name , xmlXPathObject * value )` |
| [`document\xpath\xmlXPathRegisterVariableLookup`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L312) | `XMLPUBFUN void xmlXPathRegisterVariableLookup ( xmlXPathContext * ctxt , xmlXPathVariableLookupFunc f , void * data )` |
| [`document\xpath\xmlXPathRegisterVariableNS`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L425) | `XMLPUBFUN int xmlXPathRegisterVariableNS ( xmlXPathContext * ctxt , const xmlChar * name , const xmlChar * ns_uri , xmlXPathObject * value )` |
| [`document\xpath\xmlXPathRegisteredFuncsCleanup`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L437) | `XMLPUBFUN void xmlXPathRegisteredFuncsCleanup ( xmlXPathContext * ctxt )` |
| [`document\xpath\xmlXPathRegisteredNsCleanup`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L409) | `XMLPUBFUN void xmlXPathRegisteredNsCleanup ( xmlXPathContext * ctxt )` |
| [`document\xpath\xmlXPathRegisteredVariablesCleanup`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L446) | `XMLPUBFUN void xmlXPathRegisteredVariablesCleanup ( xmlXPathContext * ctxt )` |
| [`document\xpath\xmlXPathRoot`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L493) | `XMLPUBFUN void xmlXPathRoot ( xmlXPathParserContext * ctxt )` |
| [`document\xpath\xmlXPathRoundFunction`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L596) | `XMLPUBFUN void xmlXPathRoundFunction ( xmlXPathParserContext * ctxt , int nargs )` |
| [`document\xpath\xmlXPathStartsWithFunction`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L582) | `XMLPUBFUN void xmlXPathStartsWithFunction ( xmlXPathParserContext * ctxt , int nargs )` |
| [`document\xpath\xmlXPathStringEvalNumber`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L506) | `XMLPUBFUN double xmlXPathStringEvalNumber ( const xmlChar * str )` |
| [`document\xpath\xmlXPathStringFunction`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L578) | `XMLPUBFUN void xmlXPathStringFunction ( xmlXPathParserContext * ctxt , int nargs )` |
| [`document\xpath\xmlXPathStringLengthFunction`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L579) | `XMLPUBFUN void xmlXPathStringLengthFunction ( xmlXPathParserContext * ctxt , int nargs )` |
| [`document\xpath\xmlXPathSubValues`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L533) | `XMLPUBFUN void xmlXPathSubValues ( xmlXPathParserContext * ctxt )` |
| [`document\xpath\xmlXPathSubstringAfterFunction`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L585) | `XMLPUBFUN void xmlXPathSubstringAfterFunction ( xmlXPathParserContext * ctxt , int nargs )` |
| [`document\xpath\xmlXPathSubstringBeforeFunction`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L584) | `XMLPUBFUN void xmlXPathSubstringBeforeFunction ( xmlXPathParserContext * ctxt , int nargs )` |
| [`document\xpath\xmlXPathSubstringFunction`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L583) | `XMLPUBFUN void xmlXPathSubstringFunction ( xmlXPathParserContext * ctxt , int nargs )` |
| [`document\xpath\xmlXPathSumFunction`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L593) | `XMLPUBFUN void xmlXPathSumFunction ( xmlXPathParserContext * ctxt , int nargs )` |
| [`document\xpath\xmlXPathTrailing`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L393) | `XMLPUBFUN xmlNodeSet * xmlXPathTrailing ( xmlNodeSet * nodes1 , xmlNodeSet * nodes2 )` |
| [`document\xpath\xmlXPathTrailingSorted`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L387) | `XMLPUBFUN xmlNodeSet * xmlXPathTrailingSorted ( xmlNodeSet * nodes1 , xmlNodeSet * nodes2 )` |
| [`document\xpath\xmlXPathTranslateFunction`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L587) | `XMLPUBFUN void xmlXPathTranslateFunction ( xmlXPathParserContext * ctxt , int nargs )` |
| [`document\xpath\xmlXPathTrueFunction`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L589) | `XMLPUBFUN void xmlXPathTrueFunction ( xmlXPathParserContext * ctxt , int nargs )` |
| [`document\xpath\xmlXPathValueFlipSign`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L531) | `XMLPUBFUN void xmlXPathValueFlipSign ( xmlXPathParserContext * ctxt )` |
| [`document\xpath\xmlXPathValuePop`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L458) | `XMLPUBFUN xmlXPathObject * xmlXPathValuePop ( xmlXPathParserContext * ctxt )` |
| [`document\xpath\xmlXPathValuePush`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L460) | `XMLPUBFUN int xmlXPathValuePush ( xmlXPathParserContext * ctxt , xmlXPathObject * value )` |
| [`document\xpath\xmlXPathVariableLookup`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L439) | `XMLPUBFUN xmlXPathObject * xmlXPathVariableLookup ( xmlXPathContext * ctxt , const xmlChar * name )` |
| [`document\xpath\xmlXPathVariableLookupNS`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L442) | `XMLPUBFUN xmlXPathObject * xmlXPathVariableLookupNS ( xmlXPathContext * ctxt , const xmlChar * name , const xmlChar * ns_uri )` |
| [`document\xpath\xmlXPathWrapCString`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L470) | `XMLPUBFUN xmlXPathObject * xmlXPathWrapCString ( char * val )` |
| [`document\xpath\xmlXPathWrapExternal`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L526) | `XMLPUBFUN xmlXPathObject * xmlXPathWrapExternal ( void * val )` |
| [`document\xpath\xmlXPathWrapNodeSet`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L524) | `XMLPUBFUN xmlXPathObject * xmlXPathWrapNodeSet ( xmlNodeSet * val )` |
| [`document\xpath\xmlXPathWrapString`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L468) | `XMLPUBFUN xmlXPathObject * xmlXPathWrapString ( xmlChar * val )` |
| [`document\xpath\xmlXPatherror`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpathInternals.h#L329) | `XMLPUBFUN void xmlXPatherror ( xmlXPathParserContext * ctxt , const char * file , int line , int no )` |

[Все группы операторов](../operators.ru.md)
