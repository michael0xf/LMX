# Catalogs and external resources

Catalogs and external resources — the libxml2 library.

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\xml`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L107336) | XML parsing, creation and editing, XPath queries and document validation. |

<a id="purpose-catalogs"></a>
## Catalogs and external resources

XML Catalog maps public or system identifiers to resources. Entities and XInclude obtain external documents through selected loaders and resolution rules.

### XML Catalog entries and resolution

| Arguments | Meaning and use |
| --- | --- |
| `ctxt` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `catal`, `pubID`, `sysID`, `catalogs`, `filename`, `URI`, `type`, `orig` | A catalog and mapping entry: original identifier and replacement URI. Prefer/allow controls selection and permitted catalog sources. |

- [`document\xml\xmlACatalogAdd`](../../docs/core_catalog/bindings/document.lm2#L111488)
- [`document\xml\xmlACatalogDump`](../../docs/core_catalog/bindings/document.lm2#L111441)
- [`document\xml\xmlACatalogRemove`](../../docs/core_catalog/bindings/document.lm2#L111499)
- [`document\xml\xmlACatalogResolve`](../../docs/core_catalog/bindings/document.lm2#L111464)
- [`document\xml\xmlACatalogResolvePublic`](../../docs/core_catalog/bindings/document.lm2#L111452)
- [`document\xml\xmlACatalogResolveSystem`](../../docs/core_catalog/bindings/document.lm2#L111475)
- [`document\xml\xmlACatalogResolveURI`](../../docs/core_catalog/bindings/document.lm2#L111430)
- [`document\xml\xmlCatalogAdd`](../../docs/core_catalog/bindings/document.lm2#L115585)
- [`document\xml\xmlCatalogAddLocal`](../../docs/core_catalog/bindings/document.lm2#L111531)
- [`document\xml\xmlCatalogCleanup`](../../docs/core_catalog/bindings/document.lm2#L116115)
- [`document\xml\xmlCatalogConvert`](../../docs/core_catalog/bindings/document.lm2#L116095)
- [`document\xml\xmlCatalogDump`](../../docs/core_catalog/bindings/document.lm2#L114508)
- [`document\xml\xmlCatalogDumpDoc`](../../docs/core_catalog/bindings/document.lm2#L110677)
- [`document\xml\xmlCatalogFreeLocal`](../../docs/core_catalog/bindings/document.lm2#L111509)
- [`document\xml\xmlCatalogGetDefaults`](../../docs/core_catalog/bindings/document.lm2#L110682)
- [`document\xml\xmlCatalogGetPublic`](../../docs/core_catalog/bindings/document.lm2#L114770)
- [`document\xml\xmlCatalogGetSystem`](../../docs/core_catalog/bindings/document.lm2#L115430)
- [`document\xml\xmlCatalogIsEmpty`](../../docs/core_catalog/bindings/document.lm2#L111409)
- [`document\xml\xmlCatalogLocalResolve`](../../docs/core_catalog/bindings/document.lm2#L111543)
- [`document\xml\xmlCatalogLocalResolveURI`](../../docs/core_catalog/bindings/document.lm2#L111520)
- [`document\xml\xmlCatalogRemove`](../../docs/core_catalog/bindings/document.lm2#L115684)
- [`document\xml\xmlCatalogResolve`](../../docs/core_catalog/bindings/document.lm2#L114786)
- [`document\xml\xmlCatalogResolvePublic`](../../docs/core_catalog/bindings/document.lm2#L114775)
- [`document\xml\xmlCatalogResolveSystem`](../../docs/core_catalog/bindings/document.lm2#L115435)
- [`document\xml\xmlCatalogResolveURI`](../../docs/core_catalog/bindings/document.lm2#L110954)
- [`document\xml\xmlCatalogSetDebug`](../../docs/core_catalog/bindings/document.lm2#L116039)
- [`document\xml\xmlCatalogSetDefaultPrefer`](../../docs/core_catalog/bindings/document.lm2#L110933)
- [`document\xml\xmlCatalogSetDefaults`](../../docs/core_catalog/bindings/document.lm2#L110878)
- [`document\xml\xmlConvertSGMLCatalog`](../../docs/core_catalog/bindings/document.lm2#L111414)
- [`document\xml\xmlCtxtGetCatalogs`](../../docs/core_catalog/bindings/document.lm2#L111912)
- [`document\xml\xmlCtxtSetCatalogs`](../../docs/core_catalog/bindings/document.lm2#L112287)
- [`document\xml\xmlFreeCatalog`](../../docs/core_catalog/bindings/document.lm2#L111419)
- [`document\xml\xmlInitializeCatalog`](../../docs/core_catalog/bindings/document.lm2#L116145)
- [`document\xml\xmlLoadACatalog`](../../docs/core_catalog/bindings/document.lm2#L113678)
- [`document\xml\xmlLoadCatalog`](../../docs/core_catalog/bindings/document.lm2#L113683)
- [`document\xml\xmlLoadCatalogs`](../../docs/core_catalog/bindings/document.lm2#L114733)
- [`document\xml\xmlLoadSGMLSuperCatalog`](../../docs/core_catalog/bindings/document.lm2#L113688)
- [`document\xml\xmlNewCatalog`](../../docs/core_catalog/bindings/document.lm2#L107342)
- [`document\xml\xmlParseCatalogFile`](../../docs/core_catalog/bindings/document.lm2#L113693)

### Entities and external declarations

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `doc`, `ctx` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `name`, `publicId`, `systemId`, `URL`, `ID`, `content`, `type`, `entity` | An entity name, public/system identifier and contents or base URI for external-entity loading. |

- [`document\xml\xmlAddDocEntity`](../../docs/core_catalog/bindings/document.lm2#L109406)
- [`document\xml\xmlAddEntity`](../../docs/core_catalog/bindings/document.lm2#L108167)
- [`document\xml\xmlCopyEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L115466)
- [`document\xml\xmlCreateEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L110687)
- [`document\xml\xmlCreateEntityParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L111014)
- [`document\xml\xmlDebugDumpEntities`](../../docs/core_catalog/bindings/document.lm2#L114601)
- [`document\xml\xmlDumpEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L111372)
- [`document\xml\xmlDumpEntityDecl`](../../docs/core_catalog/bindings/document.lm2#L111303)
- [`document\xml\xmlEncodeEntitiesReentrant`](../../docs/core_catalog/bindings/document.lm2#L113234)
- [`document\xml\xmlFreeEntitiesTable`](../../docs/core_catalog/bindings/document.lm2#L115486)
- [`document\xml\xmlFreeEntity`](../../docs/core_catalog/bindings/document.lm2#L113513)
- [`document\xml\xmlGetDocEntity`](../../docs/core_catalog/bindings/document.lm2#L113250)
- [`document\xml\xmlGetExternalEntityLoader`](../../docs/core_catalog/bindings/document.lm2#L110712)
- [`document\xml\xmlGetParameterEntity`](../../docs/core_catalog/bindings/document.lm2#L113260)
- [`document\xml\xmlGetPredefinedEntity`](../../docs/core_catalog/bindings/document.lm2#L114241)
- [`document\xml\xmlLoadExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L111026)
- [`document\xml\xmlNewEntity`](../../docs/core_catalog/bindings/document.lm2#L109416)
- [`document\xml\xmlNewEntityInputStream`](../../docs/core_catalog/bindings/document.lm2#L112536)
- [`document\xml\xmlNoNetExternalEntityLoader`](../../docs/core_catalog/bindings/document.lm2#L111031)
- [`document\xml\xmlParseCtxtExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L111753)
- [`document\xml\xmlParseEntity`](../../docs/core_catalog/bindings/document.lm2#L113698)
- [`document\xml\xmlParseEntityDecl`](../../docs/core_catalog/bindings/document.lm2#L112092)
- [`document\xml\xmlParseEntityRef`](../../docs/core_catalog/bindings/document.lm2#L112097)
- [`document\xml\xmlParseEntityValue`](../../docs/core_catalog/bindings/document.lm2#L112706)
- [`document\xml\xmlParseExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L110309)
- [`document\xml\xmlSAX2EntityDecl`](../../docs/core_catalog/bindings/document.lm2#L109391)
- [`document\xml\xmlSAX2GetEntity`](../../docs/core_catalog/bindings/document.lm2#L111805)
- [`document\xml\xmlSAX2GetParameterEntity`](../../docs/core_catalog/bindings/document.lm2#L111810)
- [`document\xml\xmlSAX2ResolveEntity`](../../docs/core_catalog/bindings/document.lm2#L111864)
- [`document\xml\xmlSAX2UnparsedEntityDecl`](../../docs/core_catalog/bindings/document.lm2#L111852)
- [`document\xml\xmlSAXParseEntity`](../../docs/core_catalog/bindings/document.lm2#L115206)
- [`document\xml\xmlSetExternalEntityLoader`](../../docs/core_catalog/bindings/document.lm2#L110764)
- [`document\xml\xmlStringDecodeEntities`](../../docs/core_catalog/bindings/document.lm2#L109551)
- [`document\xml\xmlStringLenDecodeEntities`](../../docs/core_catalog/bindings/document.lm2#L109346)
- [`document\xml\xmlSubstituteEntitiesDefault`](../../docs/core_catalog/bindings/document.lm2#L116078)
- [`document\xml\xmlThrDefSubstituteEntitiesDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L116066)

### XInclude and links

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `doc`, `node` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `doc`, `flags`, `tree`, `data`, `handler`, `node`, `func`, `loader` | The document/subtree for XInclude, processing flags and a loader with user data. Loader returns input for an external document. |

- [`document\xml\xlinkGetDefaultDetect`](../../docs/core_catalog/bindings/document.lm2#L110662)
- [`document\xml\xlinkGetDefaultHandler`](../../docs/core_catalog/bindings/document.lm2#L110667)
- [`document\xml\xlinkIsLink`](../../docs/core_catalog/bindings/document.lm2#L113328)
- [`document\xml\xlinkSetDefaultDetect`](../../docs/core_catalog/bindings/document.lm2#L110801)
- [`document\xml\xlinkSetDefaultHandler`](../../docs/core_catalog/bindings/document.lm2#L113805)
- [`document\xml\xmlEncodeSpecialChars`](../../docs/core_catalog/bindings/document.lm2#L113239)
- [`document\xml\xmlXIncludeFreeContext`](../../docs/core_catalog/bindings/document.lm2#L112237)
- [`document\xml\xmlXIncludeGetLastError`](../../docs/core_catalog/bindings/document.lm2#L112242)
- [`document\xml\xmlXIncludeNewContext`](../../docs/core_catalog/bindings/document.lm2#L113095)
- [`document\xml\xmlXIncludeProcess`](../../docs/core_catalog/bindings/document.lm2#L113100)
- [`document\xml\xmlXIncludeProcessFlags`](../../docs/core_catalog/bindings/document.lm2#L107698)
- [`document\xml\xmlXIncludeProcessFlagsData`](../../docs/core_catalog/bindings/document.lm2#L108049)
- [`document\xml\xmlXIncludeProcessNode`](../../docs/core_catalog/bindings/document.lm2#L112772)
- [`document\xml\xmlXIncludeProcessTree`](../../docs/core_catalog/bindings/document.lm2#L115562)
- [`document\xml\xmlXIncludeProcessTreeFlags`](../../docs/core_catalog/bindings/document.lm2#L107882)
- [`document\xml\xmlXIncludeProcessTreeFlagsData`](../../docs/core_catalog/bindings/document.lm2#L108109)
- [`document\xml\xmlXIncludeSetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L108550)
- [`document\xml\xmlXIncludeSetFlags`](../../docs/core_catalog/bindings/document.lm2#L107606)
- [`document\xml\xmlXIncludeSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L108574)

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)
