# Узлы, атрибуты и дерево

Узлы, атрибуты и дерево — библиотеки Apache APR-util и libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-tree"></a>
## Узлы, атрибуты и дерево

Дерево связывает документ, элементы, текст и атрибуты. Узел можно создать, присоединить, скопировать или отсоединить; освобождение отсоединённого узла выполняют с учётом его владельца.

### Создание, копирование и освобождение

- `document\xml\xmlCopyDoc`
- `document\xml\xmlCopyNamespace`
- `document\xml\xmlCopyNamespaceList`
- `document\xml\xmlCopyNode`
- `document\xml\xmlCopyNodeList`
- `document\xml\xmlCopyProp`
- `document\xml\xmlCopyPropList`
- `document\xml\xmlFreeDoc`
- `document\xml\xmlFreeNode`
- `document\xml\xmlFreeNodeList`
- `document\xml\xmlFreeNs`
- `document\xml\xmlFreeNsList`
- `document\xml\xmlFreeProp`
- `document\xml\xmlFreePropList`
- `document\xml\xmlNewCDataBlock`
- `document\xml\xmlNewCharRef`
- `document\xml\xmlNewChild`
- `document\xml\xmlNewComment`
- `document\xml\xmlNewDoc`
- `document\xml\xmlNewDocComment`
- `document\xml\xmlNewDocFragment`
- `document\xml\xmlNewDocNode`
- `document\xml\xmlNewDocNodeEatName`
- `document\xml\xmlNewDocPI`
- `document\xml\xmlNewDocProp`
- `document\xml\xmlNewDocRawNode`
- `document\xml\xmlNewDocText`
- `document\xml\xmlNewDocTextLen`
- `document\xml\xmlNewNode`
- `document\xml\xmlNewNodeEatName`
- `document\xml\xmlNewNs`
- `document\xml\xmlNewNsProp`
- `document\xml\xmlNewNsPropEatName`
- `document\xml\xmlNewPI`
- `document\xml\xmlNewProp`
- `document\xml\xmlNewReference`
- `document\xml\xmlNewText`
- `document\xml\xmlNewTextChild`
- `document\xml\xmlNewTextLen`

### Связи, вставка и удаление узлов

- `document\xml\xmlAddChild`
- `document\xml\xmlAddChildList`
- `document\xml\xmlAddNextSibling`
- `document\xml\xmlAddPrevSibling`
- `document\xml\xmlAddSibling`
- `document\xml\xmlDOMWrapAdoptNode`
- `document\xml\xmlDOMWrapCloneNode`
- `document\xml\xmlDOMWrapReconcileNamespaces`
- `document\xml\xmlDOMWrapRemoveNode`
- `document\xml\xmlReconciliateNs`
- `document\xml\xmlReplaceNode`
- `document\xml\xmlSetListDoc`
- `document\xml\xmlSetTreeDoc`
- `document\xml\xmlUnlinkNode`

### Атрибуты, пространства имён и текст

- `document\xml\xmlAttrSerializeTxtContent`
- `document\xml\xmlBufContent`
- `document\xml\xmlBufGetNodeContent`
- `document\xml\xmlBufferContent`
- `document\xml\xmlBufferSetAllocationScheme`
- `document\xml\xmlBuildQName`
- `document\xml\xmlGetBufferAllocationScheme`
- `document\xml\xmlGetNoNsProp`
- `document\xml\xmlGetNodePath`
- `document\xml\xmlGetNsList`
- `document\xml\xmlGetNsListSafe`
- `document\xml\xmlGetNsProp`
- `document\xml\xmlGetProp`
- `document\xml\xmlHasNsProp`
- `document\xml\xmlHasProp`
- `document\xml\xmlListInsert`
- `document\xml\xmlNodeAddContent`
- `document\xml\xmlNodeAddContentLen`
- `document\xml\xmlNodeBufGetContent`
- `document\xml\xmlNodeGetBase`
- `document\xml\xmlNodeGetBaseSafe`
- `document\xml\xmlNodeGetContent`
- `document\xml\xmlNodeGetLang`
- `document\xml\xmlNodeGetSpacePreserve`
- `document\xml\xmlNodeIsText`
- `document\xml\xmlNodeSetBase`
- `document\xml\xmlNodeSetContent`
- `document\xml\xmlNodeSetContentLen`
- `document\xml\xmlNodeSetLang`
- `document\xml\xmlNodeSetName`
- `document\xml\xmlNodeSetSpacePreserve`
- `document\xml\xmlNormalizeWindowsPath`
- `document\xml\xmlRemoveProp`
- `document\xml\xmlSearchNs`
- `document\xml\xmlSearchNsByHref`
- `document\xml\xmlSetBufferAllocationScheme`
- `document\xml\xmlSetNs`
- `document\xml\xmlSetNsProp`
- `document\xml\xmlSetProp`
- `document\xml\xmlSplitQName2`
- `document\xml\xmlSplitQName3`
- `document\xml\xmlTextConcat`
- `document\xml\xmlTextMerge`
- `document\xml\xmlUnsetNsProp`
- `document\xml\xmlUnsetProp`

