# Документы XML

Документы XML — библиотеки Apache APR-util и libxml2.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L107336) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Разбор XML и SAX](document-xml--parsing.ru.md) | 239 |
| [Потоковое чтение](document-xml--read.ru.md) | 83 |
| [Узлы, атрибуты и дерево](document-xml--tree.ru.md) | 171 |
| [Текст, кодировки и URI](document-xml--strings.ru.md) | 72 |
| [DTD и проверка документа](document-xml--validation.ru.md) | 134 |
| [Каталоги и внешние ресурсы](document-xml--catalogs.ru.md) | 94 |
| [Потоковая запись и сериализация](document-xml--write.ru.md) | 122 |
| [Память, ошибки и параметры](document-xml--utilities.ru.md) | 75 |

## Содержание

- [Шаблоны, регулярные выражения и автоматы](#purpose-patterns)
- [Получение внешних документов](#purpose-network)
- [Ввод, вывод и буферы](#purpose-io)

<a id="purpose-patterns"></a>
## Шаблоны, регулярные выражения и автоматы

Pattern сопоставляет шаблон с узлами XML, а автоматы задают переходы между состояниями. Компиляция подготавливает представление для повторного сопоставления.

### Шаблон пути и потоковое сопоставление

| Аргументы | Назначение и использование |
| --- | --- |
| `reader`, `node` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `comp`, `stream`, `pattern`, `namespaces`, `name`, `ns`, `dict`, `flags` | Текст/скомпилированный шаблон пути и окружение namespace; stream хранит стек текущего пути, name/ns/nodeType описывают очередной узел. |

- [`document\xml\xmlFreePattern`](../../docs/core_catalog/bindings/document.lm2#L111553)
- [`document\xml\xmlFreePatternList`](../../docs/core_catalog/bindings/document.lm2#L111558)
- [`document\xml\xmlFreeStreamCtxt`](../../docs/core_catalog/bindings/document.lm2#L115372)
- [`document\xml\xmlPatternCompileSafe`](../../docs/core_catalog/bindings/document.lm2#L109375)
- [`document\xml\xmlPatternFromRoot`](../../docs/core_catalog/bindings/document.lm2#L111563)
- [`document\xml\xmlPatternGetStreamCtxt`](../../docs/core_catalog/bindings/document.lm2#L111568)
- [`document\xml\xmlPatternMatch`](../../docs/core_catalog/bindings/document.lm2#L111599)
- [`document\xml\xmlPatternMaxDepth`](../../docs/core_catalog/bindings/document.lm2#L111573)
- [`document\xml\xmlPatternMinDepth`](../../docs/core_catalog/bindings/document.lm2#L111578)
- [`document\xml\xmlPatternStreamable`](../../docs/core_catalog/bindings/document.lm2#L111583)
- [`document\xml\xmlPatterncompile`](../../docs/core_catalog/bindings/document.lm2#L109522)
- [`document\xml\xmlStreamPop`](../../docs/core_catalog/bindings/document.lm2#L115377)
- [`document\xml\xmlStreamPush`](../../docs/core_catalog/bindings/document.lm2#L115394)
- [`document\xml\xmlStreamPushAttr`](../../docs/core_catalog/bindings/document.lm2#L115399)
- [`document\xml\xmlStreamPushNode`](../../docs/core_catalog/bindings/document.lm2#L109831)
- [`document\xml\xmlStreamWantsAnyNode`](../../docs/core_catalog/bindings/document.lm2#L115382)
- [`document\xml\xmlTextReaderPreservePattern`](../../docs/core_catalog/bindings/document.lm2#L115120)

### Построение автомата

| Аргументы | Назначение и использование |
| --- | --- |
| `am`, `from`, `to`, `token`, `data`, `min`, `max`, `token2` | Автомат, исходное/целевое состояние и метка перехода. Min/max/counter ограничивают повторения; data передаётся обработчику перехода. |

- [`document\xml\xmlAutomataCompile`](../../docs/core_catalog/bindings/document.lm2#L111091)
- [`document\xml\xmlAutomataGetInitState`](../../docs/core_catalog/bindings/document.lm2#L111096)
- [`document\xml\xmlAutomataIsDeterminist`](../../docs/core_catalog/bindings/document.lm2#L111101)
- [`document\xml\xmlAutomataNewAllTrans`](../../docs/core_catalog/bindings/document.lm2#L109657)
- [`document\xml\xmlAutomataNewCountTrans`](../../docs/core_catalog/bindings/document.lm2#L110035)
- [`document\xml\xmlAutomataNewCountTrans2`](../../docs/core_catalog/bindings/document.lm2#L109897)
- [`document\xml\xmlAutomataNewCountedTrans`](../../docs/core_catalog/bindings/document.lm2#L109639)
- [`document\xml\xmlAutomataNewCounter`](../../docs/core_catalog/bindings/document.lm2#L107970)
- [`document\xml\xmlAutomataNewCounterTrans`](../../docs/core_catalog/bindings/document.lm2#L109644)
- [`document\xml\xmlAutomataNewEpsilon`](../../docs/core_catalog/bindings/document.lm2#L111123)
- [`document\xml\xmlAutomataNewNegTrans`](../../docs/core_catalog/bindings/document.lm2#L111152)
- [`document\xml\xmlAutomataNewOnceTrans`](../../docs/core_catalog/bindings/document.lm2#L110040)
- [`document\xml\xmlAutomataNewOnceTrans2`](../../docs/core_catalog/bindings/document.lm2#L109902)
- [`document\xml\xmlAutomataNewState`](../../docs/core_catalog/bindings/document.lm2#L111106)
- [`document\xml\xmlAutomataNewTransition`](../../docs/core_catalog/bindings/document.lm2#L111137)
- [`document\xml\xmlAutomataNewTransition2`](../../docs/core_catalog/bindings/document.lm2#L111157)
- [`document\xml\xmlAutomataSetFinalState`](../../docs/core_catalog/bindings/document.lm2#L111168)
- [`document\xml\xmlFreeAutomata`](../../docs/core_catalog/bindings/document.lm2#L111111)
- [`document\xml\xmlNewAutomata`](../../docs/core_catalog/bindings/document.lm2#L110722)

### Регулярные выражения и контексты выполнения

| Аргументы | Назначение и использование |
| --- | --- |
| `exec`, `regexp`, `comp`, `value`, `data`, `nbval`, `nbneg`, `values` | Скомпилированное regex, контекст выполнения и очередной token. Callback/data получают события, values/nbval возвращают допустимые следующие значения. |

- [`document\xml\xmlRegExecErrInfo`](../../docs/core_catalog/bindings/document.lm2#L113573)
- [`document\xml\xmlRegExecNextValues`](../../docs/core_catalog/bindings/document.lm2#L113558)
- [`document\xml\xmlRegExecPushString`](../../docs/core_catalog/bindings/document.lm2#L113585)
- [`document\xml\xmlRegExecPushString2`](../../docs/core_catalog/bindings/document.lm2#L113598)
- [`document\xml\xmlRegFreeExecCtxt`](../../docs/core_catalog/bindings/document.lm2#L113544)
- [`document\xml\xmlRegFreeRegexp`](../../docs/core_catalog/bindings/document.lm2#L115190)
- [`document\xml\xmlRegNewExecCtxt`](../../docs/core_catalog/bindings/document.lm2#L108533)
- [`document\xml\xmlRegexpCompile`](../../docs/core_catalog/bindings/document.lm2#L115195)
- [`document\xml\xmlRegexpExec`](../../docs/core_catalog/bindings/document.lm2#L111610)
- [`document\xml\xmlRegexpIsDeterminist`](../../docs/core_catalog/bindings/document.lm2#L111588)
- [`document\xml\xmlRegexpPrint`](../../docs/core_catalog/bindings/document.lm2#L114623)

### Выражения XPointer

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx`, `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `str`, `here`, `origin` | Текст выражения или скомпилированная форма и место результата. Node/here/origin задают узлы контекста XPath/XPointer. |

- [`document\xml\xmlXPtrEval`](../../docs/core_catalog/bindings/document.lm2#L115324)
- [`document\xml\xmlXPtrNewContext`](../../docs/core_catalog/bindings/document.lm2#L113223)

<a id="purpose-network"></a>
## Получение внешних документов

HTTP-помощники загружают внешний ресурс и предоставляют код ответа, заголовки и поток содержимого. Полученный сетевой контекст закрывают после чтения.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx`, `ctxt` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `URL`, `contentType`, `filename`, `method`, `input`, `ilen`, `headers`, `redir` | Адрес, HTTP-метод, тело с длиной и заголовки. ContentType/redir принимают сведения ответа; dest/len предоставляют буфер чтения тела. |

- [`document\xml\xmlNanoHTTPAuthHeader`](../../docs/core_catalog/bindings/document.lm2#L111665)
- [`document\xml\xmlNanoHTTPCleanup`](../../docs/core_catalog/bindings/document.lm2#L116151)
- [`document\xml\xmlNanoHTTPClose`](../../docs/core_catalog/bindings/document.lm2#L111670)
- [`document\xml\xmlNanoHTTPContentLength`](../../docs/core_catalog/bindings/document.lm2#L111675)
- [`document\xml\xmlNanoHTTPEncoding`](../../docs/core_catalog/bindings/document.lm2#L111680)
- [`document\xml\xmlNanoHTTPFetch`](../../docs/core_catalog/bindings/document.lm2#L111066)
- [`document\xml\xmlNanoHTTPInit`](../../docs/core_catalog/bindings/document.lm2#L116153)
- [`document\xml\xmlNanoHTTPMethod`](../../docs/core_catalog/bindings/document.lm2#L110432)
- [`document\xml\xmlNanoHTTPMethodRedir`](../../docs/core_catalog/bindings/document.lm2#L110229)
- [`document\xml\xmlNanoHTTPMimeType`](../../docs/core_catalog/bindings/document.lm2#L111685)
- [`document\xml\xmlNanoHTTPOpen`](../../docs/core_catalog/bindings/document.lm2#L111042)
- [`document\xml\xmlNanoHTTPOpenRedir`](../../docs/core_catalog/bindings/document.lm2#L111054)
- [`document\xml\xmlNanoHTTPRead`](../../docs/core_catalog/bindings/document.lm2#L108912)
- [`document\xml\xmlNanoHTTPRedir`](../../docs/core_catalog/bindings/document.lm2#L111690)
- [`document\xml\xmlNanoHTTPReturnCode`](../../docs/core_catalog/bindings/document.lm2#L111695)
- [`document\xml\xmlNanoHTTPSave`](../../docs/core_catalog/bindings/document.lm2#L112547)
- [`document\xml\xmlNanoHTTPScanProxy`](../../docs/core_catalog/bindings/document.lm2#L111002)

<a id="purpose-io"></a>
## Ввод, вывод и буферы

Обработчики ввода связывают URI или файл с чтением байтов. Операции открытия, чтения и закрытия составляют один комплект; регистрация выбирает обработчик для соответствующего источника.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `context`, `filename`, `buffer`, `len`, `path`, `matchFunc`, `openFunc`, `readFunc` | Ресурс ввода-вывода и callbacks его открытия, чтения/записи и закрытия. Буфер сопровождается длиной, context/ioctx связывает вызовы одного ресурса. |

- [`document\xml\xmlCheckFilename`](../../docs/core_catalog/bindings/document.lm2#L114708)
- [`document\xml\xmlCheckHTTPInput`](../../docs/core_catalog/bindings/document.lm2#L112740)
- [`document\xml\xmlCheckVersion`](../../docs/core_catalog/bindings/document.lm2#L116089)
- [`document\xml\xmlCleanupInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L116123)
- [`document\xml\xmlFileClose`](../../docs/core_catalog/bindings/document.lm2#L111640)
- [`document\xml\xmlFileMatch`](../../docs/core_catalog/bindings/document.lm2#L113658)
- [`document\xml\xmlFileOpen`](../../docs/core_catalog/bindings/document.lm2#L113663)
- [`document\xml\xmlFileRead`](../../docs/core_catalog/bindings/document.lm2#L108878)
- [`document\xml\xmlIOHTTPClose`](../../docs/core_catalog/bindings/document.lm2#L111645)
- [`document\xml\xmlIOHTTPMatch`](../../docs/core_catalog/bindings/document.lm2#L113668)
- [`document\xml\xmlIOHTTPOpen`](../../docs/core_catalog/bindings/document.lm2#L113673)
- [`document\xml\xmlIOHTTPOpenW`](../../docs/core_catalog/bindings/document.lm2#L107833)
- [`document\xml\xmlIOHTTPRead`](../../docs/core_catalog/bindings/document.lm2#L108883)
- [`document\xml\xmlPopInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L116109)
- [`document\xml\xmlRegisterDefaultInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L116155)
- [`document\xml\xmlRegisterHTTPPostCallbacks`](../../docs/core_catalog/bindings/document.lm2#L116159)
- [`document\xml\xmlRegisterInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L110854)

[Все группы операторов](../operators.ru.md)
