# Потоковая запись и сериализация

Потоковая запись и сериализация — библиотека libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-write"></a>
## Потоковая запись и сериализация

Writer последовательно открывает и закрывает элементы, записывает атрибуты и текст. Сохранение готового дерева и канонизация — отдельные способы вывода с собственными настройками.

### Последовательная запись XML

| Аргументы | Назначение и использование |
| --- | --- |
| `writer`, `doc`, `ctxt`, `node` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `format`, `name`, `content`, `varargs`, `argptr`, `prefix`, `namespaceURI`, `len` | Имя/namespace элемента или атрибута, текст и его длина; format получает значения форматирования. Indent/quotechar/standalone задают форму XML-вывода. |

- [`document\xml\xmlFreeTextWriter`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16842)
- [`document\xml\xmlNewTextWriter`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19430)
- [`document\xml\xmlNewTextWriterDoc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19442)
- [`document\xml\xmlNewTextWriterFilename`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19455)
- [`document\xml\xmlNewTextWriterMemory`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19468)
- [`document\xml\xmlNewTextWriterPushParser`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19481)
- [`document\xml\xmlNewTextWriterTree`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19494)
- [`document\xml\xmlTextWriterClose`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25707)
- [`document\xml\xmlTextWriterEndAttribute`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25719)
- [`document\xml\xmlTextWriterEndCDATA`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25731)
- [`document\xml\xmlTextWriterEndComment`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25743)
- [`document\xml\xmlTextWriterEndDocument`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25803)
- [`document\xml\xmlTextWriterEndElement`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25815)
- [`document\xml\xmlTextWriterEndPI`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25827)
- [`document\xml\xmlTextWriterFlush`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25839)
- [`document\xml\xmlTextWriterFullEndElement`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25851)
- [`document\xml\xmlTextWriterSetIndent`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25863)
- [`document\xml\xmlTextWriterSetIndentString`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25876)
- [`document\xml\xmlTextWriterSetQuoteChar`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25889)
- [`document\xml\xmlTextWriterStartAttribute`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25902)
- [`document\xml\xmlTextWriterStartAttributeNS`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25915)
- [`document\xml\xmlTextWriterStartCDATA`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25930)
- [`document\xml\xmlTextWriterStartComment`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25942)
- [`document\xml\xmlTextWriterStartDocument`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26009)
- [`document\xml\xmlTextWriterStartElement`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26024)
- [`document\xml\xmlTextWriterStartElementNS`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26037)
- [`document\xml\xmlTextWriterStartPI`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26052)
- [`document\xml\xmlTextWriterWriteAttribute`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26065)
- [`document\xml\xmlTextWriterWriteAttributeNS`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26079)
- [`document\xml\xmlTextWriterWriteBase64`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26095)
- [`document\xml\xmlTextWriterWriteBinHex`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26110)
- [`document\xml\xmlTextWriterWriteCDATA`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26125)
- [`document\xml\xmlTextWriterWriteComment`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26138)
- [`document\xml\xmlTextWriterWriteElement`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26275)
- [`document\xml\xmlTextWriterWriteElementNS`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26289)
- [`document\xml\xmlTextWriterWriteFormatAttribute`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26305)
- [`document\xml\xmlTextWriterWriteFormatAttributeNS`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26320)
- [`document\xml\xmlTextWriterWriteFormatCDATA`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26337)
- [`document\xml\xmlTextWriterWriteFormatComment`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26351)
- [`document\xml\xmlTextWriterWriteFormatElement`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26428)
- [`document\xml\xmlTextWriterWriteFormatElementNS`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26443)
- [`document\xml\xmlTextWriterWriteFormatPI`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26460)
- [`document\xml\xmlTextWriterWriteFormatRaw`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26475)
- [`document\xml\xmlTextWriterWriteFormatString`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26489)
- [`document\xml\xmlTextWriterWritePI`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26503)
- [`document\xml\xmlTextWriterWriteRaw`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26517)
- [`document\xml\xmlTextWriterWriteRawLen`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26530)
- [`document\xml\xmlTextWriterWriteString`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26544)
- [`document\xml\xmlTextWriterWriteVFormatAttribute`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26557)
- [`document\xml\xmlTextWriterWriteVFormatAttributeNS`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26572)
- [`document\xml\xmlTextWriterWriteVFormatCDATA`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26589)
- [`document\xml\xmlTextWriterWriteVFormatComment`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26603)
- [`document\xml\xmlTextWriterWriteVFormatElement`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26680)
- [`document\xml\xmlTextWriterWriteVFormatElementNS`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26695)
- [`document\xml\xmlTextWriterWriteVFormatPI`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26712)
- [`document\xml\xmlTextWriterWriteVFormatRaw`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26727)
- [`document\xml\xmlTextWriterWriteVFormatString`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26741)

### Каноническое представление

| Аргументы | Назначение и использование |
| --- | --- |
| `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `mode`, `inclusive_ns_prefixes`, `with_comments`, `nodes`, `buf`, `is_visible_callback`, `user_data`, `doc_txt_ptr` | Режим канонизации, список включаемых namespace-префиксов и признак комментариев. Nodes/callback выбирают видимые узлы; buf/doc_txt_ptr получает результат. |

- [`document\xml\xmlC14NDocDumpMemory`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14172)
- [`document\xml\xmlC14NDocSave`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14189)
- [`document\xml\xmlC14NDocSaveTo`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14207)
- [`document\xml\xmlC14NExecute`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14224)

### Сохранение дерева и вывод узла

| Аргументы | Назначение и использование |
| --- | --- |
| `cur`, `ctxt`, `doc`, `node` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `encoding`, `format`, `output`, `buf`, `filename`, `depth`, `options`, `f` | Назначение сериализации: файл, поток или получаемый буфер с длиной. Encoding/format/options задают запись, depth — начальный уровень вывода узла. |

- [`document\xml\xmlBufNodeDump`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13796)
- [`document\xml\xmlBufferDump`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13951)
- [`document\xml\xmlDebugDumpAttr`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15797)
- [`document\xml\xmlDebugDumpAttrList`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15811)
- [`document\xml\xmlDebugDumpDocument`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15838)
- [`document\xml\xmlDebugDumpDocumentHead`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15851)
- [`document\xml\xmlDebugDumpNode`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15877)
- [`document\xml\xmlDebugDumpNodeList`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15891)
- [`document\xml\xmlDebugDumpOneNode`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15905)
- [`document\xml\xmlDebugDumpString`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15919)
- [`document\xml\xmlDocDump`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16149)
- [`document\xml\xmlDocDumpFormatMemory`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16162)
- [`document\xml\xmlDocDumpFormatMemoryEnc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16177)
- [`document\xml\xmlDocDumpMemory`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16193)
- [`document\xml\xmlDocDumpMemoryEnc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16207)
- [`document\xml\xmlDocFormatDump`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16222)
- [`document\xml\xmlElemDump`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16365)
- [`document\xml\xmlMemoryDump`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12048)
- [`document\xml\xmlNodeDump`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19597)
- [`document\xml\xmlNodeDumpOutput`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19613)
- [`document\xml\xmlSaveClose`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22850)
- [`document\xml\xmlSaveDoc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22862)
- [`document\xml\xmlSaveFile`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22875)
- [`document\xml\xmlSaveFileEnc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22888)
- [`document\xml\xmlSaveFileTo`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22902)
- [`document\xml\xmlSaveFinish`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22916)
- [`document\xml\xmlSaveFlush`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22928)
- [`document\xml\xmlSaveFormatFile`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22940)
- [`document\xml\xmlSaveFormatFileEnc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22954)
- [`document\xml\xmlSaveFormatFileTo`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22969)
- [`document\xml\xmlSaveSetAttrEscape`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22984)
- [`document\xml\xmlSaveSetEscape`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22997)
- [`document\xml\xmlSaveSetIndentString`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23010)
- [`document\xml\xmlSaveToBuffer`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23023)
- [`document\xml\xmlSaveToFd`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23037)
- [`document\xml\xmlSaveToFilename`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23051)
- [`document\xml\xmlSaveToIO`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23065)
- [`document\xml\xmlSaveTree`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23081)
- [`document\xml\xmlSaveUri`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23094)

### Выходные буферы и обработчики

| Аргументы | Назначение и использование |
| --- | --- |
| `ioctx`, `URI`, `fd`, `file`, `buffer`, `len`, `matchFunc`, `openFunc` | Ресурс ввода-вывода и callbacks его открытия, чтения/записи и закрытия. Буфер сопровождается длиной, context/ioctx связывает вызовы одного ресурса. |
| `out`, `encoder`, `str`, `func`, `buf`, `compression`, `escaping` | Выходной XML-буфер, преобразователь кодировки и текст; escaping/func выбирает обработку специальных символов, compression — уровень сжатия файлового вывода. |

- [`document\xml\xmlAllocOutputBuffer`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13462)
- [`document\xml\xmlCleanupOutputCallbacks`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L11875)
- [`document\xml\xmlOutputBufferClose`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19865)
- [`document\xml\xmlOutputBufferCreateBuffer`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19877)
- [`document\xml\xmlOutputBufferCreateFd`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19890)
- [`document\xml\xmlOutputBufferCreateFile`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19903)
- [`document\xml\xmlOutputBufferCreateFilename`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19916)
- [`document\xml\xmlOutputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19930)
- [`document\xml\xmlOutputBufferCreateIO`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19942)
- [`document\xml\xmlOutputBufferFlush`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19957)
- [`document\xml\xmlOutputBufferGetContent`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19969)
- [`document\xml\xmlOutputBufferGetSize`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19981)
- [`document\xml\xmlOutputBufferWrite`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19993)
- [`document\xml\xmlOutputBufferWriteEscape`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20007)
- [`document\xml\xmlOutputBufferWriteString`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20021)
- [`document\xml\xmlPopOutputCallbacks`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12077)
- [`document\xml\xmlRegisterDefaultOutputCallbacks`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12088)
- [`document\xml\xmlRegisterOutputCallbacks`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21856)
- [`document\xml\xmlThrDefIndentTreeOutput`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12164)
- [`document\xml\xmlThrDefOutputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26767)
- [`document\xml\xmlThrDefSaveNoEmptyTags`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12204)
- [`document\xml\xmlThrDefTreeIndentString`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26829)

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
