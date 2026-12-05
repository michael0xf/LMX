# Схемы данных

Схемы данных — библиотека libxml2.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\schema`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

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

- [`document\schema\xmlRelaxNGFreeParserCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21909)
- [`document\schema\xmlRelaxNGGetParserErrors`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21933)
- [`document\schema\xmlRelaxNGNewDocParserCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21963)
- [`document\schema\xmlRelaxNGNewMemParserCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21975)
- [`document\schema\xmlRelaxNGNewParserCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21988)
- [`document\schema\xmlRelaxNGParse`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22012)
- [`document\schema\xmlRelaxNGSetParserErrors`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22024)
- [`document\schema\xmlRelaxNGSetParserStructuredErrors`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22039)
- [`document\schema\xmlSchemaFreeParserCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23210)
- [`document\schema\xmlSchemaGetParserErrors`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23333)
- [`document\schema\xmlSchemaNewDocParserCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23413)
- [`document\schema\xmlSchemaNewMemParserCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23436)
- [`document\schema\xmlSchemaNewParserCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23462)
- [`document\schema\xmlSchemaParse`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23512)
- [`document\schema\xmlSchemaSetParserErrors`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23550)
- [`document\schema\xmlSchemaSetParserStructuredErrors`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23565)
- [`document\schema\xmlSchemaValidCtxtGetParserCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23677)
- [`document\schema\xmlSchematronFreeParserCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23939)
- [`document\schema\xmlSchematronNewDocParserCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23963)
- [`document\schema\xmlSchematronNewMemParserCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23975)
- [`document\schema\xmlSchematronNewParserCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23988)
- [`document\schema\xmlSchematronParse`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24013)

<a id="purpose-validation"></a>
## Проверка документа и значений

Контекст проверки связывает схему, документ и обработчики ошибок. Проверять можно готовое дерево или поток событий; результат сообщает, соблюдены ли ограничения схемы.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `ctx`, `doc`, `elem`, `schema`, `vctxt` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `err`, `warn`, `serror`, `sax`, `user_data` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |
| `facet`, `value`, `val`, `type`, `options`, `valType`, `ws`, `typeDecl` | Проверяемое значение и schema-тип/ограничение. WS задаёт обработку пробелов, а actualLen/expectedLen относятся к проверке длины. |
| `elem`, `instance`, `filename`, `length`, `input`, `data`, `len`, `enc` | Экземпляр XML или его потоковое представление, проверяемое по схеме. Длина ограничивает предоставленный текст, SAX/user_data обслуживают потоковую проверку. |

