# Запросы XPath

Запросы XPath — библиотека libxml2.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xpath`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L139690) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

## Содержание

- [Компиляция и вычисление XPath](#purpose-expressions)
- [Наборы узлов и обход](#purpose-nodes)
- [Значения, преобразования и функции](#purpose-values)
- [Контексты, пространства имён и переменные](#purpose-context)

<a id="purpose-expressions"></a>
## Компиляция и вычисление XPath

XPath вычисляется относительно контекста документа и текущего узла. Выражение можно выполнить сразу либо скомпилировать для повторного использования; результат имеет собственный тип и время жизни.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `ctx`, `node` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `str`, `comp`, `res`, `node` | Текст выражения или скомпилированная форма и место результата. Node/here/origin задают узлы контекста XPath/XPointer. |

- [`document\xpath\xmlXPathCompile`](../../docs/core_catalog/bindings/document.lm2#L142399) — Скомпилировать выражение XPath.
- [`document\xpath\xmlXPathCompiledEval`](../../docs/core_catalog/bindings/document.lm2#L142400)
- [`document\xpath\xmlXPathCompiledEvalToBoolean`](../../docs/core_catalog/bindings/document.lm2#L142401)
- [`document\xpath\xmlXPathCtxtCompile`](../../docs/core_catalog/bindings/document.lm2#L142409)
- [`document\xpath\xmlXPathEval`](../../docs/core_catalog/bindings/document.lm2#L142418)
- [`document\xpath\xmlXPathEvalExpr`](../../docs/core_catalog/bindings/document.lm2#L142419)
- [`document\xpath\xmlXPathEvalExpression`](../../docs/core_catalog/bindings/document.lm2#L142420)
- [`document\xpath\xmlXPathEvalPredicate`](../../docs/core_catalog/bindings/document.lm2#L142421)
- [`document\xpath\xmlXPathEvaluatePredicateResult`](../../docs/core_catalog/bindings/document.lm2#L142422)
- [`document\xpath\xmlXPathFreeParserContext`](../../docs/core_catalog/bindings/document.lm2#L142430)
- [`document\xpath\xmlXPathNewParserContext`](../../docs/core_catalog/bindings/document.lm2#L142454) — Создать контекст парсера для выражения в указанном контексте XPath.
- [`document\xpath\xmlXPathNodeEval`](../../docs/core_catalog/bindings/document.lm2#L142470)
- [`document\xpath\xmlXPathParseNCName`](../../docs/core_catalog/bindings/document.lm2#L142492)
- [`document\xpath\xmlXPathParseName`](../../docs/core_catalog/bindings/document.lm2#L142493)
- [`document\xpath\xmlXPathStringEvalNumber`](../../docs/core_catalog/bindings/document.lm2#L142516)

<a id="purpose-nodes"></a>
## Наборы узлов и обход

Набор узлов хранит результаты выбора и поддерживает объединение, сравнение и обход. Преобразование набора в строку, число или boolean следует правилам XPath.

| Аргументы | Назначение и использование |
| --- | --- |
| `cur`, `ctxt`, `node`, `ctx` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `val`, `ns`, `nodes`, `obj`, `nodes1`, `nodes2`, `node1`, `node2` | Набор узлов, отдельный узел или два набора для сравнения/объединения. Namespace-узлы сохраняют связь с тем элементом, которому они принадлежат. |

- [`document\xpath\xmlXPathCastNodeSetToBoolean`](../../docs/core_catalog/bindings/document.lm2#L142384)
- [`document\xpath\xmlXPathCastNodeSetToNumber`](../../docs/core_catalog/bindings/document.lm2#L142385)
- [`document\xpath\xmlXPathCastNodeSetToString`](../../docs/core_catalog/bindings/document.lm2#L142386)
- [`document\xpath\xmlXPathCastNodeToNumber`](../../docs/core_catalog/bindings/document.lm2#L142387)
- [`document\xpath\xmlXPathCastNodeToString`](../../docs/core_catalog/bindings/document.lm2#L142388)
- [`document\xpath\xmlXPathCmpNodes`](../../docs/core_catalog/bindings/document.lm2#L142397)
- [`document\xpath\xmlXPathFreeNodeSet`](../../docs/core_catalog/bindings/document.lm2#L142427)
- [`document\xpath\xmlXPathFreeNodeSetList`](../../docs/core_catalog/bindings/document.lm2#L142428)
- [`document\xpath\xmlXPathHasSameNodes`](../../docs/core_catalog/bindings/document.lm2#L142433)
- [`document\xpath\xmlXPathIsNodeType`](../../docs/core_catalog/bindings/document.lm2#L142439)
- [`document\xpath\xmlXPathNewNodeSet`](../../docs/core_catalog/bindings/document.lm2#L142452)
- [`document\xpath\xmlXPathNewNodeSetList`](../../docs/core_catalog/bindings/document.lm2#L142453)
- [`document\xpath\xmlXPathNextAncestor`](../../docs/core_catalog/bindings/document.lm2#L142457)
- [`document\xpath\xmlXPathNextAncestorOrSelf`](../../docs/core_catalog/bindings/document.lm2#L142458)
- [`document\xpath\xmlXPathNextAttribute`](../../docs/core_catalog/bindings/document.lm2#L142459)
- [`document\xpath\xmlXPathNextChild`](../../docs/core_catalog/bindings/document.lm2#L142460)
- [`document\xpath\xmlXPathNextDescendant`](../../docs/core_catalog/bindings/document.lm2#L142461)
- [`document\xpath\xmlXPathNextDescendantOrSelf`](../../docs/core_catalog/bindings/document.lm2#L142462)
- [`document\xpath\xmlXPathNextFollowing`](../../docs/core_catalog/bindings/document.lm2#L142463)
- [`document\xpath\xmlXPathNextFollowingSibling`](../../docs/core_catalog/bindings/document.lm2#L142464)
- [`document\xpath\xmlXPathNextNamespace`](../../docs/core_catalog/bindings/document.lm2#L142465)
- [`document\xpath\xmlXPathNextParent`](../../docs/core_catalog/bindings/document.lm2#L142466)
- [`document\xpath\xmlXPathNextPreceding`](../../docs/core_catalog/bindings/document.lm2#L142467)
- [`document\xpath\xmlXPathNextPrecedingSibling`](../../docs/core_catalog/bindings/document.lm2#L142468)
- [`document\xpath\xmlXPathNextSelf`](../../docs/core_catalog/bindings/document.lm2#L142469)
- [`document\xpath\xmlXPathNodeLeading`](../../docs/core_catalog/bindings/document.lm2#L142471)
- [`document\xpath\xmlXPathNodeLeadingSorted`](../../docs/core_catalog/bindings/document.lm2#L142472)
- [`document\xpath\xmlXPathNodeSetAdd`](../../docs/core_catalog/bindings/document.lm2#L142473)
- [`document\xpath\xmlXPathNodeSetAddNs`](../../docs/core_catalog/bindings/document.lm2#L142474)
- [`document\xpath\xmlXPathNodeSetAddUnique`](../../docs/core_catalog/bindings/document.lm2#L142475)
- [`document\xpath\xmlXPathNodeSetContains`](../../docs/core_catalog/bindings/document.lm2#L142476)
- [`document\xpath\xmlXPathNodeSetCreate`](../../docs/core_catalog/bindings/document.lm2#L142477)
- [`document\xpath\xmlXPathNodeSetDel`](../../docs/core_catalog/bindings/document.lm2#L142478)
- [`document\xpath\xmlXPathNodeSetFreeNs`](../../docs/core_catalog/bindings/document.lm2#L142479)
- [`document\xpath\xmlXPathNodeSetMerge`](../../docs/core_catalog/bindings/document.lm2#L142480)
- [`document\xpath\xmlXPathNodeSetRemove`](../../docs/core_catalog/bindings/document.lm2#L142481)
- [`document\xpath\xmlXPathNodeSetSort`](../../docs/core_catalog/bindings/document.lm2#L142482)
- [`document\xpath\xmlXPathNodeTrailing`](../../docs/core_catalog/bindings/document.lm2#L142483)
- [`document\xpath\xmlXPathNodeTrailingSorted`](../../docs/core_catalog/bindings/document.lm2#L142484)
- [`document\xpath\xmlXPathPopNodeSet`](../../docs/core_catalog/bindings/document.lm2#L142496)
- [`document\xpath\xmlXPathRoot`](../../docs/core_catalog/bindings/document.lm2#L142511)
- [`document\xpath\xmlXPathSetContextNode`](../../docs/core_catalog/bindings/document.lm2#L142513)
- [`document\xpath\xmlXPathWrapNodeSet`](../../docs/core_catalog/bindings/document.lm2#L142535)

<a id="purpose-values"></a>
## Значения, преобразования и функции

XPath работает с boolean, числами, строками и наборами узлов. Встроенные функции читают аргументы из контекста вычисления; функции Cast преобразуют уже полученные значения.

### Создание и преобразование значений

| Аргументы | Назначение и использование |
| --- | --- |
| `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `val`, `obj`, `doc` | Исходный scalar или XPath-объект для создания, преобразования, копирования или освобождения значения. |

