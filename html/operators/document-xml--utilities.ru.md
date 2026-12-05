# Память, ошибки и параметры

Память, ошибки и параметры — библиотека libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-utilities"></a>
## Память, ошибки и параметры

Словари интернируют имена, хеш-таблицы связывают ключи с данными, а обработчики ошибок передают диагностику. Объекты освобождаются тем API, которое их создало.

### Интернированные имена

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

### Хеш-таблицы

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

### Выделение и учёт памяти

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

### Диагностика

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

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
