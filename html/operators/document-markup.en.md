# Document markup

Document markup — the Expat, ezXML, Gumbo, MD4C and yxml libraries.

[All operator groups](../operators.en.md)

Group: `document\markup`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| ezXML | [Help](../../docs/core_catalog/bindings/documents_ezxml.help.lmx) | [Adapters](../../docs/core_catalog/bindings/documents_ezxml.lm3) | [Catalog](../../docs/core_catalog/catalog/documents_ezxml.lmx) |
| Gumbo | [Help](../../docs/core_catalog/bindings/documents_gumbo.help.lmx) | [Adapters](../../docs/core_catalog/bindings/documents_gumbo.lm3) | [Catalog](../../docs/core_catalog/catalog/documents_gumbo.lmx) |
| MD4C | [Help](../../docs/core_catalog/bindings/documents_md4c.help.lmx) | [Adapters](../../docs/core_catalog/bindings/documents_md4c.lm3) | [Catalog](../../docs/core_catalog/catalog/documents_md4c.lmx) |
| yxml | [Help](../../docs/core_catalog/bindings/documents_yxml.help.lmx) | [Adapters](../../docs/core_catalog/bindings/documents_yxml.lm3) | [Catalog](../../docs/core_catalog/catalog/documents_yxml.lmx) |
| Expat | [Help](../../docs/core_catalog/bindings/xlsxio_expat.help.lmx) | [Adapters](../../docs/core_catalog/bindings/xlsxio_expat.lm3) | [Catalog](../../docs/core_catalog/catalog/xlsxio_expat.lmx) |

## Contents

