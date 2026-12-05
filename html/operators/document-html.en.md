# HTML documents

HTML documents — the Hubbub and libxml2 libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\html`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Hubbub | [Help](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.help.lmx) | [Adapters](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.lm3) | Tokenize and build HTML trees incrementally, using parser options and synchronous callbacks. |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) | XML parsing, creation and editing, XPath queries and document validation. |

## Contents

- [HTML parsing](#purpose-parsing)
- [HTML output](#purpose-serialization)
- [Tree, elements and properties](#purpose-tree)

<a id="purpose-parsing"></a>
## HTML parsing

Parse HTML as a complete input or through a chunked context. libxml2 builds a tree or invokes SAX handlers; Hubbub exposes its own HTML event stream.

### Creating and configuring parsers

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `parser` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `filename`, `size`, `enc`, `options`, `buffer`, `chunk`, `encoding` | A file/URI, descriptor or source-byte chunk with its length. Encoding sets the encoding, options the parse mode, and terminate completes a push stream. |
| `sax`, `user_data`, `userData` | SAX and I/O callbacks with user state. Err/warn/serror receives diagnostics; ioread/ioclose services the opened source. |

- [`document\html\htmlCreateFileParserCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12292)
- [`document\html\htmlCreateMemoryParserCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12305)
- [`document\html\htmlCreatePushParserCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12318)
- [`document\html\htmlCtxtReset`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12430)
- [`document\html\htmlCtxtSetOptions`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12442)
- [`document\html\htmlCtxtUseOptions`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12455)
- [`document\html\htmlFreeParserCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12605)
- [`document\html\htmlNewParserCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12692)
- [`document\html\htmlNewSAXParserCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12703)
- [`document\html\hubbub_parser_create`](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.lm3#L105)
- [`document\html\hubbub_parser_destroy`](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.lm3#L119)
- [`document\html\hubbub_parser_read_charset`](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.lm3#L159)
- [`document\html\hubbub_parser_setopt`](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.lm3#L172)

### Parsing documents and chunks

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `cur`, `parser` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `encoding`, `options`, `URL`, `filename`, `size`, `fd`, `buffer`, `len` | A file/URI, descriptor or source-byte chunk with its length. Encoding sets the encoding, options the parse mode, and terminate completes a push stream. |
| `sax`, `ioread`, `ioclose`, `ioctx`, `userData` | SAX and I/O callbacks with user state. Err/warn/serror receives diagnostics; ioread/ioclose services the opened source. |

- [`document\html\htmlCtxtParseDocument`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12335)
- [`document\html\htmlCtxtReadDoc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12348)
- [`document\html\htmlCtxtReadFd`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12364)
- [`document\html\htmlCtxtReadFile`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12380)
- [`document\html\htmlCtxtReadIO`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12395)
- [`document\html\htmlCtxtReadMemory`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12413)
- [`document\html\htmlParseChunk`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12816)
- [`document\html\htmlParseDoc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12831)
- [`document\html\htmlParseDocument`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12844)
- [`document\html\htmlParseElement`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12856)
- [`document\html\htmlParseFile`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12881)
- [`document\html\htmlReadDoc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12894)
- [`document\html\htmlReadFd`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12909)
- [`document\html\htmlReadFile`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12924)
- [`document\html\htmlReadIO`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12938)
- [`document\html\htmlReadMemory`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12955)
- [`document\html\htmlSAXParseDoc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12971)
- [`document\html\htmlSAXParseFile`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12986)
- [`document\html\hubbub_parser_completed`](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.lm3#L93)
- [`document\html\hubbub_parser_insert_chunk`](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.lm3#L131) — Insert a chunk of data into a hubbub parser input stream
- [`document\html\hubbub_parser_parse_chunk`](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.lm3#L145)

<a id="example-capi_4cd886a8d69706ad"></a>
#### Example: `document\html\hubbub_parser_completed`

Complete parsing <p>LMX</p> and receive exactly one EOF token.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_netsurf_extra_libhubbub\capi_4cd886a8d69706ad(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `parser` | Live UTF-8 hubbub parser with an admitted token handler installed through HUBBUB_PARSER_TOKEN_HANDLER, after successfully feeding exactly the bytes <p>LMX</p>; completion has not been called before. |

Conditions of this example:

- The synchronous token handler records token data immediately and returns HUBBUB_OK; it does not keep borrowed pointers beyond their valid callback lifetime.
- Admit a hubbub_error ordinal observer, keep parser and handler state live, and destroy the parser after checks.

The example check expects: `0`.

[LMX example](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.help.lmx#L52) · [LMX test](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.help.lmx#L84)

### Elements, attributes and character references

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `doc`, `elem` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `arg1`, `arg2`, `name`, `elem`, `doc`, `out`, `outlen`, `in` | Element/attribute names for HTML-model checks, or text for entity conversion. Inlen/outlen bounds input/output and returns processed lengths in converters. |

- [`document\html\htmlAttrAllowed`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12264)
- [`document\html\htmlAutoCloseTag`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12278)
- [`document\html\htmlElementAllowedHere`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12539)
- [`document\html\htmlElementStatusHere`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12552)
- [`document\html\htmlEncodeEntities`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12565)
- [`document\html\htmlEntityLookup`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12581)
- [`document\html\htmlEntityValueLookup`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12593)
- [`document\html\htmlHandleOmittedElem`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L11805)
- [`document\html\htmlInitAutoClose`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L11813)
- [`document\html\htmlIsAutoClosed`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12629)
- [`document\html\htmlIsScriptAttribute`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12654)
- [`document\html\htmlNodeStatus`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12791)
- [`document\html\htmlParseCharRef`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12804)
- [`document\html\htmlParseEntityRef`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12868)
- [`document\html\htmlTagLookup`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13056)
- [`document\html\htmlUTF8ToHtml`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13068)

<a id="purpose-serialization"></a>
## HTML output

Serialization writes a document or node to memory, a file or an output stream. Formatting and encoding are selected separately from tree content.

| Arguments | Meaning and use |
| --- | --- |
| `cur`, `doc` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `encoding`, `buf`, `format`, `filename`, `mem`, `size`, `f` | Serialization destination: a file, stream or returned buffer/length. Encoding/format/options controls representation; depth sets the node’s initial output level. |

- [`document\html\htmlDocContentDumpFormatOutput`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12468)
- [`document\html\htmlDocContentDumpOutput`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12483)
- [`document\html\htmlDocDump`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12497)
- [`document\html\htmlDocDumpMemory`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12510)
- [`document\html\htmlDocDumpMemoryFormat`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12524)
- [`document\html\htmlNodeDump`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12716)
- [`document\html\htmlNodeDumpFile`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12730)
- [`document\html\htmlNodeDumpFileFormat`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12744)
- [`document\html\htmlNodeDumpFormatOutput`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12760)
- [`document\html\htmlNodeDumpOutput`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12776)
- [`document\html\htmlSaveFile`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13001)
- [`document\html\htmlSaveFileEnc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13014)
- [`document\html\htmlSaveFileFormat`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13028)

<a id="purpose-tree"></a>
## Tree, elements and properties

A document holds HTML structure and encoding information. Helpers identify tag and attribute properties; error facilities report parsing outcomes.

| Arguments | Meaning and use |
| --- | --- |
| `doc` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `URI`, `ExternalID`, `name`, `encoding`, `error` | Document/DTD identifiers, encoding and an HTML error code for diagnostic text. |

- [`document\html\htmlDefaultSAXHandlerInit`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L11800)
- [`document\html\htmlGetMetaEncoding`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12617)
- [`document\html\htmlIsBooleanAttr`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12642)
- [`document\html\htmlNewDoc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12666)
- [`document\html\htmlNewDocNoDtD`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12679)
- [`document\html\htmlSetMetaEncoding`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13043)
- [`document\html\hubbub_error_to_string`](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.lm3#L81)

[All operator groups](../operators.en.md)
