# Catalogs and external resources

Catalogs and external resources — the libxml2 library.

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\xml`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L119102) | XML parsing, creation and editing, XPath queries and document validation. |

<a id="purpose-catalogs"></a>
## Catalogs and external resources

XML Catalog maps public or system identifiers to resources. Entities and XInclude obtain external documents through selected loaders and resolution rules.

### XML Catalog entries and resolution

| Arguments | Meaning and use |
| --- | --- |
| `ctxt` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `catal`, `pubID`, `sysID`, `catalogs`, `filename`, `URI`, `type`, `orig` | A catalog and mapping entry: original identifier and replacement URI. Prefer/allow controls selection and permitted catalog sources. |

- [`document\xml\xmlACatalogAdd`](../../docs/core_catalog/bindings/document.lm2#L138622)
- [`document\xml\xmlACatalogDump`](../../docs/core_catalog/bindings/document.lm2#L138623)
- [`document\xml\xmlACatalogRemove`](../../docs/core_catalog/bindings/document.lm2#L138624)
- [`document\xml\xmlACatalogResolve`](../../docs/core_catalog/bindings/document.lm2#L138625)
- [`document\xml\xmlACatalogResolvePublic`](../../docs/core_catalog/bindings/document.lm2#L138626)
- [`document\xml\xmlACatalogResolveSystem`](../../docs/core_catalog/bindings/document.lm2#L138627)
- [`document\xml\xmlACatalogResolveURI`](../../docs/core_catalog/bindings/document.lm2#L138628)
- [`document\xml\xmlCatalogAdd`](../../docs/core_catalog/bindings/document.lm2#L138701)
- [`document\xml\xmlCatalogAddLocal`](../../docs/core_catalog/bindings/document.lm2#L138702)
- [`document\xml\xmlCatalogCleanup`](../../docs/core_catalog/bindings/document.lm2#L138703)
- [`document\xml\xmlCatalogConvert`](../../docs/core_catalog/bindings/document.lm2#L138704)
- [`document\xml\xmlCatalogDump`](../../docs/core_catalog/bindings/document.lm2#L138705)
- [`document\xml\xmlCatalogDumpDoc`](../../docs/core_catalog/bindings/document.lm2#L138706)
- [`document\xml\xmlCatalogFreeLocal`](../../docs/core_catalog/bindings/document.lm2#L138707)
- [`document\xml\xmlCatalogGetDefaults`](../../docs/core_catalog/bindings/document.lm2#L138708)
- [`document\xml\xmlCatalogGetPublic`](../../docs/core_catalog/bindings/document.lm2#L138709)
- [`document\xml\xmlCatalogGetSystem`](../../docs/core_catalog/bindings/document.lm2#L138710)
- [`document\xml\xmlCatalogIsEmpty`](../../docs/core_catalog/bindings/document.lm2#L138711)
- [`document\xml\xmlCatalogLocalResolve`](../../docs/core_catalog/bindings/document.lm2#L138712)
- [`document\xml\xmlCatalogLocalResolveURI`](../../docs/core_catalog/bindings/document.lm2#L138713)
- [`document\xml\xmlCatalogRemove`](../../docs/core_catalog/bindings/document.lm2#L138714)
- [`document\xml\xmlCatalogResolve`](../../docs/core_catalog/bindings/document.lm2#L138715)
- [`document\xml\xmlCatalogResolvePublic`](../../docs/core_catalog/bindings/document.lm2#L138716)
- [`document\xml\xmlCatalogResolveSystem`](../../docs/core_catalog/bindings/document.lm2#L138717)
- [`document\xml\xmlCatalogResolveURI`](../../docs/core_catalog/bindings/document.lm2#L138718)
- [`document\xml\xmlCatalogSetDebug`](../../docs/core_catalog/bindings/document.lm2#L138719)
- [`document\xml\xmlCatalogSetDefaultPrefer`](../../docs/core_catalog/bindings/document.lm2#L138720)
- [`document\xml\xmlCatalogSetDefaults`](../../docs/core_catalog/bindings/document.lm2#L138721)
- [`document\xml\xmlConvertSGMLCatalog`](../../docs/core_catalog/bindings/document.lm2#L138747)
- [`document\xml\xmlCtxtGetCatalogs`](../../docs/core_catalog/bindings/document.lm2#L138779)
- [`document\xml\xmlCtxtSetCatalogs`](../../docs/core_catalog/bindings/document.lm2#L138812)
- [`document\xml\xmlFreeCatalog`](../../docs/core_catalog/bindings/document.lm2#L138889)
- [`document\xml\xmlInitializeCatalog`](../../docs/core_catalog/bindings/document.lm2#L138995)
- [`document\xml\xmlLoadACatalog`](../../docs/core_catalog/bindings/document.lm2#L139042)
- [`document\xml\xmlLoadCatalog`](../../docs/core_catalog/bindings/document.lm2#L139043)
- [`document\xml\xmlLoadCatalogs`](../../docs/core_catalog/bindings/document.lm2#L139044)
- [`document\xml\xmlLoadSGMLSuperCatalog`](../../docs/core_catalog/bindings/document.lm2#L139046)
- [`document\xml\xmlNewCatalog`](../../docs/core_catalog/bindings/document.lm2#L139090)
- [`document\xml\xmlParseCatalogFile`](../../docs/core_catalog/bindings/document.lm2#L139189)

### Entities and external declarations

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `doc`, `ctx` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `name`, `publicId`, `systemId`, `URL`, `ID`, `content`, `type`, `entity` | An entity name, public/system identifier and contents or base URI for external-entity loading. |

- [`document\xml\xmlAddDocEntity`](../../docs/core_catalog/bindings/document.lm2#L138632)
- [`document\xml\xmlAddEntity`](../../docs/core_catalog/bindings/document.lm2#L138636)
- [`document\xml\xmlCopyEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L138756)
- [`document\xml\xmlCreateEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L138768)
- [`document\xml\xmlCreateEntityParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L138769)
- [`document\xml\xmlDebugDumpEntities`](../../docs/core_catalog/bindings/document.lm2#L138837)
- [`document\xml\xmlDumpEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L138873)
- [`document\xml\xmlDumpEntityDecl`](../../docs/core_catalog/bindings/document.lm2#L138874)
- [`document\xml\xmlEncodeEntitiesReentrant`](../../docs/core_catalog/bindings/document.lm2#L138878)
- [`document\xml\xmlFreeEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L138895)
- [`document\xml\xmlFreeEntity`](../../docs/core_catalog/bindings/document.lm2#L138896)
- [`document\xml\xmlGetDocEntity`](../../docs/core_catalog/bindings/document.lm2#L138926)
- [`document\xml\xmlGetExternalEntityLoader`](../../docs/core_catalog/bindings/document.lm2#L138934)
- [`document\xml\xmlGetParameterEntity`](../../docs/core_catalog/bindings/document.lm2#L138945)
- [`document\xml\xmlGetPredefinedEntity`](../../docs/core_catalog/bindings/document.lm2#L138946)
- [`document\xml\xmlLoadExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L139045)
- [`document\xml\xmlNewEntity`](../../docs/core_catalog/bindings/document.lm2#L139108)
- [`document\xml\xmlNewEntityInputStream`](../../docs/core_catalog/bindings/document.lm2#L139109)
- [`document\xml\xmlNoNetExternalEntityLoader`](../../docs/core_catalog/bindings/document.lm2#L139145)
- [`document\xml\xmlParseCtxtExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L139196)
- [`document\xml\xmlParseEntity`](../../docs/core_catalog/bindings/document.lm2#L139210)
- [`document\xml\xmlParseEntityDecl`](../../docs/core_catalog/bindings/document.lm2#L139211)
- [`document\xml\xmlParseEntityRef`](../../docs/core_catalog/bindings/document.lm2#L139212)
- [`document\xml\xmlParseEntityValue`](../../docs/core_catalog/bindings/document.lm2#L139213)
- [`document\xml\xmlParseExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L139217)
- [`document\xml\xmlSAX2EntityDecl`](../../docs/core_catalog/bindings/document.lm2#L139343)
- [`document\xml\xmlSAX2GetEntity`](../../docs/core_catalog/bindings/document.lm2#L139346)
- [`document\xml\xmlSAX2GetParameterEntity`](../../docs/core_catalog/bindings/document.lm2#L139348)
- [`document\xml\xmlSAX2ResolveEntity`](../../docs/core_catalog/bindings/document.lm2#L139361)
- [`document\xml\xmlSAX2UnparsedEntityDecl`](../../docs/core_catalog/bindings/document.lm2#L139366)
- [`document\xml\xmlSAXParseEntity`](../../docs/core_catalog/bindings/document.lm2#L139370)
- [`document\xml\xmlSetExternalEntityLoader`](../../docs/core_catalog/bindings/document.lm2#L139402)
- [`document\xml\xmlStringDecodeEntities`](../../docs/core_catalog/bindings/document.lm2#L139434)
- [`document\xml\xmlStringLenDecodeEntities`](../../docs/core_catalog/bindings/document.lm2#L139436)
- [`document\xml\xmlSubstituteEntitiesDefault`](../../docs/core_catalog/bindings/document.lm2#L139446)
- [`document\xml\xmlThrDefSubstituteEntitiesDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L139615)

### XInclude and links

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `doc`, `node` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `doc`, `flags`, `tree`, `data`, `handler`, `node`, `func`, `loader` | The document/subtree for XInclude, processing flags and a loader with user data. Loader returns input for an external document. |

- [`document\xml\xlinkGetDefaultDetect`](../../docs/core_catalog/bindings/document.lm2#L138617)
- [`document\xml\xlinkGetDefaultHandler`](../../docs/core_catalog/bindings/document.lm2#L138618)
- [`document\xml\xlinkIsLink`](../../docs/core_catalog/bindings/document.lm2#L138619)
- [`document\xml\xlinkSetDefaultDetect`](../../docs/core_catalog/bindings/document.lm2#L138620)
- [`document\xml\xlinkSetDefaultHandler`](../../docs/core_catalog/bindings/document.lm2#L138621)
- [`document\xml\xmlEncodeSpecialChars`](../../docs/core_catalog/bindings/document.lm2#L138879)
- [`document\xml\xmlXIncludeFreeContext`](../../docs/core_catalog/bindings/document.lm2#L139663)
- [`document\xml\xmlXIncludeGetLastError`](../../docs/core_catalog/bindings/document.lm2#L139664)
- [`document\xml\xmlXIncludeNewContext`](../../docs/core_catalog/bindings/document.lm2#L139665)
- [`document\xml\xmlXIncludeProcess`](../../docs/core_catalog/bindings/document.lm2#L139666)
- [`document\xml\xmlXIncludeProcessFlags`](../../docs/core_catalog/bindings/document.lm2#L139667)
- [`document\xml\xmlXIncludeProcessFlagsData`](../../docs/core_catalog/bindings/document.lm2#L139668)
- [`document\xml\xmlXIncludeProcessNode`](../../docs/core_catalog/bindings/document.lm2#L139669)
- [`document\xml\xmlXIncludeProcessTree`](../../docs/core_catalog/bindings/document.lm2#L139670)
- [`document\xml\xmlXIncludeProcessTreeFlags`](../../docs/core_catalog/bindings/document.lm2#L139671)
- [`document\xml\xmlXIncludeProcessTreeFlagsData`](../../docs/core_catalog/bindings/document.lm2#L139672)
- [`document\xml\xmlXIncludeSetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L139673)
- [`document\xml\xmlXIncludeSetFlags`](../../docs/core_catalog/bindings/document.lm2#L139674)
- [`document\xml\xmlXIncludeSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L139675)

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)
