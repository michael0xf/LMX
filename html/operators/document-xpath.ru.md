# Запросы XPath

Запросы XPath — библиотека libxml2.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xpath`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L125862) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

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

- [`document\xpath\xmlXPathCompile`](../../docs/core_catalog/bindings/document.lm2#L126785) — Скомпилировать выражение XPath.
- [`document\xpath\xmlXPathCompiledEval`](../../docs/core_catalog/bindings/document.lm2#L126200)
- [`document\xpath\xmlXPathCompiledEvalToBoolean`](../../docs/core_catalog/bindings/document.lm2#L126211)
- [`document\xpath\xmlXPathCtxtCompile`](../../docs/core_catalog/bindings/document.lm2#L126515)
- [`document\xpath\xmlXPathEval`](../../docs/core_catalog/bindings/document.lm2#L126801)
- [`document\xpath\xmlXPathEvalExpr`](../../docs/core_catalog/bindings/document.lm2#L126236)
- [`document\xpath\xmlXPathEvalExpression`](../../docs/core_catalog/bindings/document.lm2#L126812)
- [`document\xpath\xmlXPathEvalPredicate`](../../docs/core_catalog/bindings/document.lm2#L126499)
- [`document\xpath\xmlXPathEvaluatePredicateResult`](../../docs/core_catalog/bindings/document.lm2#L126504)
- [`document\xpath\xmlXPathFreeParserContext`](../../docs/core_catalog/bindings/document.lm2#L126246)
- [`document\xpath\xmlXPathNewParserContext`](../../docs/core_catalog/bindings/document.lm2#L126817) — Создать контекст парсера для выражения в указанном контексте XPath.
- [`document\xpath\xmlXPathNodeEval`](../../docs/core_catalog/bindings/document.lm2#L126638)
- [`document\xpath\xmlXPathParseNCName`](../../docs/core_catalog/bindings/document.lm2#L126266)
- [`document\xpath\xmlXPathParseName`](../../docs/core_catalog/bindings/document.lm2#L126271)
- [`document\xpath\xmlXPathStringEvalNumber`](../../docs/core_catalog/bindings/document.lm2#L126790)

<a id="purpose-nodes"></a>
## Наборы узлов и обход

Набор узлов хранит результаты выбора и поддерживает объединение, сравнение и обход. Преобразование набора в строку, число или boolean следует правилам XPath.

| Аргументы | Назначение и использование |
| --- | --- |
| `cur`, `ctxt`, `node`, `ctx` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `val`, `ns`, `nodes`, `obj`, `nodes1`, `nodes2`, `node1`, `node2` | Набор узлов, отдельный узел или два набора для сравнения/объединения. Namespace-узлы сохраняют связь с тем элементом, которому они принадлежат. |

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
## Значения, преобразования и функции

XPath работает с boolean, числами, строками и наборами узлов. Встроенные функции читают аргументы из контекста вычисления; функции Cast преобразуют уже полученные значения.

### Создание и преобразование значений

| Аргументы | Назначение и использование |
| --- | --- |
| `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `val`, `obj`, `doc` | Исходный scalar или XPath-объект для создания, преобразования, копирования или освобождения значения. |

- [`document\xpath\xmlXPathCastBooleanToNumber`](../../docs/core_catalog/bindings/document.lm2#L126949)
- [`document\xpath\xmlXPathCastBooleanToString`](../../docs/core_catalog/bindings/document.lm2#L125884)
- [`document\xpath\xmlXPathCastNumberToBoolean`](../../docs/core_catalog/bindings/document.lm2#L126938) — Преобразование в базовые типы.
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

### Строковые функции

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `ctxt`, `nargs` | Контекст вычисления XPath и число аргументов встроенной функции. Сами значения берутся со стека этого контекста. |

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

### Числа и логические функции

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `cur` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `ctxt`, `nargs` | Контекст вычисления XPath и число аргументов встроенной функции. Сами значения берутся со стека этого контекста. |
| `name`, `f`, `ns_uri`, `funcCtxt`, `output`, `depth` | Имя с namespace для функции/переменной, её значение или обработчик. Prefix регистрирует namespace, options настраивает контекст, output/depth задают диагностический вывод. |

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
## Контексты, пространства имён и переменные

Контекст хранит текущий узел, пространства имён, переменные и доступные функции. Внутренние операции со стеком обслуживают вычислитель; настройки контекста задают окружение пользовательского выражения.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `name`, `value`, `ns_uri`, `prefix`, `f`, `data`, `handler`, `error` | Имя с namespace для функции/переменной, её значение или обработчик. Prefix регистрирует namespace, options настраивает контекст, output/depth задают диагностический вывод. |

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

[Все группы операторов](../operators.ru.md)
