# HTML documents

HTML documents — the Hubbub and libxml2 libraries.

[All operator groups](../operators.en.md)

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

- `document\html\htmlCreateFileParserCtxt`
- `document\html\htmlCreateMemoryParserCtxt`
- `document\html\htmlCreatePushParserCtxt`
- `document\html\htmlCtxtReset`
- `document\html\htmlCtxtSetOptions`
- `document\html\htmlCtxtUseOptions`
- `document\html\htmlFreeParserCtxt`
- `document\html\htmlNewParserCtxt`
- `document\html\htmlNewSAXParserCtxt`
- `document\html\hubbub_parser_create`
- `document\html\hubbub_parser_destroy`
- `document\html\hubbub_parser_read_charset`
- `document\html\hubbub_parser_setopt`

### Parsing documents and chunks

- `document\html\htmlCtxtParseDocument`
- `document\html\htmlCtxtReadDoc`
- `document\html\htmlCtxtReadFd`
- `document\html\htmlCtxtReadFile`
- `document\html\htmlCtxtReadIO`
- `document\html\htmlCtxtReadMemory`
- `document\html\htmlParseChunk`
- `document\html\htmlParseDoc`
- `document\html\htmlParseDocument`
- `document\html\htmlParseElement`
- `document\html\htmlParseFile`
- `document\html\htmlReadDoc`
- `document\html\htmlReadFd`
- `document\html\htmlReadFile`
- `document\html\htmlReadIO`
- `document\html\htmlReadMemory`
- `document\html\htmlSAXParseDoc`
- `document\html\htmlSAXParseFile`
- `document\html\hubbub_parser_completed`
- `document\html\hubbub_parser_insert_chunk` — Insert a chunk of data into a hubbub parser input stream
- `document\html\hubbub_parser_parse_chunk`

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

- `document\html\htmlAttrAllowed`
- `document\html\htmlAutoCloseTag`
- `document\html\htmlElementAllowedHere`
- `document\html\htmlElementStatusHere`
- `document\html\htmlEncodeEntities`
- `document\html\htmlEntityLookup`
- `document\html\htmlEntityValueLookup`
- `document\html\htmlHandleOmittedElem`
- `document\html\htmlInitAutoClose`
- `document\html\htmlIsAutoClosed`
- `document\html\htmlIsScriptAttribute`
- `document\html\htmlNodeStatus`
- `document\html\htmlParseCharRef`
- `document\html\htmlParseEntityRef`
- `document\html\htmlTagLookup`
- `document\html\htmlUTF8ToHtml`

<a id="purpose-serialization"></a>
## HTML output

Serialization writes a document or node to memory, a file or an output stream. Formatting and encoding are selected separately from tree content.

- `document\html\htmlDocContentDumpFormatOutput`
- `document\html\htmlDocContentDumpOutput`
- `document\html\htmlDocDump`
- `document\html\htmlDocDumpMemory`
- `document\html\htmlDocDumpMemoryFormat`
- `document\html\htmlNodeDump`
- `document\html\htmlNodeDumpFile`
- `document\html\htmlNodeDumpFileFormat`
- `document\html\htmlNodeDumpFormatOutput`
- `document\html\htmlNodeDumpOutput`
- `document\html\htmlSaveFile`
- `document\html\htmlSaveFileEnc`
- `document\html\htmlSaveFileFormat`

<a id="purpose-tree"></a>
## Tree, elements and properties

A document holds HTML structure and encoding information. Helpers identify tag and attribute properties; error facilities report parsing outcomes.

- `document\html\htmlDefaultSAXHandlerInit`
- `document\html\htmlGetMetaEncoding`
- `document\html\htmlIsBooleanAttr`
- `document\html\htmlNewDoc`
- `document\html\htmlNewDocNoDtD`
- `document\html\htmlSetMetaEncoding`
- `document\html\hubbub_error_to_string`

[All operator groups](../operators.en.md)
