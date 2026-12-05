# XML documents

XML documents — the Apache APR-util and libxml2 libraries.

[All operator groups](../operators.en.md)

Group: `document\xml`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) | [Catalog](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx) |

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

- [`document\xml\xmlAutomataCompile`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L337)
- [`document\xml\xmlAutomataGetInitState`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L338)
- [`document\xml\xmlAutomataIsDeterminist`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L339)
- [`document\xml\xmlAutomataNewAllTrans`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L340)
- [`document\xml\xmlAutomataNewCountTrans`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L341)
- [`document\xml\xmlAutomataNewCountTrans2`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L342)
- [`document\xml\xmlAutomataNewCountedTrans`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L343)
- [`document\xml\xmlAutomataNewCounter`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L344)
- [`document\xml\xmlAutomataNewCounterTrans`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L345)
- [`document\xml\xmlAutomataNewEpsilon`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L346)
- [`document\xml\xmlAutomataNewNegTrans`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L347)
- [`document\xml\xmlAutomataNewOnceTrans`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L348)
- [`document\xml\xmlAutomataNewOnceTrans2`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L349)
- [`document\xml\xmlAutomataNewState`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L350)
- [`document\xml\xmlAutomataNewTransition`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L351)
- [`document\xml\xmlAutomataNewTransition2`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L352)
- [`document\xml\xmlAutomataSetFinalState`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L353)
- [`document\xml\xmlFreeAutomata`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L587)
- [`document\xml\xmlFreePattern`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L608)
- [`document\xml\xmlFreePatternList`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L609)
- [`document\xml\xmlFreeStreamCtxt`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L614)
- [`document\xml\xmlNewAutomata`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L815)
- [`document\xml\xmlPatternCompileSafe`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1004)
- [`document\xml\xmlPatternFromRoot`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1005)
- [`document\xml\xmlPatternGetStreamCtxt`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1006)
- [`document\xml\xmlPatternMatch`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1007)
- [`document\xml\xmlPatternMaxDepth`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1008)
- [`document\xml\xmlPatternMinDepth`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1009)
- [`document\xml\xmlPatternStreamable`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1010)
- [`document\xml\xmlPatterncompile`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1011)
- [`document\xml\xmlRegExecErrInfo`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1045)
- [`document\xml\xmlRegExecNextValues`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1046)
- [`document\xml\xmlRegExecPushString`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1047)
- [`document\xml\xmlRegExecPushString2`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1048)
- [`document\xml\xmlRegFreeExecCtxt`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1049)
- [`document\xml\xmlRegFreeRegexp`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1050)
- [`document\xml\xmlRegNewExecCtxt`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1051)
- [`document\xml\xmlRegexpCompile`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1052)
- [`document\xml\xmlRegexpExec`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1053)
- [`document\xml\xmlRegexpIsDeterminist`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1054)
- [`document\xml\xmlRegexpPrint`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1055)
- [`document\xml\xmlStreamPop`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1273)
- [`document\xml\xmlStreamPush`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1274)
- [`document\xml\xmlStreamPushAttr`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1275)
- [`document\xml\xmlStreamPushNode`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1276)
- [`document\xml\xmlStreamWantsAnyNode`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1277)
- [`document\xml\xmlTextReaderPreservePattern`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1351)
- [`document\xml\xmlXPtrEval`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1713)
- [`document\xml\xmlXPtrNewContext`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1714)

<a id="purpose-network"></a>
## Retrieving external documents

- [`document\xml\xmlNanoHTTPAuthHeader`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L798)
- [`document\xml\xmlNanoHTTPCleanup`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L799)
- [`document\xml\xmlNanoHTTPClose`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L800)
- [`document\xml\xmlNanoHTTPContentLength`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L801)
- [`document\xml\xmlNanoHTTPEncoding`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L802)
- [`document\xml\xmlNanoHTTPFetch`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L803)
- [`document\xml\xmlNanoHTTPInit`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L804)
- [`document\xml\xmlNanoHTTPMethod`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L805)
- [`document\xml\xmlNanoHTTPMethodRedir`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L806)
- [`document\xml\xmlNanoHTTPMimeType`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L807)
- [`document\xml\xmlNanoHTTPOpen`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L808)
- [`document\xml\xmlNanoHTTPOpenRedir`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L809)
- [`document\xml\xmlNanoHTTPRead`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L810)
- [`document\xml\xmlNanoHTTPRedir`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L811)
- [`document\xml\xmlNanoHTTPReturnCode`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L812)
- [`document\xml\xmlNanoHTTPSave`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L813)
- [`document\xml\xmlNanoHTTPScanProxy`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L814)

<a id="purpose-io"></a>
## Input, output and buffers

- [`document\xml\xmlCheckFilename`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L426)
- [`document\xml\xmlCheckHTTPInput`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L427)
- [`document\xml\xmlCheckVersion`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L431)
- [`document\xml\xmlCleanupInputCallbacks`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L436)
- [`document\xml\xmlFileClose`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L579)
- [`document\xml\xmlFileMatch`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L580)
- [`document\xml\xmlFileOpen`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L581)
- [`document\xml\xmlFileRead`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L582)
- [`document\xml\xmlIOHTTPClose`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L687)
- [`document\xml\xmlIOHTTPMatch`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L688)
- [`document\xml\xmlIOHTTPOpen`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L689)
- [`document\xml\xmlIOHTTPOpenW`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L690)
- [`document\xml\xmlIOHTTPRead`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L691)
- [`document\xml\xmlPopInputCallbacks`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1014)
- [`document\xml\xmlRegisterDefaultInputCallbacks`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1057)
- [`document\xml\xmlRegisterHTTPPostCallbacks`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1059)
- [`document\xml\xmlRegisterInputCallbacks`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L1060)

[All operator groups](../operators.en.md)
