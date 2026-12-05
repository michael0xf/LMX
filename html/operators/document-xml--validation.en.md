# DTD and document validation

DTD and document validation — the libxml2 library.

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\xml`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) | XML parsing, creation and editing, XPath queries and document validation. |

<a id="purpose-validation"></a>
## DTD and document validation

A DTD declares elements, attributes and entities. Validation compares a document with those declarations; DTD writer functions produce declaration text rather than validate a document.

### Writing DTD declarations

| Arguments | Meaning and use |
| --- | --- |
| `writer` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `name`, `pubid`, `sysid`, `content` | DTD declaration name/content: element, attribute, entity or notation. Type/defaultValue sets type/default value; public/system IDs identify an external resource. |
| `writer`, `format`, `pe`, `varargs`, `argptr`, `ndataid`, `subset` | Writer and declaration format; pe selects a parameter entity, ndataid identifies an external unparsed entity’s notation, and subset supplies DTD text. |

- [`document\xml\xmlTextWriterEndDTD`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25755)
- [`document\xml\xmlTextWriterEndDTDAttlist`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25767)
- [`document\xml\xmlTextWriterEndDTDElement`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25779)
- [`document\xml\xmlTextWriterEndDTDEntity`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25791)
- [`document\xml\xmlTextWriterStartDTD`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25954)
- [`document\xml\xmlTextWriterStartDTDAttlist`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25969)
- [`document\xml\xmlTextWriterStartDTDElement`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25982)
- [`document\xml\xmlTextWriterStartDTDEntity`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25995)
- [`document\xml\xmlTextWriterWriteDTD`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26151)
- [`document\xml\xmlTextWriterWriteDTDAttlist`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26167)
- [`document\xml\xmlTextWriterWriteDTDElement`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26181)
- [`document\xml\xmlTextWriterWriteDTDEntity`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26195)
- [`document\xml\xmlTextWriterWriteDTDExternalEntity`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26213)
- [`document\xml\xmlTextWriterWriteDTDExternalEntityContents`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26230)
- [`document\xml\xmlTextWriterWriteDTDInternalEntity`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26245)
- [`document\xml\xmlTextWriterWriteDTDNotation`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26260)
- [`document\xml\xmlTextWriterWriteFormatDTD`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26365)
- [`document\xml\xmlTextWriterWriteFormatDTDAttlist`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26382)
- [`document\xml\xmlTextWriterWriteFormatDTDElement`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26397)
- [`document\xml\xmlTextWriterWriteFormatDTDInternalEntity`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26412)
- [`document\xml\xmlTextWriterWriteVFormatDTD`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26617)
- [`document\xml\xmlTextWriterWriteVFormatDTDAttlist`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26634)
- [`document\xml\xmlTextWriterWriteVFormatDTDElement`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26649)
- [`document\xml\xmlTextWriterWriteVFormatDTDInternalEntity`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26664)

### Validating documents and values

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `doc`, `elem`, `reader` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `value`, `elem`, `attr`, `name`, `dtd`, `type` | DTD declaration name/content: element, attribute, entity or notation. Type/defaultValue sets type/default value; public/system IDs identify an external resource. |
| `doc`, `value`, `elem`, `attr`, `reader`, `options`, `qname`, `rng` | A document, node or text value/length to validate and its DTD/Relax NG/XSD model. QName/namespace identifies the element under validation. |

- [`document\xml\xmlCtxtGetValidCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15273)
- [`document\xml\xmlCtxtValidateDocument`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15656)
- [`document\xml\xmlCtxtValidateDtd`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15669)
- [`document\xml\xmlFreeValidCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16866)
- [`document\xml\xmlIsBaseChar`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L11943)
- [`document\xml\xmlIsBlank`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L11951)
- [`document\xml\xmlIsChar`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L11959)
- [`document\xml\xmlIsCombining`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L11967)
- [`document\xml\xmlIsDigit`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L11975)
- [`document\xml\xmlIsExtender`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L11983)
- [`document\xml\xmlIsID`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17855)
- [`document\xml\xmlIsIdeographic`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L11991)
- [`document\xml\xmlIsMixedElement`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17869)
- [`document\xml\xmlIsPubidChar`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12007)
- [`document\xml\xmlIsRef`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17882)
- [`document\xml\xmlNewValidCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19508)
- [`document\xml\xmlTextReaderRelaxNGValidate`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25519)
- [`document\xml\xmlTextReaderRelaxNGValidateCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25532)
- [`document\xml\xmlTextReaderSchemaValidate`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25546)
- [`document\xml\xmlTextReaderSchemaValidateCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25559)
- [`document\xml\xmlValidCtxtNormalizeAttributeValue`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27050)
- [`document\xml\xmlValidateAttributeDecl`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27111)
- [`document\xml\xmlValidateAttributeValue`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27125)
- [`document\xml\xmlValidateDocument`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27138)
- [`document\xml\xmlValidateDocumentFinal`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27151)
- [`document\xml\xmlValidateDtd`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27164)
- [`document\xml\xmlValidateDtdFinal`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27178)
- [`document\xml\xmlValidateElement`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27191)
- [`document\xml\xmlValidateElementDecl`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27205)
- [`document\xml\xmlValidateNCName`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27219)
- [`document\xml\xmlValidateNMToken`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27232)
- [`document\xml\xmlValidateName`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27245)
- [`document\xml\xmlValidateNameValue`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27258)
- [`document\xml\xmlValidateNamesValue`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27270)
- [`document\xml\xmlValidateNmtokenValue`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27282)
- [`document\xml\xmlValidateNmtokensValue`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27294)
- [`document\xml\xmlValidateNotationDecl`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27306)
- [`document\xml\xmlValidateNotationUse`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27320)
- [`document\xml\xmlValidateOneAttribute`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27334)
- [`document\xml\xmlValidateOneElement`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27350)
- [`document\xml\xmlValidateOneNamespace`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27364)
- [`document\xml\xmlValidatePopElement`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27381)
- [`document\xml\xmlValidatePushCData`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27396)
- [`document\xml\xmlValidatePushElement`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27410)
- [`document\xml\xmlValidateQName`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27425)
- [`document\xml\xmlValidateRoot`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27438)

