# XML documents

XML documents — the Apache APR-util and libxml2 libraries.

[All operator groups](../operators.en.md)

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

- `document\xml\xmlFreePattern`
- `document\xml\xmlFreePatternList`
- `document\xml\xmlFreeStreamCtxt`
- `document\xml\xmlPatternCompileSafe`
- `document\xml\xmlPatternFromRoot`
- `document\xml\xmlPatternGetStreamCtxt`
- `document\xml\xmlPatternMatch`
- `document\xml\xmlPatternMaxDepth`
- `document\xml\xmlPatternMinDepth`
- `document\xml\xmlPatternStreamable`
- `document\xml\xmlPatterncompile`
- `document\xml\xmlStreamPop`
- `document\xml\xmlStreamPush`
- `document\xml\xmlStreamPushAttr`
- `document\xml\xmlStreamPushNode`
- `document\xml\xmlStreamWantsAnyNode`
- `document\xml\xmlTextReaderPreservePattern`

### Building automata

- `document\xml\xmlAutomataCompile`
- `document\xml\xmlAutomataGetInitState`
- `document\xml\xmlAutomataIsDeterminist`
- `document\xml\xmlAutomataNewAllTrans`
- `document\xml\xmlAutomataNewCountTrans`
- `document\xml\xmlAutomataNewCountTrans2`
- `document\xml\xmlAutomataNewCountedTrans`
- `document\xml\xmlAutomataNewCounter`
- `document\xml\xmlAutomataNewCounterTrans`
- `document\xml\xmlAutomataNewEpsilon`
- `document\xml\xmlAutomataNewNegTrans`
- `document\xml\xmlAutomataNewOnceTrans`
- `document\xml\xmlAutomataNewOnceTrans2`
- `document\xml\xmlAutomataNewState`
- `document\xml\xmlAutomataNewTransition`
- `document\xml\xmlAutomataNewTransition2`
- `document\xml\xmlAutomataSetFinalState`
- `document\xml\xmlFreeAutomata`
- `document\xml\xmlNewAutomata`

### Regular expressions and execution contexts

- `document\xml\xmlRegExecErrInfo`
- `document\xml\xmlRegExecNextValues`
- `document\xml\xmlRegExecPushString`
- `document\xml\xmlRegExecPushString2`
- `document\xml\xmlRegFreeExecCtxt`
- `document\xml\xmlRegFreeRegexp`
- `document\xml\xmlRegNewExecCtxt`
- `document\xml\xmlRegexpCompile`
- `document\xml\xmlRegexpExec`
- `document\xml\xmlRegexpIsDeterminist`
- `document\xml\xmlRegexpPrint`

### XPointer expressions

- `document\xml\xmlXPtrEval`
- `document\xml\xmlXPtrNewContext`

<a id="purpose-network"></a>
## Retrieving external documents

HTTP helpers fetch an external resource and expose response status, headers and body data. Close the network context after reading.

- `document\xml\xmlNanoHTTPAuthHeader`
- `document\xml\xmlNanoHTTPCleanup`
- `document\xml\xmlNanoHTTPClose`
- `document\xml\xmlNanoHTTPContentLength`
- `document\xml\xmlNanoHTTPEncoding`
- `document\xml\xmlNanoHTTPFetch`
- `document\xml\xmlNanoHTTPInit`
- `document\xml\xmlNanoHTTPMethod`
- `document\xml\xmlNanoHTTPMethodRedir`
- `document\xml\xmlNanoHTTPMimeType`
- `document\xml\xmlNanoHTTPOpen`
- `document\xml\xmlNanoHTTPOpenRedir`
- `document\xml\xmlNanoHTTPRead`
- `document\xml\xmlNanoHTTPRedir`
- `document\xml\xmlNanoHTTPReturnCode`
- `document\xml\xmlNanoHTTPSave`
- `document\xml\xmlNanoHTTPScanProxy`

<a id="purpose-io"></a>
## Input, output and buffers

Input handlers connect a URI or file to byte reading. Open, read and close form one set; registration selects a handler for a matching source.

- `document\xml\xmlCheckFilename`
- `document\xml\xmlCheckHTTPInput`
- `document\xml\xmlCheckVersion`
- `document\xml\xmlCleanupInputCallbacks`
- `document\xml\xmlFileClose`
- `document\xml\xmlFileMatch`
- `document\xml\xmlFileOpen`
- `document\xml\xmlFileRead`
- `document\xml\xmlIOHTTPClose`
- `document\xml\xmlIOHTTPMatch`
- `document\xml\xmlIOHTTPOpen`
- `document\xml\xmlIOHTTPOpenW`
- `document\xml\xmlIOHTTPRead`
- `document\xml\xmlPopInputCallbacks`
- `document\xml\xmlRegisterDefaultInputCallbacks`
- `document\xml\xmlRegisterHTTPPostCallbacks`
- `document\xml\xmlRegisterInputCallbacks`

[All operator groups](../operators.en.md)
