# Text, encodings and URIs

Text, encodings and URIs — the Apache APR-util and libxml2 libraries.

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)

Group: `document\xml`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Additional APR services: encoding, containers, XML and data access. |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) | XML parsing, creation and editing, XPath queries and document validation. |

<a id="purpose-strings"></a>
## Text, encodings and URIs

xmlChar normally stores UTF-8 bytes. Byte length, code-point count and URI representation length are distinct; encoding conversion and URI parsing have separate contexts.

### xmlChar strings

- `document\xml\xmlStrEqual`
- `document\xml\xmlStrPrintf`
- `document\xml\xmlStrQEqual`
- `document\xml\xmlStrVPrintf`
- `document\xml\xmlStrcasecmp`
- `document\xml\xmlStrcasestr`
- `document\xml\xmlStrcat`
- `document\xml\xmlStrchr`
- `document\xml\xmlStrcmp`
- `document\xml\xmlStrdup`
- `document\xml\xmlStringGetNodeList`
- `document\xml\xmlStringLenGetNodeList`
- `document\xml\xmlStrlen`
- `document\xml\xmlStrncasecmp`
- `document\xml\xmlStrncat`
- `document\xml\xmlStrncatNew`
- `document\xml\xmlStrncmp`
- `document\xml\xmlStrndup`
- `document\xml\xmlStrstr`
- `document\xml\xmlStrsub`
- `document\xml\xmlUTF8Charcmp`
- `document\xml\xmlUTF8Size`
- `document\xml\xmlUTF8Strlen`
- `document\xml\xmlUTF8Strloc`
- `document\xml\xmlUTF8Strndup`
- `document\xml\xmlUTF8Strpos`
- `document\xml\xmlUTF8Strsize`
- `document\xml\xmlUTF8Strsub`
- `document\xml\xmlUTF8ToIsolat1`

<a id="example-capi_de52a96810e94fae"></a>
#### Example: `document\xml\xmlStrlen`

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

[LMX example](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx#L44) · [LMX test](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx#L61)

### Encodings and conversion

- `document\xml\xmlAddEncodingAlias`
- `document\xml\xmlCharEncCloseFunc`
- `document\xml\xmlCharEncFirstLine`
- `document\xml\xmlCharEncInFunc`
- `document\xml\xmlCharEncNewCustomHandler`
- `document\xml\xmlCharEncOutFunc`
- `document\xml\xmlCheckUTF8`
- `document\xml\xmlCleanupCharEncodingHandlers`
- `document\xml\xmlCleanupEncodingAliases`
- `document\xml\xmlCreateCharEncodingHandler`
- `document\xml\xmlDelEncodingAlias`
- `document\xml\xmlDetectCharEncoding`
- `document\xml\xmlFindCharEncodingHandler`
- `document\xml\xmlGetCharEncodingHandler`
- `document\xml\xmlGetCharEncodingName`
- `document\xml\xmlGetEncodingAlias`
- `document\xml\xmlGetUTF8Char`
- `document\xml\xmlInitCharEncodingHandlers`
- `document\xml\xmlIsolat1ToUTF8`
- `document\xml\xmlLookupCharEncodingHandler`
- `document\xml\xmlNewCharEncodingHandler`
- `document\xml\xmlOpenCharEncodingHandler`
- `document\xml\xmlRegisterCharEncodingHandler`

### URIs and text representation

- `document\xml\apr_text_append` — Append a piece of text to the end of a list
- `document\xml\apr_xml_insert_uri`
- `document\xml\apr_xml_quote_elem` — Quote an XML element
- `document\xml\apr_xml_quote_string` — quote an XML string Replace '\<', '\>', and '\&' with '\&lt;', '\&gt;', and '\&amp;'.
- `document\xml\apr_xml_to_text` — Converts an XML element tree to flat text
- `document\xml\xmlBuildRelativeURI`
- `document\xml\xmlBuildRelativeURISafe`
- `document\xml\xmlBuildURI`
- `document\xml\xmlBuildURISafe`
- `document\xml\xmlCanonicPath`
- `document\xml\xmlCharStrdup`
- `document\xml\xmlCharStrndup`
- `document\xml\xmlCreateURI`
- `document\xml\xmlFreeURI`
- `document\xml\xmlNormalizeURIPath`
- `document\xml\xmlPathToURI`
- `document\xml\xmlPrintURI`
- `document\xml\xmlURIEscape`
- `document\xml\xmlURIEscapeStr`
- `document\xml\xmlURIUnescapeString`

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)
