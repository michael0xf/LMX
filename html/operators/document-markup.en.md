# Document markup

Document markup — the Expat, ezXML, Gumbo, MD4C and yxml libraries.

[All operator groups](../operators.en.md)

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

- `document\markup\XML_ExternalEntityParserCreate`
- `document\markup\XML_Parse`
- `document\markup\XML_Parse64`
- `document\markup\XML_ParseBuffer`
- `document\markup\XML_ParseBuffer64`
- `document\markup\XML_ParserCreate`
- `document\markup\XML_ParserCreateNS`
- `document\markup\XML_ParserCreate_MM`
- `document\markup\XML_ParserFree`
- `document\markup\XML_ParserReset`
- `document\markup\XML_ResumeParser`
- `document\markup\XML_SetReparseDeferralEnabled`
- `document\markup\XML_SetUnparsedEntityDeclHandler`
- `document\markup\XML_StopParser`
- `document\markup\XML_UseParserAsHandlerArg`
- `document\markup\ezxml_parse_fd`
- `document\markup\ezxml_parse_file`
- `document\markup\ezxml_parse_fp`
- `document\markup\ezxml_parse_str`
- `document\markup\gumbo_parse` — Parses a buffer of UTF8 text into an GumboNode parse tree.
- `document\markup\gumbo_parse_with_options` — Extended version of gumbo_parse that takes an explicit options structure, buffer, and length.
- `document\markup\md_parse`
- `document\markup\yxml_parse`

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

- `document\markup\XML_GetFeatureList`
- `document\markup\XML_SetAttlistDeclHandler`
- `document\markup\ezxml_add_child`
- `document\markup\ezxml_child`

<a id="purpose-rendering"></a>
## Handlers, text and positions

Expat handlers receive parsing events, while position and error queries describe parser state. ezXML reads, modifies and serializes an XML tree; md_html converts Markdown to HTML.

### Event handlers and parser settings

- `document\markup\XML_DefaultCurrent`
- `document\markup\XML_SetAllocTrackerActivationThreshold`
- `document\markup\XML_SetAllocTrackerMaximumAmplification`
- `document\markup\XML_SetBase`
- `document\markup\XML_SetBillionLaughsAttackProtectionActivationThreshold`
- `document\markup\XML_SetBillionLaughsAttackProtectionMaximumAmplification`
- `document\markup\XML_SetCdataSectionHandler`
- `document\markup\XML_SetCharacterDataHandler`
- `document\markup\XML_SetCommentHandler`
- `document\markup\XML_SetDefaultHandler`
- `document\markup\XML_SetDefaultHandlerExpand`
- `document\markup\XML_SetDoctypeDeclHandler`
- `document\markup\XML_SetElementDeclHandler`
- `document\markup\XML_SetElementHandler`
- `document\markup\XML_SetEncoding`
- `document\markup\XML_SetEndCdataSectionHandler`
- `document\markup\XML_SetEndDoctypeDeclHandler`
- `document\markup\XML_SetEndElementHandler`
- `document\markup\XML_SetEndNamespaceDeclHandler`
- `document\markup\XML_SetEntityDeclHandler`
- `document\markup\XML_SetExternalEntityRefHandler`
- `document\markup\XML_SetExternalEntityRefHandlerArg`
- `document\markup\XML_SetHashSalt`
- `document\markup\XML_SetHashSalt16Bytes`
- `document\markup\XML_SetNamespaceDeclHandler`
- `document\markup\XML_SetNotStandaloneHandler`
- `document\markup\XML_SetNotationDeclHandler`
- `document\markup\XML_SetParamEntityParsing`
- `document\markup\XML_SetProcessingInstructionHandler`
- `document\markup\XML_SetPropertyBool`
- `document\markup\XML_SetPropertyDouble`
- `document\markup\XML_SetPropertyUInt64`
- `document\markup\XML_SetReturnNSTriplet`
- `document\markup\XML_SetSkippedEntityHandler`
- `document\markup\XML_SetStartCdataSectionHandler`
- `document\markup\XML_SetStartDoctypeDeclHandler`
- `document\markup\XML_SetStartElementHandler`
- `document\markup\XML_SetStartNamespaceDeclHandler`
- `document\markup\XML_SetUnknownEncodingHandler`
- `document\markup\XML_SetUserData`
- `document\markup\XML_SetXmlDeclHandler`
- `document\markup\XML_UseForeignDTD`

