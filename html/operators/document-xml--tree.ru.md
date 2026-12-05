# Узлы, атрибуты и дерево

Узлы, атрибуты и дерево — библиотеки Apache APR-util и libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-tree"></a>
## Узлы, атрибуты и дерево

Дерево связывает документ, элементы, текст и атрибуты. Узел можно создать, присоединить, скопировать или отсоединить; освобождение отсоединённого узла выполняют с учётом его владельца.

### Создание, копирование и освобождение

| Аргументы | Назначение и использование |
| --- | --- |
| `doc`, `cur`, `node` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `name`, `content`, `ns`, `value`, `len`, `parent`, `target`, `prefix` | Имя, текст и namespace узла/атрибута; len ограничивает текст в байтах. Parent/target задаёт место нового узла или processing instruction. |
| `recursive` | Источник и назначение переноса/копирования дерева, место получаемого клона и глубина копии. Old выбирает заменяемый узел, list — цепочку добавляемых узлов. |

- [`document\xml\xmlCopyDoc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14721)
- [`document\xml\xmlCopyNamespace`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14820)
- [`document\xml\xmlCopyNamespaceList`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14832)
- [`document\xml\xmlCopyNode`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14844)
- [`document\xml\xmlCopyNodeList`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14857)
- [`document\xml\xmlCopyProp`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14881)
- [`document\xml\xmlCopyPropList`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14894)
- [`document\xml\xmlFreeDoc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16529)
- [`document\xml\xmlFreeNode`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16662)
- [`document\xml\xmlFreeNodeList`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16674)
- [`document\xml\xmlFreeNs`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16698)
- [`document\xml\xmlFreeNsList`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16710)
- [`document\xml\xmlFreeProp`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16770)
- [`document\xml\xmlFreePropList`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16782)
- [`document\xml\xmlNewCDataBlock`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18795)
- [`document\xml\xmlNewCharRef`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18835)
- [`document\xml\xmlNewChild`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18848)
- [`document\xml\xmlNewComment`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18863)
- [`document\xml\xmlNewDoc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18875)
- [`document\xml\xmlNewDocComment`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18887)
- [`document\xml\xmlNewDocFragment`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18914)
- [`document\xml\xmlNewDocNode`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18926)
- [`document\xml\xmlNewDocNodeEatName`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18941)
- [`document\xml\xmlNewDocPI`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18956)
- [`document\xml\xmlNewDocProp`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18970)
- [`document\xml\xmlNewDocRawNode`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18984)
- [`document\xml\xmlNewDocText`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18999)
- [`document\xml\xmlNewDocTextLen`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19012)
- [`document\xml\xmlNewNode`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19207)
- [`document\xml\xmlNewNodeEatName`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19220)
- [`document\xml\xmlNewNs`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19233)
- [`document\xml\xmlNewNsProp`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19247)
- [`document\xml\xmlNewNsPropEatName`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19262)
- [`document\xml\xmlNewPI`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19277)
- [`document\xml\xmlNewProp`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19301)
- [`document\xml\xmlNewReference`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19326)
- [`document\xml\xmlNewText`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19365)
- [`document\xml\xmlNewTextChild`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19377)
- [`document\xml\xmlNewTextLen`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19392)

### Связи, вставка и удаление узлов

| Аргументы | Назначение и использование |
| --- | --- |
| `cur`, `ctxt`, `doc`, `elem`, `node` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `parent` | Имя, текст и namespace узла/атрибута; len ограничивает текст в байтах. Parent/target задаёт место нового узла или processing instruction. |
| `options`, `sourceDoc`, `destDoc`, `destParent`, `tree`, `clonedNode`, `deep`, `old` | Источник и назначение переноса/копирования дерева, место получаемого клона и глубина копии. Old выбирает заменяемый узел, list — цепочку добавляемых узлов. |

- [`document\xml\xmlAddChild`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13256)
- [`document\xml\xmlAddChildList`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13269)
- [`document\xml\xmlAddNextSibling`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13392)
- [`document\xml\xmlAddPrevSibling`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13421)
- [`document\xml\xmlAddSibling`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13449)
- [`document\xml\xmlDOMWrapAdoptNode`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15696)
- [`document\xml\xmlDOMWrapCloneNode`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15713)
- [`document\xml\xmlDOMWrapReconcileNamespaces`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15755)
- [`document\xml\xmlDOMWrapRemoveNode`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15769)
- [`document\xml\xmlReconciliateNs`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21617)
- [`document\xml\xmlReplaceNode`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22241)
- [`document\xml\xmlSetListDoc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24130)
- [`document\xml\xmlSetTreeDoc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24198)
- [`document\xml\xmlUnlinkNode`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26998)

### Атрибуты, пространства имён и текст

| Аргументы | Назначение и использование |
| --- | --- |
| `node`, `cur`, `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `name`, `content`, `len`, `ns`, `nameSpace`, `value`, `prefix`, `href` | Имя, текст и namespace узла/атрибута; len ограничивает текст в байтах. Parent/target задаёт место нового узла или processing instruction. |
| `buf`, `buffer`, `data`, `string`, `l` | Буфер текста либо список узлов/данных. Walker/func обслуживает обход, compare задаёт порядок, deallocator освобождает содержимое списка. |

- [`document\xml\xmlAttrSerializeTxtContent`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13486)
- [`document\xml\xmlBufContent`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13759)
- [`document\xml\xmlBufGetNodeContent`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13783)
- [`document\xml\xmlBufferContent`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13891)
- [`document\xml\xmlBufferSetAllocationScheme`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14026)
- [`document\xml\xmlBuildQName`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14091)
- [`document\xml\xmlGetBufferAllocationScheme`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16910)
- [`document\xml\xmlGetNoNsProp`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17135)
- [`document\xml\xmlGetNodePath`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17148)
- [`document\xml\xmlGetNsList`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17160)
- [`document\xml\xmlGetNsListSafe`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17173)
- [`document\xml\xmlGetNsProp`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17187)
- [`document\xml\xmlGetProp`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17226)
- [`document\xml\xmlHasNsProp`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17277)
- [`document\xml\xmlHasProp`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17291)
- [`document\xml\xmlListInsert`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18059)
- [`document\xml\xmlNodeAddContent`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19557)
- [`document\xml\xmlNodeAddContentLen`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19570)
- [`document\xml\xmlNodeBufGetContent`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19584)
- [`document\xml\xmlNodeGetBase`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19645)
- [`document\xml\xmlNodeGetBaseSafe`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19658)
- [`document\xml\xmlNodeGetContent`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19672)
- [`document\xml\xmlNodeGetLang`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19684)
- [`document\xml\xmlNodeGetSpacePreserve`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19696)
- [`document\xml\xmlNodeIsText`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19708)
- [`document\xml\xmlNodeSetBase`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19748)
- [`document\xml\xmlNodeSetContent`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19761)
- [`document\xml\xmlNodeSetContentLen`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19774)
- [`document\xml\xmlNodeSetLang`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19788)
- [`document\xml\xmlNodeSetName`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19801)
- [`document\xml\xmlNodeSetSpacePreserve`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19814)
- [`document\xml\xmlNormalizeWindowsPath`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19839)
- [`document\xml\xmlRemoveProp`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22216)
- [`document\xml\xmlSearchNs`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24052)
- [`document\xml\xmlSearchNsByHref`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24066)
- [`document\xml\xmlSetBufferAllocationScheme`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24080)
- [`document\xml\xmlSetNs`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24143)
- [`document\xml\xmlSetNsProp`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24156)
- [`document\xml\xmlSetProp`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24171)
- [`document\xml\xmlSplitQName2`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24266)
- [`document\xml\xmlSplitQName3`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24279)
- [`document\xml\xmlTextConcat`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24756)
- [`document\xml\xmlTextMerge`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24770)
- [`document\xml\xmlUnsetNsProp`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27010)
- [`document\xml\xmlUnsetProp`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27024)

### Списки, буферы и сведения о дереве

| Аргументы | Назначение и использование |
| --- | --- |
| `doc`, `node`, `cur`, `elem` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `len`, `parent`, `name` | Имя, текст и namespace узла/атрибута; len ограничивает текст в байтах. Parent/target задаёт место нового узла или processing instruction. |
| `l`, `buf`, `data`, `str`, `func`, `size`, `string`, `list` | Буфер текста либо список узлов/данных. Walker/func обслуживает обход, compare задаёт порядок, deallocator освобождает содержимое списка. |

- [`document\xml\apr_xml_empty_elem`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L7044)
- [`document\xml\xmlBufEnd`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13771)
- [`document\xml\xmlBufShrink`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13812)
- [`document\xml\xmlBufUse`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13825)
- [`document\xml\xmlBufferAdd`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13837)
- [`document\xml\xmlBufferAddHead`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13851)
- [`document\xml\xmlBufferCCat`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13865)
- [`document\xml\xmlBufferCat`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13878)
- [`document\xml\xmlBufferCreate`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13903)
- [`document\xml\xmlBufferCreateSize`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13914)
- [`document\xml\xmlBufferCreateStatic`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13926)
- [`document\xml\xmlBufferDetach`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13939)
- [`document\xml\xmlBufferEmpty`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13964)
- [`document\xml\xmlBufferFree`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13976)
- [`document\xml\xmlBufferGrow`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13988)
- [`document\xml\xmlBufferLength`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14001)
- [`document\xml\xmlBufferResize`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14013)
- [`document\xml\xmlBufferShrink`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14039)
- [`document\xml\xmlBufferWriteCHAR`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14052)
- [`document\xml\xmlBufferWriteChar`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14065)
- [`document\xml\xmlBufferWriteQuotedString`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14078)
- [`document\xml\xmlChildElementCount`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14634)
- [`document\xml\xmlCreateIntSubset`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15001)
- [`document\xml\xmlDebugCheckDocument`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15784)
- [`document\xml\xmlDeregisterNodeDefault`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15944)
- [`document\xml\xmlDocCopyNode`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16122)
- [`document\xml\xmlDocCopyNodeList`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16136)
- [`document\xml\xmlDocGetRootElement`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16236)
- [`document\xml\xmlDocSetRootElement`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16248)
- [`document\xml\xmlFirstElementChild`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16467)
- [`document\xml\xmlGetCompressMode`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L11900)
- [`document\xml\xmlGetDocCompressMode`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16945)
- [`document\xml\xmlGetIntSubset`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17088)
- [`document\xml\xmlGetLastChild`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17100)
- [`document\xml\xmlGetLineNo`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17123)
- [`document\xml\xmlIsBlankNode`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17843)
- [`document\xml\xmlIsXHTML`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17896)
- [`document\xml\xmlLastElementChild`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17924)
- [`document\xml\xmlLinkGetData`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17936)
- [`document\xml\xmlListAppend`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17948)
- [`document\xml\xmlListClear`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17961)
- [`document\xml\xmlListCopy`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17973)
- [`document\xml\xmlListCreate`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17986)
- [`document\xml\xmlListDelete`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17999)
- [`document\xml\xmlListDup`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18011)
- [`document\xml\xmlListEmpty`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18023)
- [`document\xml\xmlListEnd`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18035)
- [`document\xml\xmlListFront`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18047)
- [`document\xml\xmlListMerge`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18072)
- [`document\xml\xmlListPopBack`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18085)
- [`document\xml\xmlListPopFront`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18097)
- [`document\xml\xmlListPushBack`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18109)
- [`document\xml\xmlListPushFront`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18122)
- [`document\xml\xmlListRemoveAll`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18135)
- [`document\xml\xmlListRemoveFirst`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18148)
- [`document\xml\xmlListRemoveLast`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18161)
- [`document\xml\xmlListReverse`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18174)
- [`document\xml\xmlListReverseSearch`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18186)
- [`document\xml\xmlListReverseWalk`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18199)
- [`document\xml\xmlListSearch`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18213)
- [`document\xml\xmlListSize`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18226)
- [`document\xml\xmlListSort`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18238)
- [`document\xml\xmlListWalk`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18250)
- [`document\xml\xmlNextElementSibling`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19531)
- [`document\xml\xmlNodeGetAttrValue`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19630)
- [`document\xml\xmlNodeListGetRawString`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19720)
- [`document\xml\xmlNodeListGetString`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19734)
- [`document\xml\xmlPreviousElementSibling`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21279)
- [`document\xml\xmlRegisterNodeDefault`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21844)
- [`document\xml\xmlSetCompressMode`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12133)
- [`document\xml\xmlSetDocCompressMode`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24092)
- [`document\xml\xmlThrDefDeregisterNodeDefault`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26755)
- [`document\xml\xmlThrDefRegisterNodeDefault`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26791)

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