- [`document\xpath\xmlXPathCastBooleanToNumber`](../../docs/core_catalog/bindings/document.lm2#L142382)
- [`document\xpath\xmlXPathCastBooleanToString`](../../docs/core_catalog/bindings/document.lm2#L142383)
- [`document\xpath\xmlXPathCastNumberToBoolean`](../../docs/core_catalog/bindings/document.lm2#L142389) — Преобразование в базовые типы.
- [`document\xpath\xmlXPathCastNumberToString`](../../docs/core_catalog/bindings/document.lm2#L142390)
- [`document\xpath\xmlXPathCastStringToBoolean`](../../docs/core_catalog/bindings/document.lm2#L142391)
- [`document\xpath\xmlXPathCastStringToNumber`](../../docs/core_catalog/bindings/document.lm2#L142392)
- [`document\xpath\xmlXPathCastToBoolean`](../../docs/core_catalog/bindings/document.lm2#L142393)
- [`document\xpath\xmlXPathCastToNumber`](../../docs/core_catalog/bindings/document.lm2#L142394)
- [`document\xpath\xmlXPathCastToString`](../../docs/core_catalog/bindings/document.lm2#L142395)
- [`document\xpath\xmlXPathConvertBoolean`](../../docs/core_catalog/bindings/document.lm2#L142405)
- [`document\xpath\xmlXPathConvertNumber`](../../docs/core_catalog/bindings/document.lm2#L142406)
- [`document\xpath\xmlXPathConvertString`](../../docs/core_catalog/bindings/document.lm2#L142407)
- [`document\xpath\xmlXPathFreeObject`](../../docs/core_catalog/bindings/document.lm2#L142429)
- [`document\xpath\xmlXPathNewBoolean`](../../docs/core_catalog/bindings/document.lm2#L142448)
- [`document\xpath\xmlXPathNewCString`](../../docs/core_catalog/bindings/document.lm2#L142449)
- [`document\xpath\xmlXPathNewContext`](../../docs/core_catalog/bindings/document.lm2#L142450)
- [`document\xpath\xmlXPathNewFloat`](../../docs/core_catalog/bindings/document.lm2#L142451)
- [`document\xpath\xmlXPathNewString`](../../docs/core_catalog/bindings/document.lm2#L142455)
- [`document\xpath\xmlXPathNewValueTree`](../../docs/core_catalog/bindings/document.lm2#L142456)
- [`document\xpath\xmlXPathObjectCopy`](../../docs/core_catalog/bindings/document.lm2#L142490)
- [`document\xpath\xmlXPathWrapCString`](../../docs/core_catalog/bindings/document.lm2#L142533)
- [`document\xpath\xmlXPathWrapExternal`](../../docs/core_catalog/bindings/document.lm2#L142534)
- [`document\xpath\xmlXPathWrapString`](../../docs/core_catalog/bindings/document.lm2#L142536)

### Строковые функции

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `ctxt`, `nargs` | Контекст вычисления XPath и число аргументов встроенной функции. Сами значения берутся со стека этого контекста. |

- [`document\xpath\xmlXPathConcatFunction`](../../docs/core_catalog/bindings/document.lm2#L142402)
- [`document\xpath\xmlXPathContainsFunction`](../../docs/core_catalog/bindings/document.lm2#L142403)
- [`document\xpath\xmlXPathNormalizeFunction`](../../docs/core_catalog/bindings/document.lm2#L142485)
- [`document\xpath\xmlXPathPopString`](../../docs/core_catalog/bindings/document.lm2#L142498)
- [`document\xpath\xmlXPathStartsWithFunction`](../../docs/core_catalog/bindings/document.lm2#L142515)
- [`document\xpath\xmlXPathStringFunction`](../../docs/core_catalog/bindings/document.lm2#L142517)
- [`document\xpath\xmlXPathStringLengthFunction`](../../docs/core_catalog/bindings/document.lm2#L142518)
- [`document\xpath\xmlXPathSubstringAfterFunction`](../../docs/core_catalog/bindings/document.lm2#L142520)
- [`document\xpath\xmlXPathSubstringBeforeFunction`](../../docs/core_catalog/bindings/document.lm2#L142521)
- [`document\xpath\xmlXPathSubstringFunction`](../../docs/core_catalog/bindings/document.lm2#L142522)
- [`document\xpath\xmlXPathTranslateFunction`](../../docs/core_catalog/bindings/document.lm2#L142526)

### Числа и логические функции

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `cur` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `ctxt`, `nargs` | Контекст вычисления XPath и число аргументов встроенной функции. Сами значения берутся со стека этого контекста. |
| `name`, `f`, `ns_uri`, `funcCtxt`, `output`, `depth` | Имя с namespace для функции/переменной, её значение или обработчик. Prefix регистрирует namespace, options настраивает контекст, output/depth задают диагностический вывод. |

- [`document\xpath\xmlXPathBooleanFunction`](../../docs/core_catalog/bindings/document.lm2#L142381)
- [`document\xpath\xmlXPathCeilingFunction`](../../docs/core_catalog/bindings/document.lm2#L142396)
- [`document\xpath\xmlXPathCountFunction`](../../docs/core_catalog/bindings/document.lm2#L142408)
- [`document\xpath\xmlXPathDebugDumpObject`](../../docs/core_catalog/bindings/document.lm2#L142411)
- [`document\xpath\xmlXPathFalseFunction`](../../docs/core_catalog/bindings/document.lm2#L142423)
- [`document\xpath\xmlXPathFloorFunction`](../../docs/core_catalog/bindings/document.lm2#L142424)
- [`document\xpath\xmlXPathFunctionLookup`](../../docs/core_catalog/bindings/document.lm2#L142431)
- [`document\xpath\xmlXPathFunctionLookupNS`](../../docs/core_catalog/bindings/document.lm2#L142432)
- [`document\xpath\xmlXPathIdFunction`](../../docs/core_catalog/bindings/document.lm2#L142434)
- [`document\xpath\xmlXPathLangFunction`](../../docs/core_catalog/bindings/document.lm2#L142440)
- [`document\xpath\xmlXPathLastFunction`](../../docs/core_catalog/bindings/document.lm2#L142441)
- [`document\xpath\xmlXPathLocalNameFunction`](../../docs/core_catalog/bindings/document.lm2#L142444)
- [`document\xpath\xmlXPathNamespaceURIFunction`](../../docs/core_catalog/bindings/document.lm2#L142447)
- [`document\xpath\xmlXPathNotFunction`](../../docs/core_catalog/bindings/document.lm2#L142487)
- [`document\xpath\xmlXPathNumberFunction`](../../docs/core_catalog/bindings/document.lm2#L142489)
- [`document\xpath\xmlXPathPopBoolean`](../../docs/core_catalog/bindings/document.lm2#L142494)
- [`document\xpath\xmlXPathPopExternal`](../../docs/core_catalog/bindings/document.lm2#L142495)
- [`document\xpath\xmlXPathPopNumber`](../../docs/core_catalog/bindings/document.lm2#L142497)
- [`document\xpath\xmlXPathPositionFunction`](../../docs/core_catalog/bindings/document.lm2#L142499)
- [`document\xpath\xmlXPathRegisterAllFunctions`](../../docs/core_catalog/bindings/document.lm2#L142500)
- [`document\xpath\xmlXPathRegisterFunc`](../../docs/core_catalog/bindings/document.lm2#L142501)
- [`document\xpath\xmlXPathRegisterFuncLookup`](../../docs/core_catalog/bindings/document.lm2#L142502)
- [`document\xpath\xmlXPathRegisterFuncNS`](../../docs/core_catalog/bindings/document.lm2#L142503)
- [`document\xpath\xmlXPathRegisteredFuncsCleanup`](../../docs/core_catalog/bindings/document.lm2#L142508)
- [`document\xpath\xmlXPathRoundFunction`](../../docs/core_catalog/bindings/document.lm2#L142512)
- [`document\xpath\xmlXPathSumFunction`](../../docs/core_catalog/bindings/document.lm2#L142523)
- [`document\xpath\xmlXPathTrueFunction`](../../docs/core_catalog/bindings/document.lm2#L142527)
- [`document\xpath\xmlXPathValuePop`](../../docs/core_catalog/bindings/document.lm2#L142529)

<a id="purpose-context"></a>
## Контексты, пространства имён и переменные

Контекст хранит текущий узел, пространства имён, переменные и доступные функции. Внутренние операции со стеком обслуживают вычислитель; настройки контекста задают окружение пользовательского выражения.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `name`, `value`, `ns_uri`, `prefix`, `f`, `data`, `handler`, `error` | Имя с namespace для функции/переменной, её значение или обработчик. Prefix регистрирует namespace, options настраивает контекст, output/depth задают диагностический вывод. |

- [`document\xpath\xmlXPathAddValues`](../../docs/core_catalog/bindings/document.lm2#L142380)
- [`document\xpath\xmlXPathCompareValues`](../../docs/core_catalog/bindings/document.lm2#L142398)
- [`document\xpath\xmlXPathContextSetCache`](../../docs/core_catalog/bindings/document.lm2#L142404)
- [`document\xpath\xmlXPathDebugDumpCompExpr`](../../docs/core_catalog/bindings/document.lm2#L142410)
- [`document\xpath\xmlXPathDifference`](../../docs/core_catalog/bindings/document.lm2#L142412)
- [`document\xpath\xmlXPathDistinct`](../../docs/core_catalog/bindings/document.lm2#L142413)
- [`document\xpath\xmlXPathDistinctSorted`](../../docs/core_catalog/bindings/document.lm2#L142414)
- [`document\xpath\xmlXPathDivValues`](../../docs/core_catalog/bindings/document.lm2#L142415)
- [`document\xpath\xmlXPathEqualValues`](../../docs/core_catalog/bindings/document.lm2#L142416)
- [`document\xpath\xmlXPathErr`](../../docs/core_catalog/bindings/document.lm2#L142417)
- [`document\xpath\xmlXPathFreeCompExpr`](../../docs/core_catalog/bindings/document.lm2#L142425)
- [`document\xpath\xmlXPathFreeContext`](../../docs/core_catalog/bindings/document.lm2#L142426)
- [`document\xpath\xmlXPathInit`](../../docs/core_catalog/bindings/document.lm2#L142435)
- [`document\xpath\xmlXPathIntersection`](../../docs/core_catalog/bindings/document.lm2#L142436)
- [`document\xpath\xmlXPathIsInf`](../../docs/core_catalog/bindings/document.lm2#L142437)
- [`document\xpath\xmlXPathIsNaN`](../../docs/core_catalog/bindings/document.lm2#L142438)
- [`document\xpath\xmlXPathLeading`](../../docs/core_catalog/bindings/document.lm2#L142442)
- [`document\xpath\xmlXPathLeadingSorted`](../../docs/core_catalog/bindings/document.lm2#L142443)
- [`document\xpath\xmlXPathModValues`](../../docs/core_catalog/bindings/document.lm2#L142445)
- [`document\xpath\xmlXPathMultValues`](../../docs/core_catalog/bindings/document.lm2#L142446)
- [`document\xpath\xmlXPathNotEqualValues`](../../docs/core_catalog/bindings/document.lm2#L142486)
- [`document\xpath\xmlXPathNsLookup`](../../docs/core_catalog/bindings/document.lm2#L142488)
- [`document\xpath\xmlXPathOrderDocElems`](../../docs/core_catalog/bindings/document.lm2#L142491)
- [`document\xpath\xmlXPathRegisterNs`](../../docs/core_catalog/bindings/document.lm2#L142504)
- [`document\xpath\xmlXPathRegisterVariable`](../../docs/core_catalog/bindings/document.lm2#L142505)
- [`document\xpath\xmlXPathRegisterVariableLookup`](../../docs/core_catalog/bindings/document.lm2#L142506)
- [`document\xpath\xmlXPathRegisterVariableNS`](../../docs/core_catalog/bindings/document.lm2#L142507)
- [`document\xpath\xmlXPathRegisteredNsCleanup`](../../docs/core_catalog/bindings/document.lm2#L142509)
- [`document\xpath\xmlXPathRegisteredVariablesCleanup`](../../docs/core_catalog/bindings/document.lm2#L142510)
- [`document\xpath\xmlXPathSetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L142514)
- [`document\xpath\xmlXPathSubValues`](../../docs/core_catalog/bindings/document.lm2#L142519)
- [`document\xpath\xmlXPathTrailing`](../../docs/core_catalog/bindings/document.lm2#L142524)
- [`document\xpath\xmlXPathTrailingSorted`](../../docs/core_catalog/bindings/document.lm2#L142525)
- [`document\xpath\xmlXPathValueFlipSign`](../../docs/core_catalog/bindings/document.lm2#L142528)
- [`document\xpath\xmlXPathValuePush`](../../docs/core_catalog/bindings/document.lm2#L142530)
- [`document\xpath\xmlXPathVariableLookup`](../../docs/core_catalog/bindings/document.lm2#L142531)
- [`document\xpath\xmlXPathVariableLookupNS`](../../docs/core_catalog/bindings/document.lm2#L142532)
- [`document\xpath\xmlXPatherror`](../../docs/core_catalog/bindings/document.lm2#L142537)

[Все группы операторов](../operators.ru.md)
