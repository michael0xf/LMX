# Data schemas

Data schemas — the libxml2 library.

[All operator groups](../operators.en.md)

Group: `document\schema`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) | [Catalog](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx) |

## Contents

- [Schema parsing and preparation](#purpose-parsing)
- [Document and value validation](#purpose-validation)
- [Types and constraints](#purpose-types)
- [Contexts and diagnostics](#purpose-resources)

<a id="purpose-parsing"></a>
## Schema parsing and preparation

- [`document\schema\xmlRelaxNGFreeParserCtxt`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1068)
- [`document\schema\xmlRelaxNGGetParserErrors`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1070)
- [`document\schema\xmlRelaxNGNewDocParserCtxt`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1073)
- [`document\schema\xmlRelaxNGNewMemParserCtxt`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1074)
- [`document\schema\xmlRelaxNGNewParserCtxt`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1075)
- [`document\schema\xmlRelaxNGParse`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1077)
- [`document\schema\xmlRelaxNGSetParserErrors`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1078)
- [`document\schema\xmlRelaxNGSetParserStructuredErrors`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1079)
- [`document\schema\xmlSchemaFreeParserCtxt`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1171)
- [`document\schema\xmlSchemaGetParserErrors`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1181)
- [`document\schema\xmlSchemaNewDocParserCtxt`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1188)
- [`document\schema\xmlSchemaNewMemParserCtxt`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1190)
- [`document\schema\xmlSchemaNewParserCtxt`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1192)
- [`document\schema\xmlSchemaParse`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1196)
- [`document\schema\xmlSchemaSetParserErrors`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1199)
- [`document\schema\xmlSchemaSetParserStructuredErrors`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1200)
- [`document\schema\xmlSchemaValidCtxtGetParserCtxt`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1208)
- [`document\schema\xmlSchematronFreeParserCtxt`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1230)
- [`document\schema\xmlSchematronNewDocParserCtxt`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1232)
- [`document\schema\xmlSchematronNewMemParserCtxt`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1233)
- [`document\schema\xmlSchematronNewParserCtxt`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1234)
- [`document\schema\xmlSchematronParse`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1236)

<a id="purpose-validation"></a>
## Document and value validation

- [`document\schema\xmlRelaxNGFreeValidCtxt`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1069)
- [`document\schema\xmlRelaxNGGetValidErrors`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1071)
- [`document\schema\xmlRelaxNGNewValidCtxt`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1076)
- [`document\schema\xmlRelaxNGSetValidErrors`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1081)
- [`document\schema\xmlRelaxNGSetValidStructuredErrors`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1082)
- [`document\schema\xmlRelaxNGValidCtxtClearErrors`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1083)
- [`document\schema\xmlRelaxNGValidateDoc`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1084)
- [`document\schema\xmlRelaxNGValidateFullElement`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1085)
- [`document\schema\xmlRelaxNGValidatePopElement`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1086)
- [`document\schema\xmlRelaxNGValidatePushCData`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1087)
- [`document\schema\xmlRelaxNGValidatePushElement`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1088)
- [`document\schema\xmlSchemaCheckFacet`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1162)
- [`document\schema\xmlSchemaFreeFacet`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1170)
- [`document\schema\xmlSchemaFreeValidCtxt`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1173)
- [`document\schema\xmlSchemaGetFacetValueAsULong`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1180)
- [`document\schema\xmlSchemaGetValidErrors`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1184)
- [`document\schema\xmlSchemaIsBuiltInTypeFacet`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1186)
- [`document\schema\xmlSchemaIsValid`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1187)
- [`document\schema\xmlSchemaNewFacet`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1189)
- [`document\schema\xmlSchemaNewValidCtxt`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1195)
- [`document\schema\xmlSchemaSetValidErrors`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1202)
- [`document\schema\xmlSchemaSetValidOptions`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1203)
- [`document\schema\xmlSchemaSetValidStructuredErrors`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1204)
- [`document\schema\xmlSchemaValidCtxtGetOptions`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1207)
- [`document\schema\xmlSchemaValidateDoc`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1209)
- [`document\schema\xmlSchemaValidateFacet`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1210)
- [`document\schema\xmlSchemaValidateFacetWhtsp`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1211)
- [`document\schema\xmlSchemaValidateFile`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1212)
- [`document\schema\xmlSchemaValidateLengthFacet`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1213)
- [`document\schema\xmlSchemaValidateLengthFacetWhtsp`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1214)
- [`document\schema\xmlSchemaValidateListSimpleTypeFacet`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1215)
- [`document\schema\xmlSchemaValidateOneElement`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1216)
- [`document\schema\xmlSchemaValidatePredefinedType`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1217)
- [`document\schema\xmlSchemaValidateSetFilename`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1218)
- [`document\schema\xmlSchemaValidateSetLocator`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1219)
- [`document\schema\xmlSchemaValidateStream`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1220)
- [`document\schema\xmlSchematronFreeValidCtxt`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1231)
- [`document\schema\xmlSchematronNewValidCtxt`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1235)
- [`document\schema\xmlSchematronSetValidStructuredErrors`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1237)
- [`document\schema\xmlSchematronValidateDoc`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1238)

<a id="purpose-types"></a>
## Types and constraints

- [`document\schema\xmlRelaxNGCleanupTypes`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1064)
- [`document\schema\xmlRelaxNGInitTypes`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1072)
- [`document\schema\xmlSchemaCleanupTypes`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1163)
- [`document\schema\xmlSchemaCollapseString`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1164)
- [`document\schema\xmlSchemaCompareValues`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1165)
- [`document\schema\xmlSchemaCompareValuesWhtsp`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1166)
- [`document\schema\xmlSchemaCopyValue`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1167)
- [`document\schema\xmlSchemaFreeType`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1172)
- [`document\schema\xmlSchemaFreeValue`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1174)
- [`document\schema\xmlSchemaGetBuiltInListSimpleTypeItemType`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1176)
- [`document\schema\xmlSchemaGetBuiltInType`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1177)
- [`document\schema\xmlSchemaGetCanonValue`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1178)
- [`document\schema\xmlSchemaGetCanonValueWhtsp`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1179)
- [`document\schema\xmlSchemaGetPredefinedType`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1182)
- [`document\schema\xmlSchemaGetValType`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1183)
- [`document\schema\xmlSchemaInitTypes`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1185)
- [`document\schema\xmlSchemaNewNOTATIONValue`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1191)
- [`document\schema\xmlSchemaNewQNameValue`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1193)
- [`document\schema\xmlSchemaNewStringValue`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1194)
- [`document\schema\xmlSchemaValPredefTypeNode`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1205)
- [`document\schema\xmlSchemaValPredefTypeNodeNoNorm`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1206)
- [`document\schema\xmlSchemaValueAppend`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1224)
- [`document\schema\xmlSchemaValueGetAsBoolean`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1225)
- [`document\schema\xmlSchemaValueGetAsString`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1226)
- [`document\schema\xmlSchemaValueGetNext`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1227)
- [`document\schema\xmlSchemaWhiteSpaceReplace`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1228)

<a id="purpose-resources"></a>
## Contexts and diagnostics

- [`document\schema\xmlRelaxNGDump`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1065)
- [`document\schema\xmlRelaxNGDumpTree`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1066)
- [`document\schema\xmlRelaxNGFree`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1067)
- [`document\schema\xmlRelaxNGSetResourceLoader`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1080)
- [`document\schema\xmlSchemaDump`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1168)
- [`document\schema\xmlSchemaFree`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1169)
- [`document\schema\xmlSchemaFreeWildcard`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1175)
- [`document\schema\xmlSchemaSAXPlug`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1197)
- [`document\schema\xmlSchemaSAXUnplug`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1198)
- [`document\schema\xmlSchemaSetResourceLoader`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1201)
- [`document\schema\xmlSchematronFree`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1229)

[All operator groups](../operators.en.md)
