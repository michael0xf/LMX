# XML documents

XML documents — the Apache APR-util and libxml2 libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\xml`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) | XML parsing, creation and editing, XPath queries and document validation. |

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

- [`document\xml\xmlFreePattern`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16746)
- [`document\xml\xmlFreePatternList`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16758)
- [`document\xml\xmlFreeStreamCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16818)
- [`document\xml\xmlPatternCompileSafe`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21163)
- [`document\xml\xmlPatternFromRoot`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21179)
- [`document\xml\xmlPatternGetStreamCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21191)
- [`document\xml\xmlPatternMatch`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21203)
- [`document\xml\xmlPatternMaxDepth`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21216)
- [`document\xml\xmlPatternMinDepth`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21228)
- [`document\xml\xmlPatternStreamable`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21240)
- [`document\xml\xmlPatterncompile`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21252)
- [`document\xml\xmlStreamPop`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24452)
- [`document\xml\xmlStreamPush`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24464)
- [`document\xml\xmlStreamPushAttr`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24478)
- [`document\xml\xmlStreamPushNode`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24492)
- [`document\xml\xmlStreamWantsAnyNode`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24507)
- [`document\xml\xmlTextReaderPreservePattern`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L25408)

### Building automata

| Arguments | Meaning and use |
| --- | --- |
| `am`, `from`, `to`, `token`, `data`, `min`, `max`, `token2` | An automaton, source/destination states and transition label. Min/max/counter bounds repetition; data is passed to the transition handler. |

- [`document\xml\xmlAutomataCompile`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13501)
- [`document\xml\xmlAutomataGetInitState`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13513)
- [`document\xml\xmlAutomataIsDeterminist`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13525)
- [`document\xml\xmlAutomataNewAllTrans`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13537)
- [`document\xml\xmlAutomataNewCountTrans`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13552)
- [`document\xml\xmlAutomataNewCountTrans2`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13570)
- [`document\xml\xmlAutomataNewCountedTrans`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13589)
- [`document\xml\xmlAutomataNewCounter`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13604)
- [`document\xml\xmlAutomataNewCounterTrans`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13618)
- [`document\xml\xmlAutomataNewEpsilon`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13633)
- [`document\xml\xmlAutomataNewNegTrans`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13647)
- [`document\xml\xmlAutomataNewOnceTrans`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13664)
- [`document\xml\xmlAutomataNewOnceTrans2`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13682)
- [`document\xml\xmlAutomataNewState`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13701)
- [`document\xml\xmlAutomataNewTransition`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13713)
- [`document\xml\xmlAutomataNewTransition2`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13729)
- [`document\xml\xmlAutomataSetFinalState`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13746)
- [`document\xml\xmlFreeAutomata`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16505)
- [`document\xml\xmlNewAutomata`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18784)

### Regular expressions and execution contexts

| Arguments | Meaning and use |
| --- | --- |
| `exec`, `regexp`, `comp`, `value`, `data`, `nbval`, `nbneg`, `values` | A compiled regex, execution context and next token. Callback/data handles events, while values/nbval returns permissible next values. |

- [`document\xml\xmlRegExecErrInfo`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21667)
- [`document\xml\xmlRegExecNextValues`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21684)
- [`document\xml\xmlRegExecPushString`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21700)
- [`document\xml\xmlRegExecPushString2`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21714)
- [`document\xml\xmlRegFreeExecCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21729)
- [`document\xml\xmlRegFreeRegexp`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21741)
- [`document\xml\xmlRegNewExecCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21753)
- [`document\xml\xmlRegexpCompile`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21767)
- [`document\xml\xmlRegexpExec`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21779)
- [`document\xml\xmlRegexpIsDeterminist`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21792)
- [`document\xml\xmlRegexpPrint`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21804)

### XPointer expressions

| Arguments | Meaning and use |
| --- | --- |
| `ctx`, `doc` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `str`, `here`, `origin` | Expression text/compiled form and result storage. Node/here/origin selects XPath/XPointer context nodes. |

- [`document\xml\xmlXPtrEval`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29564)
- [`document\xml\xmlXPtrNewContext`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L29577)

<a id="purpose-network"></a>
## Retrieving external documents

HTTP helpers fetch an external resource and expose response status, headers and body data. Close the network context after reading.

| Arguments | Meaning and use |
| --- | --- |
| `ctx`, `ctxt` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `URL`, `contentType`, `filename`, `method`, `input`, `ilen`, `headers`, `redir` | Address, HTTP method, body/length and headers. ContentType/redir receives response metadata; dest/len supplies body-read storage. |

- [`document\xml\xmlNanoHTTPAuthHeader`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18585)
- [`document\xml\xmlNanoHTTPCleanup`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12053)
- [`document\xml\xmlNanoHTTPClose`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18597)
- [`document\xml\xmlNanoHTTPContentLength`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18609)
- [`document\xml\xmlNanoHTTPEncoding`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18621)
- [`document\xml\xmlNanoHTTPFetch`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18633)
- [`document\xml\xmlNanoHTTPInit`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12058)
- [`document\xml\xmlNanoHTTPMethod`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18647)
- [`document\xml\xmlNanoHTTPMethodRedir`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18664)
- [`document\xml\xmlNanoHTTPMimeType`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18682)
- [`document\xml\xmlNanoHTTPOpen`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18694)
- [`document\xml\xmlNanoHTTPOpenRedir`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18707)
- [`document\xml\xmlNanoHTTPRead`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18721)
- [`document\xml\xmlNanoHTTPRedir`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18735)
- [`document\xml\xmlNanoHTTPReturnCode`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18747)
- [`document\xml\xmlNanoHTTPSave`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18759)
- [`document\xml\xmlNanoHTTPScanProxy`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18772)

<a id="purpose-io"></a>
## Input, output and buffers

Input handlers connect a URI or file to byte reading. Open, read and close form one set; registration selects a handler for a matching source.

| Arguments | Meaning and use |
| --- | --- |
| `ctxt` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `context`, `filename`, `buffer`, `len`, `path`, `matchFunc`, `openFunc`, `readFunc` | An I/O resource and callbacks to open, read/write and close it. A buffer has a length; context/ioctx links calls for the same resource. |

- [`document\xml\xmlCheckFilename`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14585)
- [`document\xml\xmlCheckHTTPInput`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14597)
- [`document\xml\xmlCheckVersion`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L11843)
- [`document\xml\xmlCleanupInputCallbacks`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L11865)
- [`document\xml\xmlFileClose`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16405)
- [`document\xml\xmlFileMatch`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16417)
- [`document\xml\xmlFileOpen`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16429)
- [`document\xml\xmlFileRead`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16441)
- [`document\xml\xmlIOHTTPClose`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17729)
- [`document\xml\xmlIOHTTPMatch`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17741)
- [`document\xml\xmlIOHTTPOpen`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17753)
- [`document\xml\xmlIOHTTPOpenW`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17765)
- [`document\xml\xmlIOHTTPRead`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17778)
- [`document\xml\xmlPopInputCallbacks`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12071)
- [`document\xml\xmlRegisterDefaultInputCallbacks`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12083)
- [`document\xml\xmlRegisterHTTPPostCallbacks`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12093)
- [`document\xml\xmlRegisterInputCallbacks`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21829)

[All operator groups](../operators.en.md)
