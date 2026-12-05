# Memory, errors and options

Memory, errors and options — the libxml2 library.

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\xml`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) | XML parsing, creation and editing, XPath queries and document validation. |

<a id="purpose-utilities"></a>
## Memory, errors and options

Dictionaries intern names, hash tables associate keys with data, and error handlers deliver diagnostics. Release objects through the API that created them.

### Interned names

| Arguments | Meaning and use |
| --- | --- |
| `dict`, `name`, `len`, `sub`, `prefix`, `str`, `limit` | An interned-string dictionary, a name/length and optional prefix. Sub supplies the parent dictionary for a new child; limit bounds memory usage. |

- [`document\xml\xmlDictCleanup`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L11895)
- [`document\xml\xmlDictCreate`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15969)
- [`document\xml\xmlDictCreateSub`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15980)
- [`document\xml\xmlDictExists`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15992)
- [`document\xml\xmlDictFree`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16006)
- [`document\xml\xmlDictGetUsage`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16018)
- [`document\xml\xmlDictLookup`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16030)
- [`document\xml\xmlDictOwns`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16044)
- [`document\xml\xmlDictQLookup`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16057)
- [`document\xml\xmlDictReference`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16071)
- [`document\xml\xmlDictSetLimit`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16083)
- [`document\xml\xmlDictSize`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16096)

### Hash tables

| Arguments | Meaning and use |
| --- | --- |
| `hash`, `name`, `name2`, `userdata`, `name3`, `dealloc`, `data`, `scan` | A hash table with a one-to-three-name key and value. Scan/dealloc/copy defines traversal, value cleanup and copying. |

- [`document\xml\xmlHashAdd`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17304)
- [`document\xml\xmlHashAdd2`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17318)
- [`document\xml\xmlHashAdd3`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17333)
- [`document\xml\xmlHashAddEntry`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17349)
- [`document\xml\xmlHashAddEntry2`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17363)
- [`document\xml\xmlHashAddEntry3`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17378)
- [`document\xml\xmlHashCopy`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17394)
- [`document\xml\xmlHashCopySafe`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17407)
- [`document\xml\xmlHashCreate`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17421)
- [`document\xml\xmlHashCreateDict`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17433)
- [`document\xml\xmlHashDefaultDeallocator`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17446)
- [`document\xml\xmlHashFree`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17459)
- [`document\xml\xmlHashLookup`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17472)
- [`document\xml\xmlHashLookup2`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17485)
- [`document\xml\xmlHashLookup3`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17499)
- [`document\xml\xmlHashQLookup`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17514)
- [`document\xml\xmlHashQLookup2`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17528)
- [`document\xml\xmlHashQLookup3`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17544)
- [`document\xml\xmlHashRemoveEntry`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17562)
- [`document\xml\xmlHashRemoveEntry2`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17576)
- [`document\xml\xmlHashRemoveEntry3`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17591)
- [`document\xml\xmlHashScan`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17607)
- [`document\xml\xmlHashScan3`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17621)
- [`document\xml\xmlHashScanFull`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17638)
- [`document\xml\xmlHashScanFull3`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17652)
- [`document\xml\xmlHashSize`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17669)
- [`document\xml\xmlHashUpdateEntry`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17681)
- [`document\xml\xmlHashUpdateEntry2`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17696)
- [`document\xml\xmlHashUpdateEntry3`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17712)

### Memory allocation and accounting

| Arguments | Meaning and use |
| --- | --- |
| `size`, `ptr`, `freeFunc`, `mallocFunc`, `reallocFunc`, `strdupFunc`, `file`, `line` | Allocation size/address and a compatible allocator set. File/line identifies the allocation site for memory accounting. |

- [`document\xml\xmlCleanupMemory`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L11870)
- [`document\xml\xmlGcMemGet`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16878)
- [`document\xml\xmlGcMemSetup`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16894)
- [`document\xml\xmlInitMemory`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L11916)
- [`document\xml\xmlMallocAtomicLoc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18339)
- [`document\xml\xmlMallocLoc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18353)
- [`document\xml\xmlMemBlocks`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12036)
- [`document\xml\xmlMemDisplay`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18367)
- [`document\xml\xmlMemDisplayLast`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18379)
- [`document\xml\xmlMemFree`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18392)
- [`document\xml\xmlMemGet`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18404)
- [`document\xml\xmlMemMalloc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18419)
- [`document\xml\xmlMemRealloc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18431)
- [`document\xml\xmlMemSetup`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18444)
- [`document\xml\xmlMemShow`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18459)
- [`document\xml\xmlMemSize`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18472)
- [`document\xml\xmlMemStrdupLoc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18484)
- [`document\xml\xmlMemUsed`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12042)
- [`document\xml\xmlMemoryStrdup`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18498)
- [`document\xml\xmlModuleFree`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18522)
- [`document\xml\xmlReallocLoc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21602)

### Diagnostics

| Arguments | Meaning and use |
| --- | --- |
| `ctx` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `handler`, `ctx`, `err`, `module`, `data`, `channel`, `from`, `to` | An error, copy/result location and diagnostic handler with user state. Module identifies a loaded module for support operations. |

- [`document\xml\xmlCopyError`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14807)
- [`document\xml\xmlFormatError`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16479)
- [`document\xml\xmlGetLastError`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17112)
- [`document\xml\xmlInitializeDict`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L11937)
- [`document\xml\xmlModuleClose`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18510)
- [`document\xml\xmlModuleOpen`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18534)
- [`document\xml\xmlModuleSymbol`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18547)
- [`document\xml\xmlResetError`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22254)
- [`document\xml\xmlResetLastError`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12109)
- [`document\xml\xmlSetGenericErrorFunc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24117)
- [`document\xml\xmlSetStructuredErrorFunc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24185)
- [`document\xml\xmlThrDefSetGenericErrorFunc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26803)
- [`document\xml\xmlThrDefSetStructuredErrorFunc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26816)

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)
