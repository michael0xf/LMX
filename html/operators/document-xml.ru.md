# Документы XML

Документы XML — библиотеки Apache APR-util и libxml2.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L119102) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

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

- [`document\xml\xmlFreePattern`](../../docs/core_catalog/bindings/document.lm2#L138908)
- [`document\xml\xmlFreePatternList`](../../docs/core_catalog/bindings/document.lm2#L138909)
- [`document\xml\xmlFreeStreamCtxt`](../../docs/core_catalog/bindings/document.lm2#L138914)
- [`document\xml\xmlPatternCompileSafe`](../../docs/core_catalog/bindings/document.lm2#L139270)
- [`document\xml\xmlPatternFromRoot`](../../docs/core_catalog/bindings/document.lm2#L139271)
- [`document\xml\xmlPatternGetStreamCtxt`](../../docs/core_catalog/bindings/document.lm2#L139272)
- [`document\xml\xmlPatternMatch`](../../docs/core_catalog/bindings/document.lm2#L139273)
- [`document\xml\xmlPatternMaxDepth`](../../docs/core_catalog/bindings/document.lm2#L139274)
- [`document\xml\xmlPatternMinDepth`](../../docs/core_catalog/bindings/document.lm2#L139275)
- [`document\xml\xmlPatternStreamable`](../../docs/core_catalog/bindings/document.lm2#L139276)
- [`document\xml\xmlPatterncompile`](../../docs/core_catalog/bindings/document.lm2#L139277)
- [`document\xml\xmlStreamPop`](../../docs/core_catalog/bindings/document.lm2#L139428)
- [`document\xml\xmlStreamPush`](../../docs/core_catalog/bindings/document.lm2#L139429)
- [`document\xml\xmlStreamPushAttr`](../../docs/core_catalog/bindings/document.lm2#L139430)
- [`document\xml\xmlStreamPushNode`](../../docs/core_catalog/bindings/document.lm2#L139431)
- [`document\xml\xmlStreamWantsAnyNode`](../../docs/core_catalog/bindings/document.lm2#L139432)
- [`document\xml\xmlTextReaderPreservePattern`](../../docs/core_catalog/bindings/document.lm2#L139504)

### Построение автомата

| Аргументы | Назначение и использование |
| --- | --- |
| `am`, `from`, `to`, `token`, `data`, `min`, `max`, `token2` | Автомат, исходное/целевое состояние и метка перехода. Min/max/counter ограничивают повторения; data передаётся обработчику перехода. |

- [`document\xml\xmlAutomataCompile`](../../docs/core_catalog/bindings/document.lm2#L138647)
- [`document\xml\xmlAutomataGetInitState`](../../docs/core_catalog/bindings/document.lm2#L138648)
- [`document\xml\xmlAutomataIsDeterminist`](../../docs/core_catalog/bindings/document.lm2#L138649)
- [`document\xml\xmlAutomataNewAllTrans`](../../docs/core_catalog/bindings/document.lm2#L138650)
- [`document\xml\xmlAutomataNewCountTrans`](../../docs/core_catalog/bindings/document.lm2#L138651)
- [`document\xml\xmlAutomataNewCountTrans2`](../../docs/core_catalog/bindings/document.lm2#L138652)
- [`document\xml\xmlAutomataNewCountedTrans`](../../docs/core_catalog/bindings/document.lm2#L138653)
- [`document\xml\xmlAutomataNewCounter`](../../docs/core_catalog/bindings/document.lm2#L138654)
- [`document\xml\xmlAutomataNewCounterTrans`](../../docs/core_catalog/bindings/document.lm2#L138655)
- [`document\xml\xmlAutomataNewEpsilon`](../../docs/core_catalog/bindings/document.lm2#L138656)
- [`document\xml\xmlAutomataNewNegTrans`](../../docs/core_catalog/bindings/document.lm2#L138657)
- [`document\xml\xmlAutomataNewOnceTrans`](../../docs/core_catalog/bindings/document.lm2#L138658)
- [`document\xml\xmlAutomataNewOnceTrans2`](../../docs/core_catalog/bindings/document.lm2#L138659)
- [`document\xml\xmlAutomataNewState`](../../docs/core_catalog/bindings/document.lm2#L138660)
- [`document\xml\xmlAutomataNewTransition`](../../docs/core_catalog/bindings/document.lm2#L138661)
- [`document\xml\xmlAutomataNewTransition2`](../../docs/core_catalog/bindings/document.lm2#L138662)
- [`document\xml\xmlAutomataSetFinalState`](../../docs/core_catalog/bindings/document.lm2#L138663)
- [`document\xml\xmlFreeAutomata`](../../docs/core_catalog/bindings/document.lm2#L138888)
- [`document\xml\xmlNewAutomata`](../../docs/core_catalog/bindings/document.lm2#L139088)

### Регулярные выражения и контексты выполнения

| Аргументы | Назначение и использование |
| --- | --- |
| `exec`, `regexp`, `comp`, `value`, `data`, `nbval`, `nbneg`, `values` | Скомпилированное regex, контекст выполнения и очередной token. Callback/data получают события, values/nbval возвращают допустимые следующие значения. |

- [`document\xml\xmlRegExecErrInfo`](../../docs/core_catalog/bindings/document.lm2#L139309)
- [`document\xml\xmlRegExecNextValues`](../../docs/core_catalog/bindings/document.lm2#L139310)
- [`document\xml\xmlRegExecPushString`](../../docs/core_catalog/bindings/document.lm2#L139311)
- [`document\xml\xmlRegExecPushString2`](../../docs/core_catalog/bindings/document.lm2#L139312)
- [`document\xml\xmlRegFreeExecCtxt`](../../docs/core_catalog/bindings/document.lm2#L139313)
- [`document\xml\xmlRegFreeRegexp`](../../docs/core_catalog/bindings/document.lm2#L139314)
- [`document\xml\xmlRegNewExecCtxt`](../../docs/core_catalog/bindings/document.lm2#L139315)
- [`document\xml\xmlRegexpCompile`](../../docs/core_catalog/bindings/document.lm2#L139316)
- [`document\xml\xmlRegexpExec`](../../docs/core_catalog/bindings/document.lm2#L139317)
- [`document\xml\xmlRegexpIsDeterminist`](../../docs/core_catalog/bindings/document.lm2#L139318)
- [`document\xml\xmlRegexpPrint`](../../docs/core_catalog/bindings/document.lm2#L139319)

### Выражения XPointer

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx`, `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `str`, `here`, `origin` | Текст выражения или скомпилированная форма и место результата. Node/here/origin задают узлы контекста XPath/XPointer. |

- [`document\xml\xmlXPtrEval`](../../docs/core_catalog/bindings/document.lm2#L139676)
- [`document\xml\xmlXPtrNewContext`](../../docs/core_catalog/bindings/document.lm2#L139677)

<a id="purpose-network"></a>
## Получение внешних документов

HTTP-помощники загружают внешний ресурс и предоставляют код ответа, заголовки и поток содержимого. Полученный сетевой контекст закрывают после чтения.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx`, `ctxt` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `URL`, `contentType`, `filename`, `method`, `input`, `ilen`, `headers`, `redir` | Адрес, HTTP-метод, тело с длиной и заголовки. ContentType/redir принимают сведения ответа; dest/len предоставляют буфер чтения тела. |

- [`document\xml\xmlNanoHTTPAuthHeader`](../../docs/core_catalog/bindings/document.lm2#L139071)
- [`document\xml\xmlNanoHTTPCleanup`](../../docs/core_catalog/bindings/document.lm2#L139072)
- [`document\xml\xmlNanoHTTPClose`](../../docs/core_catalog/bindings/document.lm2#L139073)
- [`document\xml\xmlNanoHTTPContentLength`](../../docs/core_catalog/bindings/document.lm2#L139074)
- [`document\xml\xmlNanoHTTPEncoding`](../../docs/core_catalog/bindings/document.lm2#L139075)
- [`document\xml\xmlNanoHTTPFetch`](../../docs/core_catalog/bindings/document.lm2#L139076)
- [`document\xml\xmlNanoHTTPInit`](../../docs/core_catalog/bindings/document.lm2#L139077)
- [`document\xml\xmlNanoHTTPMethod`](../../docs/core_catalog/bindings/document.lm2#L139078)
- [`document\xml\xmlNanoHTTPMethodRedir`](../../docs/core_catalog/bindings/document.lm2#L139079)
- [`document\xml\xmlNanoHTTPMimeType`](../../docs/core_catalog/bindings/document.lm2#L139080)
- [`document\xml\xmlNanoHTTPOpen`](../../docs/core_catalog/bindings/document.lm2#L139081)
- [`document\xml\xmlNanoHTTPOpenRedir`](../../docs/core_catalog/bindings/document.lm2#L139082)
- [`document\xml\xmlNanoHTTPRead`](../../docs/core_catalog/bindings/document.lm2#L139083)
- [`document\xml\xmlNanoHTTPRedir`](../../docs/core_catalog/bindings/document.lm2#L139084)
- [`document\xml\xmlNanoHTTPReturnCode`](../../docs/core_catalog/bindings/document.lm2#L139085)
- [`document\xml\xmlNanoHTTPSave`](../../docs/core_catalog/bindings/document.lm2#L139086)
- [`document\xml\xmlNanoHTTPScanProxy`](../../docs/core_catalog/bindings/document.lm2#L139087)

<a id="purpose-io"></a>
## Ввод, вывод и буферы

Обработчики ввода связывают URI или файл с чтением байтов. Операции открытия, чтения и закрытия составляют один комплект; регистрация выбирает обработчик для соответствующего источника.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `context`, `filename`, `buffer`, `len`, `path`, `matchFunc`, `openFunc`, `readFunc` | Ресурс ввода-вывода и callbacks его открытия, чтения/записи и закрытия. Буфер сопровождается длиной, context/ioctx связывает вызовы одного ресурса. |

- [`document\xml\xmlCheckFilename`](../../docs/core_catalog/bindings/document.lm2#L138730)
- [`document\xml\xmlCheckHTTPInput`](../../docs/core_catalog/bindings/document.lm2#L138731)
- [`document\xml\xmlCheckVersion`](../../docs/core_catalog/bindings/document.lm2#L138735)
- [`document\xml\xmlCleanupInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L138740)
- [`document\xml\xmlFileClose`](../../docs/core_catalog/bindings/document.lm2#L138880)
- [`document\xml\xmlFileMatch`](../../docs/core_catalog/bindings/document.lm2#L138881)
- [`document\xml\xmlFileOpen`](../../docs/core_catalog/bindings/document.lm2#L138882)
- [`document\xml\xmlFileRead`](../../docs/core_catalog/bindings/document.lm2#L138883)
- [`document\xml\xmlIOHTTPClose`](../../docs/core_catalog/bindings/document.lm2#L138982)
- [`document\xml\xmlIOHTTPMatch`](../../docs/core_catalog/bindings/document.lm2#L138983)
- [`document\xml\xmlIOHTTPOpen`](../../docs/core_catalog/bindings/document.lm2#L138984)
- [`document\xml\xmlIOHTTPOpenW`](../../docs/core_catalog/bindings/document.lm2#L138985)
- [`document\xml\xmlIOHTTPRead`](../../docs/core_catalog/bindings/document.lm2#L138986)
- [`document\xml\xmlPopInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L139280)
- [`document\xml\xmlRegisterDefaultInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L139321)
- [`document\xml\xmlRegisterHTTPPostCallbacks`](../../docs/core_catalog/bindings/document.lm2#L139323)
- [`document\xml\xmlRegisterInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L139324)

[Все группы операторов](../operators.ru.md)
