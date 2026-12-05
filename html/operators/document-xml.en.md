# XML documents

XML documents — the Apache APR-util and libxml2 libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\xml`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L107336) | XML parsing, creation and editing, XPath queries and document validation. |

## Operations by purpose

| Section | Operations |
| --- | ---: |
| [XML parsing and SAX](document-xml--parsing.en.md) | 239 |
| [Streaming input](document-xml--read.en.md) | 83 |
| [Nodes, attributes and tree structure](document-xml--tree.en.md) | 171 |
| [Text, encodings and URIs](document-xml--strings.en.md) | 72 |
| [DTD and document validation](document-xml--validation.en.md) | 134 |
| [Catalogs and external resources](document-xml--catalogs.en.md) | 94 |
| [Streaming output and serialization](document-xml--write.en.md) | 122 |
| [Memory, errors and options](document-xml--utilities.en.md) | 75 |

## Contents

- [Patterns, regular expressions and automata](#purpose-patterns)
- [Retrieving external documents](#purpose-network)
- [Input, output and buffers](#purpose-io)

<a id="purpose-patterns"></a>
## Patterns, regular expressions and automata

Patterns match XML nodes, while automata describe state transitions. Compilation prepares a representation for repeated matching.

### Path patterns and streaming matching

| Arguments | Meaning and use |
| --- | --- |
| `reader`, `node` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `comp`, `stream`, `pattern`, `namespaces`, `name`, `ns`, `dict`, `flags` | Path-pattern text/compiled pattern and namespace environment; stream retains the current-path stack, and name/ns/nodeType describes the next node. |

- [`document\xml\xmlFreePattern`](../../docs/core_catalog/bindings/document.lm2#L111553)
- [`document\xml\xmlFreePatternList`](../../docs/core_catalog/bindings/document.lm2#L111558)
- [`document\xml\xmlFreeStreamCtxt`](../../docs/core_catalog/bindings/document.lm2#L115372)
- [`document\xml\xmlPatternCompileSafe`](../../docs/core_catalog/bindings/document.lm2#L109375)
- [`document\xml\xmlPatternFromRoot`](../../docs/core_catalog/bindings/document.lm2#L111563)
- [`document\xml\xmlPatternGetStreamCtxt`](../../docs/core_catalog/bindings/document.lm2#L111568)
- [`document\xml\xmlPatternMatch`](../../docs/core_catalog/bindings/document.lm2#L111599)
- [`document\xml\xmlPatternMaxDepth`](../../docs/core_catalog/bindings/document.lm2#L111573)
- [`document\xml\xmlPatternMinDepth`](../../docs/core_catalog/bindings/document.lm2#L111578)
- [`document\xml\xmlPatternStreamable`](../../docs/core_catalog/bindings/document.lm2#L111583)
- [`document\xml\xmlPatterncompile`](../../docs/core_catalog/bindings/document.lm2#L109522)
- [`document\xml\xmlStreamPop`](../../docs/core_catalog/bindings/document.lm2#L115377)
- [`document\xml\xmlStreamPush`](../../docs/core_catalog/bindings/document.lm2#L115394)
- [`document\xml\xmlStreamPushAttr`](../../docs/core_catalog/bindings/document.lm2#L115399)
- [`document\xml\xmlStreamPushNode`](../../docs/core_catalog/bindings/document.lm2#L109831)
- [`document\xml\xmlStreamWantsAnyNode`](../../docs/core_catalog/bindings/document.lm2#L115382)
- [`document\xml\xmlTextReaderPreservePattern`](../../docs/core_catalog/bindings/document.lm2#L115120)

### Building automata

| Arguments | Meaning and use |
| --- | --- |
| `am`, `from`, `to`, `token`, `data`, `min`, `max`, `token2` | An automaton, source/destination states and transition label. Min/max/counter bounds repetition; data is passed to the transition handler. |

- [`document\xml\xmlAutomataCompile`](../../docs/core_catalog/bindings/document.lm2#L111091)
- [`document\xml\xmlAutomataGetInitState`](../../docs/core_catalog/bindings/document.lm2#L111096)
- [`document\xml\xmlAutomataIsDeterminist`](../../docs/core_catalog/bindings/document.lm2#L111101)
- [`document\xml\xmlAutomataNewAllTrans`](../../docs/core_catalog/bindings/document.lm2#L109657)
- [`document\xml\xmlAutomataNewCountTrans`](../../docs/core_catalog/bindings/document.lm2#L110035)
- [`document\xml\xmlAutomataNewCountTrans2`](../../docs/core_catalog/bindings/document.lm2#L109897)
- [`document\xml\xmlAutomataNewCountedTrans`](../../docs/core_catalog/bindings/document.lm2#L109639)
- [`document\xml\xmlAutomataNewCounter`](../../docs/core_catalog/bindings/document.lm2#L107970)
- [`document\xml\xmlAutomataNewCounterTrans`](../../docs/core_catalog/bindings/document.lm2#L109644)
- [`document\xml\xmlAutomataNewEpsilon`](../../docs/core_catalog/bindings/document.lm2#L111123)
- [`document\xml\xmlAutomataNewNegTrans`](../../docs/core_catalog/bindings/document.lm2#L111152)
- [`document\xml\xmlAutomataNewOnceTrans`](../../docs/core_catalog/bindings/document.lm2#L110040)
- [`document\xml\xmlAutomataNewOnceTrans2`](../../docs/core_catalog/bindings/document.lm2#L109902)
- [`document\xml\xmlAutomataNewState`](../../docs/core_catalog/bindings/document.lm2#L111106)
- [`document\xml\xmlAutomataNewTransition`](../../docs/core_catalog/bindings/document.lm2#L111137)
- [`document\xml\xmlAutomataNewTransition2`](../../docs/core_catalog/bindings/document.lm2#L111157)
- [`document\xml\xmlAutomataSetFinalState`](../../docs/core_catalog/bindings/document.lm2#L111168)
- [`document\xml\xmlFreeAutomata`](../../docs/core_catalog/bindings/document.lm2#L111111)
- [`document\xml\xmlNewAutomata`](../../docs/core_catalog/bindings/document.lm2#L110722)

### Regular expressions and execution contexts

| Arguments | Meaning and use |
| --- | --- |
| `exec`, `regexp`, `comp`, `value`, `data`, `nbval`, `nbneg`, `values` | A compiled regex, execution context and next token. Callback/data handles events, while values/nbval returns permissible next values. |

- [`document\xml\xmlRegExecErrInfo`](../../docs/core_catalog/bindings/document.lm2#L113573)
- [`document\xml\xmlRegExecNextValues`](../../docs/core_catalog/bindings/document.lm2#L113558)
- [`document\xml\xmlRegExecPushString`](../../docs/core_catalog/bindings/document.lm2#L113585)
- [`document\xml\xmlRegExecPushString2`](../../docs/core_catalog/bindings/document.lm2#L113598)
- [`document\xml\xmlRegFreeExecCtxt`](../../docs/core_catalog/bindings/document.lm2#L113544)
- [`document\xml\xmlRegFreeRegexp`](../../docs/core_catalog/bindings/document.lm2#L115190)
- [`document\xml\xmlRegNewExecCtxt`](../../docs/core_catalog/bindings/document.lm2#L108533)
- [`document\xml\xmlRegexpCompile`](../../docs/core_catalog/bindings/document.lm2#L115195)
- [`document\xml\xmlRegexpExec`](../../docs/core_catalog/bindings/document.lm2#L111610)
- [`document\xml\xmlRegexpIsDeterminist`](../../docs/core_catalog/bindings/document.lm2#L111588)
- [`document\xml\xmlRegexpPrint`](../../docs/core_catalog/bindings/document.lm2#L114623)

### XPointer expressions

| Arguments | Meaning and use |
| --- | --- |
| `ctx`, `doc` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `str`, `here`, `origin` | Expression text/compiled form and result storage. Node/here/origin selects XPath/XPointer context nodes. |

- [`document\xml\xmlXPtrEval`](../../docs/core_catalog/bindings/document.lm2#L115324)
- [`document\xml\xmlXPtrNewContext`](../../docs/core_catalog/bindings/document.lm2#L113223)

<a id="purpose-network"></a>
## Retrieving external documents

HTTP helpers fetch an external resource and expose response status, headers and body data. Close the network context after reading.

| Arguments | Meaning and use |
| --- | --- |
| `ctx`, `ctxt` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `URL`, `contentType`, `filename`, `method`, `input`, `ilen`, `headers`, `redir` | Address, HTTP method, body/length and headers. ContentType/redir receives response metadata; dest/len supplies body-read storage. |

- [`document\xml\xmlNanoHTTPAuthHeader`](../../docs/core_catalog/bindings/document.lm2#L111665)
- [`document\xml\xmlNanoHTTPCleanup`](../../docs/core_catalog/bindings/document.lm2#L116151)
- [`document\xml\xmlNanoHTTPClose`](../../docs/core_catalog/bindings/document.lm2#L111670)
- [`document\xml\xmlNanoHTTPContentLength`](../../docs/core_catalog/bindings/document.lm2#L111675)
- [`document\xml\xmlNanoHTTPEncoding`](../../docs/core_catalog/bindings/document.lm2#L111680)
- [`document\xml\xmlNanoHTTPFetch`](../../docs/core_catalog/bindings/document.lm2#L111066)
- [`document\xml\xmlNanoHTTPInit`](../../docs/core_catalog/bindings/document.lm2#L116153)
- [`document\xml\xmlNanoHTTPMethod`](../../docs/core_catalog/bindings/document.lm2#L110432)
- [`document\xml\xmlNanoHTTPMethodRedir`](../../docs/core_catalog/bindings/document.lm2#L110229)
- [`document\xml\xmlNanoHTTPMimeType`](../../docs/core_catalog/bindings/document.lm2#L111685)
- [`document\xml\xmlNanoHTTPOpen`](../../docs/core_catalog/bindings/document.lm2#L111042)
- [`document\xml\xmlNanoHTTPOpenRedir`](../../docs/core_catalog/bindings/document.lm2#L111054)
- [`document\xml\xmlNanoHTTPRead`](../../docs/core_catalog/bindings/document.lm2#L108912)
- [`document\xml\xmlNanoHTTPRedir`](../../docs/core_catalog/bindings/document.lm2#L111690)
- [`document\xml\xmlNanoHTTPReturnCode`](../../docs/core_catalog/bindings/document.lm2#L111695)
- [`document\xml\xmlNanoHTTPSave`](../../docs/core_catalog/bindings/document.lm2#L112547)
- [`document\xml\xmlNanoHTTPScanProxy`](../../docs/core_catalog/bindings/document.lm2#L111002)

<a id="purpose-io"></a>
## Input, output and buffers

Input handlers connect a URI or file to byte reading. Open, read and close form one set; registration selects a handler for a matching source.

| Arguments | Meaning and use |
| --- | --- |
| `ctxt` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `context`, `filename`, `buffer`, `len`, `path`, `matchFunc`, `openFunc`, `readFunc` | An I/O resource and callbacks to open, read/write and close it. A buffer has a length; context/ioctx links calls for the same resource. |

- [`document\xml\xmlCheckFilename`](../../docs/core_catalog/bindings/document.lm2#L114708)
- [`document\xml\xmlCheckHTTPInput`](../../docs/core_catalog/bindings/document.lm2#L112740)
- [`document\xml\xmlCheckVersion`](../../docs/core_catalog/bindings/document.lm2#L116089)
- [`document\xml\xmlCleanupInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L116123)
- [`document\xml\xmlFileClose`](../../docs/core_catalog/bindings/document.lm2#L111640)
- [`document\xml\xmlFileMatch`](../../docs/core_catalog/bindings/document.lm2#L113658)
- [`document\xml\xmlFileOpen`](../../docs/core_catalog/bindings/document.lm2#L113663)
- [`document\xml\xmlFileRead`](../../docs/core_catalog/bindings/document.lm2#L108878)
- [`document\xml\xmlIOHTTPClose`](../../docs/core_catalog/bindings/document.lm2#L111645)
- [`document\xml\xmlIOHTTPMatch`](../../docs/core_catalog/bindings/document.lm2#L113668)
- [`document\xml\xmlIOHTTPOpen`](../../docs/core_catalog/bindings/document.lm2#L113673)
- [`document\xml\xmlIOHTTPOpenW`](../../docs/core_catalog/bindings/document.lm2#L107833)
- [`document\xml\xmlIOHTTPRead`](../../docs/core_catalog/bindings/document.lm2#L108883)
- [`document\xml\xmlPopInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L116109)
- [`document\xml\xmlRegisterDefaultInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L116155)
- [`document\xml\xmlRegisterHTTPPostCallbacks`](../../docs/core_catalog/bindings/document.lm2#L116159)
- [`document\xml\xmlRegisterInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L110854)

[All operator groups](../operators.en.md)
