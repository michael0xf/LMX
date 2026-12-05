# Схемы данных

Схемы данных — библиотека libxml2.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\schema`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L114949) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

## Содержание

- [Разбор и подготовка схемы](#purpose-parsing)
- [Проверка документа и значений](#purpose-validation)
- [Типы и ограничения](#purpose-types)
- [Контексты и диагностика](#purpose-resources)

<a id="purpose-parsing"></a>
## Разбор и подготовка схемы

Сначала разбирают схему XSD, Relax NG или Schematron. Полученное описание используют для проверки документов; контекст разбора и готовая схема освобождаются отдельно.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `ctx`, `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `URL`, `buffer`, `size` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `err`, `warn`, `serror` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |

- [`document\schema\xmlRelaxNGFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L116788)
- [`document\schema\xmlRelaxNGGetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L116790)
- [`document\schema\xmlRelaxNGNewDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L116793)
- [`document\schema\xmlRelaxNGNewMemParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L116794)
- [`document\schema\xmlRelaxNGNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L116795)
- [`document\schema\xmlRelaxNGParse`](../../docs/core_catalog/bindings/document.lm2#L116797)
- [`document\schema\xmlRelaxNGSetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L116798)
- [`document\schema\xmlRelaxNGSetParserStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L116799)
- [`document\schema\xmlSchemaFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L116818)
- [`document\schema\xmlSchemaGetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L116828)
- [`document\schema\xmlSchemaNewDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L116835)
- [`document\schema\xmlSchemaNewMemParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L116837)
- [`document\schema\xmlSchemaNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L116839)
- [`document\schema\xmlSchemaParse`](../../docs/core_catalog/bindings/document.lm2#L116843)
- [`document\schema\xmlSchemaSetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L116846)
- [`document\schema\xmlSchemaSetParserStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L116847)
- [`document\schema\xmlSchemaValidCtxtGetParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L116855)
- [`document\schema\xmlSchematronFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L116874)
- [`document\schema\xmlSchematronNewDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L116876)
- [`document\schema\xmlSchematronNewMemParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L116877)
- [`document\schema\xmlSchematronNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L116878)
- [`document\schema\xmlSchematronParse`](../../docs/core_catalog/bindings/document.lm2#L116880)

<a id="purpose-validation"></a>
## Проверка документа и значений

Контекст проверки связывает схему, документ и обработчики ошибок. Проверять можно готовое дерево или поток событий; результат сообщает, соблюдены ли ограничения схемы.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `ctx`, `doc`, `elem`, `schema`, `vctxt` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `err`, `warn`, `serror`, `sax`, `user_data` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |
| `facet`, `value`, `val`, `type`, `options`, `valType`, `ws`, `typeDecl` | Проверяемое значение и schema-тип/ограничение. WS задаёт обработку пробелов, а actualLen/expectedLen относятся к проверке длины. |
| `elem`, `instance`, `filename`, `length`, `input`, `data`, `len`, `enc` | Экземпляр XML или его потоковое представление, проверяемое по схеме. Длина ограничивает предоставленный текст, SAX/user_data обслуживают потоковую проверку. |

- [`document\schema\xmlRelaxNGFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L116789)
- [`document\schema\xmlRelaxNGGetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L116791)
- [`document\schema\xmlRelaxNGNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L116796)
- [`document\schema\xmlRelaxNGSetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L116801)
- [`document\schema\xmlRelaxNGSetValidStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L116802)
- [`document\schema\xmlRelaxNGValidCtxtClearErrors`](../../docs/core_catalog/bindings/document.lm2#L116803)
- [`document\schema\xmlRelaxNGValidateDoc`](../../docs/core_catalog/bindings/document.lm2#L116804)
- [`document\schema\xmlRelaxNGValidateFullElement`](../../docs/core_catalog/bindings/document.lm2#L116805)
- [`document\schema\xmlRelaxNGValidatePopElement`](../../docs/core_catalog/bindings/document.lm2#L116806)
- [`document\schema\xmlRelaxNGValidatePushCData`](../../docs/core_catalog/bindings/document.lm2#L116807)
- [`document\schema\xmlRelaxNGValidatePushElement`](../../docs/core_catalog/bindings/document.lm2#L116808)
- [`document\schema\xmlSchemaCheckFacet`](../../docs/core_catalog/bindings/document.lm2#L116809)
- [`document\schema\xmlSchemaFreeFacet`](../../docs/core_catalog/bindings/document.lm2#L116817)
- [`document\schema\xmlSchemaFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L116820)
- [`document\schema\xmlSchemaGetFacetValueAsULong`](../../docs/core_catalog/bindings/document.lm2#L116827)
- [`document\schema\xmlSchemaGetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L116831)
- [`document\schema\xmlSchemaIsBuiltInTypeFacet`](../../docs/core_catalog/bindings/document.lm2#L116833)
- [`document\schema\xmlSchemaIsValid`](../../docs/core_catalog/bindings/document.lm2#L116834)
- [`document\schema\xmlSchemaNewFacet`](../../docs/core_catalog/bindings/document.lm2#L116836)
- [`document\schema\xmlSchemaNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L116842)
- [`document\schema\xmlSchemaSetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L116849)
- [`document\schema\xmlSchemaSetValidOptions`](../../docs/core_catalog/bindings/document.lm2#L116850)
- [`document\schema\xmlSchemaSetValidStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L116851)
- [`document\schema\xmlSchemaValidCtxtGetOptions`](../../docs/core_catalog/bindings/document.lm2#L116854)
- [`document\schema\xmlSchemaValidateDoc`](../../docs/core_catalog/bindings/document.lm2#L116856)
- [`document\schema\xmlSchemaValidateFacet`](../../docs/core_catalog/bindings/document.lm2#L116857)
- [`document\schema\xmlSchemaValidateFacetWhtsp`](../../docs/core_catalog/bindings/document.lm2#L116858)
- [`document\schema\xmlSchemaValidateFile`](../../docs/core_catalog/bindings/document.lm2#L116859)
- [`document\schema\xmlSchemaValidateLengthFacet`](../../docs/core_catalog/bindings/document.lm2#L116860)
- [`document\schema\xmlSchemaValidateLengthFacetWhtsp`](../../docs/core_catalog/bindings/document.lm2#L116861)
- [`document\schema\xmlSchemaValidateListSimpleTypeFacet`](../../docs/core_catalog/bindings/document.lm2#L116862)
- [`document\schema\xmlSchemaValidateOneElement`](../../docs/core_catalog/bindings/document.lm2#L116863)
- [`document\schema\xmlSchemaValidatePredefinedType`](../../docs/core_catalog/bindings/document.lm2#L116864)
- [`document\schema\xmlSchemaValidateSetFilename`](../../docs/core_catalog/bindings/document.lm2#L116865)
- [`document\schema\xmlSchemaValidateSetLocator`](../../docs/core_catalog/bindings/document.lm2#L116866)
- [`document\schema\xmlSchemaValidateStream`](../../docs/core_catalog/bindings/document.lm2#L116867)
- [`document\schema\xmlSchematronFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L116875)
- [`document\schema\xmlSchematronNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L116879)
- [`document\schema\xmlSchematronSetValidStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L116881)
- [`document\schema\xmlSchematronValidateDoc`](../../docs/core_catalog/bindings/document.lm2#L116882)

<a id="purpose-types"></a>
## Типы и ограничения

Типы XML Schema задают допустимое лексическое представление, диапазоны и ограничения значений. Преобразование, сравнение и обработка пробелов выполняются по правилам выбранного типа.

| Аргументы | Назначение и использование |
| --- | --- |
| `node`, `cur` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `val`, `type`, `value`, `x`, `y`, `name`, `ns`, `retValue` | Schema-значения и их правила пробелов либо имя типа с namespace. RetValue получает результат сравнения/преобразования. |

- [`document\schema\xmlRelaxNGCleanupTypes`](../../docs/core_catalog/bindings/document.lm2#L116784)
- [`document\schema\xmlRelaxNGInitTypes`](../../docs/core_catalog/bindings/document.lm2#L116792)
- [`document\schema\xmlSchemaCleanupTypes`](../../docs/core_catalog/bindings/document.lm2#L116810)
- [`document\schema\xmlSchemaCollapseString`](../../docs/core_catalog/bindings/document.lm2#L116811)
- [`document\schema\xmlSchemaCompareValues`](../../docs/core_catalog/bindings/document.lm2#L116812)
- [`document\schema\xmlSchemaCompareValuesWhtsp`](../../docs/core_catalog/bindings/document.lm2#L116813)
- [`document\schema\xmlSchemaCopyValue`](../../docs/core_catalog/bindings/document.lm2#L116814)
- [`document\schema\xmlSchemaFreeType`](../../docs/core_catalog/bindings/document.lm2#L116819)
- [`document\schema\xmlSchemaFreeValue`](../../docs/core_catalog/bindings/document.lm2#L116821)
- [`document\schema\xmlSchemaGetBuiltInListSimpleTypeItemType`](../../docs/core_catalog/bindings/document.lm2#L116823)
- [`document\schema\xmlSchemaGetBuiltInType`](../../docs/core_catalog/bindings/document.lm2#L116824)
- [`document\schema\xmlSchemaGetCanonValue`](../../docs/core_catalog/bindings/document.lm2#L116825)
- [`document\schema\xmlSchemaGetCanonValueWhtsp`](../../docs/core_catalog/bindings/document.lm2#L116826)
- [`document\schema\xmlSchemaGetPredefinedType`](../../docs/core_catalog/bindings/document.lm2#L116829)
- [`document\schema\xmlSchemaGetValType`](../../docs/core_catalog/bindings/document.lm2#L116830)
- [`document\schema\xmlSchemaInitTypes`](../../docs/core_catalog/bindings/document.lm2#L116832)
- [`document\schema\xmlSchemaNewNOTATIONValue`](../../docs/core_catalog/bindings/document.lm2#L116838)
- [`document\schema\xmlSchemaNewQNameValue`](../../docs/core_catalog/bindings/document.lm2#L116840)
- [`document\schema\xmlSchemaNewStringValue`](../../docs/core_catalog/bindings/document.lm2#L116841)
- [`document\schema\xmlSchemaValPredefTypeNode`](../../docs/core_catalog/bindings/document.lm2#L116852)
- [`document\schema\xmlSchemaValPredefTypeNodeNoNorm`](../../docs/core_catalog/bindings/document.lm2#L116853)
- [`document\schema\xmlSchemaValueAppend`](../../docs/core_catalog/bindings/document.lm2#L116868)
- [`document\schema\xmlSchemaValueGetAsBoolean`](../../docs/core_catalog/bindings/document.lm2#L116869)
- [`document\schema\xmlSchemaValueGetAsString`](../../docs/core_catalog/bindings/document.lm2#L116870)
- [`document\schema\xmlSchemaValueGetNext`](../../docs/core_catalog/bindings/document.lm2#L116871)
- [`document\schema\xmlSchemaWhiteSpaceReplace`](../../docs/core_catalog/bindings/document.lm2#L116872)

<a id="purpose-resources"></a>
## Контексты и диагностика

Схема и контексты проверки имеют собственные операции освобождения. Загрузчик ресурсов находит внешние части схемы; SAX-подключение связывает проверку с потоком событий парсера.

| Аргументы | Назначение и использование |
| --- | --- |
| `schema`, `ctxt`, `vctxt` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `sax`, `user_data` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |
| `output`, `loader`, `sax`, `user_data`, `plug`, `data`, `wildcard` | Поток диагностического вывода, загрузчик внешних ресурсов или SAX plug с пользовательским состоянием; wildcard — объект ограничения имён схемы. |

- [`document\schema\xmlRelaxNGDump`](../../docs/core_catalog/bindings/document.lm2#L116785)
- [`document\schema\xmlRelaxNGDumpTree`](../../docs/core_catalog/bindings/document.lm2#L116786)
- [`document\schema\xmlRelaxNGFree`](../../docs/core_catalog/bindings/document.lm2#L116787)
- [`document\schema\xmlRelaxNGSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L116800)
- [`document\schema\xmlSchemaDump`](../../docs/core_catalog/bindings/document.lm2#L116815)
- [`document\schema\xmlSchemaFree`](../../docs/core_catalog/bindings/document.lm2#L116816)
- [`document\schema\xmlSchemaFreeWildcard`](../../docs/core_catalog/bindings/document.lm2#L116822)
- [`document\schema\xmlSchemaSAXPlug`](../../docs/core_catalog/bindings/document.lm2#L116844)
- [`document\schema\xmlSchemaSAXUnplug`](../../docs/core_catalog/bindings/document.lm2#L116845)
- [`document\schema\xmlSchemaSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L116848)
- [`document\schema\xmlSchematronFree`](../../docs/core_catalog/bindings/document.lm2#L116873)

[Все группы операторов](../operators.ru.md)
