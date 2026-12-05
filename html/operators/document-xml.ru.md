# Документы XML

Документы XML — библиотеки Apache APR-util и libxml2.

[Все группы операторов](../operators.ru.md)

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

- `document\xml\xmlFreePattern`
- `document\xml\xmlFreePatternList`
- `document\xml\xmlFreeStreamCtxt`
- `document\xml\xmlPatternCompileSafe`
- `document\xml\xmlPatternFromRoot`
- `document\xml\xmlPatternGetStreamCtxt`
- `document\xml\xmlPatternMatch`
- `document\xml\xmlPatternMaxDepth`
- `document\xml\xmlPatternMinDepth`
- `document\xml\xmlPatternStreamable`
- `document\xml\xmlPatterncompile`
- `document\xml\xmlStreamPop`
- `document\xml\xmlStreamPush`
- `document\xml\xmlStreamPushAttr`
- `document\xml\xmlStreamPushNode`
- `document\xml\xmlStreamWantsAnyNode`
- `document\xml\xmlTextReaderPreservePattern`

### Построение автомата

- `document\xml\xmlAutomataCompile`
- `document\xml\xmlAutomataGetInitState`
- `document\xml\xmlAutomataIsDeterminist`
- `document\xml\xmlAutomataNewAllTrans`
- `document\xml\xmlAutomataNewCountTrans`
- `document\xml\xmlAutomataNewCountTrans2`
- `document\xml\xmlAutomataNewCountedTrans`
- `document\xml\xmlAutomataNewCounter`
- `document\xml\xmlAutomataNewCounterTrans`
- `document\xml\xmlAutomataNewEpsilon`
- `document\xml\xmlAutomataNewNegTrans`
- `document\xml\xmlAutomataNewOnceTrans`
- `document\xml\xmlAutomataNewOnceTrans2`
- `document\xml\xmlAutomataNewState`
- `document\xml\xmlAutomataNewTransition`
- `document\xml\xmlAutomataNewTransition2`
- `document\xml\xmlAutomataSetFinalState`
- `document\xml\xmlFreeAutomata`
- `document\xml\xmlNewAutomata`

### Регулярные выражения и контексты выполнения

- `document\xml\xmlRegExecErrInfo`
- `document\xml\xmlRegExecNextValues`
- `document\xml\xmlRegExecPushString`
- `document\xml\xmlRegExecPushString2`
- `document\xml\xmlRegFreeExecCtxt`
- `document\xml\xmlRegFreeRegexp`
- `document\xml\xmlRegNewExecCtxt`
- `document\xml\xmlRegexpCompile`
- `document\xml\xmlRegexpExec`
- `document\xml\xmlRegexpIsDeterminist`
- `document\xml\xmlRegexpPrint`

### Выражения XPointer

- `document\xml\xmlXPtrEval`
- `document\xml\xmlXPtrNewContext`

<a id="purpose-network"></a>
## Получение внешних документов

HTTP-помощники загружают внешний ресурс и предоставляют код ответа, заголовки и поток содержимого. Полученный сетевой контекст закрывают после чтения.

- `document\xml\xmlNanoHTTPAuthHeader`
- `document\xml\xmlNanoHTTPCleanup`
- `document\xml\xmlNanoHTTPClose`
- `document\xml\xmlNanoHTTPContentLength`
- `document\xml\xmlNanoHTTPEncoding`
- `document\xml\xmlNanoHTTPFetch`
- `document\xml\xmlNanoHTTPInit`
- `document\xml\xmlNanoHTTPMethod`
- `document\xml\xmlNanoHTTPMethodRedir`
- `document\xml\xmlNanoHTTPMimeType`
- `document\xml\xmlNanoHTTPOpen`
- `document\xml\xmlNanoHTTPOpenRedir`
- `document\xml\xmlNanoHTTPRead`
- `document\xml\xmlNanoHTTPRedir`
- `document\xml\xmlNanoHTTPReturnCode`
- `document\xml\xmlNanoHTTPSave`
- `document\xml\xmlNanoHTTPScanProxy`

<a id="purpose-io"></a>
## Ввод, вывод и буферы

Обработчики ввода связывают URI или файл с чтением байтов. Операции открытия, чтения и закрытия составляют один комплект; регистрация выбирает обработчик для соответствующего источника.

- `document\xml\xmlCheckFilename`
- `document\xml\xmlCheckHTTPInput`
- `document\xml\xmlCheckVersion`
- `document\xml\xmlCleanupInputCallbacks`
- `document\xml\xmlFileClose`
- `document\xml\xmlFileMatch`
- `document\xml\xmlFileOpen`
- `document\xml\xmlFileRead`
- `document\xml\xmlIOHTTPClose`
- `document\xml\xmlIOHTTPMatch`
- `document\xml\xmlIOHTTPOpen`
- `document\xml\xmlIOHTTPOpenW`
- `document\xml\xmlIOHTTPRead`
- `document\xml\xmlPopInputCallbacks`
- `document\xml\xmlRegisterDefaultInputCallbacks`
- `document\xml\xmlRegisterHTTPPostCallbacks`
- `document\xml\xmlRegisterInputCallbacks`

[Все группы операторов](../operators.ru.md)
