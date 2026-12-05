# Потоковая запись и сериализация

Потоковая запись и сериализация — библиотека libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L107336) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-write"></a>
## Потоковая запись и сериализация

Writer последовательно открывает и закрывает элементы, записывает атрибуты и текст. Сохранение готового дерева и канонизация — отдельные способы вывода с собственными настройками.

### Последовательная запись XML

| Аргументы | Назначение и использование |
| --- | --- |
| `writer`, `doc`, `ctxt`, `node` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `format`, `name`, `content`, `varargs`, `argptr`, `prefix`, `namespaceURI`, `len` | Имя/namespace элемента или атрибута, текст и его длина; format получает значения форматирования. Indent/quotechar/standalone задают форму XML-вывода. |

- [`document\xml\xmlFreeTextWriter`](../../docs/core_catalog/bindings/document.lm2#L115724)
- [`document\xml\xmlNewTextWriter`](../../docs/core_catalog/bindings/document.lm2#L114513)
- [`document\xml\xmlNewTextWriterDoc`](../../docs/core_catalog/bindings/document.lm2#L107687)
- [`document\xml\xmlNewTextWriterFilename`](../../docs/core_catalog/bindings/document.lm2#L107893)
- [`document\xml\xmlNewTextWriterMemory`](../../docs/core_catalog/bindings/document.lm2#L107530)
- [`document\xml\xmlNewTextWriterPushParser`](../../docs/core_catalog/bindings/document.lm2#L107584)
- [`document\xml\xmlNewTextWriterTree`](../../docs/core_catalog/bindings/document.lm2#L109052)
- [`document\xml\xmlTextWriterClose`](../../docs/core_catalog/bindings/document.lm2#L115729)
- [`document\xml\xmlTextWriterEndAttribute`](../../docs/core_catalog/bindings/document.lm2#L115734)
- [`document\xml\xmlTextWriterEndCDATA`](../../docs/core_catalog/bindings/document.lm2#L115739)
- [`document\xml\xmlTextWriterEndComment`](../../docs/core_catalog/bindings/document.lm2#L115744)
- [`document\xml\xmlTextWriterEndDocument`](../../docs/core_catalog/bindings/document.lm2#L115769)
- [`document\xml\xmlTextWriterEndElement`](../../docs/core_catalog/bindings/document.lm2#L115774)
- [`document\xml\xmlTextWriterEndPI`](../../docs/core_catalog/bindings/document.lm2#L115779)
- [`document\xml\xmlTextWriterFlush`](../../docs/core_catalog/bindings/document.lm2#L115784)
- [`document\xml\xmlTextWriterFullEndElement`](../../docs/core_catalog/bindings/document.lm2#L115789)
- [`document\xml\xmlTextWriterSetIndent`](../../docs/core_catalog/bindings/document.lm2#L107957)
- [`document\xml\xmlTextWriterSetIndentString`](../../docs/core_catalog/bindings/document.lm2#L115971)
- [`document\xml\xmlTextWriterSetQuoteChar`](../../docs/core_catalog/bindings/document.lm2#L110559)
- [`document\xml\xmlTextWriterStartAttribute`](../../docs/core_catalog/bindings/document.lm2#L115836)
- [`document\xml\xmlTextWriterStartAttributeNS`](../../docs/core_catalog/bindings/document.lm2#L115923)
- [`document\xml\xmlTextWriterStartCDATA`](../../docs/core_catalog/bindings/document.lm2#L115794)
- [`document\xml\xmlTextWriterStartComment`](../../docs/core_catalog/bindings/document.lm2#L115799)
- [`document\xml\xmlTextWriterStartDocument`](../../docs/core_catalog/bindings/document.lm2#L116007)
- [`document\xml\xmlTextWriterStartElement`](../../docs/core_catalog/bindings/document.lm2#L115851)
- [`document\xml\xmlTextWriterStartElementNS`](../../docs/core_catalog/bindings/document.lm2#L115928)
- [`document\xml\xmlTextWriterStartPI`](../../docs/core_catalog/bindings/document.lm2#L115982)
- [`document\xml\xmlTextWriterWriteAttribute`](../../docs/core_catalog/bindings/document.lm2#L115863)
- [`document\xml\xmlTextWriterWriteAttributeNS`](../../docs/core_catalog/bindings/document.lm2#L115942)
- [`document\xml\xmlTextWriterWriteBase64`](../../docs/core_catalog/bindings/document.lm2#L109295)
- [`document\xml\xmlTextWriterWriteBinHex`](../../docs/core_catalog/bindings/document.lm2#L109300)
- [`document\xml\xmlTextWriterWriteCDATA`](../../docs/core_catalog/bindings/document.lm2#L115810)
- [`document\xml\xmlTextWriterWriteComment`](../../docs/core_catalog/bindings/document.lm2#L115815)
- [`document\xml\xmlTextWriterWriteElement`](../../docs/core_catalog/bindings/document.lm2#L115878)
- [`document\xml\xmlTextWriterWriteElementNS`](../../docs/core_catalog/bindings/document.lm2#L115947)
- [`document\xml\xmlTextWriterWriteFormatAttribute`](../../docs/core_catalog/bindings/document.lm2#L110388)
- [`document\xml\xmlTextWriterWriteFormatAttributeNS`](../../docs/core_catalog/bindings/document.lm2#L110260)
- [`document\xml\xmlTextWriterWriteFormatCDATA`](../../docs/core_catalog/bindings/document.lm2#L108785)
- [`document\xml\xmlTextWriterWriteFormatComment`](../../docs/core_catalog/bindings/document.lm2#L108790)
- [`document\xml\xmlTextWriterWriteFormatElement`](../../docs/core_catalog/bindings/document.lm2#L110403)
- [`document\xml\xmlTextWriterWriteFormatElementNS`](../../docs/core_catalog/bindings/document.lm2#L110265)
- [`document\xml\xmlTextWriterWriteFormatPI`](../../docs/core_catalog/bindings/document.lm2#L110416)
- [`document\xml\xmlTextWriterWriteFormatRaw`](../../docs/core_catalog/bindings/document.lm2#L108795)
- [`document\xml\xmlTextWriterWriteFormatString`](../../docs/core_catalog/bindings/document.lm2#L108800)
- [`document\xml\xmlTextWriterWritePI`](../../docs/core_catalog/bindings/document.lm2#L115994)
- [`document\xml\xmlTextWriterWriteRaw`](../../docs/core_catalog/bindings/document.lm2#L115820)
- [`document\xml\xmlTextWriterWriteRawLen`](../../docs/core_catalog/bindings/document.lm2#L109255)
- [`document\xml\xmlTextWriterWriteString`](../../docs/core_catalog/bindings/document.lm2#L115825)
- [`document\xml\xmlTextWriterWriteVFormatAttribute`](../../docs/core_catalog/bindings/document.lm2#L110054)
- [`document\xml\xmlTextWriterWriteVFormatAttributeNS`](../../docs/core_catalog/bindings/document.lm2#L110186)
- [`document\xml\xmlTextWriterWriteVFormatCDATA`](../../docs/core_catalog/bindings/document.lm2#L109864)
- [`document\xml\xmlTextWriterWriteVFormatComment`](../../docs/core_catalog/bindings/document.lm2#L109869)
- [`document\xml\xmlTextWriterWriteVFormatElement`](../../docs/core_catalog/bindings/document.lm2#L110069)
- [`document\xml\xmlTextWriterWriteVFormatElementNS`](../../docs/core_catalog/bindings/document.lm2#L110191)
- [`document\xml\xmlTextWriterWriteVFormatPI`](../../docs/core_catalog/bindings/document.lm2#L110082)
- [`document\xml\xmlTextWriterWriteVFormatRaw`](../../docs/core_catalog/bindings/document.lm2#L109874)
- [`document\xml\xmlTextWriterWriteVFormatString`](../../docs/core_catalog/bindings/document.lm2#L109879)

### Каноническое представление

| Аргументы | Назначение и использование |
| --- | --- |
| `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `mode`, `inclusive_ns_prefixes`, `with_comments`, `nodes`, `buf`, `is_visible_callback`, `user_data`, `doc_txt_ptr` | Режим канонизации, список включаемых namespace-префиксов и признак комментариев. Nodes/callback выбирают видимые узлы; buf/doc_txt_ptr получает результат. |

- [`document\xml\xmlC14NDocDumpMemory`](../../docs/core_catalog/bindings/document.lm2#L109447)
- [`document\xml\xmlC14NDocSave`](../../docs/core_catalog/bindings/document.lm2#L109464)
- [`document\xml\xmlC14NDocSaveTo`](../../docs/core_catalog/bindings/document.lm2#L109432)
- [`document\xml\xmlC14NExecute`](../../docs/core_catalog/bindings/document.lm2#L108478)

### Сохранение дерева и вывод узла

| Аргументы | Назначение и использование |
| --- | --- |
| `cur`, `ctxt`, `doc`, `node` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `encoding`, `format`, `output`, `buf`, `filename`, `depth`, `options`, `f` | Назначение сериализации: файл, поток или получаемый буфер с длиной. Encoding/format/options задают запись, depth — начальный уровень вывода узла. |

- [`document\xml\xmlBufNodeDump`](../../docs/core_catalog/bindings/document.lm2#L109846)
- [`document\xml\xmlBufferDump`](../../docs/core_catalog/bindings/document.lm2#L113632)
- [`document\xml\xmlDebugDumpAttr`](../../docs/core_catalog/bindings/document.lm2#L109141)
- [`document\xml\xmlDebugDumpAttrList`](../../docs/core_catalog/bindings/document.lm2#L109146)
- [`document\xml\xmlDebugDumpDocument`](../../docs/core_catalog/bindings/document.lm2#L114591)
- [`document\xml\xmlDebugDumpDocumentHead`](../../docs/core_catalog/bindings/document.lm2#L114596)
- [`document\xml\xmlDebugDumpNode`](../../docs/core_catalog/bindings/document.lm2#L109158)
- [`document\xml\xmlDebugDumpNodeList`](../../docs/core_catalog/bindings/document.lm2#L109163)
- [`document\xml\xmlDebugDumpOneNode`](../../docs/core_catalog/bindings/document.lm2#L109168)
- [`document\xml\xmlDebugDumpString`](../../docs/core_catalog/bindings/document.lm2#L114634)
- [`document\xml\xmlDocDump`](../../docs/core_catalog/bindings/document.lm2#L113609)
- [`document\xml\xmlDocDumpFormatMemory`](../../docs/core_catalog/bindings/document.lm2#L109753)
- [`document\xml\xmlDocDumpFormatMemoryEnc`](../../docs/core_catalog/bindings/document.lm2#L110111)
- [`document\xml\xmlDocDumpMemory`](../../docs/core_catalog/bindings/document.lm2#L112979)
- [`document\xml\xmlDocDumpMemoryEnc`](../../docs/core_catalog/bindings/document.lm2#L114575)
- [`document\xml\xmlDocFormatDump`](../../docs/core_catalog/bindings/document.lm2#L109076)
- [`document\xml\xmlElemDump`](../../docs/core_catalog/bindings/document.lm2#L113621)
- [`document\xml\xmlMemoryDump`](../../docs/core_catalog/bindings/document.lm2#L116149)
- [`document\xml\xmlNodeDump`](../../docs/core_catalog/bindings/document.lm2#L109851)
- [`document\xml\xmlNodeDumpOutput`](../../docs/core_catalog/bindings/document.lm2#L109947)
- [`document\xml\xmlSaveClose`](../../docs/core_catalog/bindings/document.lm2#L112212)
- [`document\xml\xmlSaveDoc`](../../docs/core_catalog/bindings/document.lm2#L112315)
- [`document\xml\xmlSaveFile`](../../docs/core_catalog/bindings/document.lm2#L113724)
- [`document\xml\xmlSaveFileEnc`](../../docs/core_catalog/bindings/document.lm2#L113736)
- [`document\xml\xmlSaveFileTo`](../../docs/core_catalog/bindings/document.lm2#L111268)
- [`document\xml\xmlSaveFinish`](../../docs/core_catalog/bindings/document.lm2#L112217)
- [`document\xml\xmlSaveFlush`](../../docs/core_catalog/bindings/document.lm2#L112222)
- [`document\xml\xmlSaveFormatFile`](../../docs/core_catalog/bindings/document.lm2#L109088)
- [`document\xml\xmlSaveFormatFileEnc`](../../docs/core_catalog/bindings/document.lm2#L109766)
- [`document\xml\xmlSaveFormatFileTo`](../../docs/core_catalog/bindings/document.lm2#L109670)
- [`document\xml\xmlSaveSetAttrEscape`](../../docs/core_catalog/bindings/document.lm2#L108386)
- [`document\xml\xmlSaveSetEscape`](../../docs/core_catalog/bindings/document.lm2#L108391)
- [`document\xml\xmlSaveSetIndentString`](../../docs/core_catalog/bindings/document.lm2#L112574)
- [`document\xml\xmlSaveToBuffer`](../../docs/core_catalog/bindings/document.lm2#L108866)
- [`document\xml\xmlSaveToFd`](../../docs/core_catalog/bindings/document.lm2#L107400)
- [`document\xml\xmlSaveToFilename`](../../docs/core_catalog/bindings/document.lm2#L109105)
- [`document\xml\xmlSaveToIO`](../../docs/core_catalog/bindings/document.lm2#L107446)
- [`document\xml\xmlSaveTree`](../../docs/core_catalog/bindings/document.lm2#L112695)
- [`document\xml\xmlSaveUri`](../../docs/core_catalog/bindings/document.lm2#L115600)

### Выходные буферы и обработчики

| Аргументы | Назначение и использование |
| --- | --- |
| `ioctx`, `URI`, `fd`, `file`, `buffer`, `len`, `matchFunc`, `openFunc` | Ресурс ввода-вывода и callbacks его открытия, чтения/записи и закрытия. Буфер сопровождается длиной, context/ioctx связывает вызовы одного ресурса. |
| `out`, `encoder`, `str`, `func`, `buf`, `compression`, `escaping` | Выходной XML-буфер, преобразователь кодировки и текст; escaping/func выбирает обработку специальных символов, compression — уровень сжатия файлового вывода. |

- [`document\xml\xmlAllocOutputBuffer`](../../docs/core_catalog/bindings/document.lm2#L113503)
- [`document\xml\xmlCleanupOutputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L116127)
- [`document\xml\xmlOutputBufferClose`](../../docs/core_catalog/bindings/document.lm2#L114518)
- [`document\xml\xmlOutputBufferCreateBuffer`](../../docs/core_catalog/bindings/document.lm2#L111399)
- [`document\xml\xmlOutputBufferCreateFd`](../../docs/core_catalog/bindings/document.lm2#L107376)
- [`document\xml\xmlOutputBufferCreateFile`](../../docs/core_catalog/bindings/document.lm2#L113643)
- [`document\xml\xmlOutputBufferCreateFilename`](../../docs/core_catalog/bindings/document.lm2#L108813)
- [`document\xml\xmlOutputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/document.lm2#L110811)
- [`document\xml\xmlOutputBufferCreateIO`](../../docs/core_catalog/bindings/document.lm2#L107495)
- [`document\xml\xmlOutputBufferFlush`](../../docs/core_catalog/bindings/document.lm2#L114523)
- [`document\xml\xmlOutputBufferGetContent`](../../docs/core_catalog/bindings/document.lm2#L114528)
- [`document\xml\xmlOutputBufferGetSize`](../../docs/core_catalog/bindings/document.lm2#L114533)
- [`document\xml\xmlOutputBufferWrite`](../../docs/core_catalog/bindings/document.lm2#L108085)
- [`document\xml\xmlOutputBufferWriteEscape`](../../docs/core_catalog/bindings/document.lm2#L109576)
- [`document\xml\xmlOutputBufferWriteString`](../../docs/core_catalog/bindings/document.lm2#L114562)
- [`document\xml\xmlPopOutputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L116111)
- [`document\xml\xmlRegisterDefaultOutputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L116157)
- [`document\xml\xmlRegisterOutputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L110867)
- [`document\xml\xmlThrDefIndentTreeOutput`](../../docs/core_catalog/bindings/document.lm2#L116054)
- [`document\xml\xmlThrDefOutputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/document.lm2#L110831)
- [`document\xml\xmlThrDefSaveNoEmptyTags`](../../docs/core_catalog/bindings/document.lm2#L116064)
- [`document\xml\xmlThrDefTreeIndentString`](../../docs/core_catalog/bindings/document.lm2#L115674)

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
