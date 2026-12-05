# Схемы данных

Схемы данных — библиотека libxml2.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\schema`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L103572) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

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

- [`document\schema\xmlRelaxNGFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103910)
- [`document\schema\xmlRelaxNGGetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L104027)
- [`document\schema\xmlRelaxNGNewDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104090)
- [`document\schema\xmlRelaxNGNewMemParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103591)
- [`document\schema\xmlRelaxNGNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103877)
- [`document\schema\xmlRelaxNGParse`](../../docs/core_catalog/bindings/document.lm2#L103920)
- [`document\schema\xmlRelaxNGSetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L103648)
- [`document\schema\xmlRelaxNGSetParserStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L103700)
- [`document\schema\xmlSchemaFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103930)
- [`document\schema\xmlSchemaGetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L104037)
- [`document\schema\xmlSchemaNewDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104095)
- [`document\schema\xmlSchemaNewMemParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103596)
- [`document\schema\xmlSchemaNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103882)
- [`document\schema\xmlSchemaParse`](../../docs/core_catalog/bindings/document.lm2#L103945)
- [`document\schema\xmlSchemaSetParserErrors`](../../docs/core_catalog/bindings/document.lm2#L103658)
- [`document\schema\xmlSchemaSetParserStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L103710)
- [`document\schema\xmlSchemaValidCtxtGetParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103955)
- [`document\schema\xmlSchematronFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103960)
- [`document\schema\xmlSchematronNewDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L104100)
- [`document\schema\xmlSchematronNewMemParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103601)
- [`document\schema\xmlSchematronNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L103887)
- [`document\schema\xmlSchematronParse`](../../docs/core_catalog/bindings/document.lm2#L103970)

<a id="purpose-validation"></a>
## Проверка документа и значений

Контекст проверки связывает схему, документ и обработчики ошибок. Проверять можно готовое дерево или поток событий; результат сообщает, соблюдены ли ограничения схемы.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `ctx`, `doc`, `elem`, `schema`, `vctxt` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `err`, `warn`, `serror`, `sax`, `user_data` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |
| `facet`, `value`, `val`, `type`, `options`, `valType`, `ws`, `typeDecl` | Проверяемое значение и schema-тип/ограничение. WS задаёт обработку пробелов, а actualLen/expectedLen относятся к проверке длины. |
| `elem`, `instance`, `filename`, `length`, `input`, `data`, `len`, `enc` | Экземпляр XML или его потоковое представление, проверяемое по схеме. Длина ограничивает предоставленный текст, SAX/user_data обслуживают потоковую проверку. |

- [`document\schema\xmlRelaxNGFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L103915)
- [`document\schema\xmlRelaxNGGetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L104032)
- [`document\schema\xmlRelaxNGNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L104212)
- [`document\schema\xmlRelaxNGSetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L103653)
- [`document\schema\xmlRelaxNGSetValidStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L103705)
- [`document\schema\xmlRelaxNGValidCtxtClearErrors`](../../docs/core_catalog/bindings/document.lm2#L103925)
- [`document\schema\xmlRelaxNGValidateDoc`](../../docs/core_catalog/bindings/document.lm2#L103981)
- [`document\schema\xmlRelaxNGValidateFullElement`](../../docs/core_catalog/bindings/document.lm2#L103993)
- [`document\schema\xmlRelaxNGValidatePopElement`](../../docs/core_catalog/bindings/document.lm2#L103998)
- [`document\schema\xmlRelaxNGValidatePushCData`](../../docs/core_catalog/bindings/document.lm2#L103791)
- [`document\schema\xmlRelaxNGValidatePushElement`](../../docs/core_catalog/bindings/document.lm2#L104003)
- [`document\schema\xmlSchemaCheckFacet`](../../docs/core_catalog/bindings/document.lm2#L104128)
- [`document\schema\xmlSchemaFreeFacet`](../../docs/core_catalog/bindings/document.lm2#L104110)
- [`document\schema\xmlSchemaFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L103935)
- [`document\schema\xmlSchemaGetFacetValueAsULong`](../../docs/core_catalog/bindings/document.lm2#L104115)
- [`document\schema\xmlSchemaGetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L104042)
- [`document\schema\xmlSchemaIsBuiltInTypeFacet`](../../docs/core_catalog/bindings/document.lm2#L103634)
- [`document\schema\xmlSchemaIsValid`](../../docs/core_catalog/bindings/document.lm2#L103940)
- [`document\schema\xmlSchemaNewFacet`](../../docs/core_catalog/bindings/document.lm2#L103855)
- [`document\schema\xmlSchemaNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L104222)
- [`document\schema\xmlSchemaSetValidErrors`](../../docs/core_catalog/bindings/document.lm2#L103663)
- [`document\schema\xmlSchemaSetValidOptions`](../../docs/core_catalog/bindings/document.lm2#L103612)
- [`document\schema\xmlSchemaSetValidStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L103715)
- [`document\schema\xmlSchemaValidCtxtGetOptions`](../../docs/core_catalog/bindings/document.lm2#L103950)
- [`document\schema\xmlSchemaValidateDoc`](../../docs/core_catalog/bindings/document.lm2#L104053)
- [`document\schema\xmlSchemaValidateFacet`](../../docs/core_catalog/bindings/document.lm2#L103900)
- [`document\schema\xmlSchemaValidateFacetWhtsp`](../../docs/core_catalog/bindings/document.lm2#L103778)
- [`document\schema\xmlSchemaValidateFile`](../../docs/core_catalog/bindings/document.lm2#L103803)
- [`document\schema\xmlSchemaValidateLengthFacet`](../../docs/core_catalog/bindings/document.lm2#L104256)
- [`document\schema\xmlSchemaValidateLengthFacetWhtsp`](../../docs/core_catalog/bindings/document.lm2#L103762)
- [`document\schema\xmlSchemaValidateListSimpleTypeFacet`](../../docs/core_catalog/bindings/document.lm2#L103845)
- [`document\schema\xmlSchemaValidateOneElement`](../../docs/core_catalog/bindings/document.lm2#L104014)
- [`document\schema\xmlSchemaValidatePredefinedType`](../../docs/core_catalog/bindings/document.lm2#L104268)
- [`document\schema\xmlSchemaValidateSetFilename`](../../docs/core_catalog/bindings/document.lm2#L104353)
- [`document\schema\xmlSchemaValidateSetLocator`](../../docs/core_catalog/bindings/document.lm2#L103732)
- [`document\schema\xmlSchemaValidateStream`](../../docs/core_catalog/bindings/document.lm2#L103831)
- [`document\schema\xmlSchematronFreeValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L103965)
- [`document\schema\xmlSchematronNewValidCtxt`](../../docs/core_catalog/bindings/document.lm2#L103623)
- [`document\schema\xmlSchematronSetValidStructuredErrors`](../../docs/core_catalog/bindings/document.lm2#L103720)
- [`document\schema\xmlSchematronValidateDoc`](../../docs/core_catalog/bindings/document.lm2#L104058)

<a id="purpose-types"></a>
## Типы и ограничения

Типы XML Schema задают допустимое лексическое представление, диапазоны и ограничения значений. Преобразование, сравнение и обработка пробелов выполняются по правилам выбранного типа.

| Аргументы | Назначение и использование |
| --- | --- |
| `node`, `cur` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `val`, `type`, `value`, `x`, `y`, `name`, `ns`, `retValue` | Schema-значения и их правила пробелов либо имя типа с namespace. RetValue получает результат сравнения/преобразования. |

- [`document\schema\xmlRelaxNGCleanupTypes`](../../docs/core_catalog/bindings/document.lm2#L104389)
- [`document\schema\xmlRelaxNGInitTypes`](../../docs/core_catalog/bindings/document.lm2#L104383)
- [`document\schema\xmlSchemaCleanupTypes`](../../docs/core_catalog/bindings/document.lm2#L104391)
- [`document\schema\xmlSchemaCollapseString`](../../docs/core_catalog/bindings/document.lm2#L104337)
- [`document\schema\xmlSchemaCompareValues`](../../docs/core_catalog/bindings/document.lm2#L104374)
- [`document\schema\xmlSchemaCompareValuesWhtsp`](../../docs/core_catalog/bindings/document.lm2#L103746)
- [`document\schema\xmlSchemaCopyValue`](../../docs/core_catalog/bindings/document.lm2#L104296)
- [`document\schema\xmlSchemaFreeType`](../../docs/core_catalog/bindings/document.lm2#L104237)
- [`document\schema\xmlSchemaFreeValue`](../../docs/core_catalog/bindings/document.lm2#L104301)
- [`document\schema\xmlSchemaGetBuiltInListSimpleTypeItemType`](../../docs/core_catalog/bindings/document.lm2#L104242)
- [`document\schema\xmlSchemaGetBuiltInType`](../../docs/core_catalog/bindings/document.lm2#L103866)
- [`document\schema\xmlSchemaGetCanonValue`](../../docs/core_catalog/bindings/document.lm2#L104327)
- [`document\schema\xmlSchemaGetCanonValueWhtsp`](../../docs/core_catalog/bindings/document.lm2#L103816)
- [`document\schema\xmlSchemaGetPredefinedType`](../../docs/core_catalog/bindings/document.lm2#L104139)
- [`document\schema\xmlSchemaGetValType`](../../docs/core_catalog/bindings/document.lm2#L104306)
- [`document\schema\xmlSchemaInitTypes`](../../docs/core_catalog/bindings/document.lm2#L104385)
- [`document\schema\xmlSchemaNewNOTATIONValue`](../../docs/core_catalog/bindings/document.lm2#L104144)
- [`document\schema\xmlSchemaNewQNameValue`](../../docs/core_catalog/bindings/document.lm2#L104155)
- [`document\schema\xmlSchemaNewStringValue`](../../docs/core_catalog/bindings/document.lm2#L103579)
- [`document\schema\xmlSchemaValPredefTypeNode`](../../docs/core_catalog/bindings/document.lm2#L104281)
- [`document\schema\xmlSchemaValPredefTypeNodeNoNorm`](../../docs/core_catalog/bindings/document.lm2#L104286)
- [`document\schema\xmlSchemaValueAppend`](../../docs/core_catalog/bindings/document.lm2#L104197)
- [`document\schema\xmlSchemaValueGetAsBoolean`](../../docs/core_catalog/bindings/document.lm2#L104311)
- [`document\schema\xmlSchemaValueGetAsString`](../../docs/core_catalog/bindings/document.lm2#L104316)
- [`document\schema\xmlSchemaValueGetNext`](../../docs/core_catalog/bindings/document.lm2#L104080)
- [`document\schema\xmlSchemaWhiteSpaceReplace`](../../docs/core_catalog/bindings/document.lm2#L104342)

<a id="purpose-resources"></a>
## Контексты и диагностика

Схема и контексты проверки имеют собственные операции освобождения. Загрузчик ресурсов находит внешние части схемы; SAX-подключение связывает проверку с потоком событий парсера.

| Аргументы | Назначение и использование |
| --- | --- |
| `schema`, `ctxt`, `vctxt` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `sax`, `user_data` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |
| `output`, `loader`, `sax`, `user_data`, `plug`, `data`, `wildcard` | Поток диагностического вывода, загрузчик внешних ресурсов или SAX plug с пользовательским состоянием; wildcard — объект ограничения имён схемы. |

- [`document\schema\xmlRelaxNGDump`](../../docs/core_catalog/bindings/document.lm2#L104166)
- [`document\schema\xmlRelaxNGDumpTree`](../../docs/core_catalog/bindings/document.lm2#L104171)
- [`document\schema\xmlRelaxNGFree`](../../docs/core_catalog/bindings/document.lm2#L104207)
- [`document\schema\xmlRelaxNGSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L103688)
- [`document\schema\xmlSchemaDump`](../../docs/core_catalog/bindings/document.lm2#L104176)
- [`document\schema\xmlSchemaFree`](../../docs/core_catalog/bindings/document.lm2#L104217)
- [`document\schema\xmlSchemaFreeWildcard`](../../docs/core_catalog/bindings/document.lm2#L104363)
- [`document\schema\xmlSchemaSAXPlug`](../../docs/core_catalog/bindings/document.lm2#L104070)
- [`document\schema\xmlSchemaSAXUnplug`](../../docs/core_catalog/bindings/document.lm2#L104186)
- [`document\schema\xmlSchemaSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L103676)
- [`document\schema\xmlSchematronFree`](../../docs/core_catalog/bindings/document.lm2#L104227)

[Все группы операторов](../operators.ru.md)
