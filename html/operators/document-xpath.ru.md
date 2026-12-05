# Запросы XPath

Запросы XPath — библиотека libxml2.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `ctx`, `node` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `str`, `comp`, `res`, `node` | Текст выражения или скомпилированная форма и место результата. Node/here/origin задают узлы контекста XPath/XPointer. |

- [`document\xpath\xmlXPathCompile`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27828) — Скомпилировать выражение XPath.
- [`document\xpath\xmlXPathCompiledEval`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27840)
- [`document\xpath\xmlXPathCompiledEvalToBoolean`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27853)
- [`document\xpath\xmlXPathCtxtCompile`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27956)
- [`document\xpath\xmlXPathEval`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28071)
- [`document\xpath\xmlXPathEvalExpr`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28084)
- [`document\xpath\xmlXPathEvalExpression`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28096)
- [`document\xpath\xmlXPathEvalPredicate`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28109)
- [`document\xpath\xmlXPathEvaluatePredicateResult`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28122)
- [`document\xpath\xmlXPathFreeParserContext`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28221)
- [`document\xpath\xmlXPathNewParserContext`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28485) — Создать контекст парсера для выражения в указанном контексте XPath.
- [`document\xpath\xmlXPathNodeEval`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28691)
- [`document\xpath\xmlXPathParseNCName`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28973)
- [`document\xpath\xmlXPathParseName`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28985)
- [`document\xpath\xmlXPathStringEvalNumber`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29283)

<a id="purpose-nodes"></a>
## Наборы узлов и обход

Набор узлов хранит результаты выбора и поддерживает объединение, сравнение и обход. Преобразование набора в строку, число или boolean следует правилам XPath.

| Аргументы | Назначение и использование |
| --- | --- |
| `cur`, `ctxt`, `node`, `ctx` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `val`, `ns`, `nodes`, `obj`, `nodes1`, `nodes2`, `node1`, `node2` | Набор узлов, отдельный узел или два набора для сравнения/объединения. Namespace-узлы сохраняют связь с тем элементом, которому они принадлежат. |

- [`document\xpath\xmlXPathCastNodeSetToBoolean`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27656)
- [`document\xpath\xmlXPathCastNodeSetToNumber`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27668)
- [`document\xpath\xmlXPathCastNodeSetToString`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27680)
- [`document\xpath\xmlXPathCastNodeToNumber`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27692)
- [`document\xpath\xmlXPathCastNodeToString`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27704)
- [`document\xpath\xmlXPathCmpNodes`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27801)
- [`document\xpath\xmlXPathFreeNodeSet`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28185)
- [`document\xpath\xmlXPathFreeNodeSetList`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28197)
- [`document\xpath\xmlXPathHasSameNodes`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28260)
- [`document\xpath\xmlXPathIsNodeType`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28299)
- [`document\xpath\xmlXPathNewNodeSet`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28461)
- [`document\xpath\xmlXPathNewNodeSetList`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28473)
- [`document\xpath\xmlXPathNextAncestor`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28522)
- [`document\xpath\xmlXPathNextAncestorOrSelf`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28535)
- [`document\xpath\xmlXPathNextAttribute`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28548)
- [`document\xpath\xmlXPathNextChild`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28561)
- [`document\xpath\xmlXPathNextDescendant`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28574)
- [`document\xpath\xmlXPathNextDescendantOrSelf`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28587)
- [`document\xpath\xmlXPathNextFollowing`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28600)
- [`document\xpath\xmlXPathNextFollowingSibling`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28613)
- [`document\xpath\xmlXPathNextNamespace`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28626)
- [`document\xpath\xmlXPathNextParent`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28639)
- [`document\xpath\xmlXPathNextPreceding`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28652)
- [`document\xpath\xmlXPathNextPrecedingSibling`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28665)
- [`document\xpath\xmlXPathNextSelf`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28678)
- [`document\xpath\xmlXPathNodeLeading`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28705)
- [`document\xpath\xmlXPathNodeLeadingSorted`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28718)
- [`document\xpath\xmlXPathNodeSetAdd`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28731)
- [`document\xpath\xmlXPathNodeSetAddNs`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28744)
- [`document\xpath\xmlXPathNodeSetAddUnique`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28758)
- [`document\xpath\xmlXPathNodeSetContains`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28771)
- [`document\xpath\xmlXPathNodeSetCreate`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28784)
- [`document\xpath\xmlXPathNodeSetDel`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28796)
- [`document\xpath\xmlXPathNodeSetFreeNs`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28809)
- [`document\xpath\xmlXPathNodeSetMerge`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28821)
- [`document\xpath\xmlXPathNodeSetRemove`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28834)
- [`document\xpath\xmlXPathNodeSetSort`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28847)
- [`document\xpath\xmlXPathNodeTrailing`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28859)
- [`document\xpath\xmlXPathNodeTrailingSorted`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28872)
- [`document\xpath\xmlXPathPopNodeSet`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29021)
- [`document\xpath\xmlXPathRoot`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29218)
- [`document\xpath\xmlXPathSetContextNode`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29243)
- [`document\xpath\xmlXPathWrapNodeSet`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29525)

