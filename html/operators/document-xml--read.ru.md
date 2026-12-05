# Потоковое чтение

Потоковое чтение — библиотека libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L119102) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-read"></a>
## Потоковое чтение

TextReader последовательно переходит по узлам XML. После Read проверяют результат, затем читают тип узла, имя, значение и атрибуты; состояние reader определяет доступность этих данных.

### Создание и завершение reader

| Аргументы | Назначение и использование |
| --- | --- |
| `reader`, `doc`, `cur` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `encoding`, `options`, `URL`, `URI`, `filename`, `fd`, `buffer`, `size` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `ioread`, `ioclose`, `ioctx` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |

- [`document\xml\xmlFreeTextReader`](../../docs/core_catalog/bindings/document.lm2#L138915)
- [`document\xml\xmlNewTextReader`](../../docs/core_catalog/bindings/document.lm2#L139134)
- [`document\xml\xmlNewTextReaderFilename`](../../docs/core_catalog/bindings/document.lm2#L139135)
- [`document\xml\xmlReaderForDoc`](../../docs/core_catalog/bindings/document.lm2#L139292)
- [`document\xml\xmlReaderForFd`](../../docs/core_catalog/bindings/document.lm2#L139293)
- [`document\xml\xmlReaderForFile`](../../docs/core_catalog/bindings/document.lm2#L139294)
- [`document\xml\xmlReaderForIO`](../../docs/core_catalog/bindings/document.lm2#L139295)
- [`document\xml\xmlReaderForMemory`](../../docs/core_catalog/bindings/document.lm2#L139296)
- [`document\xml\xmlReaderNewDoc`](../../docs/core_catalog/bindings/document.lm2#L139297)
- [`document\xml\xmlReaderNewFd`](../../docs/core_catalog/bindings/document.lm2#L139298)
- [`document\xml\xmlReaderNewFile`](../../docs/core_catalog/bindings/document.lm2#L139299)
- [`document\xml\xmlReaderNewIO`](../../docs/core_catalog/bindings/document.lm2#L139300)
- [`document\xml\xmlReaderNewMemory`](../../docs/core_catalog/bindings/document.lm2#L139301)
- [`document\xml\xmlReaderNewWalker`](../../docs/core_catalog/bindings/document.lm2#L139302)
- [`document\xml\xmlReaderWalker`](../../docs/core_catalog/bindings/document.lm2#L139303)
- [`document\xml\xmlTextReaderClose`](../../docs/core_catalog/bindings/document.lm2#L139456)
- [`document\xml\xmlTextReaderSetup`](../../docs/core_catalog/bindings/document.lm2#L139523)

### Переходы и атрибуты

| Аргументы | Назначение и использование |
| --- | --- |
| `reader` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `name`, `no`, `localName`, `namespaceURI`, `prefix` | Имя или номер атрибута, к которому перемещается reader. LocalName вместе с namespaceURI выбирают имя в пространстве имён. |

- [`document\xml\xmlTextReaderExpand`](../../docs/core_catalog/bindings/document.lm2#L139470)
- [`document\xml\xmlTextReaderGetAttribute`](../../docs/core_catalog/bindings/document.lm2#L139471)
- [`document\xml\xmlTextReaderGetAttributeNo`](../../docs/core_catalog/bindings/document.lm2#L139472)
- [`document\xml\xmlTextReaderGetAttributeNs`](../../docs/core_catalog/bindings/document.lm2#L139473)
- [`document\xml\xmlTextReaderLookupNamespace`](../../docs/core_catalog/bindings/document.lm2#L139489)
- [`document\xml\xmlTextReaderMoveToAttribute`](../../docs/core_catalog/bindings/document.lm2#L139490)
- [`document\xml\xmlTextReaderMoveToAttributeNo`](../../docs/core_catalog/bindings/document.lm2#L139491)
- [`document\xml\xmlTextReaderMoveToAttributeNs`](../../docs/core_catalog/bindings/document.lm2#L139492)
- [`document\xml\xmlTextReaderMoveToElement`](../../docs/core_catalog/bindings/document.lm2#L139493)
- [`document\xml\xmlTextReaderMoveToFirstAttribute`](../../docs/core_catalog/bindings/document.lm2#L139494)
- [`document\xml\xmlTextReaderMoveToNextAttribute`](../../docs/core_catalog/bindings/document.lm2#L139495)
- [`document\xml\xmlTextReaderNext`](../../docs/core_catalog/bindings/document.lm2#L139498)
- [`document\xml\xmlTextReaderNextSibling`](../../docs/core_catalog/bindings/document.lm2#L139499)
- [`document\xml\xmlTextReaderPreserve`](../../docs/core_catalog/bindings/document.lm2#L139503)
- [`document\xml\xmlTextReaderRead`](../../docs/core_catalog/bindings/document.lm2#L139506)

### Сведения о текущем узле

| Аргументы | Назначение и использование |
| --- | --- |
| `reader`, `schema` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `f`, `arg`, `prop`, `locator`, `schema`, `value`, `loader`, `data` | Свойство reader и его значение, схема проверки или обработчик ошибок/загрузки с состоянием. Locator описывает место текущего сообщения. |

- [`document\xml\xmlTextReaderAttributeCount`](../../docs/core_catalog/bindings/document.lm2#L139453)
- [`document\xml\xmlTextReaderBaseUri`](../../docs/core_catalog/bindings/document.lm2#L139454)
- [`document\xml\xmlTextReaderByteConsumed`](../../docs/core_catalog/bindings/document.lm2#L139455)
- [`document\xml\xmlTextReaderConstBaseUri`](../../docs/core_catalog/bindings/document.lm2#L139457)
- [`document\xml\xmlTextReaderConstEncoding`](../../docs/core_catalog/bindings/document.lm2#L139458)
- [`document\xml\xmlTextReaderConstLocalName`](../../docs/core_catalog/bindings/document.lm2#L139459)
- [`document\xml\xmlTextReaderConstName`](../../docs/core_catalog/bindings/document.lm2#L139460)
- [`document\xml\xmlTextReaderConstNamespaceUri`](../../docs/core_catalog/bindings/document.lm2#L139461)
- [`document\xml\xmlTextReaderConstPrefix`](../../docs/core_catalog/bindings/document.lm2#L139462)
- [`document\xml\xmlTextReaderConstString`](../../docs/core_catalog/bindings/document.lm2#L139463)
- [`document\xml\xmlTextReaderConstValue`](../../docs/core_catalog/bindings/document.lm2#L139464)
- [`document\xml\xmlTextReaderConstXmlLang`](../../docs/core_catalog/bindings/document.lm2#L139465)
- [`document\xml\xmlTextReaderConstXmlVersion`](../../docs/core_catalog/bindings/document.lm2#L139466)
- [`document\xml\xmlTextReaderCurrentDoc`](../../docs/core_catalog/bindings/document.lm2#L139467)
- [`document\xml\xmlTextReaderCurrentNode`](../../docs/core_catalog/bindings/document.lm2#L139468)
- [`document\xml\xmlTextReaderDepth`](../../docs/core_catalog/bindings/document.lm2#L139469)
- [`document\xml\xmlTextReaderGetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L139474)
- [`document\xml\xmlTextReaderGetLastError`](../../docs/core_catalog/bindings/document.lm2#L139475)
- [`document\xml\xmlTextReaderGetParserColumnNumber`](../../docs/core_catalog/bindings/document.lm2#L139476)
- [`document\xml\xmlTextReaderGetParserLineNumber`](../../docs/core_catalog/bindings/document.lm2#L139477)
- [`document\xml\xmlTextReaderGetParserProp`](../../docs/core_catalog/bindings/document.lm2#L139478)
- [`document\xml\xmlTextReaderGetRemainder`](../../docs/core_catalog/bindings/document.lm2#L139479)
- [`document\xml\xmlTextReaderHasAttributes`](../../docs/core_catalog/bindings/document.lm2#L139480)
- [`document\xml\xmlTextReaderHasValue`](../../docs/core_catalog/bindings/document.lm2#L139481)
- [`document\xml\xmlTextReaderIsDefault`](../../docs/core_catalog/bindings/document.lm2#L139482)
- [`document\xml\xmlTextReaderIsEmptyElement`](../../docs/core_catalog/bindings/document.lm2#L139483)
- [`document\xml\xmlTextReaderIsNamespaceDecl`](../../docs/core_catalog/bindings/document.lm2#L139484)
- [`document\xml\xmlTextReaderLocalName`](../../docs/core_catalog/bindings/document.lm2#L139486)
- [`document\xml\xmlTextReaderLocatorBaseURI`](../../docs/core_catalog/bindings/document.lm2#L139487)
- [`document\xml\xmlTextReaderLocatorLineNumber`](../../docs/core_catalog/bindings/document.lm2#L139488)
- [`document\xml\xmlTextReaderName`](../../docs/core_catalog/bindings/document.lm2#L139496)
- [`document\xml\xmlTextReaderNamespaceUri`](../../docs/core_catalog/bindings/document.lm2#L139497)
- [`document\xml\xmlTextReaderNodeType`](../../docs/core_catalog/bindings/document.lm2#L139500)
- [`document\xml\xmlTextReaderNormalization`](../../docs/core_catalog/bindings/document.lm2#L139501)
- [`document\xml\xmlTextReaderPrefix`](../../docs/core_catalog/bindings/document.lm2#L139502)
- [`document\xml\xmlTextReaderQuoteChar`](../../docs/core_catalog/bindings/document.lm2#L139505)
- [`document\xml\xmlTextReaderReadAttributeValue`](../../docs/core_catalog/bindings/document.lm2#L139507)
- [`document\xml\xmlTextReaderReadInnerXml`](../../docs/core_catalog/bindings/document.lm2#L139508)
- [`document\xml\xmlTextReaderReadOuterXml`](../../docs/core_catalog/bindings/document.lm2#L139509)
- [`document\xml\xmlTextReaderReadState`](../../docs/core_catalog/bindings/document.lm2#L139510)
- [`document\xml\xmlTextReaderReadString`](../../docs/core_catalog/bindings/document.lm2#L139511)
- [`document\xml\xmlTextReaderRelaxNGSetSchema`](../../docs/core_catalog/bindings/document.lm2#L139512)
- [`document\xml\xmlTextReaderSetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L139517)
- [`document\xml\xmlTextReaderSetMaxAmplification`](../../docs/core_catalog/bindings/document.lm2#L139518)
- [`document\xml\xmlTextReaderSetParserProp`](../../docs/core_catalog/bindings/document.lm2#L139519)
- [`document\xml\xmlTextReaderSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L139520)
- [`document\xml\xmlTextReaderSetSchema`](../../docs/core_catalog/bindings/document.lm2#L139521)
- [`document\xml\xmlTextReaderSetStructuredErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L139522)
- [`document\xml\xmlTextReaderStandalone`](../../docs/core_catalog/bindings/document.lm2#L139524)
- [`document\xml\xmlTextReaderValue`](../../docs/core_catalog/bindings/document.lm2#L139525)
- [`document\xml\xmlTextReaderXmlLang`](../../docs/core_catalog/bindings/document.lm2#L139526)

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
