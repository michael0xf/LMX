# Узлы, атрибуты и дерево

Узлы, атрибуты и дерево — библиотеки Apache APR-util и libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L107081) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L107336) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-tree"></a>
## Узлы, атрибуты и дерево

Дерево связывает документ, элементы, текст и атрибуты. Узел можно создать, присоединить, скопировать или отсоединить; освобождение отсоединённого узла выполняют с учётом его владельца.

### Создание, копирование и освобождение

| Аргументы | Назначение и использование |
| --- | --- |
| `doc`, `cur`, `node` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `name`, `content`, `ns`, `value`, `len`, `parent`, `target`, `prefix` | Имя, текст и namespace узла/атрибута; len ограничивает текст в байтах. Parent/target задаёт место нового узла или processing instruction. |
| `recursive` | Источник и назначение переноса/копирования дерева, место получаемого клона и глубина копии. Old выбирает заменяемый узел, list — цепочку добавляемых узлов. |

- [`document\xml\xmlCopyDoc`](../../docs/core_catalog/bindings/document.lm2#L107720)
- [`document\xml\xmlCopyNamespace`](../../docs/core_catalog/bindings/document.lm2#L112808)
- [`document\xml\xmlCopyNamespaceList`](../../docs/core_catalog/bindings/document.lm2#L112813)
- [`document\xml\xmlCopyNode`](../../docs/core_catalog/bindings/document.lm2#L107811)
- [`document\xml\xmlCopyNodeList`](../../docs/core_catalog/bindings/document.lm2#L114300)
- [`document\xml\xmlCopyProp`](../../docs/core_catalog/bindings/document.lm2#L115512)
- [`document\xml\xmlCopyPropList`](../../docs/core_catalog/bindings/document.lm2#L115517)
- [`document\xml\xmlFreeDoc`](../../docs/core_catalog/bindings/document.lm2#L112823)
- [`document\xml\xmlFreeNode`](../../docs/core_catalog/bindings/document.lm2#L112843)
- [`document\xml\xmlFreeNodeList`](../../docs/core_catalog/bindings/document.lm2#L112848)
- [`document\xml\xmlFreeNs`](../../docs/core_catalog/bindings/document.lm2#L112853)
- [`document\xml\xmlFreeNsList`](../../docs/core_catalog/bindings/document.lm2#L112858)
- [`document\xml\xmlFreeProp`](../../docs/core_catalog/bindings/document.lm2#L112863)
- [`document\xml\xmlFreePropList`](../../docs/core_catalog/bindings/document.lm2#L112868)
- [`document\xml\xmlNewCDataBlock`](../../docs/core_catalog/bindings/document.lm2#L109018)
- [`document\xml\xmlNewCharRef`](../../docs/core_catalog/bindings/document.lm2#L113270)
- [`document\xml\xmlNewChild`](../../docs/core_catalog/bindings/document.lm2#L114688)
- [`document\xml\xmlNewComment`](../../docs/core_catalog/bindings/document.lm2#L111625)
- [`document\xml\xmlNewDoc`](../../docs/core_catalog/bindings/document.lm2#L115714)
- [`document\xml\xmlNewDocComment`](../../docs/core_catalog/bindings/document.lm2#L113148)
- [`document\xml\xmlNewDocFragment`](../../docs/core_catalog/bindings/document.lm2#L113085)
- [`document\xml\xmlNewDocNode`](../../docs/core_catalog/bindings/document.lm2#L113387)
- [`document\xml\xmlNewDocNodeEatName`](../../docs/core_catalog/bindings/document.lm2#L113392)
- [`document\xml\xmlNewDocPI`](../../docs/core_catalog/bindings/document.lm2#L113287)
- [`document\xml\xmlNewDocProp`](../../docs/core_catalog/bindings/document.lm2#L113317)
- [`document\xml\xmlNewDocRawNode`](../../docs/core_catalog/bindings/document.lm2#L113397)
- [`document\xml\xmlNewDocText`](../../docs/core_catalog/bindings/document.lm2#L113153)
- [`document\xml\xmlNewDocTextLen`](../../docs/core_catalog/bindings/document.lm2#L109023)
- [`document\xml\xmlNewNode`](../../docs/core_catalog/bindings/document.lm2#L114472)
- [`document\xml\xmlNewNodeEatName`](../../docs/core_catalog/bindings/document.lm2#L114477)
- [`document\xml\xmlNewNs`](../../docs/core_catalog/bindings/document.lm2#L114342)
- [`document\xml\xmlNewNsProp`](../../docs/core_catalog/bindings/document.lm2#L114451)
- [`document\xml\xmlNewNsPropEatName`](../../docs/core_catalog/bindings/document.lm2#L114456)
- [`document\xml\xmlNewPI`](../../docs/core_catalog/bindings/document.lm2#L114268)
- [`document\xml\xmlNewProp`](../../docs/core_catalog/bindings/document.lm2#L114410)
- [`document\xml\xmlNewReference`](../../docs/core_catalog/bindings/document.lm2#L113275)
- [`document\xml\xmlNewText`](../../docs/core_catalog/bindings/document.lm2#L111630)
- [`document\xml\xmlNewTextChild`](../../docs/core_catalog/bindings/document.lm2#L114693)
- [`document\xml\xmlNewTextLen`](../../docs/core_catalog/bindings/document.lm2#L107562)

### Связи, вставка и удаление узлов

| Аргументы | Назначение и использование |
| --- | --- |
| `cur`, `ctxt`, `doc`, `elem`, `node` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `parent` | Имя, текст и namespace узла/атрибута; len ограничивает текст в байтах. Parent/target задаёт место нового узла или processing instruction. |
| `options`, `sourceDoc`, `destDoc`, `destParent`, `tree`, `clonedNode`, `deep`, `old` | Источник и назначение переноса/копирования дерева, место получаемого клона и глубина копии. Old выбирает заменяемый узел, list — цепочку добавляемых узлов. |

- [`document\xml\xmlAddChild`](../../docs/core_catalog/bindings/document.lm2#L114670)
- [`document\xml\xmlAddChildList`](../../docs/core_catalog/bindings/document.lm2#L114675)
- [`document\xml\xmlAddNextSibling`](../../docs/core_catalog/bindings/document.lm2#L112946)
- [`document\xml\xmlAddPrevSibling`](../../docs/core_catalog/bindings/document.lm2#L112951)
- [`document\xml\xmlAddSibling`](../../docs/core_catalog/bindings/document.lm2#L112956)
- [`document\xml\xmlDOMWrapAdoptNode`](../../docs/core_catalog/bindings/document.lm2#L110447)
- [`document\xml\xmlDOMWrapCloneNode`](../../docs/core_catalog/bindings/document.lm2#L109984)
- [`document\xml\xmlDOMWrapReconcileNamespaces`](../../docs/core_catalog/bindings/document.lm2#L108948)
- [`document\xml\xmlDOMWrapRemoveNode`](../../docs/core_catalog/bindings/document.lm2#L109696)
- [`document\xml\xmlReconciliateNs`](../../docs/core_catalog/bindings/document.lm2#L113419)
- [`document\xml\xmlReplaceNode`](../../docs/core_catalog/bindings/document.lm2#L114498)
- [`document\xml\xmlSetListDoc`](../../docs/core_catalog/bindings/document.lm2#L114184)
- [`document\xml\xmlSetTreeDoc`](../../docs/core_catalog/bindings/document.lm2#L115573)
- [`document\xml\xmlUnlinkNode`](../../docs/core_catalog/bindings/document.lm2#L112908)

### Атрибуты, пространства имён и текст

| Аргументы | Назначение и использование |
| --- | --- |
| `node`, `cur`, `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `name`, `content`, `len`, `ns`, `nameSpace`, `value`, `prefix`, `href` | Имя, текст и namespace узла/атрибута; len ограничивает текст в байтах. Parent/target задаёт место нового узла или processing instruction. |
| `buf`, `buffer`, `data`, `string`, `l` | Буфер текста либо список узлов/данных. Walker/func обслуживает обход, compare задаёт порядок, deallocator освобождает содержимое списка. |

- [`document\xml\xmlAttrSerializeTxtContent`](../../docs/core_catalog/bindings/document.lm2#L111281)
- [`document\xml\xmlBufContent`](../../docs/core_catalog/bindings/document.lm2#L111199)
- [`document\xml\xmlBufGetNodeContent`](../../docs/core_catalog/bindings/document.lm2#L111256)
- [`document\xml\xmlBufferContent`](../../docs/core_catalog/bindings/document.lm2#L111214)
- [`document\xml\xmlBufferSetAllocationScheme`](../../docs/core_catalog/bindings/document.lm2#L108684)
- [`document\xml\xmlBuildQName`](../../docs/core_catalog/bindings/document.lm2#L109779)
- [`document\xml\xmlGetBufferAllocationScheme`](../../docs/core_catalog/bindings/document.lm2#L110707)
- [`document\xml\xmlGetNoNsProp`](../../docs/core_catalog/bindings/document.lm2#L114353)
- [`document\xml\xmlGetNodePath`](../../docs/core_catalog/bindings/document.lm2#L114310)
- [`document\xml\xmlGetNsList`](../../docs/core_catalog/bindings/document.lm2#L113338)
- [`document\xml\xmlGetNsListSafe`](../../docs/core_catalog/bindings/document.lm2#L113374)
- [`document\xml\xmlGetNsProp`](../../docs/core_catalog/bindings/document.lm2#L114380)
- [`document\xml\xmlGetProp`](../../docs/core_catalog/bindings/document.lm2#L114358)
- [`document\xml\xmlHasNsProp`](../../docs/core_catalog/bindings/document.lm2#L114385)
- [`document\xml\xmlHasProp`](../../docs/core_catalog/bindings/document.lm2#L114363)
- [`document\xml\xmlListInsert`](../../docs/core_catalog/bindings/document.lm2#L114128)
- [`document\xml\xmlNodeAddContent`](../../docs/core_catalog/bindings/document.lm2#L112930)
- [`document\xml\xmlNodeAddContentLen`](../../docs/core_catalog/bindings/document.lm2#L108984)
- [`document\xml\xmlNodeBufGetContent`](../../docs/core_catalog/bindings/document.lm2#L111388)
- [`document\xml\xmlNodeGetBase`](../../docs/core_catalog/bindings/document.lm2#L113169)
- [`document\xml\xmlNodeGetBaseSafe`](../../docs/core_catalog/bindings/document.lm2#L113181)
- [`document\xml\xmlNodeGetContent`](../../docs/core_catalog/bindings/document.lm2#L112873)
- [`document\xml\xmlNodeGetLang`](../../docs/core_catalog/bindings/document.lm2#L112878)
- [`document\xml\xmlNodeGetSpacePreserve`](../../docs/core_catalog/bindings/document.lm2#L112883)
- [`document\xml\xmlNodeIsText`](../../docs/core_catalog/bindings/document.lm2#L114325)
- [`document\xml\xmlNodeSetBase`](../../docs/core_catalog/bindings/document.lm2#L113012)
- [`document\xml\xmlNodeSetContent`](../../docs/core_catalog/bindings/document.lm2#L112935)
- [`document\xml\xmlNodeSetContentLen`](../../docs/core_catalog/bindings/document.lm2#L108989)
- [`document\xml\xmlNodeSetLang`](../../docs/core_catalog/bindings/document.lm2#L112967)
- [`document\xml\xmlNodeSetName`](../../docs/core_catalog/bindings/document.lm2#L112990)
- [`document\xml\xmlNodeSetSpacePreserve`](../../docs/core_catalog/bindings/document.lm2#L107676)
- [`document\xml\xmlNormalizeWindowsPath`](../../docs/core_catalog/bindings/document.lm2#L114718)
- [`document\xml\xmlRemoveProp`](../../docs/core_catalog/bindings/document.lm2#L112898)
- [`document\xml\xmlSearchNs`](../../docs/core_catalog/bindings/document.lm2#L113362)
- [`document\xml\xmlSearchNsByHref`](../../docs/core_catalog/bindings/document.lm2#L113350)
- [`document\xml\xmlSetBufferAllocationScheme`](../../docs/core_catalog/bindings/document.lm2#L110943)
- [`document\xml\xmlSetNs`](../../docs/core_catalog/bindings/document.lm2#L114426)
- [`document\xml\xmlSetNsProp`](../../docs/core_catalog/bindings/document.lm2#L114461)
- [`document\xml\xmlSetProp`](../../docs/core_catalog/bindings/document.lm2#L114415)
- [`document\xml\xmlSplitQName2`](../../docs/core_catalog/bindings/document.lm2#L114290)
- [`document\xml\xmlSplitQName3`](../../docs/core_catalog/bindings/document.lm2#L114279)
- [`document\xml\xmlTextConcat`](../../docs/core_catalog/bindings/document.lm2#L109117)
- [`document\xml\xmlTextMerge`](../../docs/core_catalog/bindings/document.lm2#L113747)
- [`document\xml\xmlUnsetNsProp`](../../docs/core_catalog/bindings/document.lm2#L114438)
- [`document\xml\xmlUnsetProp`](../../docs/core_catalog/bindings/document.lm2#L114368)

### Списки, буферы и сведения о дереве

| Аргументы | Назначение и использование |
| --- | --- |
| `doc`, `node`, `cur`, `elem` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `len`, `parent`, `name` | Имя, текст и namespace узла/атрибута; len ограничивает текст в байтах. Parent/target задаёт место нового узла или processing instruction. |
| `l`, `buf`, `data`, `str`, `func`, `size`, `string`, `list` | Буфер текста либо список узлов/данных. Walker/func обслуживает обход, compare задаёт порядок, deallocator освобождает содержимое списка. |

- [`document\xml\xml_empty_elem`](../../docs/core_catalog/bindings/document.lm2#L107158)
- [`document\xml\xmlBufEnd`](../../docs/core_catalog/bindings/document.lm2#L111204)
- [`document\xml\xmlBufShrink`](../../docs/core_catalog/bindings/document.lm2#L110489)
- [`document\xml\xmlBufUse`](../../docs/core_catalog/bindings/document.lm2#L111209)
- [`document\xml\xmlBufferAdd`](../../docs/core_catalog/bindings/document.lm2#L108849)
- [`document\xml\xmlBufferAddHead`](../../docs/core_catalog/bindings/document.lm2#L108854)
- [`document\xml\xmlBufferCCat`](../../docs/core_catalog/bindings/document.lm2#L111325)
- [`document\xml\xmlBufferCat`](../../docs/core_catalog/bindings/document.lm2#L111330)
- [`document\xml\xmlBufferCreate`](../../docs/core_catalog/bindings/document.lm2#L110672)
- [`document\xml\xmlBufferCreateSize`](../../docs/core_catalog/bindings/document.lm2#L116018)
- [`document\xml\xmlBufferCreateStatic`](../../docs/core_catalog/bindings/document.lm2#L110511)
- [`document\xml\xmlBufferDetach`](../../docs/core_catalog/bindings/document.lm2#L111219)
- [`document\xml\xmlBufferEmpty`](../../docs/core_catalog/bindings/document.lm2#L111224)
- [`document\xml\xmlBufferFree`](../../docs/core_catalog/bindings/document.lm2#L111229)
- [`document\xml\xmlBufferGrow`](../../docs/core_catalog/bindings/document.lm2#L110584)
- [`document\xml\xmlBufferLength`](../../docs/core_catalog/bindings/document.lm2#L111234)
- [`document\xml\xmlBufferResize`](../../docs/core_catalog/bindings/document.lm2#L110600)
- [`document\xml\xmlBufferShrink`](../../docs/core_catalog/bindings/document.lm2#L110589)
- [`document\xml\xmlBufferWriteCHAR`](../../docs/core_catalog/bindings/document.lm2#L111341)
- [`document\xml\xmlBufferWriteChar`](../../docs/core_catalog/bindings/document.lm2#L111346)
- [`document\xml\xmlBufferWriteQuotedString`](../../docs/core_catalog/bindings/document.lm2#L111351)
- [`document\xml\xmlChildElementCount`](../../docs/core_catalog/bindings/document.lm2#L114644)
- [`document\xml\xmlCreateIntSubset`](../../docs/core_catalog/bindings/document.lm2#L113300)
- [`document\xml\xmlDebugCheckDocument`](../../docs/core_catalog/bindings/document.lm2#L114586)
- [`document\xml\xmlDeregisterNodeDefault`](../../docs/core_catalog/bindings/document.lm2#L110806)
- [`document\xml\xmlDocCopyNode`](../../docs/core_catalog/bindings/document.lm2#L109129)
- [`document\xml\xmlDocCopyNodeList`](../../docs/core_catalog/bindings/document.lm2#L113333)
- [`document\xml\xmlDocGetRootElement`](../../docs/core_catalog/bindings/document.lm2#L113070)
- [`document\xml\xmlDocSetRootElement`](../../docs/core_catalog/bindings/document.lm2#L113408)
- [`document\xml\xmlFirstElementChild`](../../docs/core_catalog/bindings/document.lm2#L114649)
- [`document\xml\xmlGetCompressMode`](../../docs/core_catalog/bindings/document.lm2#L116099)
- [`document\xml\xmlGetDocCompressMode`](../../docs/core_catalog/bindings/document.lm2#L113075)
- [`document\xml\xmlGetIntSubset`](../../docs/core_catalog/bindings/document.lm2#L113080)
- [`document\xml\xmlGetLastChild`](../../docs/core_catalog/bindings/document.lm2#L114654)
- [`document\xml\xmlGetLineNo`](../../docs/core_catalog/bindings/document.lm2#L114305)
- [`document\xml\xmlIsBlankNode`](../../docs/core_catalog/bindings/document.lm2#L114315)
- [`document\xml\xmlIsXHTML`](../../docs/core_catalog/bindings/document.lm2#L115446)
- [`document\xml\xmlLastElementChild`](../../docs/core_catalog/bindings/document.lm2#L114659)
- [`document\xml\xmlLinkGetData`](../../docs/core_catalog/bindings/document.lm2#L114194)
- [`document\xml\xmlListAppend`](../../docs/core_catalog/bindings/document.lm2#L114123)
- [`document\xml\xmlListClear`](../../docs/core_catalog/bindings/document.lm2#L114056)
- [`document\xml\xmlListCopy`](../../docs/core_catalog/bindings/document.lm2#L113001)
- [`document\xml\xmlListCreate`](../../docs/core_catalog/bindings/document.lm2#L110754)
- [`document\xml\xmlListDelete`](../../docs/core_catalog/bindings/document.lm2#L114061)
- [`document\xml\xmlListDup`](../../docs/core_catalog/bindings/document.lm2#L114487)
- [`document\xml\xmlListEmpty`](../../docs/core_catalog/bindings/document.lm2#L114066)
- [`document\xml\xmlListEnd`](../../docs/core_catalog/bindings/document.lm2#L114071)
- [`document\xml\xmlListFront`](../../docs/core_catalog/bindings/document.lm2#L114076)
- [`document\xml\xmlListMerge`](../../docs/core_catalog/bindings/document.lm2#L114112)
- [`document\xml\xmlListPopBack`](../../docs/core_catalog/bindings/document.lm2#L114081)
- [`document\xml\xmlListPopFront`](../../docs/core_catalog/bindings/document.lm2#L114086)
- [`document\xml\xmlListPushBack`](../../docs/core_catalog/bindings/document.lm2#L114133)
- [`document\xml\xmlListPushFront`](../../docs/core_catalog/bindings/document.lm2#L114138)
- [`document\xml\xmlListRemoveAll`](../../docs/core_catalog/bindings/document.lm2#L114143)
- [`document\xml\xmlListRemoveFirst`](../../docs/core_catalog/bindings/document.lm2#L114148)
- [`document\xml\xmlListRemoveLast`](../../docs/core_catalog/bindings/document.lm2#L114153)
- [`document\xml\xmlListReverse`](../../docs/core_catalog/bindings/document.lm2#L114091)
- [`document\xml\xmlListReverseSearch`](../../docs/core_catalog/bindings/document.lm2#L114158)
- [`document\xml\xmlListReverseWalk`](../../docs/core_catalog/bindings/document.lm2#L108627)
- [`document\xml\xmlListSearch`](../../docs/core_catalog/bindings/document.lm2#L114163)
- [`document\xml\xmlListSize`](../../docs/core_catalog/bindings/document.lm2#L114096)
- [`document\xml\xmlListSort`](../../docs/core_catalog/bindings/document.lm2#L114101)
- [`document\xml\xmlListWalk`](../../docs/core_catalog/bindings/document.lm2#L108632)
- [`document\xml\xmlNextElementSibling`](../../docs/core_catalog/bindings/document.lm2#L114320)
- [`document\xml\xmlNodeGetAttrValue`](../../docs/core_catalog/bindings/document.lm2#L114398)
- [`document\xml\xmlNodeListGetRawString`](../../docs/core_catalog/bindings/document.lm2#L109035)
- [`document\xml\xmlNodeListGetString`](../../docs/core_catalog/bindings/document.lm2#L109040)
- [`document\xml\xmlPreviousElementSibling`](../../docs/core_catalog/bindings/document.lm2#L114330)
- [`document\xml\xmlRegisterNodeDefault`](../../docs/core_catalog/bindings/document.lm2#L110821)
- [`document\xml\xmlSetCompressMode`](../../docs/core_catalog/bindings/document.lm2#L116044)
- [`document\xml\xmlSetDocCompressMode`](../../docs/core_catalog/bindings/document.lm2#L107709)
- [`document\xml\xmlThrDefDeregisterNodeDefault`](../../docs/core_catalog/bindings/document.lm2#L110826)
- [`document\xml\xmlThrDefRegisterNodeDefault`](../../docs/core_catalog/bindings/document.lm2#L110841)

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
