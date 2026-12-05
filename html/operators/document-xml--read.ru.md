# Потоковое чтение

Потоковое чтение — библиотека libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-read"></a>
## Потоковое чтение

TextReader последовательно переходит по узлам XML. После Read проверяют результат, затем читают тип узла, имя, значение и атрибуты; состояние reader определяет доступность этих данных.

### Создание и завершение reader

| Аргументы | Назначение и использование |
| --- | --- |
| `reader`, `doc`, `cur` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `encoding`, `options`, `URL`, `URI`, `filename`, `fd`, `buffer`, `size` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `ioread`, `ioclose`, `ioctx` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |

- [`document\xml\xmlFreeTextReader`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16830)
- [`document\xml\xmlNewTextReader`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19405)
- [`document\xml\xmlNewTextReaderFilename`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19418)
- [`document\xml\xmlReaderForDoc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21418)
- [`document\xml\xmlReaderForFd`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21433)
- [`document\xml\xmlReaderForFile`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21448)
- [`document\xml\xmlReaderForIO`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21462)
- [`document\xml\xmlReaderForMemory`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21479)
- [`document\xml\xmlReaderNewDoc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21495)
- [`document\xml\xmlReaderNewFd`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21511)
- [`document\xml\xmlReaderNewFile`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21527)
- [`document\xml\xmlReaderNewIO`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21542)
- [`document\xml\xmlReaderNewMemory`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21560)
- [`document\xml\xmlReaderNewWalker`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21577)
- [`document\xml\xmlReaderWalker`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21590)
- [`document\xml\xmlTextReaderClose`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24819)
- [`document\xml\xmlTextReaderSetup`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25655)

### Переходы и атрибуты

| Аргументы | Назначение и использование |
| --- | --- |
| `reader` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `name`, `no`, `localName`, `namespaceURI`, `prefix` | Имя или номер атрибута, к которому перемещается reader. LocalName вместе с namespaceURI выбирают имя в пространстве имён. |

- [`document\xml\xmlTextReaderExpand`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24988)
- [`document\xml\xmlTextReaderGetAttribute`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25000)
- [`document\xml\xmlTextReaderGetAttributeNo`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25013)
- [`document\xml\xmlTextReaderGetAttributeNs`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25026)
- [`document\xml\xmlTextReaderLookupNamespace`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25223)
- [`document\xml\xmlTextReaderMoveToAttribute`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25236)
- [`document\xml\xmlTextReaderMoveToAttributeNo`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25249)
- [`document\xml\xmlTextReaderMoveToAttributeNs`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25262)
- [`document\xml\xmlTextReaderMoveToElement`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25276)
- [`document\xml\xmlTextReaderMoveToFirstAttribute`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25288)
- [`document\xml\xmlTextReaderMoveToNextAttribute`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25300)
- [`document\xml\xmlTextReaderNext`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25336)
- [`document\xml\xmlTextReaderNextSibling`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25348)
- [`document\xml\xmlTextReaderPreserve`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25396)
- [`document\xml\xmlTextReaderRead`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25434)

### Сведения о текущем узле

| Аргументы | Назначение и использование |
| --- | --- |
| `reader`, `schema` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `f`, `arg`, `prop`, `locator`, `schema`, `value`, `loader`, `data` | Свойство reader и его значение, схема проверки или обработчик ошибок/загрузки с состоянием. Locator описывает место текущего сообщения. |

- [`document\xml\xmlTextReaderAttributeCount`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24783)
- [`document\xml\xmlTextReaderBaseUri`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24795)
- [`document\xml\xmlTextReaderByteConsumed`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24807)
- [`document\xml\xmlTextReaderConstBaseUri`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24831)
- [`document\xml\xmlTextReaderConstEncoding`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24843)
- [`document\xml\xmlTextReaderConstLocalName`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24855)
- [`document\xml\xmlTextReaderConstName`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24867)
- [`document\xml\xmlTextReaderConstNamespaceUri`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24879)
- [`document\xml\xmlTextReaderConstPrefix`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24891)
- [`document\xml\xmlTextReaderConstString`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24903)
- [`document\xml\xmlTextReaderConstValue`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24916)
- [`document\xml\xmlTextReaderConstXmlLang`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24928)
- [`document\xml\xmlTextReaderConstXmlVersion`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24940)
- [`document\xml\xmlTextReaderCurrentDoc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24952)
- [`document\xml\xmlTextReaderCurrentNode`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24964)
- [`document\xml\xmlTextReaderDepth`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24976)
- [`document\xml\xmlTextReaderGetErrorHandler`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25040)
- [`document\xml\xmlTextReaderGetLastError`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25054)
- [`document\xml\xmlTextReaderGetParserColumnNumber`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25066)
- [`document\xml\xmlTextReaderGetParserLineNumber`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25078)
- [`document\xml\xmlTextReaderGetParserProp`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25090)
- [`document\xml\xmlTextReaderGetRemainder`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25103)
- [`document\xml\xmlTextReaderHasAttributes`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25115)
- [`document\xml\xmlTextReaderHasValue`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25127)
- [`document\xml\xmlTextReaderIsDefault`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25139)
- [`document\xml\xmlTextReaderIsEmptyElement`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25151)
- [`document\xml\xmlTextReaderIsNamespaceDecl`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25163)
- [`document\xml\xmlTextReaderLocalName`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25187)
- [`document\xml\xmlTextReaderLocatorBaseURI`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25199)
- [`document\xml\xmlTextReaderLocatorLineNumber`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25211)
- [`document\xml\xmlTextReaderName`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25312)
- [`document\xml\xmlTextReaderNamespaceUri`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25324)
- [`document\xml\xmlTextReaderNodeType`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25360)
- [`document\xml\xmlTextReaderNormalization`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25372)
- [`document\xml\xmlTextReaderPrefix`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25384)
- [`document\xml\xmlTextReaderQuoteChar`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25422)
- [`document\xml\xmlTextReaderReadAttributeValue`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25446)
- [`document\xml\xmlTextReaderReadInnerXml`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25458)
- [`document\xml\xmlTextReaderReadOuterXml`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25470)
- [`document\xml\xmlTextReaderReadState`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25482)
- [`document\xml\xmlTextReaderReadString`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25494)
- [`document\xml\xmlTextReaderRelaxNGSetSchema`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25506)
- [`document\xml\xmlTextReaderSetErrorHandler`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25573)
- [`document\xml\xmlTextReaderSetMaxAmplification`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25587)
- [`document\xml\xmlTextReaderSetParserProp`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25600)
- [`document\xml\xmlTextReaderSetResourceLoader`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25614)
- [`document\xml\xmlTextReaderSetSchema`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25628)
- [`document\xml\xmlTextReaderSetStructuredErrorHandler`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25641)
- [`document\xml\xmlTextReaderStandalone`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25671)
- [`document\xml\xmlTextReaderValue`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25683)
- [`document\xml\xmlTextReaderXmlLang`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25695)

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
