# Text, encodings and URIs

Text, encodings and URIs — the Apache APR-util and libxml2 libraries.

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\xml`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L107081) | Additional APR services: encoding, containers, XML and data access. |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L107336) | XML parsing, creation and editing, XPath queries and document validation. |

<a id="purpose-strings"></a>
## Text, encodings and URIs

xmlChar normally stores UTF-8 bytes. Byte length, code-point count and URI representation length are distinct; encoding conversion and URI parsing have separate contexts.

### xmlChar strings

| Arguments | Meaning and use |
| --- | --- |
| `cur`, `doc` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `len`, `utf`, `str`, `str1`, `str2`, `cur`, `add`, `start` | xmlChar/UTF-8 strings, appended text and a length bound. UTF8 variants select code points; ordinary byte variants count bytes. |

- [`document\xml\xmlStrEqual`](../../docs/core_catalog/bindings/document.lm2#L115303)
- [`document\xml\xmlStrPrintf`](../../docs/core_catalog/bindings/document.lm2#L108135)
- [`document\xml\xmlStrQEqual`](../../docs/core_catalog/bindings/document.lm2#L114745)
- [`document\xml\xmlStrVPrintf`](../../docs/core_catalog/bindings/document.lm2#L108336)
- [`document\xml\xmlStrcasecmp`](../../docs/core_catalog/bindings/document.lm2#L115308)
- [`document\xml\xmlStrcasestr`](../../docs/core_catalog/bindings/document.lm2#L115357)
- [`document\xml\xmlStrcat`](../../docs/core_catalog/bindings/document.lm2#L112919)
- [`document\xml\xmlStrchr`](../../docs/core_catalog/bindings/document.lm2#L110548)
- [`document\xml\xmlStrcmp`](../../docs/core_catalog/bindings/document.lm2#L115313)
- [`document\xml\xmlStrdup`](../../docs/core_catalog/bindings/document.lm2#L112903)
- [`document\xml\xmlStringGetNodeList`](../../docs/core_catalog/bindings/document.lm2#L113430)
- [`document\xml\xmlStringLenGetNodeList`](../../docs/core_catalog/bindings/document.lm2#L109064)
- [`document\xml\xmlStrlen`](../../docs/core_catalog/bindings/document.lm2#L115287)
- [`document\xml\xmlStrncasecmp`](../../docs/core_catalog/bindings/document.lm2#L109221)
- [`document\xml\xmlStrncat`](../../docs/core_catalog/bindings/document.lm2#L108972)
- [`document\xml\xmlStrncatNew`](../../docs/core_catalog/bindings/document.lm2#L109226)
- [`document\xml\xmlStrncmp`](../../docs/core_catalog/bindings/document.lm2#L109231)
- [`document\xml\xmlStrndup`](../../docs/core_catalog/bindings/document.lm2#L107665)
- [`document\xml\xmlStrstr`](../../docs/core_catalog/bindings/document.lm2#L115362)
- [`document\xml\xmlStrsub`](../../docs/core_catalog/bindings/document.lm2#L107994)
- [`document\xml\xmlUTF8Charcmp`](../../docs/core_catalog/bindings/document.lm2#L115642)
- [`document\xml\xmlUTF8Size`](../../docs/core_catalog/bindings/document.lm2#L115626)
- [`document\xml\xmlUTF8Strlen`](../../docs/core_catalog/bindings/document.lm2#L115631)
- [`document\xml\xmlUTF8Strloc`](../../docs/core_catalog/bindings/document.lm2#L115664)
- [`document\xml\xmlUTF8Strndup`](../../docs/core_catalog/bindings/document.lm2#L107904)
- [`document\xml\xmlUTF8Strpos`](../../docs/core_catalog/bindings/document.lm2#L107920)
- [`document\xml\xmlUTF8Strsize`](../../docs/core_catalog/bindings/document.lm2#L107909)
- [`document\xml\xmlUTF8Strsub`](../../docs/core_catalog/bindings/document.lm2#L108006)
- [`document\xml\xmlUTF8ToIsolat1`](../../docs/core_catalog/bindings/document.lm2#L114551)

<a id="example-capi_de52a96810e94fae"></a>
#### Example: `document\xml\xmlStrlen`

Count bytes in the NUL-terminated UTF-8 string cafe with e-acute: 63 61 66 C3 A9.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\xml\libxml2\prepared\xmlStrlen(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_str` | A readable xmlChar array containing 0x63,0x61,0x66,0xc3,0xa9,0x00. |

Conditions of this example:

- The input is borrowed and remains unchanged. This API counts bytes; it does not count Unicode scalar values.

The example check expects: `5`.

