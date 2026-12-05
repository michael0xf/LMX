# Text, encodings and URIs

Text, encodings and URIs — the Apache APR-util and libxml2 libraries.

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\xml`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L118823) | Additional APR services: encoding, containers, XML and data access. |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L119102) | XML parsing, creation and editing, XPath queries and document validation. |

<a id="purpose-strings"></a>
## Text, encodings and URIs

xmlChar normally stores UTF-8 bytes. Byte length, code-point count and URI representation length are distinct; encoding conversion and URI parsing have separate contexts.

### xmlChar strings

| Arguments | Meaning and use |
| --- | --- |
| `cur`, `doc` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `len`, `utf`, `str`, `str1`, `str2`, `cur`, `add`, `start` | xmlChar/UTF-8 strings, appended text and a length bound. UTF8 variants select code points; ordinary byte variants count bytes. |

- [`document\xml\xmlStrEqual`](../../docs/core_catalog/bindings/document.lm2#L139418)
- [`document\xml\xmlStrPrintf`](../../docs/core_catalog/bindings/document.lm2#L139419)
- [`document\xml\xmlStrQEqual`](../../docs/core_catalog/bindings/document.lm2#L139420)
- [`document\xml\xmlStrVPrintf`](../../docs/core_catalog/bindings/document.lm2#L139421)
- [`document\xml\xmlStrcasecmp`](../../docs/core_catalog/bindings/document.lm2#L139422)
- [`document\xml\xmlStrcasestr`](../../docs/core_catalog/bindings/document.lm2#L139423)
- [`document\xml\xmlStrcat`](../../docs/core_catalog/bindings/document.lm2#L139424)
- [`document\xml\xmlStrchr`](../../docs/core_catalog/bindings/document.lm2#L139425)
- [`document\xml\xmlStrcmp`](../../docs/core_catalog/bindings/document.lm2#L139426)
- [`document\xml\xmlStrdup`](../../docs/core_catalog/bindings/document.lm2#L139427)
- [`document\xml\xmlStringGetNodeList`](../../docs/core_catalog/bindings/document.lm2#L139435)
- [`document\xml\xmlStringLenGetNodeList`](../../docs/core_catalog/bindings/document.lm2#L139437)
- [`document\xml\xmlStrlen`](../../docs/core_catalog/bindings/document.lm2#L139438)
- [`document\xml\xmlStrncasecmp`](../../docs/core_catalog/bindings/document.lm2#L139439)
- [`document\xml\xmlStrncat`](../../docs/core_catalog/bindings/document.lm2#L139440)
- [`document\xml\xmlStrncatNew`](../../docs/core_catalog/bindings/document.lm2#L139441)
- [`document\xml\xmlStrncmp`](../../docs/core_catalog/bindings/document.lm2#L139442)
- [`document\xml\xmlStrndup`](../../docs/core_catalog/bindings/document.lm2#L139443)
- [`document\xml\xmlStrstr`](../../docs/core_catalog/bindings/document.lm2#L139444)
- [`document\xml\xmlStrsub`](../../docs/core_catalog/bindings/document.lm2#L139445)
- [`document\xml\xmlUTF8Charcmp`](../../docs/core_catalog/bindings/document.lm2#L139620)
- [`document\xml\xmlUTF8Size`](../../docs/core_catalog/bindings/document.lm2#L139621)
- [`document\xml\xmlUTF8Strlen`](../../docs/core_catalog/bindings/document.lm2#L139622)
- [`document\xml\xmlUTF8Strloc`](../../docs/core_catalog/bindings/document.lm2#L139623)
- [`document\xml\xmlUTF8Strndup`](../../docs/core_catalog/bindings/document.lm2#L139624)
- [`document\xml\xmlUTF8Strpos`](../../docs/core_catalog/bindings/document.lm2#L139625)
- [`document\xml\xmlUTF8Strsize`](../../docs/core_catalog/bindings/document.lm2#L139626)
- [`document\xml\xmlUTF8Strsub`](../../docs/core_catalog/bindings/document.lm2#L139627)
- [`document\xml\xmlUTF8ToIsolat1`](../../docs/core_catalog/bindings/document.lm2#L139628)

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

- [`document\xml\xmlAddEncodingAlias`](../../docs/core_catalog/bindings/document.lm2#L138635)
- [`document\xml\xmlCharEncCloseFunc`](../../docs/core_catalog/bindings/document.lm2#L138722)
- [`document\xml\xmlCharEncFirstLine`](../../docs/core_catalog/bindings/document.lm2#L138723)
- [`document\xml\xmlCharEncInFunc`](../../docs/core_catalog/bindings/document.lm2#L138724)
- [`document\xml\xmlCharEncNewCustomHandler`](../../docs/core_catalog/bindings/document.lm2#L138725)
- [`document\xml\xmlCharEncOutFunc`](../../docs/core_catalog/bindings/document.lm2#L138726)
- [`document\xml\xmlCheckUTF8`](../../docs/core_catalog/bindings/document.lm2#L138734)
- [`document\xml\xmlCleanupCharEncodingHandlers`](../../docs/core_catalog/bindings/document.lm2#L138737)
- [`document\xml\xmlCleanupEncodingAliases`](../../docs/core_catalog/bindings/document.lm2#L138738)
- [`document\xml\xmlCreateCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L138766)
- [`document\xml\xmlDelEncodingAlias`](../../docs/core_catalog/bindings/document.lm2#L138843)
- [`document\xml\xmlDetectCharEncoding`](../../docs/core_catalog/bindings/document.lm2#L138845)
- [`document\xml\xmlFindCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L138884)
- [`document\xml\xmlGetCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L138922)
- [`document\xml\xmlGetCharEncodingName`](../../docs/core_catalog/bindings/document.lm2#L138923)
- [`document\xml\xmlGetEncodingAlias`](../../docs/core_catalog/bindings/document.lm2#L138933)
- [`document\xml\xmlGetUTF8Char`](../../docs/core_catalog/bindings/document.lm2#L138949)
- [`document\xml\xmlInitCharEncodingHandlers`](../../docs/core_catalog/bindings/document.lm2#L138988)
- [`document\xml\xmlIsolat1ToUTF8`](../../docs/core_catalog/bindings/document.lm2#L139012)
- [`document\xml\xmlLookupCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L139048)
- [`document\xml\xmlNewCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L139091)
- [`document\xml\xmlOpenCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L139168)
- [`document\xml\xmlRegisterCharEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L139320)

### URIs and text representation

| Arguments | Meaning and use |
| --- | --- |
| `cur`, `elem` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `URI`, `base`, `uri`, `path`, `str`, `target`, `text`, `quotes` | A URI/path and base URI for resolution, or text to represent with quotes. Pbuf/psize receives the constructed string and its size. |

- [`document\xml\text_append`](../../docs/core_catalog/bindings/document.lm2#L138616) — Append a piece of text to the end of a list
- [`document\xml\xml_insert_uri`](../../docs/core_catalog/bindings/document.lm2#L139679)
- [`document\xml\xml_quote_elem`](../../docs/core_catalog/bindings/document.lm2#L139686) — Quote an XML element
- [`document\xml\xml_quote_string`](../../docs/core_catalog/bindings/document.lm2#L139687) — quote an XML string Replace '\<', '\>', and '\&' with '\&lt;', '\&gt;', and '\&amp;'.
- [`document\xml\xml_to_text`](../../docs/core_catalog/bindings/document.lm2#L139688) — Converts an XML element tree to flat text
- [`document\xml\xmlBuildRelativeURI`](../../docs/core_catalog/bindings/document.lm2#L138691)
- [`document\xml\xmlBuildRelativeURISafe`](../../docs/core_catalog/bindings/document.lm2#L138692)
- [`document\xml\xmlBuildURI`](../../docs/core_catalog/bindings/document.lm2#L138693)
- [`document\xml\xmlBuildURISafe`](../../docs/core_catalog/bindings/document.lm2#L138694)
- [`document\xml\xmlCanonicPath`](../../docs/core_catalog/bindings/document.lm2#L138700)
- [`document\xml\xmlCharStrdup`](../../docs/core_catalog/bindings/document.lm2#L138728)
- [`document\xml\xmlCharStrndup`](../../docs/core_catalog/bindings/document.lm2#L138729)
- [`document\xml\xmlCreateURI`](../../docs/core_catalog/bindings/document.lm2#L138776)
- [`document\xml\xmlFreeURI`](../../docs/core_catalog/bindings/document.lm2#L138917)
- [`document\xml\xmlNormalizeURIPath`](../../docs/core_catalog/bindings/document.lm2#L139166)
- [`document\xml\xmlPathToURI`](../../docs/core_catalog/bindings/document.lm2#L139269)
- [`document\xml\xmlPrintURI`](../../docs/core_catalog/bindings/document.lm2#L139283)
- [`document\xml\xmlURIEscape`](../../docs/core_catalog/bindings/document.lm2#L139617)
- [`document\xml\xmlURIEscapeStr`](../../docs/core_catalog/bindings/document.lm2#L139618)
- [`document\xml\xmlURIUnescapeString`](../../docs/core_catalog/bindings/document.lm2#L139619)

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)
