# Потоковая запись и сериализация

Потоковая запись и сериализация — библиотека libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L119102) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-write"></a>
## Потоковая запись и сериализация

Writer последовательно открывает и закрывает элементы, записывает атрибуты и текст. Сохранение готового дерева и канонизация — отдельные способы вывода с собственными настройками.

### Последовательная запись XML

| Аргументы | Назначение и использование |
| --- | --- |
| `writer`, `doc`, `ctxt`, `node` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `format`, `name`, `content`, `varargs`, `argptr`, `prefix`, `namespaceURI`, `len` | Имя/namespace элемента или атрибута, текст и его длина; format получает значения форматирования. Indent/quotechar/standalone задают форму XML-вывода. |

- [`document\xml\xmlFreeTextWriter`](../../docs/core_catalog/bindings/document.lm2#L138916)
- [`document\xml\xmlNewTextWriter`](../../docs/core_catalog/bindings/document.lm2#L139136)
- [`document\xml\xmlNewTextWriterDoc`](../../docs/core_catalog/bindings/document.lm2#L139137)
- [`document\xml\xmlNewTextWriterFilename`](../../docs/core_catalog/bindings/document.lm2#L139138)
- [`document\xml\xmlNewTextWriterMemory`](../../docs/core_catalog/bindings/document.lm2#L139139)
- [`document\xml\xmlNewTextWriterPushParser`](../../docs/core_catalog/bindings/document.lm2#L139140)
- [`document\xml\xmlNewTextWriterTree`](../../docs/core_catalog/bindings/document.lm2#L139141)
- [`document\xml\xmlTextWriterClose`](../../docs/core_catalog/bindings/document.lm2#L139527)
- [`document\xml\xmlTextWriterEndAttribute`](../../docs/core_catalog/bindings/document.lm2#L139528)
- [`document\xml\xmlTextWriterEndCDATA`](../../docs/core_catalog/bindings/document.lm2#L139529)
- [`document\xml\xmlTextWriterEndComment`](../../docs/core_catalog/bindings/document.lm2#L139530)
- [`document\xml\xmlTextWriterEndDocument`](../../docs/core_catalog/bindings/document.lm2#L139535)
- [`document\xml\xmlTextWriterEndElement`](../../docs/core_catalog/bindings/document.lm2#L139536)
- [`document\xml\xmlTextWriterEndPI`](../../docs/core_catalog/bindings/document.lm2#L139537)
- [`document\xml\xmlTextWriterFlush`](../../docs/core_catalog/bindings/document.lm2#L139538)
- [`document\xml\xmlTextWriterFullEndElement`](../../docs/core_catalog/bindings/document.lm2#L139539)
- [`document\xml\xmlTextWriterSetIndent`](../../docs/core_catalog/bindings/document.lm2#L139540)
- [`document\xml\xmlTextWriterSetIndentString`](../../docs/core_catalog/bindings/document.lm2#L139541)
- [`document\xml\xmlTextWriterSetQuoteChar`](../../docs/core_catalog/bindings/document.lm2#L139542)
- [`document\xml\xmlTextWriterStartAttribute`](../../docs/core_catalog/bindings/document.lm2#L139543)
- [`document\xml\xmlTextWriterStartAttributeNS`](../../docs/core_catalog/bindings/document.lm2#L139544)
- [`document\xml\xmlTextWriterStartCDATA`](../../docs/core_catalog/bindings/document.lm2#L139545)
- [`document\xml\xmlTextWriterStartComment`](../../docs/core_catalog/bindings/document.lm2#L139546)
- [`document\xml\xmlTextWriterStartDocument`](../../docs/core_catalog/bindings/document.lm2#L139551)
- [`document\xml\xmlTextWriterStartElement`](../../docs/core_catalog/bindings/document.lm2#L139552)
- [`document\xml\xmlTextWriterStartElementNS`](../../docs/core_catalog/bindings/document.lm2#L139553)
- [`document\xml\xmlTextWriterStartPI`](../../docs/core_catalog/bindings/document.lm2#L139554)
- [`document\xml\xmlTextWriterWriteAttribute`](../../docs/core_catalog/bindings/document.lm2#L139555)
- [`document\xml\xmlTextWriterWriteAttributeNS`](../../docs/core_catalog/bindings/document.lm2#L139556)
- [`document\xml\xmlTextWriterWriteBase64`](../../docs/core_catalog/bindings/document.lm2#L139557)
- [`document\xml\xmlTextWriterWriteBinHex`](../../docs/core_catalog/bindings/document.lm2#L139558)
- [`document\xml\xmlTextWriterWriteCDATA`](../../docs/core_catalog/bindings/document.lm2#L139559)
- [`document\xml\xmlTextWriterWriteComment`](../../docs/core_catalog/bindings/document.lm2#L139560)
- [`document\xml\xmlTextWriterWriteElement`](../../docs/core_catalog/bindings/document.lm2#L139569)
- [`document\xml\xmlTextWriterWriteElementNS`](../../docs/core_catalog/bindings/document.lm2#L139570)
- [`document\xml\xmlTextWriterWriteFormatAttribute`](../../docs/core_catalog/bindings/document.lm2#L139571)
- [`document\xml\xmlTextWriterWriteFormatAttributeNS`](../../docs/core_catalog/bindings/document.lm2#L139572)
- [`document\xml\xmlTextWriterWriteFormatCDATA`](../../docs/core_catalog/bindings/document.lm2#L139573)
- [`document\xml\xmlTextWriterWriteFormatComment`](../../docs/core_catalog/bindings/document.lm2#L139574)
- [`document\xml\xmlTextWriterWriteFormatElement`](../../docs/core_catalog/bindings/document.lm2#L139579)
- [`document\xml\xmlTextWriterWriteFormatElementNS`](../../docs/core_catalog/bindings/document.lm2#L139580)
- [`document\xml\xmlTextWriterWriteFormatPI`](../../docs/core_catalog/bindings/document.lm2#L139581)
- [`document\xml\xmlTextWriterWriteFormatRaw`](../../docs/core_catalog/bindings/document.lm2#L139582)
- [`document\xml\xmlTextWriterWriteFormatString`](../../docs/core_catalog/bindings/document.lm2#L139583)
- [`document\xml\xmlTextWriterWritePI`](../../docs/core_catalog/bindings/document.lm2#L139584)
- [`document\xml\xmlTextWriterWriteRaw`](../../docs/core_catalog/bindings/document.lm2#L139585)
- [`document\xml\xmlTextWriterWriteRawLen`](../../docs/core_catalog/bindings/document.lm2#L139586)
- [`document\xml\xmlTextWriterWriteString`](../../docs/core_catalog/bindings/document.lm2#L139587)
- [`document\xml\xmlTextWriterWriteVFormatAttribute`](../../docs/core_catalog/bindings/document.lm2#L139588)
- [`document\xml\xmlTextWriterWriteVFormatAttributeNS`](../../docs/core_catalog/bindings/document.lm2#L139589)
- [`document\xml\xmlTextWriterWriteVFormatCDATA`](../../docs/core_catalog/bindings/document.lm2#L139590)
- [`document\xml\xmlTextWriterWriteVFormatComment`](../../docs/core_catalog/bindings/document.lm2#L139591)
- [`document\xml\xmlTextWriterWriteVFormatElement`](../../docs/core_catalog/bindings/document.lm2#L139596)
- [`document\xml\xmlTextWriterWriteVFormatElementNS`](../../docs/core_catalog/bindings/document.lm2#L139597)
- [`document\xml\xmlTextWriterWriteVFormatPI`](../../docs/core_catalog/bindings/document.lm2#L139598)
- [`document\xml\xmlTextWriterWriteVFormatRaw`](../../docs/core_catalog/bindings/document.lm2#L139599)
- [`document\xml\xmlTextWriterWriteVFormatString`](../../docs/core_catalog/bindings/document.lm2#L139600)

### Каноническое представление

| Аргументы | Назначение и использование |
| --- | --- |
| `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `mode`, `inclusive_ns_prefixes`, `with_comments`, `nodes`, `buf`, `is_visible_callback`, `user_data`, `doc_txt_ptr` | Режим канонизации, список включаемых namespace-префиксов и признак комментариев. Nodes/callback выбирают видимые узлы; buf/doc_txt_ptr получает результат. |

- [`document\xml\xmlC14NDocDumpMemory`](../../docs/core_catalog/bindings/document.lm2#L138696)
- [`document\xml\xmlC14NDocSave`](../../docs/core_catalog/bindings/document.lm2#L138697)
- [`document\xml\xmlC14NDocSaveTo`](../../docs/core_catalog/bindings/document.lm2#L138698)
- [`document\xml\xmlC14NExecute`](../../docs/core_catalog/bindings/document.lm2#L138699)

### Сохранение дерева и вывод узла

| Аргументы | Назначение и использование |
| --- | --- |
| `cur`, `ctxt`, `doc`, `node` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `encoding`, `format`, `output`, `buf`, `filename`, `depth`, `options`, `f` | Назначение сериализации: файл, поток или получаемый буфер с длиной. Encoding/format/options задают запись, depth — начальный уровень вывода узла. |

- [`document\xml\xmlBufNodeDump`](../../docs/core_catalog/bindings/document.lm2#L138667)
- [`document\xml\xmlBufferDump`](../../docs/core_catalog/bindings/document.lm2#L138679)
- [`document\xml\xmlDebugDumpAttr`](../../docs/core_catalog/bindings/document.lm2#L138832)
- [`document\xml\xmlDebugDumpAttrList`](../../docs/core_catalog/bindings/document.lm2#L138833)
- [`document\xml\xmlDebugDumpDocument`](../../docs/core_catalog/bindings/document.lm2#L138835)
- [`document\xml\xmlDebugDumpDocumentHead`](../../docs/core_catalog/bindings/document.lm2#L138836)
- [`document\xml\xmlDebugDumpNode`](../../docs/core_catalog/bindings/document.lm2#L138838)
- [`document\xml\xmlDebugDumpNodeList`](../../docs/core_catalog/bindings/document.lm2#L138839)
- [`document\xml\xmlDebugDumpOneNode`](../../docs/core_catalog/bindings/document.lm2#L138840)
- [`document\xml\xmlDebugDumpString`](../../docs/core_catalog/bindings/document.lm2#L138841)
- [`document\xml\xmlDocDump`](../../docs/core_catalog/bindings/document.lm2#L138861)
- [`document\xml\xmlDocDumpFormatMemory`](../../docs/core_catalog/bindings/document.lm2#L138862)
- [`document\xml\xmlDocDumpFormatMemoryEnc`](../../docs/core_catalog/bindings/document.lm2#L138863)
- [`document\xml\xmlDocDumpMemory`](../../docs/core_catalog/bindings/document.lm2#L138864)
- [`document\xml\xmlDocDumpMemoryEnc`](../../docs/core_catalog/bindings/document.lm2#L138865)
- [`document\xml\xmlDocFormatDump`](../../docs/core_catalog/bindings/document.lm2#L138866)
- [`document\xml\xmlElemDump`](../../docs/core_catalog/bindings/document.lm2#L138877)
- [`document\xml\xmlMemoryDump`](../../docs/core_catalog/bindings/document.lm2#L139063)
- [`document\xml\xmlNodeDump`](../../docs/core_catalog/bindings/document.lm2#L139149)
- [`document\xml\xmlNodeDumpOutput`](../../docs/core_catalog/bindings/document.lm2#L139150)
- [`document\xml\xmlSaveClose`](../../docs/core_catalog/bindings/document.lm2#L139378)
- [`document\xml\xmlSaveDoc`](../../docs/core_catalog/bindings/document.lm2#L139379)
- [`document\xml\xmlSaveFile`](../../docs/core_catalog/bindings/document.lm2#L139380)
- [`document\xml\xmlSaveFileEnc`](../../docs/core_catalog/bindings/document.lm2#L139381)
- [`document\xml\xmlSaveFileTo`](../../docs/core_catalog/bindings/document.lm2#L139382)
- [`document\xml\xmlSaveFinish`](../../docs/core_catalog/bindings/document.lm2#L139383)
- [`document\xml\xmlSaveFlush`](../../docs/core_catalog/bindings/document.lm2#L139384)
- [`document\xml\xmlSaveFormatFile`](../../docs/core_catalog/bindings/document.lm2#L139385)
- [`document\xml\xmlSaveFormatFileEnc`](../../docs/core_catalog/bindings/document.lm2#L139386)
- [`document\xml\xmlSaveFormatFileTo`](../../docs/core_catalog/bindings/document.lm2#L139387)
- [`document\xml\xmlSaveSetAttrEscape`](../../docs/core_catalog/bindings/document.lm2#L139388)
- [`document\xml\xmlSaveSetEscape`](../../docs/core_catalog/bindings/document.lm2#L139389)
- [`document\xml\xmlSaveSetIndentString`](../../docs/core_catalog/bindings/document.lm2#L139390)
- [`document\xml\xmlSaveToBuffer`](../../docs/core_catalog/bindings/document.lm2#L139391)
- [`document\xml\xmlSaveToFd`](../../docs/core_catalog/bindings/document.lm2#L139392)
- [`document\xml\xmlSaveToFilename`](../../docs/core_catalog/bindings/document.lm2#L139393)
- [`document\xml\xmlSaveToIO`](../../docs/core_catalog/bindings/document.lm2#L139394)
- [`document\xml\xmlSaveTree`](../../docs/core_catalog/bindings/document.lm2#L139395)
- [`document\xml\xmlSaveUri`](../../docs/core_catalog/bindings/document.lm2#L139396)

### Выходные буферы и обработчики

| Аргументы | Назначение и использование |
| --- | --- |
| `ioctx`, `URI`, `fd`, `file`, `buffer`, `len`, `matchFunc`, `openFunc` | Ресурс ввода-вывода и callbacks его открытия, чтения/записи и закрытия. Буфер сопровождается длиной, context/ioctx связывает вызовы одного ресурса. |
| `out`, `encoder`, `str`, `func`, `buf`, `compression`, `escaping` | Выходной XML-буфер, преобразователь кодировки и текст; escaping/func выбирает обработку специальных символов, compression — уровень сжатия файлового вывода. |

- [`document\xml\xmlAllocOutputBuffer`](../../docs/core_catalog/bindings/document.lm2#L138644)
- [`document\xml\xmlCleanupOutputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L138742)
- [`document\xml\xmlOutputBufferClose`](../../docs/core_catalog/bindings/document.lm2#L139169)
- [`document\xml\xmlOutputBufferCreateBuffer`](../../docs/core_catalog/bindings/document.lm2#L139170)
- [`document\xml\xmlOutputBufferCreateFd`](../../docs/core_catalog/bindings/document.lm2#L139171)
- [`document\xml\xmlOutputBufferCreateFile`](../../docs/core_catalog/bindings/document.lm2#L139172)
- [`document\xml\xmlOutputBufferCreateFilename`](../../docs/core_catalog/bindings/document.lm2#L139173)
- [`document\xml\xmlOutputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/document.lm2#L139174)
- [`document\xml\xmlOutputBufferCreateIO`](../../docs/core_catalog/bindings/document.lm2#L139175)
- [`document\xml\xmlOutputBufferFlush`](../../docs/core_catalog/bindings/document.lm2#L139176)
- [`document\xml\xmlOutputBufferGetContent`](../../docs/core_catalog/bindings/document.lm2#L139177)
- [`document\xml\xmlOutputBufferGetSize`](../../docs/core_catalog/bindings/document.lm2#L139178)
- [`document\xml\xmlOutputBufferWrite`](../../docs/core_catalog/bindings/document.lm2#L139179)
- [`document\xml\xmlOutputBufferWriteEscape`](../../docs/core_catalog/bindings/document.lm2#L139180)
- [`document\xml\xmlOutputBufferWriteString`](../../docs/core_catalog/bindings/document.lm2#L139181)
- [`document\xml\xmlPopOutputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L139281)
- [`document\xml\xmlRegisterDefaultOutputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L139322)
- [`document\xml\xmlRegisterOutputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L139326)
- [`document\xml\xmlThrDefIndentTreeOutput`](../../docs/core_catalog/bindings/document.lm2#L139604)
- [`document\xml\xmlThrDefOutputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/document.lm2#L139608)
- [`document\xml\xmlThrDefSaveNoEmptyTags`](../../docs/core_catalog/bindings/document.lm2#L139612)
- [`document\xml\xmlThrDefTreeIndentString`](../../docs/core_catalog/bindings/document.lm2#L139616)

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
