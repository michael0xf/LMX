# DTD и проверка документа

DTD и проверка документа — библиотека libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L119102) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-validation"></a>
## DTD и проверка документа

DTD задаёт объявления элементов, атрибутов и сущностей. Проверка сопоставляет документ с этими объявлениями; функции writer для DTD формируют текст объявления, а не проверяют документ.

### Запись объявлений DTD

| Аргументы | Назначение и использование |
| --- | --- |
| `writer` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `name`, `pubid`, `sysid`, `content` | Имя и содержимое объявления DTD: элемент, атрибут, сущность или notation. Type/defaultValue задают тип и значение по умолчанию; public/system ID выбирают внешний ресурс. |
| `writer`, `format`, `pe`, `varargs`, `argptr`, `ndataid`, `subset` | Writer и формат объявления; pe выбирает parameter entity, ndataid задаёт notation внешней неразобранной сущности, subset — текст DTD. |

- [`document\xml\xmlTextWriterEndDTD`](../../docs/core_catalog/bindings/document.lm2#L139531)
- [`document\xml\xmlTextWriterEndDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L139532)
- [`document\xml\xmlTextWriterEndDTDElement`](../../docs/core_catalog/bindings/document.lm2#L139533)
- [`document\xml\xmlTextWriterEndDTDEntity`](../../docs/core_catalog/bindings/document.lm2#L139534)
- [`document\xml\xmlTextWriterStartDTD`](../../docs/core_catalog/bindings/document.lm2#L139547)
- [`document\xml\xmlTextWriterStartDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L139548)
- [`document\xml\xmlTextWriterStartDTDElement`](../../docs/core_catalog/bindings/document.lm2#L139549)
- [`document\xml\xmlTextWriterStartDTDEntity`](../../docs/core_catalog/bindings/document.lm2#L139550)
- [`document\xml\xmlTextWriterWriteDTD`](../../docs/core_catalog/bindings/document.lm2#L139561)
- [`document\xml\xmlTextWriterWriteDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L139562)
- [`document\xml\xmlTextWriterWriteDTDElement`](../../docs/core_catalog/bindings/document.lm2#L139563)
- [`document\xml\xmlTextWriterWriteDTDEntity`](../../docs/core_catalog/bindings/document.lm2#L139564)
- [`document\xml\xmlTextWriterWriteDTDExternalEntity`](../../docs/core_catalog/bindings/document.lm2#L139565)
- [`document\xml\xmlTextWriterWriteDTDExternalEntityContents`](../../docs/core_catalog/bindings/document.lm2#L139566)
- [`document\xml\xmlTextWriterWriteDTDInternalEntity`](../../docs/core_catalog/bindings/document.lm2#L139567)
- [`document\xml\xmlTextWriterWriteDTDNotation`](../../docs/core_catalog/bindings/document.lm2#L139568)
- [`document\xml\xmlTextWriterWriteFormatDTD`](../../docs/core_catalog/bindings/document.lm2#L139575)
- [`document\xml\xmlTextWriterWriteFormatDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L139576)
- [`document\xml\xmlTextWriterWriteFormatDTDElement`](../../docs/core_catalog/bindings/document.lm2#L139577)
- [`document\xml\xmlTextWriterWriteFormatDTDInternalEntity`](../../docs/core_catalog/bindings/document.lm2#L139578)
- [`document\xml\xmlTextWriterWriteVFormatDTD`](../../docs/core_catalog/bindings/document.lm2#L139592)
- [`document\xml\xmlTextWriterWriteVFormatDTDAttlist`](../../docs/core_catalog/bindings/document.lm2#L139593)
- [`document\xml\xmlTextWriterWriteVFormatDTDElement`](../../docs/core_catalog/bindings/document.lm2#L139594)
- [`document\xml\xmlTextWriterWriteVFormatDTDInternalEntity`](../../docs/core_catalog/bindings/document.lm2#L139595)

### Проверка документа и значений

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `doc`, `elem`, `reader` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `value`, `elem`, `attr`, `name`, `dtd`, `type` | Имя и содержимое объявления DTD: элемент, атрибут, сущность или notation. Type/defaultValue задают тип и значение по умолчанию; public/system ID выбирают внешний ресурс. |
| `doc`, `value`, `elem`, `attr`, `reader`, `options`, `qname`, `rng` | Проверяемый документ, узел или текстовое значение с длиной, а также DTD/Relax NG/XSD-модель. QName/namespace задают имя проверяемого элемента. |

- [`document\xml\xmlCtxtGetValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L138794)
- [`document\xml\xmlCtxtValidateDocument`](../../docs/core_catalog/bindings/document.lm2#L138822)
- [`document\xml\xmlCtxtValidateDtd`](../../docs/core_catalog/bindings/document.lm2#L138823)
- [`document\xml\xmlFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L138918)
- [`document\xml\xmlIsBaseChar`](../../docs/core_catalog/bindings/document.lm2#L138998)
- [`document\xml\xmlIsBlank`](../../docs/core_catalog/bindings/document.lm2#L138999)
- [`document\xml\xmlIsChar`](../../docs/core_catalog/bindings/document.lm2#L139001)
- [`document\xml\xmlIsCombining`](../../docs/core_catalog/bindings/document.lm2#L139002)
- [`document\xml\xmlIsDigit`](../../docs/core_catalog/bindings/document.lm2#L139003)
- [`document\xml\xmlIsExtender`](../../docs/core_catalog/bindings/document.lm2#L139004)
- [`document\xml\xmlIsID`](../../docs/core_catalog/bindings/document.lm2#L139005)
- [`document\xml\xmlIsIdeographic`](../../docs/core_catalog/bindings/document.lm2#L139006)
- [`document\xml\xmlIsMixedElement`](../../docs/core_catalog/bindings/document.lm2#L139008)
- [`document\xml\xmlIsPubidChar`](../../docs/core_catalog/bindings/document.lm2#L139009)
- [`document\xml\xmlIsRef`](../../docs/core_catalog/bindings/document.lm2#L139010)
- [`document\xml\xmlNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L139142)
- [`document\xml\xmlTextReaderRelaxNGValidate`](../../docs/core_catalog/bindings/document.lm2#L139513)
- [`document\xml\xmlTextReaderRelaxNGValidateCtxt`](../../docs/core_catalog/bindings/document.lm2#L139514)
- [`document\xml\xmlTextReaderSchemaValidate`](../../docs/core_catalog/bindings/document.lm2#L139515)
- [`document\xml\xmlTextReaderSchemaValidateCtxt`](../../docs/core_catalog/bindings/document.lm2#L139516)
- [`document\xml\xmlValidCtxtNormalizeAttributeValue`](../../docs/core_catalog/bindings/document.lm2#L139634)
- [`document\xml\xmlValidateAttributeDecl`](../../docs/core_catalog/bindings/document.lm2#L139638)
- [`document\xml\xmlValidateAttributeValue`](../../docs/core_catalog/bindings/document.lm2#L139639)
- [`document\xml\xmlValidateDocument`](../../docs/core_catalog/bindings/document.lm2#L139640)
- [`document\xml\xmlValidateDocumentFinal`](../../docs/core_catalog/bindings/document.lm2#L139641)
- [`document\xml\xmlValidateDtd`](../../docs/core_catalog/bindings/document.lm2#L139642)
- [`document\xml\xmlValidateDtdFinal`](../../docs/core_catalog/bindings/document.lm2#L139643)
- [`document\xml\xmlValidateElement`](../../docs/core_catalog/bindings/document.lm2#L139644)
- [`document\xml\xmlValidateElementDecl`](../../docs/core_catalog/bindings/document.lm2#L139645)
- [`document\xml\xmlValidateNCName`](../../docs/core_catalog/bindings/document.lm2#L139646)
- [`document\xml\xmlValidateNMToken`](../../docs/core_catalog/bindings/document.lm2#L139647)
- [`document\xml\xmlValidateName`](../../docs/core_catalog/bindings/document.lm2#L139648)
- [`document\xml\xmlValidateNameValue`](../../docs/core_catalog/bindings/document.lm2#L139649)
- [`document\xml\xmlValidateNamesValue`](../../docs/core_catalog/bindings/document.lm2#L139650)
- [`document\xml\xmlValidateNmtokenValue`](../../docs/core_catalog/bindings/document.lm2#L139651)
- [`document\xml\xmlValidateNmtokensValue`](../../docs/core_catalog/bindings/document.lm2#L139652)
- [`document\xml\xmlValidateNotationDecl`](../../docs/core_catalog/bindings/document.lm2#L139653)
- [`document\xml\xmlValidateNotationUse`](../../docs/core_catalog/bindings/document.lm2#L139654)
- [`document\xml\xmlValidateOneAttribute`](../../docs/core_catalog/bindings/document.lm2#L139655)
- [`document\xml\xmlValidateOneElement`](../../docs/core_catalog/bindings/document.lm2#L139656)
- [`document\xml\xmlValidateOneNamespace`](../../docs/core_catalog/bindings/document.lm2#L139657)
- [`document\xml\xmlValidatePopElement`](../../docs/core_catalog/bindings/document.lm2#L139658)
- [`document\xml\xmlValidatePushCData`](../../docs/core_catalog/bindings/document.lm2#L139659)
- [`document\xml\xmlValidatePushElement`](../../docs/core_catalog/bindings/document.lm2#L139660)
- [`document\xml\xmlValidateQName`](../../docs/core_catalog/bindings/document.lm2#L139661)
- [`document\xml\xmlValidateRoot`](../../docs/core_catalog/bindings/document.lm2#L139662)

### Объявления, ID и ссылки

| Аргументы | Назначение и использование |
| --- | --- |
| `doc`, `ctxt`, `elem`, `cur`, `ctx`, `reader` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `name`, `table`, `dtd`, `publicId`, `systemId`, `content`, `attr`, `elem` | Имя и содержимое объявления DTD: элемент, атрибут, сущность или notation. Type/defaultValue задают тип и значение по умолчанию; public/system ID выбирают внешний ресурс. |

- [`document\xml\xmlAddAttributeDecl`](../../docs/core_catalog/bindings/document.lm2#L138629)
- [`document\xml\xmlAddDtdEntity`](../../docs/core_catalog/bindings/document.lm2#L138633)
- [`document\xml\xmlAddElementDecl`](../../docs/core_catalog/bindings/document.lm2#L138634)
- [`document\xml\xmlAddID`](../../docs/core_catalog/bindings/document.lm2#L138637)
- [`document\xml\xmlAddIDSafe`](../../docs/core_catalog/bindings/document.lm2#L138638)
- [`document\xml\xmlAddNotationDecl`](../../docs/core_catalog/bindings/document.lm2#L138640)
- [`document\xml\xmlAddRef`](../../docs/core_catalog/bindings/document.lm2#L138642)
- [`document\xml\xmlCharInRange`](../../docs/core_catalog/bindings/document.lm2#L138727)
- [`document\xml\xmlCopyAttributeTable`](../../docs/core_catalog/bindings/document.lm2#L138748)
- [`document\xml\xmlCopyDocElementContent`](../../docs/core_catalog/bindings/document.lm2#L138752)
- [`document\xml\xmlCopyDtd`](../../docs/core_catalog/bindings/document.lm2#L138753)
- [`document\xml\xmlCopyElementContent`](../../docs/core_catalog/bindings/document.lm2#L138754)
- [`document\xml\xmlCopyElementTable`](../../docs/core_catalog/bindings/document.lm2#L138755)
- [`document\xml\xmlCopyEnumeration`](../../docs/core_catalog/bindings/document.lm2#L138757)
- [`document\xml\xmlCopyNotationTable`](../../docs/core_catalog/bindings/document.lm2#L138763)
- [`document\xml\xmlCreateEnumeration`](../../docs/core_catalog/bindings/document.lm2#L138770)
- [`document\xml\xmlCtxtGetDeclaredEncoding`](../../docs/core_catalog/bindings/document.lm2#L138780)
- [`document\xml\xmlCtxtParseDtd`](../../docs/core_catalog/bindings/document.lm2#L138801)
- [`document\xml\xmlDebugDumpDTD`](../../docs/core_catalog/bindings/document.lm2#L138834)
- [`document\xml\xmlDumpAttributeDecl`](../../docs/core_catalog/bindings/document.lm2#L138869)
- [`document\xml\xmlDumpAttributeTable`](../../docs/core_catalog/bindings/document.lm2#L138870)
- [`document\xml\xmlDumpElementDecl`](../../docs/core_catalog/bindings/document.lm2#L138871)
- [`document\xml\xmlDumpElementTable`](../../docs/core_catalog/bindings/document.lm2#L138872)
- [`document\xml\xmlDumpNotationDecl`](../../docs/core_catalog/bindings/document.lm2#L138875)
- [`document\xml\xmlDumpNotationTable`](../../docs/core_catalog/bindings/document.lm2#L138876)
- [`document\xml\xmlFreeAttributeTable`](../../docs/core_catalog/bindings/document.lm2#L138887)
- [`document\xml\xmlFreeDocElementContent`](../../docs/core_catalog/bindings/document.lm2#L138891)
- [`document\xml\xmlFreeDtd`](../../docs/core_catalog/bindings/document.lm2#L138892)
- [`document\xml\xmlFreeElementContent`](../../docs/core_catalog/bindings/document.lm2#L138893)
- [`document\xml\xmlFreeElementTable`](../../docs/core_catalog/bindings/document.lm2#L138894)
- [`document\xml\xmlFreeEnumeration`](../../docs/core_catalog/bindings/document.lm2#L138897)
- [`document\xml\xmlFreeIDTable`](../../docs/core_catalog/bindings/document.lm2#L138898)
- [`document\xml\xmlFreeNotationTable`](../../docs/core_catalog/bindings/document.lm2#L138903)
- [`document\xml\xmlFreeRefTable`](../../docs/core_catalog/bindings/document.lm2#L138913)
- [`document\xml\xmlGetDtdAttrDesc`](../../docs/core_catalog/bindings/document.lm2#L138927)
- [`document\xml\xmlGetDtdElementDesc`](../../docs/core_catalog/bindings/document.lm2#L138928)
- [`document\xml\xmlGetDtdEntity`](../../docs/core_catalog/bindings/document.lm2#L138929)
- [`document\xml\xmlGetDtdNotationDesc`](../../docs/core_catalog/bindings/document.lm2#L138930)
- [`document\xml\xmlGetDtdQAttrDesc`](../../docs/core_catalog/bindings/document.lm2#L138931)
- [`document\xml\xmlGetDtdQElementDesc`](../../docs/core_catalog/bindings/document.lm2#L138932)
- [`document\xml\xmlGetID`](../../docs/core_catalog/bindings/document.lm2#L138935)
- [`document\xml\xmlGetRefs`](../../docs/core_catalog/bindings/document.lm2#L138948)
- [`document\xml\xmlIOParseDTD`](../../docs/core_catalog/bindings/document.lm2#L138987)
- [`document\xml\xmlNewDocElementContent`](../../docs/core_catalog/bindings/document.lm2#L139097)
- [`document\xml\xmlNewDtd`](../../docs/core_catalog/bindings/document.lm2#L139106)
- [`document\xml\xmlNewElementContent`](../../docs/core_catalog/bindings/document.lm2#L139107)
- [`document\xml\xmlParseDTD`](../../docs/core_catalog/bindings/document.lm2#L139197)
- [`document\xml\xmlParseNotationDecl`](../../docs/core_catalog/bindings/document.lm2#L139227)
- [`document\xml\xmlParseNotationType`](../../docs/core_catalog/bindings/document.lm2#L139228)
- [`document\xml\xmlParserValidityError`](../../docs/core_catalog/bindings/document.lm2#L139266)
- [`document\xml\xmlParserValidityWarning`](../../docs/core_catalog/bindings/document.lm2#L139267)
- [`document\xml\xmlRemoveID`](../../docs/core_catalog/bindings/document.lm2#L139329)
- [`document\xml\xmlRemoveRef`](../../docs/core_catalog/bindings/document.lm2#L139331)
- [`document\xml\xmlSAX2NotationDecl`](../../docs/core_catalog/bindings/document.lm2#L139358)
- [`document\xml\xmlSAXParseDTD`](../../docs/core_catalog/bindings/document.lm2#L139368)
- [`document\xml\xmlSnprintfElementContent`](../../docs/core_catalog/bindings/document.lm2#L139412)
- [`document\xml\xmlSprintfElementContent`](../../docs/core_catalog/bindings/document.lm2#L139416)
- [`document\xml\xmlTextReaderIsValid`](../../docs/core_catalog/bindings/document.lm2#L139485)
- [`document\xml\xmlThrDefDoValidityCheckingDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L139602)
- [`document\xml\xmlThrDefLoadExtDtdDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L139607)
- [`document\xml\xmlValidBuildContentModel`](../../docs/core_catalog/bindings/document.lm2#L139633)
- [`document\xml\xmlValidGetPotentialChildren`](../../docs/core_catalog/bindings/document.lm2#L139635)
- [`document\xml\xmlValidGetValidElements`](../../docs/core_catalog/bindings/document.lm2#L139636)
- [`document\xml\xmlValidNormalizeAttributeValue`](../../docs/core_catalog/bindings/document.lm2#L139637)

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