### Списки, буферы и сведения о дереве

- `document\xml\apr_xml_empty_elem`
- `document\xml\xmlBufEnd`
- `document\xml\xmlBufShrink`
- `document\xml\xmlBufUse`
- `document\xml\xmlBufferAdd`
- `document\xml\xmlBufferAddHead`
- `document\xml\xmlBufferCCat`
- `document\xml\xmlBufferCat`
- `document\xml\xmlBufferCreate`
- `document\xml\xmlBufferCreateSize`
- `document\xml\xmlBufferCreateStatic`
- `document\xml\xmlBufferDetach`
- `document\xml\xmlBufferEmpty`
- `document\xml\xmlBufferFree`
- `document\xml\xmlBufferGrow`
- `document\xml\xmlBufferLength`
- `document\xml\xmlBufferResize`
- `document\xml\xmlBufferShrink`
- `document\xml\xmlBufferWriteCHAR`
- `document\xml\xmlBufferWriteChar`
- `document\xml\xmlBufferWriteQuotedString`
- `document\xml\xmlChildElementCount`
- `document\xml\xmlCreateIntSubset`
- `document\xml\xmlDebugCheckDocument`
- `document\xml\xmlDeregisterNodeDefault`
- `document\xml\xmlDocCopyNode`
- `document\xml\xmlDocCopyNodeList`
- `document\xml\xmlDocGetRootElement`
- `document\xml\xmlDocSetRootElement`
- `document\xml\xmlFirstElementChild`
- `document\xml\xmlGetCompressMode`
- `document\xml\xmlGetDocCompressMode`
- `document\xml\xmlGetIntSubset`
- `document\xml\xmlGetLastChild`
- `document\xml\xmlGetLineNo`
- `document\xml\xmlIsBlankNode`
- `document\xml\xmlIsXHTML`
- `document\xml\xmlLastElementChild`
- `document\xml\xmlLinkGetData`
- `document\xml\xmlListAppend`
- `document\xml\xmlListClear`
- `document\xml\xmlListCopy`
- `document\xml\xmlListCreate`
- `document\xml\xmlListDelete`
- `document\xml\xmlListDup`
- `document\xml\xmlListEmpty`
- `document\xml\xmlListEnd`
- `document\xml\xmlListFront`
- `document\xml\xmlListMerge`
- `document\xml\xmlListPopBack`
- `document\xml\xmlListPopFront`
- `document\xml\xmlListPushBack`
- `document\xml\xmlListPushFront`
- `document\xml\xmlListRemoveAll`
- `document\xml\xmlListRemoveFirst`
- `document\xml\xmlListRemoveLast`
- `document\xml\xmlListReverse`
- `document\xml\xmlListReverseSearch`
- `document\xml\xmlListReverseWalk`
- `document\xml\xmlListSearch`
- `document\xml\xmlListSize`
- `document\xml\xmlListSort`
- `document\xml\xmlListWalk`
- `document\xml\xmlNextElementSibling`
- `document\xml\xmlNodeGetAttrValue`
- `document\xml\xmlNodeListGetRawString`
- `document\xml\xmlNodeListGetString`
- `document\xml\xmlPreviousElementSibling`
- `document\xml\xmlRegisterNodeDefault`
- `document\xml\xmlSetCompressMode`
- `document\xml\xmlSetDocCompressMode`
- `document\xml\xmlThrDefDeregisterNodeDefault`
- `document\xml\xmlThrDefRegisterNodeDefault`

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
