# Document markup

Document markup — the Expat, ezXML, Gumbo, MD4C and yxml libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\markup`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| ezXML | [Help](../../docs/core_catalog/bindings/documents_ezxml.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L73551) | Parse XML into trees with borrowed attribute/text strings. |
| Gumbo | [Help](../../docs/core_catalog/bindings/documents_gumbo.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L73924) | HTML5 document parsing and bounded string/vector helpers. |
| MD4C | [Help](../../docs/core_catalog/bindings/documents_md4c.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L74156) | Markdown parsing through synchronous block, span and text callbacks. |
| yxml | [Help](../../docs/core_catalog/bindings/documents_yxml.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L74209) | Parse XML one byte at a time with caller-owned parser and stack storage. |
| Expat | [Help](../../docs/core_catalog/bindings/xlsxio_expat.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L72082) | Streaming XML parsing with handlers for elements with attributes and character data. |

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

- [`document\markup\XML_ExternalEntityParserCreate`](../../docs/core_catalog/bindings/document.lm2#L72514)
- [`document\markup\XML_Parse`](../../docs/core_catalog/bindings/document.lm2#L72501)
- [`document\markup\XML_Parse64`](../../docs/core_catalog/bindings/document.lm2#L72558)
- [`document\markup\XML_ParseBuffer`](../../docs/core_catalog/bindings/document.lm2#L72130)
- [`document\markup\XML_ParseBuffer64`](../../docs/core_catalog/bindings/document.lm2#L72594)
- [`document\markup\XML_ParserCreate`](../../docs/core_catalog/bindings/document.lm2#L72797)
- [`document\markup\XML_ParserCreateNS`](../../docs/core_catalog/bindings/document.lm2#L72669)
- [`document\markup\XML_ParserCreate_MM`](../../docs/core_catalog/bindings/document.lm2#L72809)
- [`document\markup\XML_ParserFree`](../../docs/core_catalog/bindings/document.lm2#L72776)
- [`document\markup\XML_ParserReset`](../../docs/core_catalog/bindings/document.lm2#L72438)
- [`document\markup\XML_ResumeParser`](../../docs/core_catalog/bindings/document.lm2#L72781)
- [`document\markup\XML_SetReparseDeferralEnabled`](../../docs/core_catalog/bindings/document.lm2#L72606)
- [`document\markup\XML_SetUnparsedEntityDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L72245)
- [`document\markup\XML_StopParser`](../../docs/core_catalog/bindings/document.lm2#L72617)
- [`document\markup\XML_UseParserAsHandlerArg`](../../docs/core_catalog/bindings/document.lm2#L72786)
- [`document\markup\ezxml_parse_fd`](../../docs/core_catalog/bindings/document.lm2#L73557)
- [`document\markup\ezxml_parse_file`](../../docs/core_catalog/bindings/document.lm2#L73726)
- [`document\markup\ezxml_parse_fp`](../../docs/core_catalog/bindings/document.lm2#L73736)
- [`document\markup\ezxml_parse_str`](../../docs/core_catalog/bindings/document.lm2#L73689)
- [`document\markup\gumbo_parse`](../../docs/core_catalog/bindings/document.lm2#L73977) — Parses a buffer of UTF8 text into an GumboNode parse tree.
- [`document\markup\gumbo_parse_with_options`](../../docs/core_catalog/bindings/document.lm2#L73932) — Extended version of gumbo_parse that takes an explicit options structure, buffer, and length.
- [`document\markup\md_parse`](../../docs/core_catalog/bindings/document.lm2#L74181)
- [`document\markup\yxml_parse`](../../docs/core_catalog/bindings/document.lm2#L74216)

<a id="example-capi_30bf1b1fd3228f1f"></a>
### Example: `document\markup\md_parse`

Parse the three-byte Markdown heading # H with callbacks that accept every event.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\markup\md4c\prepared\md_parse(request := activeRequest)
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

[LMX example](../../docs/core_catalog/bindings/documents_md4c.help.lmx#L65) · [LMX test](../../docs/core_catalog/bindings/documents_md4c.help.lmx#L101)

<a id="purpose-nodes"></a>
## Nodes and traversal

An ezXML tree supports finding or adding child elements. Expat reports attribute declarations to a handler and exposes parser-feature descriptions.

| Arguments | Meaning and use |
| --- | --- |
| `xml`, `parser` | The selected library’s parser or parsed document. Options configures Gumbo and is also used when releasing output. |
| `name`, `off` | An ezXML element/attribute name/value, same-name child index and insertion target; off specifies text position for insertion. |

- [`document\markup\XML_GetFeatureList`](../../docs/core_catalog/bindings/document.lm2#L72689)
- [`document\markup\XML_SetAttlistDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L72142)
- [`document\markup\ezxml_add_child`](../../docs/core_catalog/bindings/document.lm2#L73665)
- [`document\markup\ezxml_child`](../../docs/core_catalog/bindings/document.lm2#L73617)

<a id="purpose-rendering"></a>
## Handlers, text and positions

Expat handlers receive parsing events, while position and error queries describe parser state. ezXML reads, modifies and serializes an XML tree; md_html converts Markdown to HTML.

### Event handlers and parser settings

| Arguments | Meaning and use |
| --- | --- |
| `parser` | The selected library’s parser or parsed document. Options configures Gumbo and is also used when releasing output. |
| `handler`, `start`, `end`, `userData`, `encodingHandlerData`, `arg`, `encoding` | Event callbacks and their state, encoding and Expat’s namespace-name separator. Memsuite supplies compatible parser allocators. |
| `property`, `value`, `activationThresholdBytes`, `maximumAmplificationFactor`, `hash_salt`, `entropy`, `parsing`, `do_nst` | A parser property/value, amplification limit, hash salt and DTD/namespace settings. ThresholdBytes counts input bytes. |

- [`document\markup\XML_DefaultCurrent`](../../docs/core_catalog/bindings/document.lm2#L72711)
- [`document\markup\XML_SetAllocTrackerActivationThreshold`](../../docs/core_catalog/bindings/document.lm2#L72640)
- [`document\markup\XML_SetAllocTrackerMaximumAmplification`](../../docs/core_catalog/bindings/document.lm2#L72089)
- [`document\markup\XML_SetBase`](../../docs/core_catalog/bindings/document.lm2#L72427)
- [`document\markup\XML_SetBillionLaughsAttackProtectionActivationThreshold`](../../docs/core_catalog/bindings/document.lm2#L72645)
- [`document\markup\XML_SetBillionLaughsAttackProtectionMaximumAmplification`](../../docs/core_catalog/bindings/document.lm2#L72094)
- [`document\markup\XML_SetCdataSectionHandler`](../../docs/core_catalog/bindings/document.lm2#L72290)
- [`document\markup\XML_SetCharacterDataHandler`](../../docs/core_catalog/bindings/document.lm2#L72185)
- [`document\markup\XML_SetCommentHandler`](../../docs/core_catalog/bindings/document.lm2#L72190)
- [`document\markup\XML_SetDefaultHandler`](../../docs/core_catalog/bindings/document.lm2#L72195)
- [`document\markup\XML_SetDefaultHandlerExpand`](../../docs/core_catalog/bindings/document.lm2#L72200)
- [`document\markup\XML_SetDoctypeDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L72295)
- [`document\markup\XML_SetElementDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L72153)
- [`document\markup\XML_SetElementHandler`](../../docs/core_catalog/bindings/document.lm2#L72300)
- [`document\markup\XML_SetEncoding`](../../docs/core_catalog/bindings/document.lm2#L72443)
- [`document\markup\XML_SetEndCdataSectionHandler`](../../docs/core_catalog/bindings/document.lm2#L72164)
- [`document\markup\XML_SetEndDoctypeDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L72169)
- [`document\markup\XML_SetEndElementHandler`](../../docs/core_catalog/bindings/document.lm2#L72205)
- [`document\markup\XML_SetEndNamespaceDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L72174)
- [`document\markup\XML_SetEntityDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L72210)
- [`document\markup\XML_SetExternalEntityRefHandler`](../../docs/core_catalog/bindings/document.lm2#L72215)
- [`document\markup\XML_SetExternalEntityRefHandlerArg`](../../docs/core_catalog/bindings/document.lm2#L72416)
- [`document\markup\XML_SetHashSalt`](../../docs/core_catalog/bindings/document.lm2#L72657)
- [`document\markup\XML_SetHashSalt16Bytes`](../../docs/core_catalog/bindings/document.lm2#L72404)
- [`document\markup\XML_SetNamespaceDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L72305)
- [`document\markup\XML_SetNotStandaloneHandler`](../../docs/core_catalog/bindings/document.lm2#L72220)
- [`document\markup\XML_SetNotationDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L72225)
- [`document\markup\XML_SetParamEntityParsing`](../../docs/core_catalog/bindings/document.lm2#L72330)
- [`document\markup\XML_SetProcessingInstructionHandler`](../../docs/core_catalog/bindings/document.lm2#L72230)
- [`document\markup\XML_SetPropertyBool`](../../docs/core_catalog/bindings/document.lm2#L72392)
- [`document\markup\XML_SetPropertyDouble`](../../docs/core_catalog/bindings/document.lm2#L72343)
- [`document\markup\XML_SetPropertyUInt64`](../../docs/core_catalog/bindings/document.lm2#L72379)
- [`document\markup\XML_SetReturnNSTriplet`](../../docs/core_catalog/bindings/document.lm2#L72106)
- [`document\markup\XML_SetSkippedEntityHandler`](../../docs/core_catalog/bindings/document.lm2#L72235)
- [`document\markup\XML_SetStartCdataSectionHandler`](../../docs/core_catalog/bindings/document.lm2#L72256)
- [`document\markup\XML_SetStartDoctypeDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L72261)
- [`document\markup\XML_SetStartElementHandler`](../../docs/core_catalog/bindings/document.lm2#L72240)
- [`document\markup\XML_SetStartNamespaceDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L72266)
- [`document\markup\XML_SetUnknownEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L72318)
- [`document\markup\XML_SetUserData`](../../docs/core_catalog/bindings/document.lm2#L72487)
- [`document\markup\XML_SetXmlDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L72277)
- [`document\markup\XML_UseForeignDTD`](../../docs/core_catalog/bindings/document.lm2#L72628)

### Positions, errors and parse state

| Arguments | Meaning and use |
| --- | --- |
| `parser` | The selected library’s parser or parsed document. Options configures Gumbo and is also used when releasing output. |
| `code`, `status` | An error code to describe as text, or storage for the current XML_ParsingStatus. |

- [`document\markup\XML_ErrorString`](../../docs/core_catalog/bindings/document.lm2#L72700)
- [`document\markup\XML_ExpatVersion`](../../docs/core_catalog/bindings/document.lm2#L72679)
- [`document\markup\XML_ExpatVersionInfo`](../../docs/core_catalog/bindings/document.lm2#L72684)
- [`document\markup\XML_GetCurrentByteCount`](../../docs/core_catalog/bindings/document.lm2#L72721)
- [`document\markup\XML_GetCurrentByteCount64`](../../docs/core_catalog/bindings/document.lm2#L72726)
- [`document\markup\XML_GetCurrentByteIndex`](../../docs/core_catalog/bindings/document.lm2#L72731)
- [`document\markup\XML_GetCurrentByteIndex64`](../../docs/core_catalog/bindings/document.lm2#L72736)
- [`document\markup\XML_GetCurrentColumnNumber`](../../docs/core_catalog/bindings/document.lm2#L72741)
- [`document\markup\XML_GetCurrentColumnNumber64`](../../docs/core_catalog/bindings/document.lm2#L72746)
- [`document\markup\XML_GetCurrentLineNumber`](../../docs/core_catalog/bindings/document.lm2#L72751)
- [`document\markup\XML_GetCurrentLineNumber64`](../../docs/core_catalog/bindings/document.lm2#L72756)
- [`document\markup\XML_GetErrorCode`](../../docs/core_catalog/bindings/document.lm2#L72761)
- [`document\markup\XML_GetParsingStatus`](../../docs/core_catalog/bindings/document.lm2#L72476)

<a id="example-capi_34b7ef32abb4b031"></a>
#### Example: `document\markup\XML_GetCurrentLineNumber64`

Parse a three-line XML document and read the final one-based line number.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\markup\expat\prepared\XML_GetCurrentLineNumber64(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_parser` | A live XML_Parser after a successful complete XML_Parse of <root>, newline, <item/>, newline, </root>, with no trailing newline. |

Conditions of this example:

- Check parsing succeeded and keep the parser live. Use XML_GetCurrentLineNumber64.
- The fixture owns the parser and frees it with XML_ParserFree after the query. Any callbacks complete during the parse.

The example check expects: `3`.

[LMX example](../../docs/core_catalog/bindings/xlsxio_expat.help.lmx#L47) · [LMX test](../../docs/core_catalog/bindings/xlsxio_expat.help.lmx#L63)

### Parser buffers and data

| Arguments | Meaning and use |
| --- | --- |
| `parser` | The selected library’s parser or parsed document. Options configures Gumbo and is also used when releasing output. |
| `size`, `len` | An input-text chunk and byte length; isFinal ends the Expat stream. MD4C delivers HTML output chunks to process_output with userdata. |
| `property`, `value`, `ptr`, `offset`, `model` | Memory/content model allocated by the parser, or a queried property. Offset receives the current input-context position. |

- [`document\markup\XML_FreeContentModel`](../../docs/core_catalog/bindings/document.lm2#L72454)
- [`document\markup\XML_GetBase`](../../docs/core_catalog/bindings/document.lm2#L72716)
- [`document\markup\XML_GetBuffer`](../../docs/core_catalog/bindings/document.lm2#L72117)
- [`document\markup\XML_GetBuffer64`](../../docs/core_catalog/bindings/document.lm2#L72570)
- [`document\markup\XML_GetIdAttributeIndex`](../../docs/core_catalog/bindings/document.lm2#L72766)
- [`document\markup\XML_GetInputContext`](../../docs/core_catalog/bindings/document.lm2#L72526)
- [`document\markup\XML_GetInputContext64`](../../docs/core_catalog/bindings/document.lm2#L72531)
- [`document\markup\XML_GetPropertyBool`](../../docs/core_catalog/bindings/document.lm2#L72356)
- [`document\markup\XML_GetPropertyDouble`](../../docs/core_catalog/bindings/document.lm2#L72361)
- [`document\markup\XML_GetPropertyUInt64`](../../docs/core_catalog/bindings/document.lm2#L72366)
- [`document\markup\XML_GetSpecifiedAttributeCount`](../../docs/core_catalog/bindings/document.lm2#L72771)
- [`document\markup\XML_MemFree`](../../docs/core_catalog/bindings/document.lm2#L72465)
- [`document\markup\XML_MemMalloc`](../../docs/core_catalog/bindings/document.lm2#L72581)
- [`document\markup\XML_MemRealloc`](../../docs/core_catalog/bindings/document.lm2#L72544)

### Text, names and tree operations

| Arguments | Meaning and use |
| --- | --- |
| `xml`, `x` | The selected library’s parser or parsed document. Options configures Gumbo and is also used when releasing output. |
| `s`, `input`, `input_size`, `userdata`, `process_output` | An input-text chunk and byte length; isFinal ends the Expat stream. MD4C delivers HTML output chunks to process_output with userdata. |
| `name`, `attr`, `value`, `txt`, `idx`, `off`, `dest`, `target` | An ezXML element/attribute name/value, same-name child index and insertion target; off specifies text position for insertion. |

- [`document\markup\ezxml_attr`](../../docs/core_catalog/bindings/document.lm2#L73606)
- [`document\markup\ezxml_cut`](../../docs/core_catalog/bindings/document.lm2#L73700)
- [`document\markup\ezxml_error`](../../docs/core_catalog/bindings/document.lm2#L73705)
- [`document\markup\ezxml_free`](../../docs/core_catalog/bindings/document.lm2#L73710)
- [`document\markup\ezxml_get`](../../docs/core_catalog/bindings/document.lm2#L73569)
- [`document\markup\ezxml_idx`](../../docs/core_catalog/bindings/document.lm2#L73581)
- [`document\markup\ezxml_insert`](../../docs/core_catalog/bindings/document.lm2#L73594)
- [`document\markup\ezxml_new`](../../docs/core_catalog/bindings/document.lm2#L73746)
- [`document\markup\ezxml_pi`](../../docs/core_catalog/bindings/document.lm2#L73628)
- [`document\markup\ezxml_set_attr`](../../docs/core_catalog/bindings/document.lm2#L73652)
- [`document\markup\ezxml_set_flag`](../../docs/core_catalog/bindings/document.lm2#L73677)
- [`document\markup\ezxml_set_txt`](../../docs/core_catalog/bindings/document.lm2#L73639)
- [`document\markup\ezxml_toxml`](../../docs/core_catalog/bindings/document.lm2#L73715)
- [`document\markup\md_html`](../../docs/core_catalog/bindings/document.lm2#L74167)
- [`document\markup\yxml_eof`](../../docs/core_catalog/bindings/document.lm2#L74240)
- [`document\markup\yxml_init`](../../docs/core_catalog/bindings/document.lm2#L74229)
- [`document\markup\yxml_symlen`](../../docs/core_catalog/bindings/document.lm2#L74251)

<a id="example-capi_d40db43917262b03"></a>
#### Example: `document\markup\ezxml_attr`

Look up a missing id attribute on a root element with no attributes or DTD defaults.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\markup\ezxml\prepared\ezxml_attr(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `xml` | A live ezxml root parsed from the exact writable XML buffer <root/>; keep the backing buffer and root alive. |
| `attr` | `"id"` — The absent attribute name. |

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/documents_ezxml.help.lmx#L54) · [LMX test](../../docs/core_catalog/bindings/documents_ezxml.help.lmx#L75)

<a id="example-capi_0a12629201f8dfec"></a>
#### Example: `document\markup\yxml_symlen`

Measure the root element name immediately after parsing <root>.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\markup\yxml\prepared\yxml_symlen(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `x` | Live yxml_t initialized with a stack large enough for the document and stopped immediately after YXML_ELEMSTART for <root>. |
| `s` | Exactly x->elem from that parser event, not a separately allocated copy of the name. |

Conditions of this example:

- Do not advance or destroy the parser before measuring this borrowed symbol.

The example check expects: `4`.

[LMX example](../../docs/core_catalog/bindings/documents_yxml.help.lmx#L49) · [LMX test](../../docs/core_catalog/bindings/documents_yxml.help.lmx#L65)

<a id="purpose-configuration"></a>
## Extensions, options and resources

Gumbo distinguishes original tag spelling from normalized names. String slices reference source bytes; release parse output using the options with which it was created.

| Arguments | Meaning and use |
| --- | --- |
| `options`, `output` | The selected library’s parser or parsed document. Options configures Gumbo and is also used when releasing output. |
| `tagname`, `str1`, `str2`, `tag`, `name`, `attrs`, `text`, `length` | A Gumbo tag/attribute name or string range. A vector contains parsed-tree elements; element identifies the item to find. |

- [`document\markup\gumbo_destroy_output`](../../docs/core_catalog/bindings/document.lm2#L73988) — Release the memory used for the parse tree & parse errors.
- [`document\markup\gumbo_get_attribute`](../../docs/core_catalog/bindings/document.lm2#L73967) — Given a vector of GumboAttributes, look up the one with the specified name and return it, or NULL if no such attribute exists.
- [`document\markup\gumbo_normalize_svg_tagname`](../../docs/core_catalog/bindings/document.lm2#L74014) — Fixes the case of SVG elements that are not all lowercase. This is not done at parse time because there's no place to store a mutated tag name. tag_name is an enum (which will be TAG_UNKNOWN for most SVG tags without special handling), while original_tag_name is a pointer into the original buffer.
- [`document\markup\gumbo_normalized_tagname`](../../docs/core_catalog/bindings/document.lm2#L73955)
- [`document\markup\gumbo_string_equals`](../../docs/core_catalog/bindings/document.lm2#L73999) — Compares two GumboStringPieces, and returns true if they're equal or false otherwise.
- [`document\markup\gumbo_string_equals_ignore_case`](../../docs/core_catalog/bindings/document.lm2#L74004) — Compares two GumboStringPieces ignoring case, and returns true if they're equal or false otherwise.
- [`document\markup\gumbo_tag_enum`](../../docs/core_catalog/bindings/document.lm2#L74019) — Converts a tag name string (which may be in upper or mixed case) to a tag enum.
- [`document\markup\gumbo_tag_from_original_text`](../../docs/core_catalog/bindings/document.lm2#L74029) — Extracts the tag name from the original_text field of an element or token by stripping off </> characters and attributes and adjusting the passed-in GumboStringPiece appropriately.
- [`document\markup\gumbo_tagn_enum`](../../docs/core_catalog/bindings/document.lm2#L73944)
- [`document\markup\gumbo_vector_index_of`](../../docs/core_catalog/bindings/document.lm2#L74040)

<a id="example-capi_cafcbfab56552dae"></a>
### Example: `document\markup\gumbo_string_equals`

Compare two separately owned three-byte slices containing abc.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\markup\gumbo\prepared\gumbo_string_equals(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `str1` | A GumboStringPiece with length 3 and readable bytes abc. |
| `str2` | A second GumboStringPiece with length 3 and readable bytes abc at a different allocation. |

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/documents_gumbo.help.lmx#L48) · [LMX test](../../docs/core_catalog/bindings/documents_gumbo.help.lmx#L64)

[All operator groups](../operators.en.md)