<a id="purpose-values"></a>
## Значения, преобразования и функции

XPath работает с boolean, числами, строками и наборами узлов. Встроенные функции читают аргументы из контекста вычисления; функции Cast преобразуют уже полученные значения.

### Создание и преобразование значений

| Аргументы | Назначение и использование |
| --- | --- |
| `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `val`, `obj`, `doc` | Исходный scalar или XPath-объект для создания, преобразования, копирования или освобождения значения. |

- [`document\xpath\xmlXPathCastBooleanToNumber`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12225)
- [`document\xpath\xmlXPathCastBooleanToString`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27644)
- [`document\xpath\xmlXPathCastNumberToBoolean`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12233) — Преобразование в базовые типы.
- [`document\xpath\xmlXPathCastNumberToString`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27716)
- [`document\xpath\xmlXPathCastStringToBoolean`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27728)
- [`document\xpath\xmlXPathCastStringToNumber`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27740)
- [`document\xpath\xmlXPathCastToBoolean`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27752)
- [`document\xpath\xmlXPathCastToNumber`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27764)
- [`document\xpath\xmlXPathCastToString`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27776)
- [`document\xpath\xmlXPathConvertBoolean`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27907)
- [`document\xpath\xmlXPathConvertNumber`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27919)
- [`document\xpath\xmlXPathConvertString`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27931)
- [`document\xpath\xmlXPathFreeObject`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28209)
- [`document\xpath\xmlXPathNewBoolean`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28413)
- [`document\xpath\xmlXPathNewCString`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28425)
- [`document\xpath\xmlXPathNewContext`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28437)
- [`document\xpath\xmlXPathNewFloat`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28449)
- [`document\xpath\xmlXPathNewString`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28498)
- [`document\xpath\xmlXPathNewValueTree`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28510)
- [`document\xpath\xmlXPathObjectCopy`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28949)
- [`document\xpath\xmlXPathWrapCString`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29501)
- [`document\xpath\xmlXPathWrapExternal`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29513)
- [`document\xpath\xmlXPathWrapString`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29537)

### Строковые функции

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `ctxt`, `nargs` | Контекст вычисления XPath и число аргументов встроенной функции. Сами значения берутся со стека этого контекста. |

- [`document\xpath\xmlXPathConcatFunction`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27866)
- [`document\xpath\xmlXPathContainsFunction`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27879)
- [`document\xpath\xmlXPathNormalizeFunction`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28885)
- [`document\xpath\xmlXPathPopString`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29045)
- [`document\xpath\xmlXPathStartsWithFunction`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29270)
- [`document\xpath\xmlXPathStringFunction`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29295)
- [`document\xpath\xmlXPathStringLengthFunction`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29308)
- [`document\xpath\xmlXPathSubstringAfterFunction`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29333)
- [`document\xpath\xmlXPathSubstringBeforeFunction`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29346)
- [`document\xpath\xmlXPathSubstringFunction`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29359)
- [`document\xpath\xmlXPathTranslateFunction`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29411)

### Числа и логические функции

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `cur` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `ctxt`, `nargs` | Контекст вычисления XPath и число аргументов встроенной функции. Сами значения берутся со стека этого контекста. |
| `name`, `f`, `ns_uri`, `funcCtxt`, `output`, `depth` | Имя с namespace для функции/переменной, её значение или обработчик. Prefix регистрирует namespace, options настраивает контекст, output/depth задают диагностический вывод. |

- [`document\xpath\xmlXPathBooleanFunction`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27631)
- [`document\xpath\xmlXPathCeilingFunction`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27788)
- [`document\xpath\xmlXPathCountFunction`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27943)
- [`document\xpath\xmlXPathDebugDumpObject`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27983)
- [`document\xpath\xmlXPathFalseFunction`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28135)
- [`document\xpath\xmlXPathFloorFunction`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28148)
- [`document\xpath\xmlXPathFunctionLookup`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28233)
- [`document\xpath\xmlXPathFunctionLookupNS`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28246)
- [`document\xpath\xmlXPathIdFunction`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28273)
- [`document\xpath\xmlXPathLangFunction`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28311)
- [`document\xpath\xmlXPathLastFunction`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28324)
- [`document\xpath\xmlXPathLocalNameFunction`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28363)
- [`document\xpath\xmlXPathNamespaceURIFunction`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28400)
- [`document\xpath\xmlXPathNotFunction`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28910)
- [`document\xpath\xmlXPathNumberFunction`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28936)
- [`document\xpath\xmlXPathPopBoolean`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28997)
- [`document\xpath\xmlXPathPopExternal`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29009)
- [`document\xpath\xmlXPathPopNumber`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29033)
- [`document\xpath\xmlXPathPositionFunction`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29057)
- [`document\xpath\xmlXPathRegisterAllFunctions`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29070)
- [`document\xpath\xmlXPathRegisterFunc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29082)
- [`document\xpath\xmlXPathRegisterFuncLookup`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29096)
- [`document\xpath\xmlXPathRegisterFuncNS`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29110)
- [`document\xpath\xmlXPathRegisteredFuncsCleanup`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29182)
- [`document\xpath\xmlXPathRoundFunction`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29230)
- [`document\xpath\xmlXPathSumFunction`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29372)
- [`document\xpath\xmlXPathTrueFunction`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29424)
- [`document\xpath\xmlXPathValuePop`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29449)

