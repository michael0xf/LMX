# Document markup

Document markup — the Expat, ezXML, Gumbo, MD4C and yxml libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\markup`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| ezXML | [Help](../../docs/core_catalog/bindings/documents_ezxml.help.lmx) | [Adapters](../../docs/core_catalog/bindings/documents_ezxml.lm3) | Parse XML into trees with borrowed attribute/text strings. |
| Gumbo | [Help](../../docs/core_catalog/bindings/documents_gumbo.help.lmx) | [Adapters](../../docs/core_catalog/bindings/documents_gumbo.lm3) | HTML5 document parsing and bounded string/vector helpers. |
| MD4C | [Help](../../docs/core_catalog/bindings/documents_md4c.help.lmx) | [Adapters](../../docs/core_catalog/bindings/documents_md4c.lm3) | Markdown parsing through synchronous block, span and text callbacks. |
| yxml | [Help](../../docs/core_catalog/bindings/documents_yxml.help.lmx) | [Adapters](../../docs/core_catalog/bindings/documents_yxml.lm3) | Parse XML one byte at a time with caller-owned parser and stack storage. |
| Expat | [Help](../../docs/core_catalog/bindings/xlsxio_expat.help.lmx) | [Adapters](../../docs/core_catalog/bindings/xlsxio_expat.lm3) | Streaming XML parsing with handlers for elements with attributes and character data. |

## Contents

- [Markup parsing](#purpose-parsing)
- [Nodes and traversal](#purpose-nodes)
- [Handlers, text and positions](#purpose-rendering)
- [Extensions, options and resources](#purpose-configuration)

<a id="purpose-parsing"></a>
## Markup parsing

Expat and yxml parse XML, MD4C parses Markdown, and Gumbo parses HTML. Streaming handlers receive events as input arrives; tree-building interfaces return a document object.

| Arguments | Meaning and use |
| --- | --- |
| `parser`, `context`, `options` | The selected library’s parser or parsed document. Options configures Gumbo and is also used when releasing output. |
| `len`, `isFinal`, `s`, `buffer`, `text`, `size`, `buffer_length`, `userdata` | An input-text chunk and byte length; isFinal ends the Expat stream. MD4C delivers HTML output chunks to process_output with userdata. |
| `encoding`, `namespaceSeparator`, `handler`, `memsuite` | Event callbacks and their state, encoding and Expat’s namespace-name separator. Memsuite supplies compatible parser allocators. |

- [`document\markup\XML_ExternalEntityParserCreate`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L829)
- [`document\markup\XML_Parse`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1160)
- [`document\markup\XML_Parse64`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1175)
- [`document\markup\XML_ParseBuffer`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1190)
- [`document\markup\XML_ParseBuffer64`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1204)
- [`document\markup\XML_ParserCreate`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1218)
- [`document\markup\XML_ParserCreateNS`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1230)
- [`document\markup\XML_ParserCreate_MM`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1243)
- [`document\markup\XML_ParserFree`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1257)
- [`document\markup\XML_ParserReset`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1269)
- [`document\markup\XML_ResumeParser`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1282)
- [`document\markup\XML_SetReparseDeferralEnabled`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1717)
- [`document\markup\XML_SetUnparsedEntityDeclHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1822)
- [`document\markup\XML_StopParser`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1861)
- [`document\markup\XML_UseParserAsHandlerArg`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1887)
- [`document\markup\ezxml_parse_fd`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L308)
- [`document\markup\ezxml_parse_file`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L320)
- [`document\markup\ezxml_parse_fp`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L332)
- [`document\markup\ezxml_parse_str`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L344)
- [`document\markup\gumbo_parse`](../../docs/core_catalog/bindings/documents_gumbo.lm3#L167) — Parses a buffer of UTF8 text into an GumboNode parse tree.
- [`document\markup\gumbo_parse_with_options`](../../docs/core_catalog/bindings/documents_gumbo.lm3#L179) — Extended version of gumbo_parse that takes an explicit options structure, buffer, and length.
- [`document\markup\md_parse`](../../docs/core_catalog/bindings/documents_md4c.lm3#L44)
- [`document\markup\yxml_parse`](../../docs/core_catalog/bindings/documents_yxml.lm3#L71)

<a id="example-capi_30bf1b1fd3228f1f"></a>
### Example: `document\markup\md_parse`

Parse the three-byte Markdown heading # H with callbacks that accept every event.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_documents_md4c\capi_30bf1b1fd3228f1f(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `text` | `"# H"` — A readable three-byte Markdown source. |
| `size` | `3` — Source byte length. |
| `parser` | An MD_PARSER with abi_version = 0, flags = 0 and valid synchronous callbacks that return 0 for every event. |
| `userdata` | A live callback collector recording block/span/text events. |

Conditions of this example:

- Register all required callbacks for the entire parse; they may collect events but cannot substitute asynchronous Message for a required immediate C status return.

The example check expects: `0`.

[LMX example](../../docs/core_catalog/bindings/documents_md4c.help.lmx#L63) · [LMX test](../../docs/core_catalog/bindings/documents_md4c.help.lmx#L100)

<a id="purpose-nodes"></a>
## Nodes and traversal

An ezXML tree supports finding or adding child elements. Expat reports attribute declarations to a handler and exposes parser-feature descriptions.

| Arguments | Meaning and use |
| --- | --- |
| `xml`, `parser` | The selected library’s parser or parsed document. Options configures Gumbo and is also used when releasing output. |
| `name`, `off` | An ezXML element/attribute name/value, same-name child index and insertion target; off specifies text position for insertion. |

- [`document\markup\XML_GetFeatureList`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1002)
- [`document\markup\XML_SetAttlistDeclHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1320)
- [`document\markup\ezxml_add_child`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L180)
- [`document\markup\ezxml_child`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L207)

<a id="purpose-rendering"></a>
## Handlers, text and positions

Expat handlers receive parsing events, while position and error queries describe parser state. ezXML reads, modifies and serializes an XML tree; md_html converts Markdown to HTML.

### Event handlers and parser settings

| Arguments | Meaning and use |
| --- | --- |
| `parser` | The selected library’s parser or parsed document. Options configures Gumbo and is also used when releasing output. |
| `handler`, `start`, `end`, `userData`, `encodingHandlerData`, `arg`, `encoding` | Event callbacks and their state, encoding and Expat’s namespace-name separator. Memsuite supplies compatible parser allocators. |
| `property`, `value`, `activationThresholdBytes`, `maximumAmplificationFactor`, `hash_salt`, `entropy`, `parsing`, `do_nst` | A parser property/value, amplification limit, hash salt and DTD/namespace settings. ThresholdBytes counts input bytes. |

- [`document\markup\XML_DefaultCurrent`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L783)
- [`document\markup\XML_SetAllocTrackerActivationThreshold`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1294)
- [`document\markup\XML_SetAllocTrackerMaximumAmplification`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1307)
- [`document\markup\XML_SetBase`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1333)
- [`document\markup\XML_SetBillionLaughsAttackProtectionActivationThreshold`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1346)
- [`document\markup\XML_SetBillionLaughsAttackProtectionMaximumAmplification`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1359)
- [`document\markup\XML_SetCdataSectionHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1372)
- [`document\markup\XML_SetCharacterDataHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1386)
- [`document\markup\XML_SetCommentHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1399)
- [`document\markup\XML_SetDefaultHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1412)
- [`document\markup\XML_SetDefaultHandlerExpand`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1425)
- [`document\markup\XML_SetDoctypeDeclHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1438)
- [`document\markup\XML_SetElementDeclHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1452)
- [`document\markup\XML_SetElementHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1465)
- [`document\markup\XML_SetEncoding`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1479)
- [`document\markup\XML_SetEndCdataSectionHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1492)
- [`document\markup\XML_SetEndDoctypeDeclHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1505)
- [`document\markup\XML_SetEndElementHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1518)
- [`document\markup\XML_SetEndNamespaceDeclHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1531)
- [`document\markup\XML_SetEntityDeclHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1544)
- [`document\markup\XML_SetExternalEntityRefHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1557)
- [`document\markup\XML_SetExternalEntityRefHandlerArg`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1570)
- [`document\markup\XML_SetHashSalt`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1583)
- [`document\markup\XML_SetHashSalt16Bytes`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1596)
- [`document\markup\XML_SetNamespaceDeclHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1609)
- [`document\markup\XML_SetNotStandaloneHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1623)
- [`document\markup\XML_SetNotationDeclHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1636)
- [`document\markup\XML_SetParamEntityParsing`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1649)
- [`document\markup\XML_SetProcessingInstructionHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1662)
- [`document\markup\XML_SetPropertyBool`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1675)
- [`document\markup\XML_SetPropertyDouble`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1689)
- [`document\markup\XML_SetPropertyUInt64`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1703)
- [`document\markup\XML_SetReturnNSTriplet`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1730)
- [`document\markup\XML_SetSkippedEntityHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1743)
- [`document\markup\XML_SetStartCdataSectionHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1756)
- [`document\markup\XML_SetStartDoctypeDeclHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1769)
- [`document\markup\XML_SetStartElementHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1782)
- [`document\markup\XML_SetStartNamespaceDeclHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1795)
- [`document\markup\XML_SetUnknownEncodingHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1808)
- [`document\markup\XML_SetUserData`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1835)
- [`document\markup\XML_SetXmlDeclHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1848)
- [`document\markup\XML_UseForeignDTD`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1874)

### Positions, errors and parse state

| Arguments | Meaning and use |
| --- | --- |
| `parser` | The selected library’s parser or parsed document. Options configures Gumbo and is also used when releasing output. |
| `code`, `status` | An error code to describe as text, or storage for the current XML_ParsingStatus. |

- [`document\markup\XML_ErrorString`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L795)
- [`document\markup\XML_ExpatVersion`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L807)
- [`document\markup\XML_ExpatVersionInfo`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L818)
- [`document\markup\XML_GetCurrentByteCount`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L894)
- [`document\markup\XML_GetCurrentByteCount64`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L906)
- [`document\markup\XML_GetCurrentByteIndex`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L918)
- [`document\markup\XML_GetCurrentByteIndex64`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L930)
- [`document\markup\XML_GetCurrentColumnNumber`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L942)
- [`document\markup\XML_GetCurrentColumnNumber64`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L954)
- [`document\markup\XML_GetCurrentLineNumber`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L966)
- [`document\markup\XML_GetCurrentLineNumber64`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L978)
- [`document\markup\XML_GetErrorCode`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L990)
- [`document\markup\XML_GetParsingStatus`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1053)

<a id="example-capi_34b7ef32abb4b031"></a>
#### Example: `document\markup\XML_GetCurrentLineNumber64`

Parse a three-line XML document and read the final one-based line number.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_xlsxio_expat\capi_34b7ef32abb4b031(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_parser` | A live XML_Parser after a successful complete XML_Parse of <root>, newline, <item/>, newline, </root>, with no trailing newline. |

Conditions of this example:

- Check parsing succeeded and keep the parser live. Use XML_GetCurrentLineNumber64.
- The fixture owns the parser and frees it with XML_ParserFree after the query. Any callbacks complete during the parse.

The example check expects: `3`.

[LMX example](../../docs/core_catalog/bindings/xlsxio_expat.help.lmx#L45) · [LMX test](../../docs/core_catalog/bindings/xlsxio_expat.help.lmx#L62)

### Parser buffers and data

| Arguments | Meaning and use |
| --- | --- |
| `parser` | The selected library’s parser or parsed document. Options configures Gumbo and is also used when releasing output. |
| `size`, `len` | An input-text chunk and byte length; isFinal ends the Expat stream. MD4C delivers HTML output chunks to process_output with userdata. |
| `property`, `value`, `ptr`, `offset`, `model` | Memory/content model allocated by the parser, or a queried property. Offset receives the current input-context position. |

- [`document\markup\XML_FreeContentModel`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L843)
- [`document\markup\XML_GetBase`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L856)
- [`document\markup\XML_GetBuffer`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L868)
- [`document\markup\XML_GetBuffer64`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L881)
- [`document\markup\XML_GetIdAttributeIndex`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1013)
- [`document\markup\XML_GetInputContext`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1025)
- [`document\markup\XML_GetInputContext64`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1039)
- [`document\markup\XML_GetPropertyBool`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1066)
- [`document\markup\XML_GetPropertyDouble`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1080)
- [`document\markup\XML_GetPropertyUInt64`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1094)
- [`document\markup\XML_GetSpecifiedAttributeCount`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1108)
- [`document\markup\XML_MemFree`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1120)
- [`document\markup\XML_MemMalloc`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1133)
- [`document\markup\XML_MemRealloc`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1146)

### Text, names and tree operations

| Arguments | Meaning and use |
| --- | --- |
| `xml`, `x` | The selected library’s parser or parsed document. Options configures Gumbo and is also used when releasing output. |
| `s`, `input`, `input_size`, `userdata`, `process_output` | An input-text chunk and byte length; isFinal ends the Expat stream. MD4C delivers HTML output chunks to process_output with userdata. |
| `name`, `attr`, `value`, `txt`, `idx`, `off`, `dest`, `target` | An ezXML element/attribute name/value, same-name child index and insertion target; off specifies text position for insertion. |

- [`document\markup\ezxml_attr`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L194)
- [`document\markup\ezxml_cut`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L220)
- [`document\markup\ezxml_error`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L232)
- [`document\markup\ezxml_free`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L244)
- [`document\markup\ezxml_get`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L256)
- [`document\markup\ezxml_idx`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L269)
- [`document\markup\ezxml_insert`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L282)
- [`document\markup\ezxml_new`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L296)
- [`document\markup\ezxml_pi`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L357)
- [`document\markup\ezxml_set_attr`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L370)
- [`document\markup\ezxml_set_flag`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L384)
- [`document\markup\ezxml_set_txt`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L397)
- [`document\markup\ezxml_toxml`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L410)
- [`document\markup\md_html`](../../docs/core_catalog/bindings/documents_md4c.lm3#L27)
- [`document\markup\yxml_eof`](../../docs/core_catalog/bindings/documents_yxml.lm3#L45)
- [`document\markup\yxml_init`](../../docs/core_catalog/bindings/documents_yxml.lm3#L57)
- [`document\markup\yxml_symlen`](../../docs/core_catalog/bindings/documents_yxml.lm3#L84)

<a id="example-capi_d40db43917262b03"></a>
#### Example: `document\markup\ezxml_attr`

Look up a missing id attribute on a root element with no attributes or DTD defaults.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_documents_ezxml\capi_d40db43917262b03(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `xml` | A live ezxml root parsed from the exact writable XML buffer <root/>; keep the backing buffer and root alive. |
| `attr` | `"id"` — The absent attribute name. |

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/documents_ezxml.help.lmx#L52) · [LMX test](../../docs/core_catalog/bindings/documents_ezxml.help.lmx#L74)

<a id="example-capi_0a12629201f8dfec"></a>
#### Example: `document\markup\yxml_symlen`

Measure the root element name immediately after parsing <root>.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_documents_yxml\capi_0a12629201f8dfec(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `x` | Live yxml_t initialized with a stack large enough for the document and stopped immediately after YXML_ELEMSTART for <root>. |
| `s` | Exactly x->elem from that parser event, not a separately allocated copy of the name. |

Conditions of this example:

- Do not advance or destroy the parser before measuring this borrowed symbol.

The example check expects: `4`.

[LMX example](../../docs/core_catalog/bindings/documents_yxml.help.lmx#L47) · [LMX test](../../docs/core_catalog/bindings/documents_yxml.help.lmx#L64)

<a id="purpose-configuration"></a>
## Extensions, options and resources

Gumbo distinguishes original tag spelling from normalized names. String slices reference source bytes; release parse output using the options with which it was created.

| Arguments | Meaning and use |
| --- | --- |
| `options`, `output` | The selected library’s parser or parsed document. Options configures Gumbo and is also used when releasing output. |
| `tagname`, `str1`, `str2`, `tag`, `name`, `attrs`, `text`, `length` | A Gumbo tag/attribute name or string range. A vector contains parsed-tree elements; element identifies the item to find. |

- [`document\markup\gumbo_destroy_output`](../../docs/core_catalog/bindings/documents_gumbo.lm3#L117) — Release the memory used for the parse tree & parse errors.
- [`document\markup\gumbo_get_attribute`](../../docs/core_catalog/bindings/documents_gumbo.lm3#L130) — Given a vector of GumboAttributes, look up the one with the specified name and return it, or NULL if no such attribute exists.
- [`document\markup\gumbo_normalize_svg_tagname`](../../docs/core_catalog/bindings/documents_gumbo.lm3#L143) — Fixes the case of SVG elements that are not all lowercase. This is not done at parse time because there's no place to store a mutated tag name. tag_name is an enum (which will be TAG_UNKNOWN for most SVG tags without special handling), while original_tag_name is a pointer into the original buffer.
- [`document\markup\gumbo_normalized_tagname`](../../docs/core_catalog/bindings/documents_gumbo.lm3#L155)
- [`document\markup\gumbo_string_equals`](../../docs/core_catalog/bindings/documents_gumbo.lm3#L193) — Compares two GumboStringPieces, and returns true if they're equal or false otherwise.
- [`document\markup\gumbo_string_equals_ignore_case`](../../docs/core_catalog/bindings/documents_gumbo.lm3#L206) — Compares two GumboStringPieces ignoring case, and returns true if they're equal or false otherwise.
- [`document\markup\gumbo_tag_enum`](../../docs/core_catalog/bindings/documents_gumbo.lm3#L219) — Converts a tag name string (which may be in upper or mixed case) to a tag enum.
- [`document\markup\gumbo_tag_from_original_text`](../../docs/core_catalog/bindings/documents_gumbo.lm3#L231) — Extracts the tag name from the original_text field of an element or token by stripping off </> characters and attributes and adjusting the passed-in GumboStringPiece appropriately.
- [`document\markup\gumbo_tagn_enum`](../../docs/core_catalog/bindings/documents_gumbo.lm3#L243)
- [`document\markup\gumbo_vector_index_of`](../../docs/core_catalog/bindings/documents_gumbo.lm3#L256)

<a id="example-capi_cafcbfab56552dae"></a>
### Example: `document\markup\gumbo_string_equals`

Compare two separately owned three-byte slices containing abc.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_documents_gumbo\capi_cafcbfab56552dae(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `str1` | A GumboStringPiece with length 3 and readable bytes abc. |
| `str2` | A second GumboStringPiece with length 3 and readable bytes abc at a different allocation. |

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/documents_gumbo.help.lmx#L46) · [LMX test](../../docs/core_catalog/bindings/documents_gumbo.help.lmx#L63)

[All operator groups](../operators.en.md)
