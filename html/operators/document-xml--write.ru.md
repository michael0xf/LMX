# Потоковая запись и сериализация

Потоковая запись и сериализация — библиотека libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-write"></a>
## Потоковая запись и сериализация

Writer последовательно открывает и закрывает элементы, записывает атрибуты и текст. Сохранение готового дерева и канонизация — отдельные способы вывода с собственными настройками.

### Последовательная запись XML

- `document\xml\xmlFreeTextWriter`
- `document\xml\xmlNewTextWriter`
- `document\xml\xmlNewTextWriterDoc`
- `document\xml\xmlNewTextWriterFilename`
- `document\xml\xmlNewTextWriterMemory`
- `document\xml\xmlNewTextWriterPushParser`
- `document\xml\xmlNewTextWriterTree`
- `document\xml\xmlTextWriterClose`
- `document\xml\xmlTextWriterEndAttribute`
- `document\xml\xmlTextWriterEndCDATA`
- `document\xml\xmlTextWriterEndComment`
- `document\xml\xmlTextWriterEndDocument`
- `document\xml\xmlTextWriterEndElement`
- `document\xml\xmlTextWriterEndPI`
- `document\xml\xmlTextWriterFlush`
- `document\xml\xmlTextWriterFullEndElement`
- `document\xml\xmlTextWriterSetIndent`
- `document\xml\xmlTextWriterSetIndentString`
- `document\xml\xmlTextWriterSetQuoteChar`
- `document\xml\xmlTextWriterStartAttribute`
- `document\xml\xmlTextWriterStartAttributeNS`
- `document\xml\xmlTextWriterStartCDATA`
- `document\xml\xmlTextWriterStartComment`
- `document\xml\xmlTextWriterStartDocument`
- `document\xml\xmlTextWriterStartElement`
- `document\xml\xmlTextWriterStartElementNS`
- `document\xml\xmlTextWriterStartPI`
- `document\xml\xmlTextWriterWriteAttribute`
- `document\xml\xmlTextWriterWriteAttributeNS`
- `document\xml\xmlTextWriterWriteBase64`
- `document\xml\xmlTextWriterWriteBinHex`
- `document\xml\xmlTextWriterWriteCDATA`
- `document\xml\xmlTextWriterWriteComment`
- `document\xml\xmlTextWriterWriteElement`
- `document\xml\xmlTextWriterWriteElementNS`
- `document\xml\xmlTextWriterWriteFormatAttribute`
- `document\xml\xmlTextWriterWriteFormatAttributeNS`
- `document\xml\xmlTextWriterWriteFormatCDATA`
- `document\xml\xmlTextWriterWriteFormatComment`
- `document\xml\xmlTextWriterWriteFormatElement`
- `document\xml\xmlTextWriterWriteFormatElementNS`
- `document\xml\xmlTextWriterWriteFormatPI`
- `document\xml\xmlTextWriterWriteFormatRaw`
- `document\xml\xmlTextWriterWriteFormatString`
- `document\xml\xmlTextWriterWritePI`
- `document\xml\xmlTextWriterWriteRaw`
- `document\xml\xmlTextWriterWriteRawLen`
- `document\xml\xmlTextWriterWriteString`
- `document\xml\xmlTextWriterWriteVFormatAttribute`
- `document\xml\xmlTextWriterWriteVFormatAttributeNS`
- `document\xml\xmlTextWriterWriteVFormatCDATA`
- `document\xml\xmlTextWriterWriteVFormatComment`
- `document\xml\xmlTextWriterWriteVFormatElement`
- `document\xml\xmlTextWriterWriteVFormatElementNS`
- `document\xml\xmlTextWriterWriteVFormatPI`
- `document\xml\xmlTextWriterWriteVFormatRaw`
- `document\xml\xmlTextWriterWriteVFormatString`

### Каноническое представление

- `document\xml\xmlC14NDocDumpMemory`
- `document\xml\xmlC14NDocSave`
- `document\xml\xmlC14NDocSaveTo`
- `document\xml\xmlC14NExecute`

### Сохранение дерева и вывод узла

- `document\xml\xmlBufNodeDump`
- `document\xml\xmlBufferDump`
- `document\xml\xmlDebugDumpAttr`
- `document\xml\xmlDebugDumpAttrList`
- `document\xml\xmlDebugDumpDocument`
- `document\xml\xmlDebugDumpDocumentHead`
- `document\xml\xmlDebugDumpNode`
- `document\xml\xmlDebugDumpNodeList`
- `document\xml\xmlDebugDumpOneNode`
- `document\xml\xmlDebugDumpString`
- `document\xml\xmlDocDump`
- `document\xml\xmlDocDumpFormatMemory`
- `document\xml\xmlDocDumpFormatMemoryEnc`
- `document\xml\xmlDocDumpMemory`
- `document\xml\xmlDocDumpMemoryEnc`
- `document\xml\xmlDocFormatDump`
- `document\xml\xmlElemDump`
- `document\xml\xmlMemoryDump`
- `document\xml\xmlNodeDump`
- `document\xml\xmlNodeDumpOutput`
- `document\xml\xmlSaveClose`
- `document\xml\xmlSaveDoc`
- `document\xml\xmlSaveFile`
- `document\xml\xmlSaveFileEnc`
- `document\xml\xmlSaveFileTo`
- `document\xml\xmlSaveFinish`
- `document\xml\xmlSaveFlush`
- `document\xml\xmlSaveFormatFile`
- `document\xml\xmlSaveFormatFileEnc`
- `document\xml\xmlSaveFormatFileTo`
- `document\xml\xmlSaveSetAttrEscape`
- `document\xml\xmlSaveSetEscape`
- `document\xml\xmlSaveSetIndentString`
- `document\xml\xmlSaveToBuffer`
- `document\xml\xmlSaveToFd`
- `document\xml\xmlSaveToFilename`
- `document\xml\xmlSaveToIO`
- `document\xml\xmlSaveTree`
- `document\xml\xmlSaveUri`

### Выходные буферы и обработчики

- `document\xml\xmlAllocOutputBuffer`
- `document\xml\xmlCleanupOutputCallbacks`
- `document\xml\xmlOutputBufferClose`
- `document\xml\xmlOutputBufferCreateBuffer`
- `document\xml\xmlOutputBufferCreateFd`
- `document\xml\xmlOutputBufferCreateFile`
- `document\xml\xmlOutputBufferCreateFilename`
- `document\xml\xmlOutputBufferCreateFilenameDefault`
- `document\xml\xmlOutputBufferCreateIO`
- `document\xml\xmlOutputBufferFlush`
- `document\xml\xmlOutputBufferGetContent`
- `document\xml\xmlOutputBufferGetSize`
- `document\xml\xmlOutputBufferWrite`
- `document\xml\xmlOutputBufferWriteEscape`
- `document\xml\xmlOutputBufferWriteString`
- `document\xml\xmlPopOutputCallbacks`
- `document\xml\xmlRegisterDefaultOutputCallbacks`
- `document\xml\xmlRegisterOutputCallbacks`
- `document\xml\xmlThrDefIndentTreeOutput`
- `document\xml\xmlThrDefOutputBufferCreateFilenameDefault`
- `document\xml\xmlThrDefSaveNoEmptyTags`
- `document\xml\xmlThrDefTreeIndentString`

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