- [Markup parsing](#purpose-parsing)
- [Nodes and traversal](#purpose-nodes)
- [Construction and rendering](#purpose-rendering)
- [Extensions, options and resources](#purpose-configuration)

<a id="purpose-parsing"></a>
## Markup parsing

- [`document\markup\XML_ExternalEntityParserCreate`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L70)
- [`document\markup\XML_Parse`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L103)
- [`document\markup\XML_Parse64`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L104)
- [`document\markup\XML_ParseBuffer`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L105)
- [`document\markup\XML_ParseBuffer64`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L106)
- [`document\markup\XML_ParserCreate`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L107)
- [`document\markup\XML_ParserCreateNS`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L108)
- [`document\markup\XML_ParserCreate_MM`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L109)
- [`document\markup\XML_ParserFree`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L110)
- [`document\markup\XML_ParserReset`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L111)
- [`document\markup\XML_ResumeParser`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L113)
- [`document\markup\XML_SetReparseDeferralEnabled`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L146)
- [`document\markup\XML_SetUnparsedEntityDeclHandler`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L154)
- [`document\markup\XML_StopParser`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L162)
- [`document\markup\XML_UseParserAsHandlerArg`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L166)
- [`document\markup\ezxml_parse_fd`](../../docs/core_catalog/catalog/documents_ezxml.lmx#L56)
- [`document\markup\ezxml_parse_file`](../../docs/core_catalog/catalog/documents_ezxml.lmx#L57)
- [`document\markup\ezxml_parse_fp`](../../docs/core_catalog/catalog/documents_ezxml.lmx#L58)
- [`document\markup\ezxml_parse_str`](../../docs/core_catalog/catalog/documents_ezxml.lmx#L59)
- [`document\markup\gumbo_parse`](../../docs/core_catalog/catalog/documents_gumbo.lmx#L47) — Parses a buffer of UTF8 text into an GumboNode parse tree.
- [`document\markup\gumbo_parse_with_options`](../../docs/core_catalog/catalog/documents_gumbo.lmx#L48) — Extended version of gumbo_parse that takes an explicit options structure, buffer, and length.
- [`document\markup\md_parse`](../../docs/core_catalog/catalog/documents_md4c.lmx#L47)
- [`document\markup\yxml_parse`](../../docs/core_catalog/catalog/documents_yxml.lmx#L43)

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

[Example and result check](../../docs/core_catalog/bindings/documents_md4c.help.lmx)

<a id="purpose-nodes"></a>
## Nodes and traversal

- [`document\markup\XML_GetFeatureList`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L88)
- [`document\markup\XML_SetAttlistDeclHandler`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L116)
- [`document\markup\ezxml_add_child`](../../docs/core_catalog/catalog/documents_ezxml.lmx#L41)
- [`document\markup\ezxml_child`](../../docs/core_catalog/catalog/documents_ezxml.lmx#L44)

<a id="purpose-rendering"></a>
## Construction and rendering

- [`document\markup\XML_DefaultCurrent`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L59)
- [`document\markup\XML_ErrorString`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L67)
- [`document\markup\XML_ExpatVersion`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L68)
- [`document\markup\XML_ExpatVersionInfo`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L69)
- [`document\markup\XML_FreeContentModel`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L72)
- [`document\markup\XML_GetBase`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L73)
- [`document\markup\XML_GetBuffer`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L74)
- [`document\markup\XML_GetBuffer64`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L75)
- [`document\markup\XML_GetCurrentByteCount`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L76)
- [`document\markup\XML_GetCurrentByteCount64`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L77)
- [`document\markup\XML_GetCurrentByteIndex`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L78)
- [`document\markup\XML_GetCurrentByteIndex64`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L79)
- [`document\markup\XML_GetCurrentColumnNumber`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L80)
- [`document\markup\XML_GetCurrentColumnNumber64`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L81)
- [`document\markup\XML_GetCurrentLineNumber`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L82)
- [`document\markup\XML_GetCurrentLineNumber64`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L83)
- [`document\markup\XML_GetErrorCode`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L85)
- [`document\markup\XML_GetIdAttributeIndex`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L89)
- [`document\markup\XML_GetInputContext`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L90)
- [`document\markup\XML_GetInputContext64`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L91)
- [`document\markup\XML_GetParsingStatus`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L92)
- [`document\markup\XML_GetPropertyBool`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L93)
- [`document\markup\XML_GetPropertyDouble`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L94)
- [`document\markup\XML_GetPropertyUInt64`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L95)
- [`document\markup\XML_GetSpecifiedAttributeCount`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L96)
- [`document\markup\XML_MemFree`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L98)
- [`document\markup\XML_MemMalloc`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L99)
- [`document\markup\XML_MemRealloc`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L100)
- [`document\markup\XML_SetAllocTrackerActivationThreshold`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L114)
- [`document\markup\XML_SetAllocTrackerMaximumAmplification`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L115)
- [`document\markup\XML_SetBase`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L117)
- [`document\markup\XML_SetBillionLaughsAttackProtectionActivationThreshold`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L118)
- [`document\markup\XML_SetBillionLaughsAttackProtectionMaximumAmplification`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L119)
- [`document\markup\XML_SetCdataSectionHandler`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L120)
- [`document\markup\XML_SetCharacterDataHandler`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L121)
- [`document\markup\XML_SetCommentHandler`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L122)
- [`document\markup\XML_SetDefaultHandler`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L123)
- [`document\markup\XML_SetDefaultHandlerExpand`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L124)
- [`document\markup\XML_SetDoctypeDeclHandler`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L125)
- [`document\markup\XML_SetElementDeclHandler`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L126)
- [`document\markup\XML_SetElementHandler`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L127)
- [`document\markup\XML_SetEncoding`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L128)
- [`document\markup\XML_SetEndCdataSectionHandler`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L129)
- [`document\markup\XML_SetEndDoctypeDeclHandler`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L130)
- [`document\markup\XML_SetEndElementHandler`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L131)
- [`document\markup\XML_SetEndNamespaceDeclHandler`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L132)
- [`document\markup\XML_SetEntityDeclHandler`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L133)
- [`document\markup\XML_SetExternalEntityRefHandler`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L134)
- [`document\markup\XML_SetExternalEntityRefHandlerArg`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L135)
- [`document\markup\XML_SetHashSalt`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L136)
- [`document\markup\XML_SetHashSalt16Bytes`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L137)
- [`document\markup\XML_SetNamespaceDeclHandler`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L138)
- [`document\markup\XML_SetNotStandaloneHandler`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L139)
- [`document\markup\XML_SetNotationDeclHandler`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L140)
- [`document\markup\XML_SetParamEntityParsing`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L141)
- [`document\markup\XML_SetProcessingInstructionHandler`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L142)
- [`document\markup\XML_SetPropertyBool`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L143)
- [`document\markup\XML_SetPropertyDouble`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L144)
- [`document\markup\XML_SetPropertyUInt64`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L145)
- [`document\markup\XML_SetReturnNSTriplet`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L147)
- [`document\markup\XML_SetSkippedEntityHandler`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L148)
- [`document\markup\XML_SetStartCdataSectionHandler`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L149)
- [`document\markup\XML_SetStartDoctypeDeclHandler`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L150)
- [`document\markup\XML_SetStartElementHandler`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L151)
- [`document\markup\XML_SetStartNamespaceDeclHandler`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L152)
- [`document\markup\XML_SetUnknownEncodingHandler`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L153)
- [`document\markup\XML_SetUserData`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L155)
- [`document\markup\XML_SetXmlDeclHandler`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L156)
- [`document\markup\XML_UseForeignDTD`](../../docs/core_catalog/catalog/xlsxio_expat.lmx#L165)
- [`document\markup\ezxml_attr`](../../docs/core_catalog/catalog/documents_ezxml.lmx#L43)
- [`document\markup\ezxml_cut`](../../docs/core_catalog/catalog/documents_ezxml.lmx#L45)
- [`document\markup\ezxml_error`](../../docs/core_catalog/catalog/documents_ezxml.lmx#L46)
- [`document\markup\ezxml_free`](../../docs/core_catalog/catalog/documents_ezxml.lmx#L47)
- [`document\markup\ezxml_get`](../../docs/core_catalog/catalog/documents_ezxml.lmx#L48)
- [`document\markup\ezxml_idx`](../../docs/core_catalog/catalog/documents_ezxml.lmx#L49)
- [`document\markup\ezxml_insert`](../../docs/core_catalog/catalog/documents_ezxml.lmx#L50)
- [`document\markup\ezxml_new`](../../docs/core_catalog/catalog/documents_ezxml.lmx#L53)
- [`document\markup\ezxml_pi`](../../docs/core_catalog/catalog/documents_ezxml.lmx#L60)
- [`document\markup\ezxml_set_attr`](../../docs/core_catalog/catalog/documents_ezxml.lmx#L62)
- [`document\markup\ezxml_set_flag`](../../docs/core_catalog/catalog/documents_ezxml.lmx#L64)
- [`document\markup\ezxml_set_txt`](../../docs/core_catalog/catalog/documents_ezxml.lmx#L65)
- [`document\markup\ezxml_toxml`](../../docs/core_catalog/catalog/documents_ezxml.lmx#L67)
- [`document\markup\md_html`](../../docs/core_catalog/catalog/documents_md4c.lmx#L46)
- [`document\markup\yxml_eof`](../../docs/core_catalog/catalog/documents_yxml.lmx#L41)
- [`document\markup\yxml_init`](../../docs/core_catalog/catalog/documents_yxml.lmx#L42)
- [`document\markup\yxml_symlen`](../../docs/core_catalog/catalog/documents_yxml.lmx#L44)

<a id="example-capi_d40db43917262b03"></a>
### Example: `document\markup\ezxml_attr`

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

[Example and result check](../../docs/core_catalog/bindings/documents_ezxml.help.lmx)

<a id="example-capi_0a12629201f8dfec"></a>
### Example: `document\markup\yxml_symlen`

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

[Example and result check](../../docs/core_catalog/bindings/documents_yxml.help.lmx)

<a id="example-capi_34b7ef32abb4b031"></a>
### Example: `document\markup\XML_GetCurrentLineNumber64`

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

[Example and result check](../../docs/core_catalog/bindings/xlsxio_expat.help.lmx)

<a id="purpose-configuration"></a>
## Extensions, options and resources

- [`document\markup\gumbo_destroy_output`](../../docs/core_catalog/catalog/documents_gumbo.lmx#L43) — Release the memory used for the parse tree & parse errors.
- [`document\markup\gumbo_get_attribute`](../../docs/core_catalog/catalog/documents_gumbo.lmx#L44) — Given a vector of GumboAttributes, look up the one with the specified name and return it, or NULL if no such attribute exists.
- [`document\markup\gumbo_normalize_svg_tagname`](../../docs/core_catalog/catalog/documents_gumbo.lmx#L45) — Fixes the case of SVG elements that are not all lowercase. This is not done at parse time because there's no place to store a mutated tag name. tag_name is an enum (which will be TAG_UNKNOWN for most SVG tags without special handling), while original_tag_name is a pointer into the original buffer.
- [`document\markup\gumbo_normalized_tagname`](../../docs/core_catalog/catalog/documents_gumbo.lmx#L46)
- [`document\markup\gumbo_string_equals`](../../docs/core_catalog/catalog/documents_gumbo.lmx#L49) — Compares two GumboStringPieces, and returns true if they're equal or false otherwise.
- [`document\markup\gumbo_string_equals_ignore_case`](../../docs/core_catalog/catalog/documents_gumbo.lmx#L50) — Compares two GumboStringPieces ignoring case, and returns true if they're equal or false otherwise.
- [`document\markup\gumbo_tag_enum`](../../docs/core_catalog/catalog/documents_gumbo.lmx#L51) — Converts a tag name string (which may be in upper or mixed case) to a tag enum.
- [`document\markup\gumbo_tag_from_original_text`](../../docs/core_catalog/catalog/documents_gumbo.lmx#L52) — Extracts the tag name from the original_text field of an element or token by stripping off </> characters and attributes and adjusting the passed-in GumboStringPiece appropriately.
- [`document\markup\gumbo_tagn_enum`](../../docs/core_catalog/catalog/documents_gumbo.lmx#L53)
- [`document\markup\gumbo_vector_index_of`](../../docs/core_catalog/catalog/documents_gumbo.lmx#L54)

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

[Example and result check](../../docs/core_catalog/bindings/documents_gumbo.help.lmx)

[All operator groups](../operators.en.md)
