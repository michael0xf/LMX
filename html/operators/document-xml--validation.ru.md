# DTD и проверка документа

DTD и проверка документа — библиотека libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L107336) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-validation"></a>
## DTD и проверка документа

DTD задаёт объявления элементов, атрибутов и сущностей. Проверка сопоставляет документ с этими объявлениями; функции writer для DTD формируют текст объявления, а не проверяют документ.

### Запись объявлений DTD

| Аргументы | Назначение и использование |
| --- | --- |
| `writer` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `name`, `pubid`, `sysid`, `content` | Имя и содержимое объявления DTD: элемент, атрибут, сущность или notation. Type/defaultValue задают тип и значение по умолчанию; public/system ID выбирают внешний ресурс. |
| `writer`, `format`, `pe`, `varargs`, `argptr`, `ndataid`, `subset` | Writer и формат объявления; pe выбирает parameter entity, ndataid задаёт notation внешней неразобранной сущности, subset — текст DTD. |

- [`document\xml\xmlTextWriterEndDTD`](../../docs/core_catalog/bindings/document.lm2#L115749)
- [`document\xml\xmlTextWriterEndDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L115754)
- [`document\xml\xmlTextWriterEndDTDElement`](../../docs/core_catalog/bindings/document.lm2#L115759)
- [`document\xml\xmlTextWriterEndDTDEntity`](../../docs/core_catalog/bindings/document.lm2#L115764)
- [`document\xml\xmlTextWriterStartDTD`](../../docs/core_catalog/bindings/document.lm2#L115891)
- [`document\xml\xmlTextWriterStartDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L115841)
- [`document\xml\xmlTextWriterStartDTDElement`](../../docs/core_catalog/bindings/document.lm2#L115846)
- [`document\xml\xmlTextWriterStartDTDEntity`](../../docs/core_catalog/bindings/document.lm2#L108121)
- [`document\xml\xmlTextWriterWriteDTD`](../../docs/core_catalog/bindings/document.lm2#L115910)
- [`document\xml\xmlTextWriterWriteDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L115868)
- [`document\xml\xmlTextWriterWriteDTDElement`](../../docs/core_catalog/bindings/document.lm2#L115873)
- [`document\xml\xmlTextWriterWriteDTDEntity`](../../docs/core_catalog/bindings/document.lm2#L108245)
- [`document\xml\xmlTextWriterWriteDTDExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L108213)
- [`document\xml\xmlTextWriterWriteDTDExternalEntityContents`](../../docs/core_catalog/bindings/document.lm2#L115960)
- [`document\xml\xmlTextWriterWriteDTDInternalEntity`](../../docs/core_catalog/bindings/document.lm2#L108274)
- [`document\xml\xmlTextWriterWriteDTDNotation`](../../docs/core_catalog/bindings/document.lm2#L115896)
- [`document\xml\xmlTextWriterWriteFormatDTD`](../../docs/core_catalog/bindings/document.lm2#L110245)
- [`document\xml\xmlTextWriterWriteFormatDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L110393)
- [`document\xml\xmlTextWriterWriteFormatDTDElement`](../../docs/core_catalog/bindings/document.lm2#L110398)
- [`document\xml\xmlTextWriterWriteFormatDTDInternalEntity`](../../docs/core_catalog/bindings/document.lm2#L108228)
- [`document\xml\xmlTextWriterWriteVFormatDTD`](../../docs/core_catalog/bindings/document.lm2#L110171)
- [`document\xml\xmlTextWriterWriteVFormatDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L110059)
- [`document\xml\xmlTextWriterWriteVFormatDTDElement`](../../docs/core_catalog/bindings/document.lm2#L110064)
- [`document\xml\xmlTextWriterWriteVFormatDTDInternalEntity`](../../docs/core_catalog/bindings/document.lm2#L108260)

### Проверка документа и значений

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `doc`, `elem`, `reader` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `value`, `elem`, `attr`, `name`, `dtd`, `type` | Имя и содержимое объявления DTD: элемент, атрибут, сущность или notation. Type/defaultValue задают тип и значение по умолчанию; public/system ID выбирают внешний ресурс. |
| `doc`, `value`, `elem`, `attr`, `reader`, `options`, `qname`, `rng` | Проверяемый документ, узел или текстовое значение с длиной, а также DTD/Relax NG/XSD-модель. QName/namespace задают имя проверяемого элемента. |

- [`document\xml\xmlCtxtGetValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L111967)
- [`document\xml\xmlCtxtValidateDocument`](../../docs/core_catalog/bindings/document.lm2#L112310)
- [`document\xml\xmlCtxtValidateDtd`](../../docs/core_catalog/bindings/document.lm2#L112359)
- [`document\xml\xmlFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L111178)
- [`document\xml\xmlIsBaseChar`](../../docs/core_catalog/bindings/document.lm2#L123181)
- [`document\xml\xmlIsBlank`](../../docs/core_catalog/bindings/document.lm2#L123183)
- [`document\xml\xmlIsChar`](../../docs/core_catalog/bindings/document.lm2#L123185)
- [`document\xml\xmlIsCombining`](../../docs/core_catalog/bindings/document.lm2#L123187)
- [`document\xml\xmlIsDigit`](../../docs/core_catalog/bindings/document.lm2#L123189)
- [`document\xml\xmlIsExtender`](../../docs/core_catalog/bindings/document.lm2#L123191)
- [`document\xml\xmlIsID`](../../docs/core_catalog/bindings/document.lm2#L113193)
- [`document\xml\xmlIsIdeographic`](../../docs/core_catalog/bindings/document.lm2#L123193)
- [`document\xml\xmlIsMixedElement`](../../docs/core_catalog/bindings/document.lm2#L113265)
- [`document\xml\xmlIsPubidChar`](../../docs/core_catalog/bindings/document.lm2#L123195)
- [`document\xml\xmlIsRef`](../../docs/core_catalog/bindings/document.lm2#L113198)
- [`document\xml\xmlNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L110742)
- [`document\xml\xmlTextReaderRelaxNGValidate`](../../docs/core_catalog/bindings/document.lm2#L115142)
- [`document\xml\xmlTextReaderRelaxNGValidateCtxt`](../../docs/core_catalog/bindings/document.lm2#L109180)
- [`document\xml\xmlTextReaderSchemaValidate`](../../docs/core_catalog/bindings/document.lm2#L115180)
- [`document\xml\xmlTextReaderSchemaValidateCtxt`](../../docs/core_catalog/bindings/document.lm2#L109185)
- [`document\xml\xmlValidCtxtNormalizeAttributeValue`](../../docs/core_catalog/bindings/document.lm2#L112414)
- [`document\xml\xmlValidateAttributeDecl`](../../docs/core_catalog/bindings/document.lm2#L112347)
- [`document\xml\xmlValidateAttributeValue`](../../docs/core_catalog/bindings/document.lm2#L107518)
- [`document\xml\xmlValidateDocument`](../../docs/core_catalog/bindings/document.lm2#L112320)
- [`document\xml\xmlValidateDocumentFinal`](../../docs/core_catalog/bindings/document.lm2#L112325)
- [`document\xml\xmlValidateDtd`](../../docs/core_catalog/bindings/document.lm2#L112364)
- [`document\xml\xmlValidateDtdFinal`](../../docs/core_catalog/bindings/document.lm2#L112330)
- [`document\xml\xmlValidateElement`](../../docs/core_catalog/bindings/document.lm2#L112376)
- [`document\xml\xmlValidateElementDecl`](../../docs/core_catalog/bindings/document.lm2#L112381)
- [`document\xml\xmlValidateNCName`](../../docs/core_catalog/bindings/document.lm2#L107931)
- [`document\xml\xmlValidateNMToken`](../../docs/core_catalog/bindings/document.lm2#L107936)
- [`document\xml\xmlValidateName`](../../docs/core_catalog/bindings/document.lm2#L107941)
- [`document\xml\xmlValidateNameValue`](../../docs/core_catalog/bindings/document.lm2#L115689)
- [`document\xml\xmlValidateNamesValue`](../../docs/core_catalog/bindings/document.lm2#L115694)
- [`document\xml\xmlValidateNmtokenValue`](../../docs/core_catalog/bindings/document.lm2#L115699)
- [`document\xml\xmlValidateNmtokensValue`](../../docs/core_catalog/bindings/document.lm2#L115704)
- [`document\xml\xmlValidateNotationDecl`](../../docs/core_catalog/bindings/document.lm2#L112459)
- [`document\xml\xmlValidateNotationUse`](../../docs/core_catalog/bindings/document.lm2#L112471)
- [`document\xml\xmlValidateOneAttribute`](../../docs/core_catalog/bindings/document.lm2#L112400)
- [`document\xml\xmlValidateOneElement`](../../docs/core_catalog/bindings/document.lm2#L112386)
- [`document\xml\xmlValidateOneNamespace`](../../docs/core_catalog/bindings/document.lm2#L112429)
- [`document\xml\xmlValidatePopElement`](../../docs/core_catalog/bindings/document.lm2#L112442)
- [`document\xml\xmlValidatePushCData`](../../docs/core_catalog/bindings/document.lm2#L108936)
- [`document\xml\xmlValidatePushElement`](../../docs/core_catalog/bindings/document.lm2#L112447)
- [`document\xml\xmlValidateQName`](../../docs/core_catalog/bindings/document.lm2#L107946)
- [`document\xml\xmlValidateRoot`](../../docs/core_catalog/bindings/document.lm2#L112335)

### Объявления, ID и ссылки

| Аргументы | Назначение и использование |
| --- | --- |
| `doc`, `ctxt`, `elem`, `cur`, `ctx`, `reader` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `name`, `table`, `dtd`, `publicId`, `systemId`, `content`, `attr`, `elem` | Имя и содержимое объявления DTD: элемент, атрибут, сущность или notation. Type/defaultValue задают тип и значение по умолчанию; public/system ID выбирают внешний ресурс. |

- [`document\xml\xmlAddAttributeDecl`](../../docs/core_catalog/bindings/document.lm2#L109966)
- [`document\xml\xmlAddDtdEntity`](../../docs/core_catalog/bindings/document.lm2#L109411)
- [`document\xml\xmlAddElementDecl`](../../docs/core_catalog/bindings/document.lm2#L110374)
- [`document\xml\xmlAddID`](../../docs/core_catalog/bindings/document.lm2#L112484)
- [`document\xml\xmlAddIDSafe`](../../docs/core_catalog/bindings/document.lm2#L111189)
- [`document\xml\xmlAddNotationDecl`](../../docs/core_catalog/bindings/document.lm2#L112503)
- [`document\xml\xmlAddRef`](../../docs/core_catalog/bindings/document.lm2#L112489)
- [`document\xml\xmlCharInRange`](../../docs/core_catalog/bindings/document.lm2#L110652)
- [`document\xml\xmlCopyAttributeTable`](../../docs/core_catalog/bindings/document.lm2#L115456)
- [`document\xml\xmlCopyDocElementContent`](../../docs/core_catalog/bindings/document.lm2#L113143)
- [`document\xml\xmlCopyDtd`](../../docs/core_catalog/bindings/document.lm2#L113440)
- [`document\xml\xmlCopyElementContent`](../../docs/core_catalog/bindings/document.lm2#L111620)
- [`document\xml\xmlCopyElementTable`](../../docs/core_catalog/bindings/document.lm2#L115461)
- [`document\xml\xmlCopyEnumeration`](../../docs/core_catalog/bindings/document.lm2#L112803)
- [`document\xml\xmlCopyNotationTable`](../../docs/core_catalog/bindings/document.lm2#L115471)
- [`document\xml\xmlCreateEnumeration`](../../docs/core_catalog/bindings/document.lm2#L114231)
- [`document\xml\xmlCtxtGetDeclaredEncoding`](../../docs/core_catalog/bindings/document.lm2#L111917)
- [`document\xml\xmlCtxtParseDtd`](../../docs/core_catalog/bindings/document.lm2#L112631)
- [`document\xml\xmlDebugDumpDTD`](../../docs/core_catalog/bindings/document.lm2#L114612)
- [`document\xml\xmlDumpAttributeDecl`](../../docs/core_catalog/bindings/document.lm2#L111245)
- [`document\xml\xmlDumpAttributeTable`](../../docs/core_catalog/bindings/document.lm2#L111362)
- [`document\xml\xmlDumpElementDecl`](../../docs/core_catalog/bindings/document.lm2#L111292)
- [`document\xml\xmlDumpElementTable`](../../docs/core_catalog/bindings/document.lm2#L111367)
- [`document\xml\xmlDumpNotationDecl`](../../docs/core_catalog/bindings/document.lm2#L111314)
- [`document\xml\xmlDumpNotationTable`](../../docs/core_catalog/bindings/document.lm2#L111377)
- [`document\xml\xmlFreeAttributeTable`](../../docs/core_catalog/bindings/document.lm2#L115476)
- [`document\xml\xmlFreeDocElementContent`](../../docs/core_catalog/bindings/document.lm2#L113164)
- [`document\xml\xmlFreeDtd`](../../docs/core_catalog/bindings/document.lm2#L112828)
- [`document\xml\xmlFreeElementContent`](../../docs/core_catalog/bindings/document.lm2#L112833)
- [`document\xml\xmlFreeElementTable`](../../docs/core_catalog/bindings/document.lm2#L115481)
- [`document\xml\xmlFreeEnumeration`](../../docs/core_catalog/bindings/document.lm2#L112838)
- [`document\xml\xmlFreeIDTable`](../../docs/core_catalog/bindings/document.lm2#L115491)
- [`document\xml\xmlFreeNotationTable`](../../docs/core_catalog/bindings/document.lm2#L115496)
- [`document\xml\xmlFreeRefTable`](../../docs/core_catalog/bindings/document.lm2#L115501)
- [`document\xml\xmlGetDtdAttrDesc`](../../docs/core_catalog/bindings/document.lm2#L113452)
- [`document\xml\xmlGetDtdElementDesc`](../../docs/core_catalog/bindings/document.lm2#L113476)
- [`document\xml\xmlGetDtdEntity`](../../docs/core_catalog/bindings/document.lm2#L113255)
- [`document\xml\xmlGetDtdNotationDesc`](../../docs/core_catalog/bindings/document.lm2#L113481)
- [`document\xml\xmlGetDtdQAttrDesc`](../../docs/core_catalog/bindings/document.lm2#L113465)
- [`document\xml\xmlGetDtdQElementDesc`](../../docs/core_catalog/bindings/document.lm2#L113493)
- [`document\xml\xmlGetID`](../../docs/core_catalog/bindings/document.lm2#L113111)
- [`document\xml\xmlGetRefs`](../../docs/core_catalog/bindings/document.lm2#L113116)
- [`document\xml\xmlIOParseDTD`](../../docs/core_catalog/bindings/document.lm2#L109613)
- [`document\xml\xmlNewDocElementContent`](../../docs/core_catalog/bindings/document.lm2#L109601)
- [`document\xml\xmlNewDtd`](../../docs/core_catalog/bindings/document.lm2#L113305)
- [`document\xml\xmlNewElementContent`](../../docs/core_catalog/bindings/document.lm2#L108717)
- [`document\xml\xmlParseDTD`](../../docs/core_catalog/bindings/document.lm2#L114797)
- [`document\xml\xmlParseNotationDecl`](../../docs/core_catalog/bindings/document.lm2#L112132)
- [`document\xml\xmlParseNotationType`](../../docs/core_catalog/bindings/document.lm2#L112137)
- [`document\xml\xmlParserValidityError`](../../docs/core_catalog/bindings/document.lm2#L108763)
- [`document\xml\xmlParserValidityWarning`](../../docs/core_catalog/bindings/document.lm2#L108768)
- [`document\xml\xmlRemoveID`](../../docs/core_catalog/bindings/document.lm2#L113127)
- [`document\xml\xmlRemoveRef`](../../docs/core_catalog/bindings/document.lm2#L113132)
- [`document\xml\xmlSAX2NotationDecl`](../../docs/core_catalog/bindings/document.lm2#L111838)
- [`document\xml\xmlSAXParseDTD`](../../docs/core_catalog/bindings/document.lm2#L115218)
- [`document\xml\xmlSnprintfElementContent`](../../docs/core_catalog/bindings/document.lm2#L108149)
- [`document\xml\xmlSprintfElementContent`](../../docs/core_catalog/bindings/document.lm2#L108837)
- [`document\xml\xmlTextReaderIsValid`](../../docs/core_catalog/bindings/document.lm2#L114942)
- [`document\xml\xmlThrDefDoValidityCheckingDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L116050)
- [`document\xml\xmlThrDefLoadExtDtdDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L116060)
- [`document\xml\xmlValidBuildContentModel`](../../docs/core_catalog/bindings/document.lm2#L112514)
- [`document\xml\xmlValidGetPotentialChildren`](../../docs/core_catalog/bindings/document.lm2#L109683)
- [`document\xml\xmlValidGetValidElements`](../../docs/core_catalog/bindings/document.lm2#L109792)
- [`document\xml\xmlValidNormalizeAttributeValue`](../../docs/core_catalog/bindings/document.lm2#L113211)

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
