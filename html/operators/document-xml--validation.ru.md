# DTD и проверка документа

DTD и проверка документа — библиотека libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-validation"></a>
## DTD и проверка документа

DTD задаёт объявления элементов, атрибутов и сущностей. Проверка сопоставляет документ с этими объявлениями; функции writer для DTD формируют текст объявления, а не проверяют документ.

### Запись объявлений DTD

- `document\xml\xmlTextWriterEndDTD`
- `document\xml\xmlTextWriterEndDTDAttlist`
- `document\xml\xmlTextWriterEndDTDElement`
- `document\xml\xmlTextWriterEndDTDEntity`
- `document\xml\xmlTextWriterStartDTD`
- `document\xml\xmlTextWriterStartDTDAttlist`
- `document\xml\xmlTextWriterStartDTDElement`
- `document\xml\xmlTextWriterStartDTDEntity`
- `document\xml\xmlTextWriterWriteDTD`
- `document\xml\xmlTextWriterWriteDTDAttlist`
- `document\xml\xmlTextWriterWriteDTDElement`
- `document\xml\xmlTextWriterWriteDTDEntity`
- `document\xml\xmlTextWriterWriteDTDExternalEntity`
- `document\xml\xmlTextWriterWriteDTDExternalEntityContents`
- `document\xml\xmlTextWriterWriteDTDInternalEntity`
- `document\xml\xmlTextWriterWriteDTDNotation`
- `document\xml\xmlTextWriterWriteFormatDTD`
- `document\xml\xmlTextWriterWriteFormatDTDAttlist`
- `document\xml\xmlTextWriterWriteFormatDTDElement`
- `document\xml\xmlTextWriterWriteFormatDTDInternalEntity`
- `document\xml\xmlTextWriterWriteVFormatDTD`
- `document\xml\xmlTextWriterWriteVFormatDTDAttlist`
- `document\xml\xmlTextWriterWriteVFormatDTDElement`
- `document\xml\xmlTextWriterWriteVFormatDTDInternalEntity`

### Проверка документа и значений

- `document\xml\xmlCtxtGetValidCtxt`
- `document\xml\xmlCtxtValidateDocument`
- `document\xml\xmlCtxtValidateDtd`
- `document\xml\xmlFreeValidCtxt`
- `document\xml\xmlIsBaseChar`
- `document\xml\xmlIsBlank`
- `document\xml\xmlIsChar`
- `document\xml\xmlIsCombining`
- `document\xml\xmlIsDigit`
- `document\xml\xmlIsExtender`
- `document\xml\xmlIsID`
- `document\xml\xmlIsIdeographic`
- `document\xml\xmlIsMixedElement`
- `document\xml\xmlIsPubidChar`
- `document\xml\xmlIsRef`
- `document\xml\xmlNewValidCtxt`
- `document\xml\xmlTextReaderRelaxNGValidate`
- `document\xml\xmlTextReaderRelaxNGValidateCtxt`
- `document\xml\xmlTextReaderSchemaValidate`
- `document\xml\xmlTextReaderSchemaValidateCtxt`
- `document\xml\xmlValidCtxtNormalizeAttributeValue`
- `document\xml\xmlValidateAttributeDecl`
- `document\xml\xmlValidateAttributeValue`
- `document\xml\xmlValidateDocument`
- `document\xml\xmlValidateDocumentFinal`
- `document\xml\xmlValidateDtd`
- `document\xml\xmlValidateDtdFinal`
- `document\xml\xmlValidateElement`
- `document\xml\xmlValidateElementDecl`
- `document\xml\xmlValidateNCName`
- `document\xml\xmlValidateNMToken`
- `document\xml\xmlValidateName`
- `document\xml\xmlValidateNameValue`
- `document\xml\xmlValidateNamesValue`
- `document\xml\xmlValidateNmtokenValue`
- `document\xml\xmlValidateNmtokensValue`
- `document\xml\xmlValidateNotationDecl`
- `document\xml\xmlValidateNotationUse`
- `document\xml\xmlValidateOneAttribute`
- `document\xml\xmlValidateOneElement`
- `document\xml\xmlValidateOneNamespace`
- `document\xml\xmlValidatePopElement`
- `document\xml\xmlValidatePushCData`
- `document\xml\xmlValidatePushElement`
- `document\xml\xmlValidateQName`
- `document\xml\xmlValidateRoot`

### Объявления, ID и ссылки

- `document\xml\xmlAddAttributeDecl`
- `document\xml\xmlAddDtdEntity`
- `document\xml\xmlAddElementDecl`
- `document\xml\xmlAddID`
- `document\xml\xmlAddIDSafe`
- `document\xml\xmlAddNotationDecl`
- `document\xml\xmlAddRef`
- `document\xml\xmlCharInRange`
- `document\xml\xmlCopyAttributeTable`
- `document\xml\xmlCopyDocElementContent`
- `document\xml\xmlCopyDtd`
- `document\xml\xmlCopyElementContent`
- `document\xml\xmlCopyElementTable`
- `document\xml\xmlCopyEnumeration`
- `document\xml\xmlCopyNotationTable`
- `document\xml\xmlCreateEnumeration`
- `document\xml\xmlCtxtGetDeclaredEncoding`
- `document\xml\xmlCtxtParseDtd`
- `document\xml\xmlDebugDumpDTD`
- `document\xml\xmlDumpAttributeDecl`
- `document\xml\xmlDumpAttributeTable`
- `document\xml\xmlDumpElementDecl`
- `document\xml\xmlDumpElementTable`
- `document\xml\xmlDumpNotationDecl`
- `document\xml\xmlDumpNotationTable`
- `document\xml\xmlFreeAttributeTable`
- `document\xml\xmlFreeDocElementContent`
- `document\xml\xmlFreeDtd`
- `document\xml\xmlFreeElementContent`
- `document\xml\xmlFreeElementTable`
- `document\xml\xmlFreeEnumeration`
- `document\xml\xmlFreeIDTable`
- `document\xml\xmlFreeNotationTable`
- `document\xml\xmlFreeRefTable`
- `document\xml\xmlGetDtdAttrDesc`
- `document\xml\xmlGetDtdElementDesc`
- `document\xml\xmlGetDtdEntity`
- `document\xml\xmlGetDtdNotationDesc`
- `document\xml\xmlGetDtdQAttrDesc`
- `document\xml\xmlGetDtdQElementDesc`
- `document\xml\xmlGetID`
- `document\xml\xmlGetRefs`
- `document\xml\xmlIOParseDTD`
- `document\xml\xmlNewDocElementContent`
- `document\xml\xmlNewDtd`
- `document\xml\xmlNewElementContent`
- `document\xml\xmlParseDTD`
- `document\xml\xmlParseNotationDecl`
- `document\xml\xmlParseNotationType`
- `document\xml\xmlParserValidityError`
- `document\xml\xmlParserValidityWarning`
- `document\xml\xmlRemoveID`
- `document\xml\xmlRemoveRef`
- `document\xml\xmlSAX2NotationDecl`
- `document\xml\xmlSAXParseDTD`
- `document\xml\xmlSnprintfElementContent`
- `document\xml\xmlSprintfElementContent`
- `document\xml\xmlTextReaderIsValid`
- `document\xml\xmlThrDefDoValidityCheckingDefaultValue`
- `document\xml\xmlThrDefLoadExtDtdDefaultValue`
- `document\xml\xmlValidBuildContentModel`
- `document\xml\xmlValidGetPotentialChildren`
- `document\xml\xmlValidGetValidElements`
- `document\xml\xmlValidNormalizeAttributeValue`

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
