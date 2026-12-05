# Схемы данных

Схемы данных — библиотека libxml2.

[Все группы операторов](../operators.ru.md)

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

- `document\schema\xmlRelaxNGFreeParserCtxt`
- `document\schema\xmlRelaxNGGetParserErrors`
- `document\schema\xmlRelaxNGNewDocParserCtxt`
- `document\schema\xmlRelaxNGNewMemParserCtxt`
- `document\schema\xmlRelaxNGNewParserCtxt`
- `document\schema\xmlRelaxNGParse`
- `document\schema\xmlRelaxNGSetParserErrors`
- `document\schema\xmlRelaxNGSetParserStructuredErrors`
- `document\schema\xmlSchemaFreeParserCtxt`
- `document\schema\xmlSchemaGetParserErrors`
- `document\schema\xmlSchemaNewDocParserCtxt`
- `document\schema\xmlSchemaNewMemParserCtxt`
- `document\schema\xmlSchemaNewParserCtxt`
- `document\schema\xmlSchemaParse`
- `document\schema\xmlSchemaSetParserErrors`
- `document\schema\xmlSchemaSetParserStructuredErrors`
- `document\schema\xmlSchemaValidCtxtGetParserCtxt`
- `document\schema\xmlSchematronFreeParserCtxt`
- `document\schema\xmlSchematronNewDocParserCtxt`
- `document\schema\xmlSchematronNewMemParserCtxt`
- `document\schema\xmlSchematronNewParserCtxt`
- `document\schema\xmlSchematronParse`

<a id="purpose-validation"></a>
## Проверка документа и значений

Контекст проверки связывает схему, документ и обработчики ошибок. Проверять можно готовое дерево или поток событий; результат сообщает, соблюдены ли ограничения схемы.

- `document\schema\xmlRelaxNGFreeValidCtxt`
- `document\schema\xmlRelaxNGGetValidErrors`
- `document\schema\xmlRelaxNGNewValidCtxt`
- `document\schema\xmlRelaxNGSetValidErrors`
- `document\schema\xmlRelaxNGSetValidStructuredErrors`
- `document\schema\xmlRelaxNGValidCtxtClearErrors`
- `document\schema\xmlRelaxNGValidateDoc`
- `document\schema\xmlRelaxNGValidateFullElement`
- `document\schema\xmlRelaxNGValidatePopElement`
- `document\schema\xmlRelaxNGValidatePushCData`
- `document\schema\xmlRelaxNGValidatePushElement`
- `document\schema\xmlSchemaCheckFacet`
- `document\schema\xmlSchemaFreeFacet`
- `document\schema\xmlSchemaFreeValidCtxt`
- `document\schema\xmlSchemaGetFacetValueAsULong`
- `document\schema\xmlSchemaGetValidErrors`
- `document\schema\xmlSchemaIsBuiltInTypeFacet`
- `document\schema\xmlSchemaIsValid`
- `document\schema\xmlSchemaNewFacet`
- `document\schema\xmlSchemaNewValidCtxt`
- `document\schema\xmlSchemaSetValidErrors`
- `document\schema\xmlSchemaSetValidOptions`
- `document\schema\xmlSchemaSetValidStructuredErrors`
- `document\schema\xmlSchemaValidCtxtGetOptions`
- `document\schema\xmlSchemaValidateDoc`
- `document\schema\xmlSchemaValidateFacet`
- `document\schema\xmlSchemaValidateFacetWhtsp`
- `document\schema\xmlSchemaValidateFile`
- `document\schema\xmlSchemaValidateLengthFacet`
- `document\schema\xmlSchemaValidateLengthFacetWhtsp`
- `document\schema\xmlSchemaValidateListSimpleTypeFacet`
- `document\schema\xmlSchemaValidateOneElement`
- `document\schema\xmlSchemaValidatePredefinedType`
- `document\schema\xmlSchemaValidateSetFilename`
- `document\schema\xmlSchemaValidateSetLocator`
- `document\schema\xmlSchemaValidateStream`
- `document\schema\xmlSchematronFreeValidCtxt`
- `document\schema\xmlSchematronNewValidCtxt`
- `document\schema\xmlSchematronSetValidStructuredErrors`
- `document\schema\xmlSchematronValidateDoc`

<a id="purpose-types"></a>
## Типы и ограничения

Типы XML Schema задают допустимое лексическое представление, диапазоны и ограничения значений. Преобразование, сравнение и обработка пробелов выполняются по правилам выбранного типа.

- `document\schema\xmlRelaxNGCleanupTypes`
- `document\schema\xmlRelaxNGInitTypes`
- `document\schema\xmlSchemaCleanupTypes`
- `document\schema\xmlSchemaCollapseString`
- `document\schema\xmlSchemaCompareValues`
- `document\schema\xmlSchemaCompareValuesWhtsp`
- `document\schema\xmlSchemaCopyValue`
- `document\schema\xmlSchemaFreeType`
- `document\schema\xmlSchemaFreeValue`
- `document\schema\xmlSchemaGetBuiltInListSimpleTypeItemType`
- `document\schema\xmlSchemaGetBuiltInType`
- `document\schema\xmlSchemaGetCanonValue`
- `document\schema\xmlSchemaGetCanonValueWhtsp`
- `document\schema\xmlSchemaGetPredefinedType`
- `document\schema\xmlSchemaGetValType`
- `document\schema\xmlSchemaInitTypes`
- `document\schema\xmlSchemaNewNOTATIONValue`
- `document\schema\xmlSchemaNewQNameValue`
- `document\schema\xmlSchemaNewStringValue`
- `document\schema\xmlSchemaValPredefTypeNode`
- `document\schema\xmlSchemaValPredefTypeNodeNoNorm`
- `document\schema\xmlSchemaValueAppend`
- `document\schema\xmlSchemaValueGetAsBoolean`
- `document\schema\xmlSchemaValueGetAsString`
- `document\schema\xmlSchemaValueGetNext`
- `document\schema\xmlSchemaWhiteSpaceReplace`

<a id="purpose-resources"></a>
## Контексты и диагностика

Схема и контексты проверки имеют собственные операции освобождения. Загрузчик ресурсов находит внешние части схемы; SAX-подключение связывает проверку с потоком событий парсера.

- `document\schema\xmlRelaxNGDump`
- `document\schema\xmlRelaxNGDumpTree`
- `document\schema\xmlRelaxNGFree`
- `document\schema\xmlRelaxNGSetResourceLoader`
- `document\schema\xmlSchemaDump`
- `document\schema\xmlSchemaFree`
- `document\schema\xmlSchemaFreeWildcard`
- `document\schema\xmlSchemaSAXPlug`
- `document\schema\xmlSchemaSAXUnplug`
- `document\schema\xmlSchemaSetResourceLoader`
- `document\schema\xmlSchematronFree`

[Все группы операторов](../operators.ru.md)