### Declarations, IDs and references

| Arguments | Meaning and use |
| --- | --- |
| `doc`, `ctxt`, `elem`, `cur`, `ctx`, `reader` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `name`, `table`, `dtd`, `publicId`, `systemId`, `content`, `attr`, `elem` | DTD declaration name/content: element, attribute, entity or notation. Type/defaultValue sets type/default value; public/system IDs identify an external resource. |

- [`document\xml\xmlAddAttributeDecl`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13236)
- [`document\xml\xmlAddDtdEntity`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13299)
- [`document\xml\xmlAddElementDecl`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13316)
- [`document\xml\xmlAddID`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13364)
- [`document\xml\xmlAddIDSafe`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13379)
- [`document\xml\xmlAddNotationDecl`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13405)
- [`document\xml\xmlAddRef`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13434)
- [`document\xml\xmlCharInRange`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14547)
- [`document\xml\xmlCopyAttributeTable`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14682)
- [`document\xml\xmlCopyDocElementContent`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14734)
- [`document\xml\xmlCopyDtd`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14747)
- [`document\xml\xmlCopyElementContent`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14759)
- [`document\xml\xmlCopyElementTable`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14771)
- [`document\xml\xmlCopyEnumeration`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14795)
- [`document\xml\xmlCopyNotationTable`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14869)
- [`document\xml\xmlCreateEnumeration`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14960)
- [`document\xml\xmlCtxtGetDeclaredEncoding`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15093)
- [`document\xml\xmlCtxtParseDtd`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15361)
- [`document\xml\xmlDebugDumpDTD`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15825)
- [`document\xml\xmlDumpAttributeDecl`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16261)
- [`document\xml\xmlDumpAttributeTable`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16274)
- [`document\xml\xmlDumpElementDecl`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16287)
- [`document\xml\xmlDumpElementTable`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16300)
- [`document\xml\xmlDumpNotationDecl`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16339)
- [`document\xml\xmlDumpNotationTable`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16352)
- [`document\xml\xmlFreeAttributeTable`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16493)
- [`document\xml\xmlFreeDocElementContent`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16541)
- [`document\xml\xmlFreeDtd`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16554)
- [`document\xml\xmlFreeElementContent`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16566)
- [`document\xml\xmlFreeElementTable`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16578)
- [`document\xml\xmlFreeEnumeration`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16614)
- [`document\xml\xmlFreeIDTable`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16626)
- [`document\xml\xmlFreeNotationTable`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16686)
- [`document\xml\xmlFreeRefTable`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16806)
- [`document\xml\xmlGetDtdAttrDesc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16970)
- [`document\xml\xmlGetDtdElementDesc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16984)
- [`document\xml\xmlGetDtdEntity`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16997)
- [`document\xml\xmlGetDtdNotationDesc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17010)
- [`document\xml\xmlGetDtdQAttrDesc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17023)
- [`document\xml\xmlGetDtdQElementDesc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17038)
- [`document\xml\xmlGetID`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17075)
- [`document\xml\xmlGetRefs`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17239)
- [`document\xml\xmlIOParseDTD`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17792)
- [`document\xml\xmlNewDocElementContent`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18900)
- [`document\xml\xmlNewDtd`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19026)
- [`document\xml\xmlNewElementContent`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19041)
- [`document\xml\xmlParseDTD`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20234)
- [`document\xml\xmlParseNotationDecl`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20617)
- [`document\xml\xmlParseNotationType`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20629)
- [`document\xml\xmlParserValidityError`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21109)
- [`document\xml\xmlParserValidityWarning`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21123)
- [`document\xml\xmlRemoveID`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22203)
- [`document\xml\xmlRemoveRef`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22228)
- [`document\xml\xmlSAX2NotationDecl`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22576)
- [`document\xml\xmlSAXParseDTD`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22707)
- [`document\xml\xmlSnprintfElementContent`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24237)
- [`document\xml\xmlSprintfElementContent`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24292)
- [`document\xml\xmlTextReaderIsValid`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25175)
- [`document\xml\xmlThrDefDoValidityCheckingDefaultValue`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12148)
- [`document\xml\xmlThrDefLoadExtDtdDefaultValue`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12188)
- [`document\xml\xmlValidBuildContentModel`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27037)
- [`document\xml\xmlValidGetPotentialChildren`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27066)
- [`document\xml\xmlValidGetValidElements`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27081)
- [`document\xml\xmlValidNormalizeAttributeValue`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L27096)

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)