### Positions, errors and parse state

- `document\markup\XML_ErrorString`
- `document\markup\XML_ExpatVersion`
- `document\markup\XML_ExpatVersionInfo`
- `document\markup\XML_GetCurrentByteCount`
- `document\markup\XML_GetCurrentByteCount64`
- `document\markup\XML_GetCurrentByteIndex`
- `document\markup\XML_GetCurrentByteIndex64`
- `document\markup\XML_GetCurrentColumnNumber`
- `document\markup\XML_GetCurrentColumnNumber64`
- `document\markup\XML_GetCurrentLineNumber`
- `document\markup\XML_GetCurrentLineNumber64`
- `document\markup\XML_GetErrorCode`
- `document\markup\XML_GetParsingStatus`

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

- `document\markup\XML_FreeContentModel`
- `document\markup\XML_GetBase`
- `document\markup\XML_GetBuffer`
- `document\markup\XML_GetBuffer64`
- `document\markup\XML_GetIdAttributeIndex`
- `document\markup\XML_GetInputContext`
- `document\markup\XML_GetInputContext64`
- `document\markup\XML_GetPropertyBool`
- `document\markup\XML_GetPropertyDouble`
- `document\markup\XML_GetPropertyUInt64`
- `document\markup\XML_GetSpecifiedAttributeCount`
- `document\markup\XML_MemFree`
- `document\markup\XML_MemMalloc`
- `document\markup\XML_MemRealloc`

### Text, names and tree operations

- `document\markup\ezxml_attr`
- `document\markup\ezxml_cut`
- `document\markup\ezxml_error`
- `document\markup\ezxml_free`
- `document\markup\ezxml_get`
- `document\markup\ezxml_idx`
- `document\markup\ezxml_insert`
- `document\markup\ezxml_new`
- `document\markup\ezxml_pi`
- `document\markup\ezxml_set_attr`
- `document\markup\ezxml_set_flag`
- `document\markup\ezxml_set_txt`
- `document\markup\ezxml_toxml`
- `document\markup\md_html`
- `document\markup\yxml_eof`
- `document\markup\yxml_init`
- `document\markup\yxml_symlen`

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

- `document\markup\gumbo_destroy_output` — Release the memory used for the parse tree & parse errors.
- `document\markup\gumbo_get_attribute` — Given a vector of GumboAttributes, look up the one with the specified name and return it, or NULL if no such attribute exists.
- `document\markup\gumbo_normalize_svg_tagname` — Fixes the case of SVG elements that are not all lowercase. This is not done at parse time because there's no place to store a mutated tag name. tag_name is an enum (which will be TAG_UNKNOWN for most SVG tags without special handling), while original_tag_name is a pointer into the original buffer.
- `document\markup\gumbo_normalized_tagname`
- `document\markup\gumbo_string_equals` — Compares two GumboStringPieces, and returns true if they're equal or false otherwise.
- `document\markup\gumbo_string_equals_ignore_case` — Compares two GumboStringPieces ignoring case, and returns true if they're equal or false otherwise.
- `document\markup\gumbo_tag_enum` — Converts a tag name string (which may be in upper or mixed case) to a tag enum.
- `document\markup\gumbo_tag_from_original_text` — Extracts the tag name from the original_text field of an element or token by stripping off </> characters and attributes and adjusting the passed-in GumboStringPiece appropriately.
- `document\markup\gumbo_tagn_enum`
- `document\markup\gumbo_vector_index_of`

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
