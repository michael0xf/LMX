# Запросы XPath

Запросы XPath — библиотека libxml2.

[Все группы операторов](../operators.ru.md)

Группа: `document\xpath`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

## Содержание

- [Компиляция и вычисление XPath](#purpose-expressions)
- [Наборы узлов и обход](#purpose-nodes)
- [Значения, преобразования и функции](#purpose-values)
- [Контексты, пространства имён и переменные](#purpose-context)

<a id="purpose-expressions"></a>
## Компиляция и вычисление XPath

XPath вычисляется относительно контекста документа и текущего узла. Выражение можно выполнить сразу либо скомпилировать для повторного использования; результат имеет собственный тип и время жизни.

- `document\xpath\xmlXPathCompile` — Скомпилировать выражение XPath.
- `document\xpath\xmlXPathCompiledEval`
- `document\xpath\xmlXPathCompiledEvalToBoolean`
- `document\xpath\xmlXPathCtxtCompile`
- `document\xpath\xmlXPathEval`
- `document\xpath\xmlXPathEvalExpr`
- `document\xpath\xmlXPathEvalExpression`
- `document\xpath\xmlXPathEvalPredicate`
- `document\xpath\xmlXPathEvaluatePredicateResult`
- `document\xpath\xmlXPathFreeParserContext`
- `document\xpath\xmlXPathNewParserContext` — Создать контекст парсера для выражения в указанном контексте XPath.
- `document\xpath\xmlXPathNodeEval`
- `document\xpath\xmlXPathParseNCName`
- `document\xpath\xmlXPathParseName`
- `document\xpath\xmlXPathStringEvalNumber`

<a id="purpose-nodes"></a>
## Наборы узлов и обход

Набор узлов хранит результаты выбора и поддерживает объединение, сравнение и обход. Преобразование набора в строку, число или boolean следует правилам XPath.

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
## Значения, преобразования и функции

XPath работает с boolean, числами, строками и наборами узлов. Встроенные функции читают аргументы из контекста вычисления; функции Cast преобразуют уже полученные значения.

### Создание и преобразование значений

- `document\xpath\xmlXPathCastBooleanToNumber`
- `document\xpath\xmlXPathCastBooleanToString`
- `document\xpath\xmlXPathCastNumberToBoolean` — Преобразование в базовые типы.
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

### Строковые функции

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

### Числа и логические функции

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
## Контексты, пространства имён и переменные

Контекст хранит текущий узел, пространства имён, переменные и доступные функции. Внутренние операции со стеком обслуживают вычислитель; настройки контекста задают окружение пользовательского выражения.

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

[Все группы операторов](../operators.ru.md)
