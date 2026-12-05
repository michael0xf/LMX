# Документы XML

Документы XML — библиотеки Apache APR-util и libxml2.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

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

- [`document\xml\xmlFreePattern`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16746)
- [`document\xml\xmlFreePatternList`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16758)
- [`document\xml\xmlFreeStreamCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16818)
- [`document\xml\xmlPatternCompileSafe`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21163)
- [`document\xml\xmlPatternFromRoot`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21179)
- [`document\xml\xmlPatternGetStreamCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21191)
- [`document\xml\xmlPatternMatch`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21203)
- [`document\xml\xmlPatternMaxDepth`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21216)
- [`document\xml\xmlPatternMinDepth`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21228)
- [`document\xml\xmlPatternStreamable`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21240)
- [`document\xml\xmlPatterncompile`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21252)
- [`document\xml\xmlStreamPop`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24452)
- [`document\xml\xmlStreamPush`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24464)
- [`document\xml\xmlStreamPushAttr`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24478)
- [`document\xml\xmlStreamPushNode`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24492)
- [`document\xml\xmlStreamWantsAnyNode`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24507)
- [`document\xml\xmlTextReaderPreservePattern`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25408)

### Построение автомата

| Аргументы | Назначение и использование |
| --- | --- |
| `am`, `from`, `to`, `token`, `data`, `min`, `max`, `token2` | Автомат, исходное/целевое состояние и метка перехода. Min/max/counter ограничивают повторения; data передаётся обработчику перехода. |

- [`document\xml\xmlAutomataCompile`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13501)
- [`document\xml\xmlAutomataGetInitState`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13513)
- [`document\xml\xmlAutomataIsDeterminist`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13525)
- [`document\xml\xmlAutomataNewAllTrans`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13537)
- [`document\xml\xmlAutomataNewCountTrans`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13552)
- [`document\xml\xmlAutomataNewCountTrans2`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13570)
- [`document\xml\xmlAutomataNewCountedTrans`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13589)
- [`document\xml\xmlAutomataNewCounter`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13604)
- [`document\xml\xmlAutomataNewCounterTrans`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13618)
- [`document\xml\xmlAutomataNewEpsilon`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13633)
- [`document\xml\xmlAutomataNewNegTrans`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13647)
- [`document\xml\xmlAutomataNewOnceTrans`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13664)
- [`document\xml\xmlAutomataNewOnceTrans2`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13682)
- [`document\xml\xmlAutomataNewState`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13701)
- [`document\xml\xmlAutomataNewTransition`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13713)
- [`document\xml\xmlAutomataNewTransition2`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13729)
- [`document\xml\xmlAutomataSetFinalState`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13746)
- [`document\xml\xmlFreeAutomata`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16505)
- [`document\xml\xmlNewAutomata`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18784)

### Регулярные выражения и контексты выполнения

| Аргументы | Назначение и использование |
| --- | --- |
| `exec`, `regexp`, `comp`, `value`, `data`, `nbval`, `nbneg`, `values` | Скомпилированное regex, контекст выполнения и очередной token. Callback/data получают события, values/nbval возвращают допустимые следующие значения. |

- [`document\xml\xmlRegExecErrInfo`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21667)
- [`document\xml\xmlRegExecNextValues`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21684)
- [`document\xml\xmlRegExecPushString`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21700)
- [`document\xml\xmlRegExecPushString2`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21714)
- [`document\xml\xmlRegFreeExecCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21729)
- [`document\xml\xmlRegFreeRegexp`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21741)
- [`document\xml\xmlRegNewExecCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21753)
- [`document\xml\xmlRegexpCompile`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21767)
- [`document\xml\xmlRegexpExec`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21779)
- [`document\xml\xmlRegexpIsDeterminist`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21792)
- [`document\xml\xmlRegexpPrint`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21804)

### Выражения XPointer

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx`, `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `str`, `here`, `origin` | Текст выражения или скомпилированная форма и место результата. Node/here/origin задают узлы контекста XPath/XPointer. |

- [`document\xml\xmlXPtrEval`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29564)
- [`document\xml\xmlXPtrNewContext`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29577)

<a id="purpose-network"></a>
## Получение внешних документов

HTTP-помощники загружают внешний ресурс и предоставляют код ответа, заголовки и поток содержимого. Полученный сетевой контекст закрывают после чтения.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx`, `ctxt` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `URL`, `contentType`, `filename`, `method`, `input`, `ilen`, `headers`, `redir` | Адрес, HTTP-метод, тело с длиной и заголовки. ContentType/redir принимают сведения ответа; dest/len предоставляют буфер чтения тела. |

- [`document\xml\xmlNanoHTTPAuthHeader`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18585)
- [`document\xml\xmlNanoHTTPCleanup`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12053)
- [`document\xml\xmlNanoHTTPClose`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18597)
- [`document\xml\xmlNanoHTTPContentLength`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18609)
- [`document\xml\xmlNanoHTTPEncoding`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18621)
- [`document\xml\xmlNanoHTTPFetch`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18633)
- [`document\xml\xmlNanoHTTPInit`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12058)
- [`document\xml\xmlNanoHTTPMethod`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18647)
- [`document\xml\xmlNanoHTTPMethodRedir`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18664)
- [`document\xml\xmlNanoHTTPMimeType`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18682)
- [`document\xml\xmlNanoHTTPOpen`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18694)
- [`document\xml\xmlNanoHTTPOpenRedir`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18707)
- [`document\xml\xmlNanoHTTPRead`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18721)
- [`document\xml\xmlNanoHTTPRedir`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18735)
- [`document\xml\xmlNanoHTTPReturnCode`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18747)
- [`document\xml\xmlNanoHTTPSave`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18759)
- [`document\xml\xmlNanoHTTPScanProxy`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18772)

<a id="purpose-io"></a>
## Ввод, вывод и буферы

Обработчики ввода связывают URI или файл с чтением байтов. Операции открытия, чтения и закрытия составляют один комплект; регистрация выбирает обработчик для соответствующего источника.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `context`, `filename`, `buffer`, `len`, `path`, `matchFunc`, `openFunc`, `readFunc` | Ресурс ввода-вывода и callbacks его открытия, чтения/записи и закрытия. Буфер сопровождается длиной, context/ioctx связывает вызовы одного ресурса. |

- [`document\xml\xmlCheckFilename`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14585)
- [`document\xml\xmlCheckHTTPInput`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14597)
- [`document\xml\xmlCheckVersion`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L11843)
- [`document\xml\xmlCleanupInputCallbacks`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L11865)
- [`document\xml\xmlFileClose`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16405)
- [`document\xml\xmlFileMatch`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16417)
- [`document\xml\xmlFileOpen`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16429)
- [`document\xml\xmlFileRead`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16441)
- [`document\xml\xmlIOHTTPClose`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17729)
- [`document\xml\xmlIOHTTPMatch`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17741)
- [`document\xml\xmlIOHTTPOpen`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17753)
- [`document\xml\xmlIOHTTPOpenW`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17765)
- [`document\xml\xmlIOHTTPRead`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17778)
- [`document\xml\xmlPopInputCallbacks`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12071)
- [`document\xml\xmlRegisterDefaultInputCallbacks`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12083)
- [`document\xml\xmlRegisterHTTPPostCallbacks`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12093)
- [`document\xml\xmlRegisterInputCallbacks`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21829)

[Все группы операторов](../operators.ru.md)