- [`document\schema\xmlRelaxNGFreeValidCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21921)
- [`document\schema\xmlRelaxNGGetValidErrors`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21948)
- [`document\schema\xmlRelaxNGNewValidCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22000)
- [`document\schema\xmlRelaxNGSetValidErrors`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22067)
- [`document\schema\xmlRelaxNGSetValidStructuredErrors`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22082)
- [`document\schema\xmlRelaxNGValidCtxtClearErrors`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22096)
- [`document\schema\xmlRelaxNGValidateDoc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22108)
- [`document\schema\xmlRelaxNGValidateFullElement`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22121)
- [`document\schema\xmlRelaxNGValidatePopElement`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22135)
- [`document\schema\xmlRelaxNGValidatePushCData`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22149)
- [`document\schema\xmlRelaxNGValidatePushElement`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22163)
- [`document\schema\xmlSchemaCheckFacet`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23106)
- [`document\schema\xmlSchemaFreeFacet`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23198)
- [`document\schema\xmlSchemaFreeValidCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23234)
- [`document\schema\xmlSchemaGetFacetValueAsULong`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23321)
- [`document\schema\xmlSchemaGetValidErrors`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23373)
- [`document\schema\xmlSchemaIsBuiltInTypeFacet`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23388)
- [`document\schema\xmlSchemaIsValid`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23401)
- [`document\schema\xmlSchemaNewFacet`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23425)
- [`document\schema\xmlSchemaNewValidCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23500)
- [`document\schema\xmlSchemaSetValidErrors`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23593)
- [`document\schema\xmlSchemaSetValidOptions`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23608)
- [`document\schema\xmlSchemaSetValidStructuredErrors`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23621)
- [`document\schema\xmlSchemaValidCtxtGetOptions`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23665)
- [`document\schema\xmlSchemaValidateDoc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23689)
- [`document\schema\xmlSchemaValidateFacet`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23702)
- [`document\schema\xmlSchemaValidateFacetWhtsp`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23717)
- [`document\schema\xmlSchemaValidateFile`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23734)
- [`document\schema\xmlSchemaValidateLengthFacet`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23748)
- [`document\schema\xmlSchemaValidateLengthFacetWhtsp`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23764)
- [`document\schema\xmlSchemaValidateListSimpleTypeFacet`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23781)
- [`document\schema\xmlSchemaValidateOneElement`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23796)
- [`document\schema\xmlSchemaValidatePredefinedType`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23809)
- [`document\schema\xmlSchemaValidateSetFilename`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23823)
- [`document\schema\xmlSchemaValidateSetLocator`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23836)
- [`document\schema\xmlSchemaValidateStream`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23850)
- [`document\schema\xmlSchematronFreeValidCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23951)
- [`document\schema\xmlSchematronNewValidCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24000)
- [`document\schema\xmlSchematronSetValidStructuredErrors`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24025)
- [`document\schema\xmlSchematronValidateDoc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24039)

<a id="purpose-types"></a>
## Типы и ограничения

Типы XML Schema задают допустимое лексическое представление, диапазоны и ограничения значений. Преобразование, сравнение и обработка пробелов выполняются по правилам выбранного типа.

| Аргументы | Назначение и использование |
| --- | --- |
| `node`, `cur` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `val`, `type`, `value`, `x`, `y`, `name`, `ns`, `retValue` | Schema-значения и их правила пробелов либо имя типа с namespace. RetValue получает результат сравнения/преобразования. |

- [`document\schema\xmlRelaxNGCleanupTypes`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12098)
- [`document\schema\xmlRelaxNGInitTypes`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12103)
- [`document\schema\xmlSchemaCleanupTypes`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12122)
- [`document\schema\xmlSchemaCollapseString`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23121)
- [`document\schema\xmlSchemaCompareValues`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23133)
- [`document\schema\xmlSchemaCompareValuesWhtsp`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23146)
- [`document\schema\xmlSchemaCopyValue`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23161)
- [`document\schema\xmlSchemaFreeType`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23222)
- [`document\schema\xmlSchemaFreeValue`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23246)
- [`document\schema\xmlSchemaGetBuiltInListSimpleTypeItemType`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23270)
- [`document\schema\xmlSchemaGetBuiltInType`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23282)
- [`document\schema\xmlSchemaGetCanonValue`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23294)
- [`document\schema\xmlSchemaGetCanonValueWhtsp`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23307)
- [`document\schema\xmlSchemaGetPredefinedType`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23348)
- [`document\schema\xmlSchemaGetValType`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23361)
- [`document\schema\xmlSchemaInitTypes`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12127)
- [`document\schema\xmlSchemaNewNOTATIONValue`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23449)
- [`document\schema\xmlSchemaNewQNameValue`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23474)
- [`document\schema\xmlSchemaNewStringValue`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23487)
- [`document\schema\xmlSchemaValPredefTypeNode`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23635)
- [`document\schema\xmlSchemaValPredefTypeNodeNoNorm`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23650)
- [`document\schema\xmlSchemaValueAppend`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23866)
- [`document\schema\xmlSchemaValueGetAsBoolean`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23879)
- [`document\schema\xmlSchemaValueGetAsString`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23891)
- [`document\schema\xmlSchemaValueGetNext`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23903)
- [`document\schema\xmlSchemaWhiteSpaceReplace`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23915)

<a id="purpose-resources"></a>
## Контексты и диагностика

Схема и контексты проверки имеют собственные операции освобождения. Загрузчик ресурсов находит внешние части схемы; SAX-подключение связывает проверку с потоком событий парсера.

| Аргументы | Назначение и использование |
| --- | --- |
| `schema`, `ctxt`, `vctxt` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `sax`, `user_data` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |
| `output`, `loader`, `sax`, `user_data`, `plug`, `data`, `wildcard` | Поток диагностического вывода, загрузчик внешних ресурсов или SAX plug с пользовательским состоянием; wildcard — объект ограничения имён схемы. |

- [`document\schema\xmlRelaxNGDump`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21871)
- [`document\schema\xmlRelaxNGDumpTree`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21884)
- [`document\schema\xmlRelaxNGFree`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21897)
- [`document\schema\xmlRelaxNGSetResourceLoader`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22053)
- [`document\schema\xmlSchemaDump`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23173)
- [`document\schema\xmlSchemaFree`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23186)
- [`document\schema\xmlSchemaFreeWildcard`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23258)
- [`document\schema\xmlSchemaSAXPlug`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23524)
- [`document\schema\xmlSchemaSAXUnplug`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23538)
- [`document\schema\xmlSchemaSetResourceLoader`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23579)
- [`document\schema\xmlSchematronFree`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L23927)

[Все группы операторов](../operators.ru.md)
