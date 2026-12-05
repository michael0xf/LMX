# Каталоги и внешние ресурсы

Каталоги и внешние ресурсы — библиотека libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-catalogs"></a>
## Каталоги и внешние ресурсы

XML Catalog сопоставляет публичные или системные идентификаторы с ресурсами. Сущности и XInclude используют внешние документы через выбранные загрузчики и правила разрешения имён.

### Записи и поиск в XML Catalog

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `catal`, `pubID`, `sysID`, `catalogs`, `filename`, `URI`, `type`, `orig` | Каталог и запись сопоставления: исходный идентификатор и заменяющий URI. Prefer/allow управляют выбором и разрешёнными источниками каталогов. |

- [`document\xml\xmlACatalogAdd`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13142)
- [`document\xml\xmlACatalogDump`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13157)
- [`document\xml\xmlACatalogRemove`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13170)
- [`document\xml\xmlACatalogResolve`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13183)
- [`document\xml\xmlACatalogResolvePublic`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13197)
- [`document\xml\xmlACatalogResolveSystem`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13210)
- [`document\xml\xmlACatalogResolveURI`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13223)
- [`document\xml\xmlCatalogAdd`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14254)
- [`document\xml\xmlCatalogAddLocal`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14268)
- [`document\xml\xmlCatalogCleanup`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L11818)
- [`document\xml\xmlCatalogConvert`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L11823)
- [`document\xml\xmlCatalogDump`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14281)
- [`document\xml\xmlCatalogDumpDoc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14293)
- [`document\xml\xmlCatalogFreeLocal`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14304)
- [`document\xml\xmlCatalogGetDefaults`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14316)
- [`document\xml\xmlCatalogGetPublic`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14327)
- [`document\xml\xmlCatalogGetSystem`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14339)
- [`document\xml\xmlCatalogIsEmpty`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14351)
- [`document\xml\xmlCatalogLocalResolve`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14363)
- [`document\xml\xmlCatalogLocalResolveURI`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14377)
- [`document\xml\xmlCatalogRemove`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14390)
- [`document\xml\xmlCatalogResolve`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14402)
- [`document\xml\xmlCatalogResolvePublic`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14415)
- [`document\xml\xmlCatalogResolveSystem`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14427)
- [`document\xml\xmlCatalogResolveURI`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14439)
- [`document\xml\xmlCatalogSetDebug`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L11829)
- [`document\xml\xmlCatalogSetDefaultPrefer`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14451)
- [`document\xml\xmlCatalogSetDefaults`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14463)
- [`document\xml\xmlConvertSGMLCatalog`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14670)
- [`document\xml\xmlCtxtGetCatalogs`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15081)
- [`document\xml\xmlCtxtSetCatalogs`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15523)
- [`document\xml\xmlFreeCatalog`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16517)
- [`document\xml\xmlInitializeCatalog`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L11932)
- [`document\xml\xmlLoadACatalog`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18264)
- [`document\xml\xmlLoadCatalog`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18276)
- [`document\xml\xmlLoadCatalogs`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18288)
- [`document\xml\xmlLoadSGMLSuperCatalog`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18314)
- [`document\xml\xmlNewCatalog`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18809)
- [`document\xml\xmlParseCatalogFile`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20131)

### Сущности и внешние объявления

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `doc`, `ctx` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `name`, `publicId`, `systemId`, `URL`, `ID`, `content`, `type`, `entity` | Имя сущности, публичный/системный идентификатор и содержимое либо базовый URI для загрузки внешней сущности. |

- [`document\xml\xmlAddDocEntity`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13282)
- [`document\xml\xmlAddEntity`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13345)
- [`document\xml\xmlCopyEntitiesTable`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14783)
- [`document\xml\xmlCreateEntitiesTable`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14935)
- [`document\xml\xmlCreateEntityParserCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14946)
- [`document\xml\xmlDebugDumpEntities`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15864)
- [`document\xml\xmlDumpEntitiesTable`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16313)
- [`document\xml\xmlDumpEntityDecl`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16326)
- [`document\xml\xmlEncodeEntitiesReentrant`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16379)
- [`document\xml\xmlFreeEntitiesTable`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16590)
- [`document\xml\xmlFreeEntity`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16602)
- [`document\xml\xmlGetDocEntity`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16957)
- [`document\xml\xmlGetExternalEntityLoader`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17064)
- [`document\xml\xmlGetParameterEntity`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17201)
- [`document\xml\xmlGetPredefinedEntity`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17214)
- [`document\xml\xmlLoadExternalEntity`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18300)
- [`document\xml\xmlNewEntity`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19054)
- [`document\xml\xmlNewEntityInputStream`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19071)
- [`document\xml\xmlNoNetExternalEntityLoader`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19543)
- [`document\xml\xmlParseCtxtExternalEntity`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20219)
- [`document\xml\xmlParseEntity`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20396)
- [`document\xml\xmlParseEntityDecl`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20408)
- [`document\xml\xmlParseEntityRef`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20420)
- [`document\xml\xmlParseEntityValue`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20432)
- [`document\xml\xmlParseExternalEntity`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20482)
- [`document\xml\xmlSAX2EntityDecl`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22380)
- [`document\xml\xmlSAX2GetEntity`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22424)
- [`document\xml\xmlSAX2GetParameterEntity`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22449)
- [`document\xml\xmlSAX2ResolveEntity`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22618)
- [`document\xml\xmlSAX2UnparsedEntityDecl`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22691)
- [`document\xml\xmlSAXParseEntity`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22735)
- [`document\xml\xmlSetExternalEntityLoader`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24105)
- [`document\xml\xmlStringDecodeEntities`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24533)
- [`document\xml\xmlStringLenDecodeEntities`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24563)
- [`document\xml\xmlSubstituteEntitiesDefault`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12140)
- [`document\xml\xmlThrDefSubstituteEntitiesDefaultValue`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12212)

### XInclude и ссылки

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `doc`, `node` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `doc`, `flags`, `tree`, `data`, `handler`, `node`, `func`, `loader` | Документ/поддерево для XInclude, флаги обработки и загрузчик с пользовательскими данными. Loader возвращает вход внешнего документа. |

- [`document\xml\xlinkGetDefaultDetect`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13083)
- [`document\xml\xlinkGetDefaultHandler`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13094)
- [`document\xml\xlinkIsLink`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13105)
- [`document\xml\xlinkSetDefaultDetect`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13118)
- [`document\xml\xlinkSetDefaultHandler`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13130)
- [`document\xml\xmlEncodeSpecialChars`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16392)
- [`document\xml\xmlXIncludeFreeContext`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27451)
- [`document\xml\xmlXIncludeGetLastError`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27463)
- [`document\xml\xmlXIncludeNewContext`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27475)
- [`document\xml\xmlXIncludeProcess`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27487)
- [`document\xml\xmlXIncludeProcessFlags`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27499)
- [`document\xml\xmlXIncludeProcessFlagsData`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27512)
- [`document\xml\xmlXIncludeProcessNode`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27526)
- [`document\xml\xmlXIncludeProcessTree`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27539)
- [`document\xml\xmlXIncludeProcessTreeFlags`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27551)
- [`document\xml\xmlXIncludeProcessTreeFlagsData`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27564)
- [`document\xml\xmlXIncludeSetErrorHandler`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27578)
- [`document\xml\xmlXIncludeSetFlags`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27592)
- [`document\xml\xmlXIncludeSetResourceLoader`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27605)

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