<a id="purpose-context"></a>
## Контексты, пространства имён и переменные

Контекст хранит текущий узел, пространства имён, переменные и доступные функции. Внутренние операции со стеком обслуживают вычислитель; настройки контекста задают окружение пользовательского выражения.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `name`, `value`, `ns_uri`, `prefix`, `f`, `data`, `handler`, `error` | Имя с namespace для функции/переменной, её значение или обработчик. Prefix регистрирует namespace, options настраивает контекст, output/depth задают диагностический вывод. |

- [`document\xpath\xmlXPathAddValues`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27619)
- [`document\xpath\xmlXPathCompareValues`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27814)
- [`document\xpath\xmlXPathContextSetCache`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27892)
- [`document\xpath\xmlXPathDebugDumpCompExpr`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27969)
- [`document\xpath\xmlXPathDifference`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27997)
- [`document\xpath\xmlXPathDistinct`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28010)
- [`document\xpath\xmlXPathDistinctSorted`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28022)
- [`document\xpath\xmlXPathDivValues`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28034)
- [`document\xpath\xmlXPathEqualValues`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28046)
- [`document\xpath\xmlXPathErr`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28058)
- [`document\xpath\xmlXPathFreeCompExpr`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28161)
- [`document\xpath\xmlXPathFreeContext`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28173)
- [`document\xpath\xmlXPathInit`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12241)
- [`document\xpath\xmlXPathIntersection`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28286)
- [`document\xpath\xmlXPathIsInf`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12246)
- [`document\xpath\xmlXPathIsNaN`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12254)
- [`document\xpath\xmlXPathLeading`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28337)
- [`document\xpath\xmlXPathLeadingSorted`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28350)
- [`document\xpath\xmlXPathModValues`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28376)
- [`document\xpath\xmlXPathMultValues`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28388)
- [`document\xpath\xmlXPathNotEqualValues`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28898)
- [`document\xpath\xmlXPathNsLookup`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28923)
- [`document\xpath\xmlXPathOrderDocElems`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L28961)
- [`document\xpath\xmlXPathRegisterNs`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29125)
- [`document\xpath\xmlXPathRegisterVariable`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29139)
- [`document\xpath\xmlXPathRegisterVariableLookup`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29153)
- [`document\xpath\xmlXPathRegisterVariableNS`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29167)
- [`document\xpath\xmlXPathRegisteredNsCleanup`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29194)
- [`document\xpath\xmlXPathRegisteredVariablesCleanup`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29206)
- [`document\xpath\xmlXPathSetErrorHandler`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29256)
- [`document\xpath\xmlXPathSubValues`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29321)
- [`document\xpath\xmlXPathTrailing`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29385)
- [`document\xpath\xmlXPathTrailingSorted`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29398)
- [`document\xpath\xmlXPathValueFlipSign`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29437)
- [`document\xpath\xmlXPathValuePush`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29461)
- [`document\xpath\xmlXPathVariableLookup`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29474)
- [`document\xpath\xmlXPathVariableLookupNS`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29487)
- [`document\xpath\xmlXPatherror`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29549)

[Все группы операторов](../operators.ru.md)
