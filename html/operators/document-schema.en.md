# Data schemas

Data schemas — the libxml2 library.

[All operator groups](../operators.en.md)

Group: `document\schema`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) | XML parsing, creation and editing, XPath queries and document validation. |

## Contents

- [Schema parsing and preparation](#purpose-parsing)
- [Document and value validation](#purpose-validation)
- [Types and constraints](#purpose-types)
- [Contexts and diagnostics](#purpose-resources)

<a id="purpose-parsing"></a>
## Schema parsing and preparation

First parse an XSD, Relax NG or Schematron schema. Use the compiled description to validate documents; release parsing context and schema separately.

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
## Document and value validation

A validation context connects the schema, document and error handlers. Validate an existing tree or an event stream; the result reports whether schema constraints hold.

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
## Types and constraints

XML Schema types define valid lexical forms, ranges and value constraints. Conversion, comparison and whitespace handling follow the selected type's rules.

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
## Contexts and diagnostics

Schemas and validation contexts have their own cleanup operations. A resource loader locates external schema parts; SAX integration connects validation to parser events.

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

[All operator groups](../operators.en.md)
