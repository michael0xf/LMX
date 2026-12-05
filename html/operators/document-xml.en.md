# XML documents

XML documents — the Apache APR-util and libxml2 libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\xml`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L119102) | XML parsing, creation and editing, XPath queries and document validation. |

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

- [`document\xml\xmlFreePattern`](../../docs/core_catalog/bindings/document.lm2#L138908)
- [`document\xml\xmlFreePatternList`](../../docs/core_catalog/bindings/document.lm2#L138909)
- [`document\xml\xmlFreeStreamCtxt`](../../docs/core_catalog/bindings/document.lm2#L138914)
- [`document\xml\xmlPatternCompileSafe`](../../docs/core_catalog/bindings/document.lm2#L139270)
- [`document\xml\xmlPatternFromRoot`](../../docs/core_catalog/bindings/document.lm2#L139271)
- [`document\xml\xmlPatternGetStreamCtxt`](../../docs/core_catalog/bindings/document.lm2#L139272)
- [`document\xml\xmlPatternMatch`](../../docs/core_catalog/bindings/document.lm2#L139273)
- [`document\xml\xmlPatternMaxDepth`](../../docs/core_catalog/bindings/document.lm2#L139274)
- [`document\xml\xmlPatternMinDepth`](../../docs/core_catalog/bindings/document.lm2#L139275)
- [`document\xml\xmlPatternStreamable`](../../docs/core_catalog/bindings/document.lm2#L139276)
- [`document\xml\xmlPatterncompile`](../../docs/core_catalog/bindings/document.lm2#L139277)
- [`document\xml\xmlStreamPop`](../../docs/core_catalog/bindings/document.lm2#L139428)
- [`document\xml\xmlStreamPush`](../../docs/core_catalog/bindings/document.lm2#L139429)
- [`document\xml\xmlStreamPushAttr`](../../docs/core_catalog/bindings/document.lm2#L139430)
- [`document\xml\xmlStreamPushNode`](../../docs/core_catalog/bindings/document.lm2#L139431)
- [`document\xml\xmlStreamWantsAnyNode`](../../docs/core_catalog/bindings/document.lm2#L139432)
- [`document\xml\xmlTextReaderPreservePattern`](../../docs/core_catalog/bindings/document.lm2#L139504)

### Building automata

| Arguments | Meaning and use |
| --- | --- |
| `am`, `from`, `to`, `token`, `data`, `min`, `max`, `token2` | An automaton, source/destination states and transition label. Min/max/counter bounds repetition; data is passed to the transition handler. |

- [`document\xml\xmlAutomataCompile`](../../docs/core_catalog/bindings/document.lm2#L138647)
- [`document\xml\xmlAutomataGetInitState`](../../docs/core_catalog/bindings/document.lm2#L138648)
- [`document\xml\xmlAutomataIsDeterminist`](../../docs/core_catalog/bindings/document.lm2#L138649)
- [`document\xml\xmlAutomataNewAllTrans`](../../docs/core_catalog/bindings/document.lm2#L138650)
- [`document\xml\xmlAutomataNewCountTrans`](../../docs/core_catalog/bindings/document.lm2#L138651)
- [`document\xml\xmlAutomataNewCountTrans2`](../../docs/core_catalog/bindings/document.lm2#L138652)
- [`document\xml\xmlAutomataNewCountedTrans`](../../docs/core_catalog/bindings/document.lm2#L138653)
- [`document\xml\xmlAutomataNewCounter`](../../docs/core_catalog/bindings/document.lm2#L138654)
- [`document\xml\xmlAutomataNewCounterTrans`](../../docs/core_catalog/bindings/document.lm2#L138655)
- [`document\xml\xmlAutomataNewEpsilon`](../../docs/core_catalog/bindings/document.lm2#L138656)
- [`document\xml\xmlAutomataNewNegTrans`](../../docs/core_catalog/bindings/document.lm2#L138657)
- [`document\xml\xmlAutomataNewOnceTrans`](../../docs/core_catalog/bindings/document.lm2#L138658)
- [`document\xml\xmlAutomataNewOnceTrans2`](../../docs/core_catalog/bindings/document.lm2#L138659)
- [`document\xml\xmlAutomataNewState`](../../docs/core_catalog/bindings/document.lm2#L138660)
- [`document\xml\xmlAutomataNewTransition`](../../docs/core_catalog/bindings/document.lm2#L138661)
- [`document\xml\xmlAutomataNewTransition2`](../../docs/core_catalog/bindings/document.lm2#L138662)
- [`document\xml\xmlAutomataSetFinalState`](../../docs/core_catalog/bindings/document.lm2#L138663)
- [`document\xml\xmlFreeAutomata`](../../docs/core_catalog/bindings/document.lm2#L138888)
- [`document\xml\xmlNewAutomata`](../../docs/core_catalog/bindings/document.lm2#L139088)

### Regular expressions and execution contexts

| Arguments | Meaning and use |
| --- | --- |
| `exec`, `regexp`, `comp`, `value`, `data`, `nbval`, `nbneg`, `values` | A compiled regex, execution context and next token. Callback/data handles events, while values/nbval returns permissible next values. |

- [`document\xml\xmlRegExecErrInfo`](../../docs/core_catalog/bindings/document.lm2#L139309)
- [`document\xml\xmlRegExecNextValues`](../../docs/core_catalog/bindings/document.lm2#L139310)
- [`document\xml\xmlRegExecPushString`](../../docs/core_catalog/bindings/document.lm2#L139311)
- [`document\xml\xmlRegExecPushString2`](../../docs/core_catalog/bindings/document.lm2#L139312)
- [`document\xml\xmlRegFreeExecCtxt`](../../docs/core_catalog/bindings/document.lm2#L139313)
- [`document\xml\xmlRegFreeRegexp`](../../docs/core_catalog/bindings/document.lm2#L139314)
- [`document\xml\xmlRegNewExecCtxt`](../../docs/core_catalog/bindings/document.lm2#L139315)
- [`document\xml\xmlRegexpCompile`](../../docs/core_catalog/bindings/document.lm2#L139316)
- [`document\xml\xmlRegexpExec`](../../docs/core_catalog/bindings/document.lm2#L139317)
- [`document\xml\xmlRegexpIsDeterminist`](../../docs/core_catalog/bindings/document.lm2#L139318)
- [`document\xml\xmlRegexpPrint`](../../docs/core_catalog/bindings/document.lm2#L139319)

### XPointer expressions

| Arguments | Meaning and use |
| --- | --- |
| `ctx`, `doc` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `str`, `here`, `origin` | Expression text/compiled form and result storage. Node/here/origin selects XPath/XPointer context nodes. |

- [`document\xml\xmlXPtrEval`](../../docs/core_catalog/bindings/document.lm2#L139676)
- [`document\xml\xmlXPtrNewContext`](../../docs/core_catalog/bindings/document.lm2#L139677)

<a id="purpose-network"></a>
## Retrieving external documents

HTTP helpers fetch an external resource and expose response status, headers and body data. Close the network context after reading.

| Arguments | Meaning and use |
| --- | --- |
| `ctx`, `ctxt` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `URL`, `contentType`, `filename`, `method`, `input`, `ilen`, `headers`, `redir` | Address, HTTP method, body/length and headers. ContentType/redir receives response metadata; dest/len supplies body-read storage. |

- [`document\xml\xmlNanoHTTPAuthHeader`](../../docs/core_catalog/bindings/document.lm2#L139071)
- [`document\xml\xmlNanoHTTPCleanup`](../../docs/core_catalog/bindings/document.lm2#L139072)
- [`document\xml\xmlNanoHTTPClose`](../../docs/core_catalog/bindings/document.lm2#L139073)
- [`document\xml\xmlNanoHTTPContentLength`](../../docs/core_catalog/bindings/document.lm2#L139074)
- [`document\xml\xmlNanoHTTPEncoding`](../../docs/core_catalog/bindings/document.lm2#L139075)
- [`document\xml\xmlNanoHTTPFetch`](../../docs/core_catalog/bindings/document.lm2#L139076)
- [`document\xml\xmlNanoHTTPInit`](../../docs/core_catalog/bindings/document.lm2#L139077)
- [`document\xml\xmlNanoHTTPMethod`](../../docs/core_catalog/bindings/document.lm2#L139078)
- [`document\xml\xmlNanoHTTPMethodRedir`](../../docs/core_catalog/bindings/document.lm2#L139079)
- [`document\xml\xmlNanoHTTPMimeType`](../../docs/core_catalog/bindings/document.lm2#L139080)
- [`document\xml\xmlNanoHTTPOpen`](../../docs/core_catalog/bindings/document.lm2#L139081)
- [`document\xml\xmlNanoHTTPOpenRedir`](../../docs/core_catalog/bindings/document.lm2#L139082)
- [`document\xml\xmlNanoHTTPRead`](../../docs/core_catalog/bindings/document.lm2#L139083)
- [`document\xml\xmlNanoHTTPRedir`](../../docs/core_catalog/bindings/document.lm2#L139084)
- [`document\xml\xmlNanoHTTPReturnCode`](../../docs/core_catalog/bindings/document.lm2#L139085)
- [`document\xml\xmlNanoHTTPSave`](../../docs/core_catalog/bindings/document.lm2#L139086)
- [`document\xml\xmlNanoHTTPScanProxy`](../../docs/core_catalog/bindings/document.lm2#L139087)

<a id="purpose-io"></a>
## Input, output and buffers

Input handlers connect a URI or file to byte reading. Open, read and close form one set; registration selects a handler for a matching source.

| Arguments | Meaning and use |
| --- | --- |
| `ctxt` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `context`, `filename`, `buffer`, `len`, `path`, `matchFunc`, `openFunc`, `readFunc` | An I/O resource and callbacks to open, read/write and close it. A buffer has a length; context/ioctx links calls for the same resource. |

- [`document\xml\xmlCheckFilename`](../../docs/core_catalog/bindings/document.lm2#L138730)
- [`document\xml\xmlCheckHTTPInput`](../../docs/core_catalog/bindings/document.lm2#L138731)
- [`document\xml\xmlCheckVersion`](../../docs/core_catalog/bindings/document.lm2#L138735)
- [`document\xml\xmlCleanupInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L138740)
- [`document\xml\xmlFileClose`](../../docs/core_catalog/bindings/document.lm2#L138880)
- [`document\xml\xmlFileMatch`](../../docs/core_catalog/bindings/document.lm2#L138881)
- [`document\xml\xmlFileOpen`](../../docs/core_catalog/bindings/document.lm2#L138882)
- [`document\xml\xmlFileRead`](../../docs/core_catalog/bindings/document.lm2#L138883)
- [`document\xml\xmlIOHTTPClose`](../../docs/core_catalog/bindings/document.lm2#L138982)
- [`document\xml\xmlIOHTTPMatch`](../../docs/core_catalog/bindings/document.lm2#L138983)
- [`document\xml\xmlIOHTTPOpen`](../../docs/core_catalog/bindings/document.lm2#L138984)
- [`document\xml\xmlIOHTTPOpenW`](../../docs/core_catalog/bindings/document.lm2#L138985)
- [`document\xml\xmlIOHTTPRead`](../../docs/core_catalog/bindings/document.lm2#L138986)
- [`document\xml\xmlPopInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L139280)
- [`document\xml\xmlRegisterDefaultInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L139321)
- [`document\xml\xmlRegisterHTTPPostCallbacks`](../../docs/core_catalog/bindings/document.lm2#L139323)
- [`document\xml\xmlRegisterInputCallbacks`](../../docs/core_catalog/bindings/document.lm2#L139324)

[All operator groups](../operators.en.md)
