# Memory, errors and options

Memory, errors and options — the libxml2 library.

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\xml`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L119102) | XML parsing, creation and editing, XPath queries and document validation. |

<a id="purpose-utilities"></a>
## Memory, errors and options

Dictionaries intern names, hash tables associate keys with data, and error handlers deliver diagnostics. Release objects through the API that created them.

### Interned names

| Arguments | Meaning and use |
| --- | --- |
| `dict`, `name`, `len`, `sub`, `prefix`, `str`, `limit` | An interned-string dictionary, a name/length and optional prefix. Sub supplies the parent dictionary for a new child; limit bounds memory usage. |

- [`document\xml\xmlDictCleanup`](../../docs/core_catalog/bindings/document.lm2#L138846)
- [`document\xml\xmlDictCreate`](../../docs/core_catalog/bindings/document.lm2#L138847)
- [`document\xml\xmlDictCreateSub`](../../docs/core_catalog/bindings/document.lm2#L138848)
- [`document\xml\xmlDictExists`](../../docs/core_catalog/bindings/document.lm2#L138849)
- [`document\xml\xmlDictFree`](../../docs/core_catalog/bindings/document.lm2#L138850)
- [`document\xml\xmlDictGetUsage`](../../docs/core_catalog/bindings/document.lm2#L138851)
- [`document\xml\xmlDictLookup`](../../docs/core_catalog/bindings/document.lm2#L138852)
- [`document\xml\xmlDictOwns`](../../docs/core_catalog/bindings/document.lm2#L138853)
- [`document\xml\xmlDictQLookup`](../../docs/core_catalog/bindings/document.lm2#L138854)
- [`document\xml\xmlDictReference`](../../docs/core_catalog/bindings/document.lm2#L138855)
- [`document\xml\xmlDictSetLimit`](../../docs/core_catalog/bindings/document.lm2#L138856)
- [`document\xml\xmlDictSize`](../../docs/core_catalog/bindings/document.lm2#L138857)

### Hash tables

| Arguments | Meaning and use |
| --- | --- |
| `hash`, `name`, `name2`, `userdata`, `name3`, `dealloc`, `data`, `scan` | A hash table with a one-to-three-name key and value. Scan/dealloc/copy defines traversal, value cleanup and copying. |

- [`document\xml\xmlHashAdd`](../../docs/core_catalog/bindings/document.lm2#L138953)
- [`document\xml\xmlHashAdd2`](../../docs/core_catalog/bindings/document.lm2#L138954)
- [`document\xml\xmlHashAdd3`](../../docs/core_catalog/bindings/document.lm2#L138955)
- [`document\xml\xmlHashAddEntry`](../../docs/core_catalog/bindings/document.lm2#L138956)
- [`document\xml\xmlHashAddEntry2`](../../docs/core_catalog/bindings/document.lm2#L138957)
- [`document\xml\xmlHashAddEntry3`](../../docs/core_catalog/bindings/document.lm2#L138958)
- [`document\xml\xmlHashCopy`](../../docs/core_catalog/bindings/document.lm2#L138959)
- [`document\xml\xmlHashCopySafe`](../../docs/core_catalog/bindings/document.lm2#L138960)
- [`document\xml\xmlHashCreate`](../../docs/core_catalog/bindings/document.lm2#L138961)
- [`document\xml\xmlHashCreateDict`](../../docs/core_catalog/bindings/document.lm2#L138962)
- [`document\xml\xmlHashDefaultDeallocator`](../../docs/core_catalog/bindings/document.lm2#L138963)
- [`document\xml\xmlHashFree`](../../docs/core_catalog/bindings/document.lm2#L138964)
- [`document\xml\xmlHashLookup`](../../docs/core_catalog/bindings/document.lm2#L138965)
- [`document\xml\xmlHashLookup2`](../../docs/core_catalog/bindings/document.lm2#L138966)
- [`document\xml\xmlHashLookup3`](../../docs/core_catalog/bindings/document.lm2#L138967)
- [`document\xml\xmlHashQLookup`](../../docs/core_catalog/bindings/document.lm2#L138968)
- [`document\xml\xmlHashQLookup2`](../../docs/core_catalog/bindings/document.lm2#L138969)
- [`document\xml\xmlHashQLookup3`](../../docs/core_catalog/bindings/document.lm2#L138970)
- [`document\xml\xmlHashRemoveEntry`](../../docs/core_catalog/bindings/document.lm2#L138971)
- [`document\xml\xmlHashRemoveEntry2`](../../docs/core_catalog/bindings/document.lm2#L138972)
- [`document\xml\xmlHashRemoveEntry3`](../../docs/core_catalog/bindings/document.lm2#L138973)
- [`document\xml\xmlHashScan`](../../docs/core_catalog/bindings/document.lm2#L138974)
- [`document\xml\xmlHashScan3`](../../docs/core_catalog/bindings/document.lm2#L138975)
- [`document\xml\xmlHashScanFull`](../../docs/core_catalog/bindings/document.lm2#L138976)
- [`document\xml\xmlHashScanFull3`](../../docs/core_catalog/bindings/document.lm2#L138977)
- [`document\xml\xmlHashSize`](../../docs/core_catalog/bindings/document.lm2#L138978)
- [`document\xml\xmlHashUpdateEntry`](../../docs/core_catalog/bindings/document.lm2#L138979)
- [`document\xml\xmlHashUpdateEntry2`](../../docs/core_catalog/bindings/document.lm2#L138980)
- [`document\xml\xmlHashUpdateEntry3`](../../docs/core_catalog/bindings/document.lm2#L138981)

### Memory allocation and accounting

| Arguments | Meaning and use |
| --- | --- |
| `size`, `ptr`, `freeFunc`, `mallocFunc`, `reallocFunc`, `strdupFunc`, `file`, `line` | Allocation size/address and a compatible allocator set. File/line identifies the allocation site for memory accounting. |

- [`document\xml\xmlCleanupMemory`](../../docs/core_catalog/bindings/document.lm2#L138741)
- [`document\xml\xmlGcMemGet`](../../docs/core_catalog/bindings/document.lm2#L138919)
- [`document\xml\xmlGcMemSetup`](../../docs/core_catalog/bindings/document.lm2#L138920)
- [`document\xml\xmlInitMemory`](../../docs/core_catalog/bindings/document.lm2#L138990)
- [`document\xml\xmlMallocAtomicLoc`](../../docs/core_catalog/bindings/document.lm2#L139049)
- [`document\xml\xmlMallocLoc`](../../docs/core_catalog/bindings/document.lm2#L139050)
- [`document\xml\xmlMemBlocks`](../../docs/core_catalog/bindings/document.lm2#L139051)
- [`document\xml\xmlMemDisplay`](../../docs/core_catalog/bindings/document.lm2#L139052)
- [`document\xml\xmlMemDisplayLast`](../../docs/core_catalog/bindings/document.lm2#L139053)
- [`document\xml\xmlMemFree`](../../docs/core_catalog/bindings/document.lm2#L139054)
- [`document\xml\xmlMemGet`](../../docs/core_catalog/bindings/document.lm2#L139055)
- [`document\xml\xmlMemMalloc`](../../docs/core_catalog/bindings/document.lm2#L139056)
- [`document\xml\xmlMemRealloc`](../../docs/core_catalog/bindings/document.lm2#L139057)
- [`document\xml\xmlMemSetup`](../../docs/core_catalog/bindings/document.lm2#L139058)
- [`document\xml\xmlMemShow`](../../docs/core_catalog/bindings/document.lm2#L139059)
- [`document\xml\xmlMemSize`](../../docs/core_catalog/bindings/document.lm2#L139060)
- [`document\xml\xmlMemStrdupLoc`](../../docs/core_catalog/bindings/document.lm2#L139061)
- [`document\xml\xmlMemUsed`](../../docs/core_catalog/bindings/document.lm2#L139062)
- [`document\xml\xmlMemoryStrdup`](../../docs/core_catalog/bindings/document.lm2#L139064)
- [`document\xml\xmlModuleFree`](../../docs/core_catalog/bindings/document.lm2#L139066)
- [`document\xml\xmlReallocLoc`](../../docs/core_catalog/bindings/document.lm2#L139304)

### Diagnostics

| Arguments | Meaning and use |
| --- | --- |
| `ctx` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `handler`, `ctx`, `err`, `module`, `data`, `channel`, `from`, `to` | An error, copy/result location and diagnostic handler with user state. Module identifies a loaded module for support operations. |

- [`document\xml\xmlCopyError`](../../docs/core_catalog/bindings/document.lm2#L138758)
- [`document\xml\xmlFormatError`](../../docs/core_catalog/bindings/document.lm2#L138886)
- [`document\xml\xmlGetLastError`](../../docs/core_catalog/bindings/document.lm2#L138938)
- [`document\xml\xmlInitializeDict`](../../docs/core_catalog/bindings/document.lm2#L138996)
- [`document\xml\xmlModuleClose`](../../docs/core_catalog/bindings/document.lm2#L139065)
- [`document\xml\xmlModuleOpen`](../../docs/core_catalog/bindings/document.lm2#L139067)
- [`document\xml\xmlModuleSymbol`](../../docs/core_catalog/bindings/document.lm2#L139068)
- [`document\xml\xmlResetError`](../../docs/core_catalog/bindings/document.lm2#L139333)
- [`document\xml\xmlResetLastError`](../../docs/core_catalog/bindings/document.lm2#L139334)
- [`document\xml\xmlSetGenericErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L139403)
- [`document\xml\xmlSetStructuredErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L139408)
- [`document\xml\xmlThrDefSetGenericErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L139613)
- [`document\xml\xmlThrDefSetStructuredErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L139614)

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)