[LMX example](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx#L46) · [LMX test](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx#L62)

### Encodings and conversion

| Arguments | Meaning and use |
| --- | --- |
| `out`, `name`, `in`, `handler`, `output`, `enc`, `alias`, `input` | Encoding-conversion input/output and available lengths; after the call, inlen/outlen reports consumed/written lengths. Handler and its contexts retain converter state. |

- [`document\xml\xmlAddEncodingAlias`](../../docs/core_catalog/bindings/document.lm2#L114257)
- [`document\xml\xmlCharEncCloseFunc`](../../docs/core_catalog/bindings/document.lm2#L113810)
- [`document\xml\xmlCharEncFirstLine`](../../docs/core_catalog/bindings/document.lm2#L113827)
- [`document\xml\xmlCharEncInFunc`](../../docs/core_catalog/bindings/document.lm2#L113832)
- [`document\xml\xmlCharEncNewCustomHandler`](../../docs/core_catalog/bindings/document.lm2#L108495)
- [`document\xml\xmlCharEncOutFunc`](../../docs/core_catalog/bindings/document.lm2#L113837)
- [`document\xml\xmlCheckUTF8`](../../docs/core_catalog/bindings/document.lm2#L115621)
- [`document\xml\xmlCleanupCharEncodingHandlers`](../../docs/core_catalog/bindings/document.lm2#L116117)
- [`document\xml\xmlCleanupEncodingAliases`](../../docs/core_catalog/bindings/document.lm2#L116119)
- [`document\xml\xmlCreateCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L108732)
- [`document\xml\xmlDelEncodingAlias`](../../docs/core_catalog/bindings/document.lm2#L111076)
- [`document\xml\xmlDetectCharEncoding`](../../docs/core_catalog/bindings/document.lm2#L107780)
- [`document\xml\xmlFindCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L114236)
- [`document\xml\xmlGetCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L110893)
- [`document\xml\xmlGetCharEncodingName`](../../docs/core_catalog/bindings/document.lm2#L110898)
- [`document\xml\xmlGetEncodingAlias`](../../docs/core_catalog/bindings/document.lm2#L111081)
- [`document\xml\xmlGetUTF8Char`](../../docs/core_catalog/bindings/document.lm2#L115653)
- [`document\xml\xmlInitCharEncodingHandlers`](../../docs/core_catalog/bindings/document.lm2#L116137)
- [`document\xml\xmlIsolat1ToUTF8`](../../docs/core_catalog/bindings/document.lm2#L114546)
- [`document\xml\xmlLookupCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L107507)
- [`document\xml\xmlNewCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L108520)
- [`document\xml\xmlOpenCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L108073)
- [`document\xml\xmlRegisterCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L113815)

### URIs and text representation

| Arguments | Meaning and use |
| --- | --- |
| `cur`, `elem` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `URI`, `base`, `uri`, `path`, `str`, `target`, `text`, `quotes` | A URI/path and base URI for resolution, or text to represent with quotes. Pbuf/psize receives the constructed string and its size. |

- [`document\xml\text_append`](../../docs/core_catalog/bindings/document.lm2#L107175) — Append a piece of text to the end of a list
- [`document\xml\xml_insert_uri`](../../docs/core_catalog/bindings/document.lm2#L107219)
- [`document\xml\xml_quote_elem`](../../docs/core_catalog/bindings/document.lm2#L107163) — Quote an XML element
- [`document\xml\xml_quote_string`](../../docs/core_catalog/bindings/document.lm2#L107089) — quote an XML string Replace '\<', '\>', and '\&' with '\&lt;', '\&gt;', and '\&amp;'.
- [`document\xml\xml_to_text`](../../docs/core_catalog/bindings/document.lm2#L107106) — Converts an XML element tree to flat text
- [`document\xml\xmlBuildRelativeURI`](../../docs/core_catalog/bindings/document.lm2#L110970)
- [`document\xml\xmlBuildRelativeURISafe`](../../docs/core_catalog/bindings/document.lm2#L110987)
- [`document\xml\xmlBuildURI`](../../docs/core_catalog/bindings/document.lm2#L110975)
- [`document\xml\xmlBuildURISafe`](../../docs/core_catalog/bindings/document.lm2#L110992)
- [`document\xml\xmlCanonicPath`](../../docs/core_catalog/bindings/document.lm2#L114703)
- [`document\xml\xmlCharStrdup`](../../docs/core_catalog/bindings/document.lm2#L112798)
- [`document\xml\xmlCharStrndup`](../../docs/core_catalog/bindings/document.lm2#L107660)
- [`document\xml\xmlCreateURI`](../../docs/core_catalog/bindings/document.lm2#L110692)
- [`document\xml\xmlFreeURI`](../../docs/core_catalog/bindings/document.lm2#L115595)
- [`document\xml\xmlNormalizeURIPath`](../../docs/core_catalog/bindings/document.lm2#L114713)
- [`document\xml\xmlPathToURI`](../../docs/core_catalog/bindings/document.lm2#L114723)
- [`document\xml\xmlPrintURI`](../../docs/core_catalog/bindings/document.lm2#L115410)
- [`document\xml\xmlURIEscape`](../../docs/core_catalog/bindings/document.lm2#L115292)
- [`document\xml\xmlURIEscapeStr`](../../docs/core_catalog/bindings/document.lm2#L115335)
- [`document\xml\xmlURIUnescapeString`](../../docs/core_catalog/bindings/document.lm2#L108097)

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)
