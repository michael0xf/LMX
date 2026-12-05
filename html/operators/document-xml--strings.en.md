# Text, encodings and URIs

Text, encodings and URIs — the Apache APR-util and libxml2 libraries.

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)

Group: `document\xml`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) | [Catalog](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx) |

<a id="purpose-strings"></a>
## Text, encodings and URIs

- [`document\xml\apr_text_append`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L425) — Append a piece of text to the end of a list
- [`document\xml\apr_xml_insert_uri`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L464)
- [`document\xml\apr_xml_quote_elem`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L471) — Quote an XML element
- [`document\xml\apr_xml_quote_string`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L472) — quote an XML string Replace '\<', '\>', and '\&' with '\&lt;', '\&gt;', and '\&amp;'.
- [`document\xml\apr_xml_to_text`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L473) — Converts an XML element tree to flat text
- [`document\xml\xmlAddEncodingAlias`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L325)
- [`document\xml\xmlBuildRelativeURI`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L381)
- [`document\xml\xmlBuildRelativeURISafe`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L382)
- [`document\xml\xmlBuildURI`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L383)
- [`document\xml\xmlBuildURISafe`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L384)
- [`document\xml\xmlCanonicPath`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L391)
- [`document\xml\xmlCharEncCloseFunc`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L413)
- [`document\xml\xmlCharEncFirstLine`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L417)
- [`document\xml\xmlCharEncInFunc`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L418)
- [`document\xml\xmlCharEncNewCustomHandler`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L419)
- [`document\xml\xmlCharEncOutFunc`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L420)
- [`document\xml\xmlCharStrdup`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L424)
- [`document\xml\xmlCharStrndup`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L425)
- [`document\xml\xmlCheckUTF8`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L430)
- [`document\xml\xmlCleanupCharEncodingHandlers`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L433)
- [`document\xml\xmlCleanupEncodingAliases`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L434)
- [`document\xml\xmlCreateCharEncodingHandler`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L462)
- [`document\xml\xmlCreateURI`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L472)
- [`document\xml\xmlDelEncodingAlias`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L540)
- [`document\xml\xmlDetectCharEncoding`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L543)
- [`document\xml\xmlFindCharEncodingHandler`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L583)
- [`document\xml\xmlFreeURI`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L617)
- [`document\xml\xmlGetCharEncodingHandler`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L623)
- [`document\xml\xmlGetCharEncodingName`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L624)
- [`document\xml\xmlGetEncodingAlias`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L634)
- [`document\xml\xmlGetUTF8Char`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L650)
- [`document\xml\xmlInitCharEncodingHandlers`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L693)
- [`document\xml\xmlIsolat1ToUTF8`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L735)
- [`document\xml\xmlLookupCharEncodingHandler`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L774)
- [`document\xml\xmlNewCharEncodingHandler`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L818)
- [`document\xml\xmlNormalizeURIPath`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L893)
- [`document\xml\xmlOpenCharEncodingHandler`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L895)
- [`document\xml\xmlPathToURI`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1003)
- [`document\xml\xmlPrintURI`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1017)
- [`document\xml\xmlRegisterCharEncodingHandler`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1056)
- [`document\xml\xmlStrEqual`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1262)
- [`document\xml\xmlStrPrintf`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1263)
- [`document\xml\xmlStrQEqual`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1264)
- [`document\xml\xmlStrVPrintf`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1265)
- [`document\xml\xmlStrcasecmp`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1266)
- [`document\xml\xmlStrcasestr`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1267)
- [`document\xml\xmlStrcat`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1268)
- [`document\xml\xmlStrchr`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1269)
- [`document\xml\xmlStrcmp`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1270)
- [`document\xml\xmlStrdup`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1271)
- [`document\xml\xmlStringGetNodeList`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1280)
- [`document\xml\xmlStringLenGetNodeList`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1282)
- [`document\xml\xmlStrlen`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1283)
- [`document\xml\xmlStrncasecmp`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1284)
- [`document\xml\xmlStrncat`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1285)
- [`document\xml\xmlStrncatNew`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1286)
- [`document\xml\xmlStrncmp`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1287)
- [`document\xml\xmlStrndup`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1288)
- [`document\xml\xmlStrstr`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1289)
- [`document\xml\xmlStrsub`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1290)
- [`document\xml\xmlURIEscape`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1466)
- [`document\xml\xmlURIEscapeStr`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1467)
- [`document\xml\xmlURIUnescapeString`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1468)
- [`document\xml\xmlUTF8Charcmp`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1469)
- [`document\xml\xmlUTF8Size`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1470)
- [`document\xml\xmlUTF8Strlen`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1471)
- [`document\xml\xmlUTF8Strloc`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1472)
- [`document\xml\xmlUTF8Strndup`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1473)
- [`document\xml\xmlUTF8Strpos`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1474)
- [`document\xml\xmlUTF8Strsize`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1475)
- [`document\xml\xmlUTF8Strsub`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1476)
- [`document\xml\xmlUTF8ToIsolat1`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1477)

<a id="example-capi_de52a96810e94fae"></a>
### Example: `document\xml\xmlStrlen`

Count bytes in the NUL-terminated UTF-8 string cafe with e-acute: 63 61 66 C3 A9.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_scientific_formats_libxml2\capi_de52a96810e94fae(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_str` | A readable xmlChar array containing 0x63,0x61,0x66,0xc3,0xa9,0x00. |

Conditions of this example:

- The input is borrowed and remains unchanged. This API counts bytes; it does not count Unicode scalar values.

The example check expects: `5`.

[Example and result check](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx)

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)
