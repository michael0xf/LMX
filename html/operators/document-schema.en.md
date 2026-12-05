# Data schemas

Data schemas — the libxml2 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `ctx`, `doc` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `URL`, `buffer`, `size` | A file/URI, descriptor or source-byte chunk with its length. Encoding sets the encoding, options the parse mode, and terminate completes a push stream. |
| `err`, `warn`, `serror` | SAX and I/O callbacks with user state. Err/warn/serror receives diagnostics; ioread/ioclose services the opened source. |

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
## Document and value validation

A validation context connects the schema, document and error handlers. Validate an existing tree or an event stream; the result reports whether schema constraints hold.

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `ctx`, `doc`, `elem`, `schema`, `vctxt` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `err`, `warn`, `serror`, `sax`, `user_data` | SAX and I/O callbacks with user state. Err/warn/serror receives diagnostics; ioread/ioclose services the opened source. |
| `facet`, `value`, `val`, `type`, `options`, `valType`, `ws`, `typeDecl` | A value and its schema datatype/facet. WS controls whitespace handling; actualLen/expectedLen participates in length checks. |
| `elem`, `instance`, `filename`, `length`, `input`, `data`, `len`, `enc` | An XML instance or stream to validate against the schema. Length bounds supplied text; SAX/user_data services streaming validation. |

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
## Types and constraints

XML Schema types define valid lexical forms, ranges and value constraints. Conversion, comparison and whitespace handling follow the selected type's rules.

| Arguments | Meaning and use |
| --- | --- |
| `node`, `cur` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `val`, `type`, `value`, `x`, `y`, `name`, `ns`, `retValue` | Schema values and whitespace rules, or a type name/namespace. RetValue receives comparison/conversion results. |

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
## Contexts and diagnostics

Schemas and validation contexts have their own cleanup operations. A resource loader locates external schema parts; SAX integration connects validation to parser events.

| Arguments | Meaning and use |
| --- | --- |
| `schema`, `ctxt`, `vctxt` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `sax`, `user_data` | SAX and I/O callbacks with user state. Err/warn/serror receives diagnostics; ioread/ioclose services the opened source. |
| `output`, `loader`, `sax`, `user_data`, `plug`, `data`, `wildcard` | Diagnostic output, an external-resource loader or SAX plug with user state; wildcard is a schema name-constraint object. |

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

[All operator groups](../operators.en.md)
