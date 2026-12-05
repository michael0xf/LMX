# HTML documents

HTML documents — the Hubbub and libxml2 libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\html`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Hubbub | [Help](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L66542) | Tokenize and build HTML trees incrementally, using parser options and synchronous callbacks. |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L66699) | XML parsing, creation and editing, XPath queries and document validation. |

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

- [`document\html\htmlCreateFileParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L67260)
- [`document\html\htmlCreateMemoryParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L66747)
- [`document\html\htmlCreatePushParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L67003)
- [`document\html\htmlCtxtReset`](../../docs/core_catalog/bindings/document.lm2#L67093)
- [`document\html\htmlCtxtSetOptions`](../../docs/core_catalog/bindings/document.lm2#L66758)
- [`document\html\htmlCtxtUseOptions`](../../docs/core_catalog/bindings/document.lm2#L66763)
- [`document\html\htmlFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L67098)
- [`document\html\htmlNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L67013)
- [`document\html\htmlNewSAXParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L67334)
- [`document\html\hubbub_parser_create`](../../docs/core_catalog/bindings/document.lm2#L66550)
- [`document\html\hubbub_parser_destroy`](../../docs/core_catalog/bindings/document.lm2#L66608)
- [`document\html\hubbub_parser_read_charset`](../../docs/core_catalog/bindings/document.lm2#L66619)
- [`document\html\hubbub_parser_setopt`](../../docs/core_catalog/bindings/document.lm2#L66563)

### Parsing documents and chunks

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `cur`, `parser` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `encoding`, `options`, `URL`, `filename`, `size`, `fd`, `buffer`, `len` | A file/URI, descriptor or source-byte chunk with its length. Encoding sets the encoding, options the parse mode, and terminate completes a push stream. |
| `sax`, `ioread`, `ioclose`, `ioctx`, `userData` | SAX and I/O callbacks with user state. Err/warn/serror receives diagnostics; ioread/ioclose services the opened source. |

- [`document\html\htmlCtxtParseDocument`](../../docs/core_catalog/bindings/document.lm2#L67124)
- [`document\html\htmlCtxtReadDoc`](../../docs/core_catalog/bindings/document.lm2#L66959)
- [`document\html\htmlCtxtReadFd`](../../docs/core_catalog/bindings/document.lm2#L66792)
- [`document\html\htmlCtxtReadFile`](../../docs/core_catalog/bindings/document.lm2#L66891)
- [`document\html\htmlCtxtReadIO`](../../docs/core_catalog/bindings/document.lm2#L66809)
- [`document\html\htmlCtxtReadMemory`](../../docs/core_catalog/bindings/document.lm2#L66864)
- [`document\html\htmlParseChunk`](../../docs/core_catalog/bindings/document.lm2#L66848)
- [`document\html\htmlParseDoc`](../../docs/core_catalog/bindings/document.lm2#L67146)
- [`document\html\htmlParseDocument`](../../docs/core_catalog/bindings/document.lm2#L67108)
- [`document\html\htmlParseElement`](../../docs/core_catalog/bindings/document.lm2#L67113)
- [`document\html\htmlParseFile`](../../docs/core_catalog/bindings/document.lm2#L67265)
- [`document\html\htmlReadDoc`](../../docs/core_catalog/bindings/document.lm2#L66904)
- [`document\html\htmlReadFd`](../../docs/core_catalog/bindings/document.lm2#L66708)
- [`document\html\htmlReadFile`](../../docs/core_catalog/bindings/document.lm2#L66822)
- [`document\html\htmlReadIO`](../../docs/core_catalog/bindings/document.lm2#L66724)
- [`document\html\htmlReadMemory`](../../docs/core_catalog/bindings/document.lm2#L66778)
- [`document\html\htmlSAXParseDoc`](../../docs/core_catalog/bindings/document.lm2#L67159)
- [`document\html\htmlSAXParseFile`](../../docs/core_catalog/bindings/document.lm2#L67278)
- [`document\html\hubbub_parser_completed`](../../docs/core_catalog/bindings/document.lm2#L66603)
- [`document\html\hubbub_parser_insert_chunk`](../../docs/core_catalog/bindings/document.lm2#L66576) — Insert a chunk of data into a hubbub parser input stream
- [`document\html\hubbub_parser_parse_chunk`](../../docs/core_catalog/bindings/document.lm2#L66581)

<a id="example-capi_4cd886a8d69706ad"></a>
#### Example: `document\html\hubbub_parser_completed`

Complete parsing <p>LMX</p> and receive exactly one EOF token.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\html\libhubbub\prepared\hubbub_parser_completed(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `parser` | Live UTF-8 hubbub parser with an admitted token handler installed through HUBBUB_PARSER_TOKEN_HANDLER, after successfully feeding exactly the bytes <p>LMX</p>; completion has not been called before. |

Conditions of this example:

- The synchronous token handler records token data immediately and returns HUBBUB_OK; it does not keep borrowed pointers beyond their valid callback lifetime.
- Admit a hubbub_error ordinal observer, keep parser and handler state live, and destroy the parser after checks.

The example check expects: `0`.

[LMX example](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.help.lmx#L54) · [LMX test](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.help.lmx#L85)

### Elements, attributes and character references

| Arguments | Meaning and use |
| --- | --- |
| `ctxt`, `doc`, `elem` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `arg1`, `arg2`, `name`, `elem`, `doc`, `out`, `outlen`, `in` | Element/attribute names for HTML-model checks, or text for entity conversion. Inlen/outlen bounds input/output and returns processed lengths in converters. |

- [`document\html\htmlAttrAllowed`](../../docs/core_catalog/bindings/document.lm2#L66834)
- [`document\html\htmlAutoCloseTag`](../../docs/core_catalog/bindings/document.lm2#L67215)
- [`document\html\htmlElementAllowedHere`](../../docs/core_catalog/bindings/document.lm2#L67041)
- [`document\html\htmlElementStatusHere`](../../docs/core_catalog/bindings/document.lm2#L67046)
- [`document\html\htmlEncodeEntities`](../../docs/core_catalog/bindings/document.lm2#L66987)
- [`document\html\htmlEntityLookup`](../../docs/core_catalog/bindings/document.lm2#L67288)
- [`document\html\htmlEntityValueLookup`](../../docs/core_catalog/bindings/document.lm2#L67355)
- [`document\html\htmlHandleOmittedElem`](../../docs/core_catalog/bindings/document.lm2#L67365)
- [`document\html\htmlInitAutoClose`](../../docs/core_catalog/bindings/document.lm2#L67372)
- [`document\html\htmlIsAutoClosed`](../../docs/core_catalog/bindings/document.lm2#L67192)
- [`document\html\htmlIsScriptAttribute`](../../docs/core_catalog/bindings/document.lm2#L67298)
- [`document\html\htmlNodeStatus`](../../docs/core_catalog/bindings/document.lm2#L66736)
- [`document\html\htmlParseCharRef`](../../docs/core_catalog/bindings/document.lm2#L67103)
- [`document\html\htmlParseEntityRef`](../../docs/core_catalog/bindings/document.lm2#L67135)
- [`document\html\htmlTagLookup`](../../docs/core_catalog/bindings/document.lm2#L67344)
- [`document\html\htmlUTF8ToHtml`](../../docs/core_catalog/bindings/document.lm2#L67323)

<a id="purpose-serialization"></a>
## HTML output

Serialization writes a document or node to memory, a file or an output stream. Formatting and encoding are selected separately from tree content.

| Arguments | Meaning and use |
| --- | --- |
| `cur`, `doc` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `encoding`, `buf`, `format`, `filename`, `mem`, `size`, `f` | Serialization destination: a file, stream or returned buffer/length. Encoding/format/options controls representation; depth sets the node’s initial output level. |

- [`document\html\htmlDocContentDumpFormatOutput`](../../docs/core_catalog/bindings/document.lm2#L66878)
- [`document\html\htmlDocContentDumpOutput`](../../docs/core_catalog/bindings/document.lm2#L67058)
- [`document\html\htmlDocDump`](../../docs/core_catalog/bindings/document.lm2#L67226)
- [`document\html\htmlDocDumpMemory`](../../docs/core_catalog/bindings/document.lm2#L67171)
- [`document\html\htmlDocDumpMemoryFormat`](../../docs/core_catalog/bindings/document.lm2#L66917)
- [`document\html\htmlNodeDump`](../../docs/core_catalog/bindings/document.lm2#L67070)
- [`document\html\htmlNodeDumpFile`](../../docs/core_catalog/bindings/document.lm2#L67310)
- [`document\html\htmlNodeDumpFileFormat`](../../docs/core_catalog/bindings/document.lm2#L66973)
- [`document\html\htmlNodeDumpFormatOutput`](../../docs/core_catalog/bindings/document.lm2#L66945)
- [`document\html\htmlNodeDumpOutput`](../../docs/core_catalog/bindings/document.lm2#L67083)
- [`document\html\htmlSaveFile`](../../docs/core_catalog/bindings/document.lm2#L67237)
- [`document\html\htmlSaveFileEnc`](../../docs/core_catalog/bindings/document.lm2#L67249)
- [`document\html\htmlSaveFileFormat`](../../docs/core_catalog/bindings/document.lm2#L66930)

<a id="purpose-tree"></a>
## Tree, elements and properties

A document holds HTML structure and encoding information. Helpers identify tag and attribute properties; error facilities report parsing outcomes.

| Arguments | Meaning and use |
| --- | --- |
| `doc` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `URI`, `ExternalID`, `name`, `encoding`, `error` | Document/DTD identifiers, encoding and an HTML error code for diagnostic text. |

- [`document\html\htmlDefaultSAXHandlerInit`](../../docs/core_catalog/bindings/document.lm2#L67370)
- [`document\html\htmlGetMetaEncoding`](../../docs/core_catalog/bindings/document.lm2#L67181)
- [`document\html\htmlIsBooleanAttr`](../../docs/core_catalog/bindings/document.lm2#L67293)
- [`document\html\htmlNewDoc`](../../docs/core_catalog/bindings/document.lm2#L67025)
- [`document\html\htmlNewDocNoDtD`](../../docs/core_catalog/bindings/document.lm2#L67030)
- [`document\html\htmlSetMetaEncoding`](../../docs/core_catalog/bindings/document.lm2#L67203)
- [`document\html\hubbub_error_to_string`](../../docs/core_catalog/bindings/document.lm2#L66592)

[All operator groups](../operators.en.md)
