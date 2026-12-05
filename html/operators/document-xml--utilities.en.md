# Memory, errors and options

Memory, errors and options — the libxml2 library.

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)

Group: `document\xml`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) | XML parsing, creation and editing, XPath queries and document validation. |

<a id="purpose-utilities"></a>
## Memory, errors and options

Dictionaries intern names, hash tables associate keys with data, and error handlers deliver diagnostics. Release objects through the API that created them.

### Interned names

- `document\xml\xmlDictCleanup`
- `document\xml\xmlDictCreate`
- `document\xml\xmlDictCreateSub`
- `document\xml\xmlDictExists`
- `document\xml\xmlDictFree`
- `document\xml\xmlDictGetUsage`
- `document\xml\xmlDictLookup`
- `document\xml\xmlDictOwns`
- `document\xml\xmlDictQLookup`
- `document\xml\xmlDictReference`
- `document\xml\xmlDictSetLimit`
- `document\xml\xmlDictSize`

### Hash tables

- `document\xml\xmlHashAdd`
- `document\xml\xmlHashAdd2`
- `document\xml\xmlHashAdd3`
- `document\xml\xmlHashAddEntry`
- `document\xml\xmlHashAddEntry2`
- `document\xml\xmlHashAddEntry3`
- `document\xml\xmlHashCopy`
- `document\xml\xmlHashCopySafe`
- `document\xml\xmlHashCreate`
- `document\xml\xmlHashCreateDict`
- `document\xml\xmlHashDefaultDeallocator`
- `document\xml\xmlHashFree`
- `document\xml\xmlHashLookup`
- `document\xml\xmlHashLookup2`
- `document\xml\xmlHashLookup3`
- `document\xml\xmlHashQLookup`
- `document\xml\xmlHashQLookup2`
- `document\xml\xmlHashQLookup3`
- `document\xml\xmlHashRemoveEntry`
- `document\xml\xmlHashRemoveEntry2`
- `document\xml\xmlHashRemoveEntry3`
- `document\xml\xmlHashScan`
- `document\xml\xmlHashScan3`
- `document\xml\xmlHashScanFull`
- `document\xml\xmlHashScanFull3`
- `document\xml\xmlHashSize`
- `document\xml\xmlHashUpdateEntry`
- `document\xml\xmlHashUpdateEntry2`
- `document\xml\xmlHashUpdateEntry3`

### Memory allocation and accounting

- `document\xml\xmlCleanupMemory`
- `document\xml\xmlGcMemGet`
- `document\xml\xmlGcMemSetup`
- `document\xml\xmlInitMemory`
- `document\xml\xmlMallocAtomicLoc`
- `document\xml\xmlMallocLoc`
- `document\xml\xmlMemBlocks`
- `document\xml\xmlMemDisplay`
- `document\xml\xmlMemDisplayLast`
- `document\xml\xmlMemFree`
- `document\xml\xmlMemGet`
- `document\xml\xmlMemMalloc`
- `document\xml\xmlMemRealloc`
- `document\xml\xmlMemSetup`
- `document\xml\xmlMemShow`
- `document\xml\xmlMemSize`
- `document\xml\xmlMemStrdupLoc`
- `document\xml\xmlMemUsed`
- `document\xml\xmlMemoryStrdup`
- `document\xml\xmlModuleFree`
- `document\xml\xmlReallocLoc`

### Diagnostics

- `document\xml\xmlCopyError`
- `document\xml\xmlFormatError`
- `document\xml\xmlGetLastError`
- `document\xml\xmlInitializeDict`
- `document\xml\xmlModuleClose`
- `document\xml\xmlModuleOpen`
- `document\xml\xmlModuleSymbol`
- `document\xml\xmlResetError`
- `document\xml\xmlResetLastError`
- `document\xml\xmlSetGenericErrorFunc`
- `document\xml\xmlSetStructuredErrorFunc`
- `document\xml\xmlThrDefSetGenericErrorFunc`
- `document\xml\xmlThrDefSetStructuredErrorFunc`

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)
