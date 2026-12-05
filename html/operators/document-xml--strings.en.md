# Text, encodings and URIs

Text, encodings and URIs — the Apache APR-util and libxml2 libraries.

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\xml`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Additional APR services: encoding, containers, XML and data access. |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) | XML parsing, creation and editing, XPath queries and document validation. |

<a id="purpose-strings"></a>
## Text, encodings and URIs

xmlChar normally stores UTF-8 bytes. Byte length, code-point count and URI representation length are distinct; encoding conversion and URI parsing have separate contexts.

### xmlChar strings

| Arguments | Meaning and use |
| --- | --- |
| `cur`, `doc` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `len`, `utf`, `str`, `str1`, `str2`, `cur`, `add`, `start` | xmlChar/UTF-8 strings, appended text and a length bound. UTF8 variants select code points; ordinary byte variants count bytes. |

- [`document\xml\xmlStrEqual`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24318)
- [`document\xml\xmlStrPrintf`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24331)
- [`document\xml\xmlStrQEqual`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24346)
- [`document\xml\xmlStrVPrintf`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24360)
- [`document\xml\xmlStrcasecmp`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24375)
- [`document\xml\xmlStrcasestr`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24388)
- [`document\xml\xmlStrcat`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24401)
- [`document\xml\xmlStrchr`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24414)
- [`document\xml\xmlStrcmp`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24427)
- [`document\xml\xmlStrdup`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24440)
- [`document\xml\xmlStringGetNodeList`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24550)
- [`document\xml\xmlStringLenGetNodeList`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24581)
- [`document\xml\xmlStrlen`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24595)
- [`document\xml\xmlStrncasecmp`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24607)
- [`document\xml\xmlStrncat`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24621)
- [`document\xml\xmlStrncatNew`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24635)
- [`document\xml\xmlStrncmp`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24649)
- [`document\xml\xmlStrndup`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24663)
- [`document\xml\xmlStrstr`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24676)
- [`document\xml\xmlStrsub`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24689)
- [`document\xml\xmlUTF8Charcmp`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26880)
- [`document\xml\xmlUTF8Size`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26893)
- [`document\xml\xmlUTF8Strlen`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26905)
- [`document\xml\xmlUTF8Strloc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26917)
- [`document\xml\xmlUTF8Strndup`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26930)
- [`document\xml\xmlUTF8Strpos`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26943)
- [`document\xml\xmlUTF8Strsize`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26956)
- [`document\xml\xmlUTF8Strsub`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26969)
- [`document\xml\xmlUTF8ToIsolat1`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26983)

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

| Arguments | Meaning and use |
| --- | --- |
| `out`, `name`, `in`, `handler`, `output`, `enc`, `alias`, `input` | Encoding-conversion input/output and available lengths; after the call, inlen/outlen reports consumed/written lengths. Handler and its contexts retain converter state. |

- [`document\xml\xmlAddEncodingAlias`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13332)
- [`document\xml\xmlCharEncCloseFunc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14475)
- [`document\xml\xmlCharEncFirstLine`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14487)
- [`document\xml\xmlCharEncInFunc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14501)
- [`document\xml\xmlCharEncNewCustomHandler`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14515)
- [`document\xml\xmlCharEncOutFunc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14533)
- [`document\xml\xmlCheckUTF8`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14622)
- [`document\xml\xmlCleanupCharEncodingHandlers`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L11850)
- [`document\xml\xmlCleanupEncodingAliases`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L11855)
- [`document\xml\xmlCreateCharEncodingHandler`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14907)
- [`document\xml\xmlDelEncodingAlias`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15932)
- [`document\xml\xmlDetectCharEncoding`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15956)
- [`document\xml\xmlFindCharEncodingHandler`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16455)
- [`document\xml\xmlGetCharEncodingHandler`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16921)
- [`document\xml\xmlGetCharEncodingName`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16933)
- [`document\xml\xmlGetEncodingAlias`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17052)
- [`document\xml\xmlGetUTF8Char`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17252)
- [`document\xml\xmlInitCharEncodingHandlers`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L11906)
- [`document\xml\xmlIsolat1ToUTF8`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17909)
- [`document\xml\xmlLookupCharEncodingHandler`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18326)
- [`document\xml\xmlNewCharEncodingHandler`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18821)
- [`document\xml\xmlOpenCharEncodingHandler`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19851)
- [`document\xml\xmlRegisterCharEncodingHandler`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21817)

### URIs and text representation

| Arguments | Meaning and use |
| --- | --- |
| `cur`, `elem` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `URI`, `base`, `uri`, `path`, `str`, `target`, `text`, `quotes` | A URI/path and base URI for resolution, or text to represent with quotes. Pbuf/psize receives the constructed string and its size. |

- [`document\xml\apr_text_append`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6546) — Append a piece of text to the end of a list
- [`document\xml\apr_xml_insert_uri`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L7057)
- [`document\xml\apr_xml_quote_elem`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L7153) — Quote an XML element
- [`document\xml\apr_xml_quote_string`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L7166) — quote an XML string Replace '\<', '\>', and '\&' with '\&lt;', '\&gt;', and '\&amp;'.
- [`document\xml\apr_xml_to_text`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L7180) — Converts an XML element tree to flat text
- [`document\xml\xmlBuildRelativeURI`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14106)
- [`document\xml\xmlBuildRelativeURISafe`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14119)
- [`document\xml\xmlBuildURI`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14133)
- [`document\xml\xmlBuildURISafe`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14146)
- [`document\xml\xmlCanonicPath`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14242)
- [`document\xml\xmlCharStrdup`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14560)
- [`document\xml\xmlCharStrndup`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14572)
- [`document\xml\xmlCreateURI`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15045)
- [`document\xml\xmlFreeURI`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16854)
- [`document\xml\xmlNormalizeURIPath`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19827)
- [`document\xml\xmlPathToURI`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21151)
- [`document\xml\xmlPrintURI`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21291)
- [`document\xml\xmlURIEscape`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26841)
- [`document\xml\xmlURIEscapeStr`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26853)
- [`document\xml\xmlURIUnescapeString`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26866)

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)
