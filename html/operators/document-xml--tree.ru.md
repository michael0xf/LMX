# Узлы, атрибуты и дерево

Узлы, атрибуты и дерево — библиотеки Apache APR-util и libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L118823) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L119102) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-tree"></a>
## Узлы, атрибуты и дерево

Дерево связывает документ, элементы, текст и атрибуты. Узел можно создать, присоединить, скопировать или отсоединить; освобождение отсоединённого узла выполняют с учётом его владельца.

### Создание, копирование и освобождение

| Аргументы | Назначение и использование |
| --- | --- |
| `doc`, `cur`, `node` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `name`, `content`, `ns`, `value`, `len`, `parent`, `target`, `prefix` | Имя, текст и namespace узла/атрибута; len ограничивает текст в байтах. Parent/target задаёт место нового узла или processing instruction. |
| `recursive` | Источник и назначение переноса/копирования дерева, место получаемого клона и глубина копии. Old выбирает заменяемый узел, list — цепочку добавляемых узлов. |

- [`document\xml\xmlCopyDoc`](../../docs/core_catalog/bindings/document.lm2#L138751)
- [`document\xml\xmlCopyNamespace`](../../docs/core_catalog/bindings/document.lm2#L138759)
- [`document\xml\xmlCopyNamespaceList`](../../docs/core_catalog/bindings/document.lm2#L138760)
- [`document\xml\xmlCopyNode`](../../docs/core_catalog/bindings/document.lm2#L138761)
- [`document\xml\xmlCopyNodeList`](../../docs/core_catalog/bindings/document.lm2#L138762)
- [`document\xml\xmlCopyProp`](../../docs/core_catalog/bindings/document.lm2#L138764)
- [`document\xml\xmlCopyPropList`](../../docs/core_catalog/bindings/document.lm2#L138765)
- [`document\xml\xmlFreeDoc`](../../docs/core_catalog/bindings/document.lm2#L138890)
- [`document\xml\xmlFreeNode`](../../docs/core_catalog/bindings/document.lm2#L138901)
- [`document\xml\xmlFreeNodeList`](../../docs/core_catalog/bindings/document.lm2#L138902)
- [`document\xml\xmlFreeNs`](../../docs/core_catalog/bindings/document.lm2#L138904)
- [`document\xml\xmlFreeNsList`](../../docs/core_catalog/bindings/document.lm2#L138905)
- [`document\xml\xmlFreeProp`](../../docs/core_catalog/bindings/document.lm2#L138910)
- [`document\xml\xmlFreePropList`](../../docs/core_catalog/bindings/document.lm2#L138911)
- [`document\xml\xmlNewCDataBlock`](../../docs/core_catalog/bindings/document.lm2#L139089)
- [`document\xml\xmlNewCharRef`](../../docs/core_catalog/bindings/document.lm2#L139092)
- [`document\xml\xmlNewChild`](../../docs/core_catalog/bindings/document.lm2#L139093)
- [`document\xml\xmlNewComment`](../../docs/core_catalog/bindings/document.lm2#L139094)
- [`document\xml\xmlNewDoc`](../../docs/core_catalog/bindings/document.lm2#L139095)
- [`document\xml\xmlNewDocComment`](../../docs/core_catalog/bindings/document.lm2#L139096)
- [`document\xml\xmlNewDocFragment`](../../docs/core_catalog/bindings/document.lm2#L139098)
- [`document\xml\xmlNewDocNode`](../../docs/core_catalog/bindings/document.lm2#L139099)
- [`document\xml\xmlNewDocNodeEatName`](../../docs/core_catalog/bindings/document.lm2#L139100)
- [`document\xml\xmlNewDocPI`](../../docs/core_catalog/bindings/document.lm2#L139101)
- [`document\xml\xmlNewDocProp`](../../docs/core_catalog/bindings/document.lm2#L139102)
- [`document\xml\xmlNewDocRawNode`](../../docs/core_catalog/bindings/document.lm2#L139103)
- [`document\xml\xmlNewDocText`](../../docs/core_catalog/bindings/document.lm2#L139104)
- [`document\xml\xmlNewDocTextLen`](../../docs/core_catalog/bindings/document.lm2#L139105)
- [`document\xml\xmlNewNode`](../../docs/core_catalog/bindings/document.lm2#L139119)
- [`document\xml\xmlNewNodeEatName`](../../docs/core_catalog/bindings/document.lm2#L139120)
- [`document\xml\xmlNewNs`](../../docs/core_catalog/bindings/document.lm2#L139121)
- [`document\xml\xmlNewNsProp`](../../docs/core_catalog/bindings/document.lm2#L139122)
- [`document\xml\xmlNewNsPropEatName`](../../docs/core_catalog/bindings/document.lm2#L139123)
- [`document\xml\xmlNewPI`](../../docs/core_catalog/bindings/document.lm2#L139124)
- [`document\xml\xmlNewProp`](../../docs/core_catalog/bindings/document.lm2#L139126)
- [`document\xml\xmlNewReference`](../../docs/core_catalog/bindings/document.lm2#L139128)
- [`document\xml\xmlNewText`](../../docs/core_catalog/bindings/document.lm2#L139131)
- [`document\xml\xmlNewTextChild`](../../docs/core_catalog/bindings/document.lm2#L139132)
- [`document\xml\xmlNewTextLen`](../../docs/core_catalog/bindings/document.lm2#L139133)

### Связи, вставка и удаление узлов

| Аргументы | Назначение и использование |
| --- | --- |
| `cur`, `ctxt`, `doc`, `elem`, `node` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `parent` | Имя, текст и namespace узла/атрибута; len ограничивает текст в байтах. Parent/target задаёт место нового узла или processing instruction. |
| `options`, `sourceDoc`, `destDoc`, `destParent`, `tree`, `clonedNode`, `deep`, `old` | Источник и назначение переноса/копирования дерева, место получаемого клона и глубина копии. Old выбирает заменяемый узел, list — цепочку добавляемых узлов. |

- [`document\xml\xmlAddChild`](../../docs/core_catalog/bindings/document.lm2#L138630)
- [`document\xml\xmlAddChildList`](../../docs/core_catalog/bindings/document.lm2#L138631)
- [`document\xml\xmlAddNextSibling`](../../docs/core_catalog/bindings/document.lm2#L138639)
- [`document\xml\xmlAddPrevSibling`](../../docs/core_catalog/bindings/document.lm2#L138641)
- [`document\xml\xmlAddSibling`](../../docs/core_catalog/bindings/document.lm2#L138643)
- [`document\xml\xmlDOMWrapAdoptNode`](../../docs/core_catalog/bindings/document.lm2#L138825)
- [`document\xml\xmlDOMWrapCloneNode`](../../docs/core_catalog/bindings/document.lm2#L138826)
- [`document\xml\xmlDOMWrapReconcileNamespaces`](../../docs/core_catalog/bindings/document.lm2#L138829)
- [`document\xml\xmlDOMWrapRemoveNode`](../../docs/core_catalog/bindings/document.lm2#L138830)
- [`document\xml\xmlReconciliateNs`](../../docs/core_catalog/bindings/document.lm2#L139305)
- [`document\xml\xmlReplaceNode`](../../docs/core_catalog/bindings/document.lm2#L139332)
- [`document\xml\xmlSetListDoc`](../../docs/core_catalog/bindings/document.lm2#L139404)
- [`document\xml\xmlSetTreeDoc`](../../docs/core_catalog/bindings/document.lm2#L139409)
- [`document\xml\xmlUnlinkNode`](../../docs/core_catalog/bindings/document.lm2#L139629)

### Атрибуты, пространства имён и текст

| Аргументы | Назначение и использование |
| --- | --- |
| `node`, `cur`, `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `name`, `content`, `len`, `ns`, `nameSpace`, `value`, `prefix`, `href` | Имя, текст и namespace узла/атрибута; len ограничивает текст в байтах. Parent/target задаёт место нового узла или processing instruction. |
| `buf`, `buffer`, `data`, `string`, `l` | Буфер текста либо список узлов/данных. Walker/func обслуживает обход, compare задаёт порядок, deallocator освобождает содержимое списка. |

- [`document\xml\xmlAttrSerializeTxtContent`](../../docs/core_catalog/bindings/document.lm2#L138646)
- [`document\xml\xmlBufContent`](../../docs/core_catalog/bindings/document.lm2#L138664)
- [`document\xml\xmlBufGetNodeContent`](../../docs/core_catalog/bindings/document.lm2#L138666)
- [`document\xml\xmlBufferContent`](../../docs/core_catalog/bindings/document.lm2#L138674)
- [`document\xml\xmlBufferSetAllocationScheme`](../../docs/core_catalog/bindings/document.lm2#L138685)
- [`document\xml\xmlBuildQName`](../../docs/core_catalog/bindings/document.lm2#L138690)
- [`document\xml\xmlGetBufferAllocationScheme`](../../docs/core_catalog/bindings/document.lm2#L138921)
- [`document\xml\xmlGetNoNsProp`](../../docs/core_catalog/bindings/document.lm2#L138940)
- [`document\xml\xmlGetNodePath`](../../docs/core_catalog/bindings/document.lm2#L138941)
- [`document\xml\xmlGetNsList`](../../docs/core_catalog/bindings/document.lm2#L138942)
- [`document\xml\xmlGetNsListSafe`](../../docs/core_catalog/bindings/document.lm2#L138943)
- [`document\xml\xmlGetNsProp`](../../docs/core_catalog/bindings/document.lm2#L138944)
- [`document\xml\xmlGetProp`](../../docs/core_catalog/bindings/document.lm2#L138947)
- [`document\xml\xmlHasNsProp`](../../docs/core_catalog/bindings/document.lm2#L138951)
- [`document\xml\xmlHasProp`](../../docs/core_catalog/bindings/document.lm2#L138952)
- [`document\xml\xmlListInsert`](../../docs/core_catalog/bindings/document.lm2#L139026)
- [`document\xml\xmlNodeAddContent`](../../docs/core_catalog/bindings/document.lm2#L139146)
- [`document\xml\xmlNodeAddContentLen`](../../docs/core_catalog/bindings/document.lm2#L139147)
- [`document\xml\xmlNodeBufGetContent`](../../docs/core_catalog/bindings/document.lm2#L139148)
- [`document\xml\xmlNodeGetBase`](../../docs/core_catalog/bindings/document.lm2#L139152)
- [`document\xml\xmlNodeGetBaseSafe`](../../docs/core_catalog/bindings/document.lm2#L139153)
- [`document\xml\xmlNodeGetContent`](../../docs/core_catalog/bindings/document.lm2#L139154)
- [`document\xml\xmlNodeGetLang`](../../docs/core_catalog/bindings/document.lm2#L139155)
- [`document\xml\xmlNodeGetSpacePreserve`](../../docs/core_catalog/bindings/document.lm2#L139156)
- [`document\xml\xmlNodeIsText`](../../docs/core_catalog/bindings/document.lm2#L139157)
- [`document\xml\xmlNodeSetBase`](../../docs/core_catalog/bindings/document.lm2#L139160)
- [`document\xml\xmlNodeSetContent`](../../docs/core_catalog/bindings/document.lm2#L139161)
- [`document\xml\xmlNodeSetContentLen`](../../docs/core_catalog/bindings/document.lm2#L139162)
- [`document\xml\xmlNodeSetLang`](../../docs/core_catalog/bindings/document.lm2#L139163)
- [`document\xml\xmlNodeSetName`](../../docs/core_catalog/bindings/document.lm2#L139164)
- [`document\xml\xmlNodeSetSpacePreserve`](../../docs/core_catalog/bindings/document.lm2#L139165)
- [`document\xml\xmlNormalizeWindowsPath`](../../docs/core_catalog/bindings/document.lm2#L139167)
- [`document\xml\xmlRemoveProp`](../../docs/core_catalog/bindings/document.lm2#L139330)
- [`document\xml\xmlSearchNs`](../../docs/core_catalog/bindings/document.lm2#L139397)
- [`document\xml\xmlSearchNsByHref`](../../docs/core_catalog/bindings/document.lm2#L139398)
- [`document\xml\xmlSetBufferAllocationScheme`](../../docs/core_catalog/bindings/document.lm2#L139399)
- [`document\xml\xmlSetNs`](../../docs/core_catalog/bindings/document.lm2#L139405)
- [`document\xml\xmlSetNsProp`](../../docs/core_catalog/bindings/document.lm2#L139406)
- [`document\xml\xmlSetProp`](../../docs/core_catalog/bindings/document.lm2#L139407)
- [`document\xml\xmlSplitQName2`](../../docs/core_catalog/bindings/document.lm2#L139414)
- [`document\xml\xmlSplitQName3`](../../docs/core_catalog/bindings/document.lm2#L139415)
- [`document\xml\xmlTextConcat`](../../docs/core_catalog/bindings/document.lm2#L139451)
- [`document\xml\xmlTextMerge`](../../docs/core_catalog/bindings/document.lm2#L139452)
- [`document\xml\xmlUnsetNsProp`](../../docs/core_catalog/bindings/document.lm2#L139631)
- [`document\xml\xmlUnsetProp`](../../docs/core_catalog/bindings/document.lm2#L139632)

### Списки, буферы и сведения о дереве

| Аргументы | Назначение и использование |
| --- | --- |
| `doc`, `node`, `cur`, `elem` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `len`, `parent`, `name` | Имя, текст и namespace узла/атрибута; len ограничивает текст в байтах. Parent/target задаёт место нового узла или processing instruction. |
| `l`, `buf`, `data`, `str`, `func`, `size`, `string`, `list` | Буфер текста либо список узлов/данных. Walker/func обслуживает обход, compare задаёт порядок, deallocator освобождает содержимое списка. |

- [`document\xml\xml_empty_elem`](../../docs/core_catalog/bindings/document.lm2#L139678)
- [`document\xml\xmlBufEnd`](../../docs/core_catalog/bindings/document.lm2#L138665)
- [`document\xml\xmlBufShrink`](../../docs/core_catalog/bindings/document.lm2#L138668)
- [`document\xml\xmlBufUse`](../../docs/core_catalog/bindings/document.lm2#L138669)
- [`document\xml\xmlBufferAdd`](../../docs/core_catalog/bindings/document.lm2#L138670)
- [`document\xml\xmlBufferAddHead`](../../docs/core_catalog/bindings/document.lm2#L138671)
- [`document\xml\xmlBufferCCat`](../../docs/core_catalog/bindings/document.lm2#L138672)
- [`document\xml\xmlBufferCat`](../../docs/core_catalog/bindings/document.lm2#L138673)
- [`document\xml\xmlBufferCreate`](../../docs/core_catalog/bindings/document.lm2#L138675)
- [`document\xml\xmlBufferCreateSize`](../../docs/core_catalog/bindings/document.lm2#L138676)
- [`document\xml\xmlBufferCreateStatic`](../../docs/core_catalog/bindings/document.lm2#L138677)
- [`document\xml\xmlBufferDetach`](../../docs/core_catalog/bindings/document.lm2#L138678)
- [`document\xml\xmlBufferEmpty`](../../docs/core_catalog/bindings/document.lm2#L138680)
- [`document\xml\xmlBufferFree`](../../docs/core_catalog/bindings/document.lm2#L138681)
- [`document\xml\xmlBufferGrow`](../../docs/core_catalog/bindings/document.lm2#L138682)
- [`document\xml\xmlBufferLength`](../../docs/core_catalog/bindings/document.lm2#L138683)
- [`document\xml\xmlBufferResize`](../../docs/core_catalog/bindings/document.lm2#L138684)
- [`document\xml\xmlBufferShrink`](../../docs/core_catalog/bindings/document.lm2#L138686)
- [`document\xml\xmlBufferWriteCHAR`](../../docs/core_catalog/bindings/document.lm2#L138687)
- [`document\xml\xmlBufferWriteChar`](../../docs/core_catalog/bindings/document.lm2#L138688)
- [`document\xml\xmlBufferWriteQuotedString`](../../docs/core_catalog/bindings/document.lm2#L138689)
- [`document\xml\xmlChildElementCount`](../../docs/core_catalog/bindings/document.lm2#L138736)
- [`document\xml\xmlCreateIntSubset`](../../docs/core_catalog/bindings/document.lm2#L138773)
- [`document\xml\xmlDebugCheckDocument`](../../docs/core_catalog/bindings/document.lm2#L138831)
- [`document\xml\xmlDeregisterNodeDefault`](../../docs/core_catalog/bindings/document.lm2#L138844)
- [`document\xml\xmlDocCopyNode`](../../docs/core_catalog/bindings/document.lm2#L138859)
- [`document\xml\xmlDocCopyNodeList`](../../docs/core_catalog/bindings/document.lm2#L138860)
- [`document\xml\xmlDocGetRootElement`](../../docs/core_catalog/bindings/document.lm2#L138867)
- [`document\xml\xmlDocSetRootElement`](../../docs/core_catalog/bindings/document.lm2#L138868)
- [`document\xml\xmlFirstElementChild`](../../docs/core_catalog/bindings/document.lm2#L138885)
- [`document\xml\xmlGetCompressMode`](../../docs/core_catalog/bindings/document.lm2#L138924)
- [`document\xml\xmlGetDocCompressMode`](../../docs/core_catalog/bindings/document.lm2#L138925)
- [`document\xml\xmlGetIntSubset`](../../docs/core_catalog/bindings/document.lm2#L138936)
- [`document\xml\xmlGetLastChild`](../../docs/core_catalog/bindings/document.lm2#L138937)
- [`document\xml\xmlGetLineNo`](../../docs/core_catalog/bindings/document.lm2#L138939)
- [`document\xml\xmlIsBlankNode`](../../docs/core_catalog/bindings/document.lm2#L139000)
- [`document\xml\xmlIsXHTML`](../../docs/core_catalog/bindings/document.lm2#L139011)
- [`document\xml\xmlLastElementChild`](../../docs/core_catalog/bindings/document.lm2#L139014)
- [`document\xml\xmlLinkGetData`](../../docs/core_catalog/bindings/document.lm2#L139016)
- [`document\xml\xmlListAppend`](../../docs/core_catalog/bindings/document.lm2#L139017)
- [`document\xml\xmlListClear`](../../docs/core_catalog/bindings/document.lm2#L139018)
- [`document\xml\xmlListCopy`](../../docs/core_catalog/bindings/document.lm2#L139019)
- [`document\xml\xmlListCreate`](../../docs/core_catalog/bindings/document.lm2#L139020)
- [`document\xml\xmlListDelete`](../../docs/core_catalog/bindings/document.lm2#L139021)
- [`document\xml\xmlListDup`](../../docs/core_catalog/bindings/document.lm2#L139022)
- [`document\xml\xmlListEmpty`](../../docs/core_catalog/bindings/document.lm2#L139023)
- [`document\xml\xmlListEnd`](../../docs/core_catalog/bindings/document.lm2#L139024)
- [`document\xml\xmlListFront`](../../docs/core_catalog/bindings/document.lm2#L139025)
- [`document\xml\xmlListMerge`](../../docs/core_catalog/bindings/document.lm2#L139027)
- [`document\xml\xmlListPopBack`](../../docs/core_catalog/bindings/document.lm2#L139028)
- [`document\xml\xmlListPopFront`](../../docs/core_catalog/bindings/document.lm2#L139029)
- [`document\xml\xmlListPushBack`](../../docs/core_catalog/bindings/document.lm2#L139030)
- [`document\xml\xmlListPushFront`](../../docs/core_catalog/bindings/document.lm2#L139031)
- [`document\xml\xmlListRemoveAll`](../../docs/core_catalog/bindings/document.lm2#L139032)
- [`document\xml\xmlListRemoveFirst`](../../docs/core_catalog/bindings/document.lm2#L139033)
- [`document\xml\xmlListRemoveLast`](../../docs/core_catalog/bindings/document.lm2#L139034)
- [`document\xml\xmlListReverse`](../../docs/core_catalog/bindings/document.lm2#L139035)
- [`document\xml\xmlListReverseSearch`](../../docs/core_catalog/bindings/document.lm2#L139036)
- [`document\xml\xmlListReverseWalk`](../../docs/core_catalog/bindings/document.lm2#L139037)
- [`document\xml\xmlListSearch`](../../docs/core_catalog/bindings/document.lm2#L139038)
- [`document\xml\xmlListSize`](../../docs/core_catalog/bindings/document.lm2#L139039)
- [`document\xml\xmlListSort`](../../docs/core_catalog/bindings/document.lm2#L139040)
- [`document\xml\xmlListWalk`](../../docs/core_catalog/bindings/document.lm2#L139041)
- [`document\xml\xmlNextElementSibling`](../../docs/core_catalog/bindings/document.lm2#L139144)
- [`document\xml\xmlNodeGetAttrValue`](../../docs/core_catalog/bindings/document.lm2#L139151)
- [`document\xml\xmlNodeListGetRawString`](../../docs/core_catalog/bindings/document.lm2#L139158)
- [`document\xml\xmlNodeListGetString`](../../docs/core_catalog/bindings/document.lm2#L139159)
- [`document\xml\xmlPreviousElementSibling`](../../docs/core_catalog/bindings/document.lm2#L139282)
- [`document\xml\xmlRegisterNodeDefault`](../../docs/core_catalog/bindings/document.lm2#L139325)
- [`document\xml\xmlSetCompressMode`](../../docs/core_catalog/bindings/document.lm2#L139400)
- [`document\xml\xmlSetDocCompressMode`](../../docs/core_catalog/bindings/document.lm2#L139401)
- [`document\xml\xmlThrDefDeregisterNodeDefault`](../../docs/core_catalog/bindings/document.lm2#L139601)
- [`document\xml\xmlThrDefRegisterNodeDefault`](../../docs/core_catalog/bindings/document.lm2#L139611)

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
