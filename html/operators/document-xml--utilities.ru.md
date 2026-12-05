# Память, ошибки и параметры

Память, ошибки и параметры — библиотека libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L107336) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-utilities"></a>
## Память, ошибки и параметры

Словари интернируют имена, хеш-таблицы связывают ключи с данными, а обработчики ошибок передают диагностику. Объекты освобождаются тем API, которое их создало.

### Интернированные имена

| Аргументы | Назначение и использование |
| --- | --- |
| `dict`, `name`, `len`, `sub`, `prefix`, `str`, `limit` | Словарь интернированных строк, имя с длиной и необязательным префиксом. Sub задаёт родительский словарь для нового дочернего, limit ограничивает занимаемую память. |

- [`document\xml\xmlDictCleanup`](../../docs/core_catalog/bindings/document.lm2#L116135)
- [`document\xml\xmlDictCreate`](../../docs/core_catalog/bindings/document.lm2#L110702)
- [`document\xml\xmlDictCreateSub`](../../docs/core_catalog/bindings/document.lm2#L115420)
- [`document\xml\xmlDictExists`](../../docs/core_catalog/bindings/document.lm2#L109001)
- [`document\xml\xmlDictFree`](../../docs/core_catalog/bindings/document.lm2#L113022)
- [`document\xml\xmlDictGetUsage`](../../docs/core_catalog/bindings/document.lm2#L113027)
- [`document\xml\xmlDictLookup`](../../docs/core_catalog/bindings/document.lm2#L109006)
- [`document\xml\xmlDictOwns`](../../docs/core_catalog/bindings/document.lm2#L113060)
- [`document\xml\xmlDictQLookup`](../../docs/core_catalog/bindings/document.lm2#L113049)
- [`document\xml\xmlDictReference`](../../docs/core_catalog/bindings/document.lm2#L113032)
- [`document\xml\xmlDictSetLimit`](../../docs/core_catalog/bindings/document.lm2#L110500)
- [`document\xml\xmlDictSize`](../../docs/core_catalog/bindings/document.lm2#L113037)

### Хеш-таблицы

| Аргументы | Назначение и использование |
| --- | --- |
| `hash`, `name`, `name2`, `userdata`, `name3`, `dealloc`, `data`, `scan` | Хеш-таблица с составным ключом из одного–трёх имён и значением. Scan/dealloc/copy задают обход, освобождение и копирование значений. |

- [`document\xml\xmlHashAdd`](../../docs/core_catalog/bindings/document.lm2#L113932)
- [`document\xml\xmlHashAdd2`](../../docs/core_catalog/bindings/document.lm2#L113915)
- [`document\xml\xmlHashAdd3`](../../docs/core_catalog/bindings/document.lm2#L113897)
- [`document\xml\xmlHashAddEntry`](../../docs/core_catalog/bindings/document.lm2#L113937)
- [`document\xml\xmlHashAddEntry2`](../../docs/core_catalog/bindings/document.lm2#L113920)
- [`document\xml\xmlHashAddEntry3`](../../docs/core_catalog/bindings/document.lm2#L113902)
- [`document\xml\xmlHashCopy`](../../docs/core_catalog/bindings/document.lm2#L108402)
- [`document\xml\xmlHashCopySafe`](../../docs/core_catalog/bindings/document.lm2#L108508)
- [`document\xml\xmlHashCreate`](../../docs/core_catalog/bindings/document.lm2#L107352)
- [`document\xml\xmlHashCreateDict`](../../docs/core_catalog/bindings/document.lm2#L107387)
- [`document\xml\xmlHashDefaultDeallocator`](../../docs/core_catalog/bindings/document.lm2#L113524)
- [`document\xml\xmlHashFree`](../../docs/core_catalog/bindings/document.lm2#L108413)
- [`document\xml\xmlHashLookup`](../../docs/core_catalog/bindings/document.lm2#L113858)
- [`document\xml\xmlHashLookup2`](../../docs/core_catalog/bindings/document.lm2#L113870)
- [`document\xml\xmlHashLookup3`](../../docs/core_catalog/bindings/document.lm2#L113883)
- [`document\xml\xmlHashQLookup`](../../docs/core_catalog/bindings/document.lm2#L113949)
- [`document\xml\xmlHashQLookup2`](../../docs/core_catalog/bindings/document.lm2#L113963)
- [`document\xml\xmlHashQLookup3`](../../docs/core_catalog/bindings/document.lm2#L113979)
- [`document\xml\xmlHashRemoveEntry`](../../docs/core_catalog/bindings/document.lm2#L109564)
- [`document\xml\xmlHashRemoveEntry2`](../../docs/core_catalog/bindings/document.lm2#L110279)
- [`document\xml\xmlHashRemoveEntry3`](../../docs/core_catalog/bindings/document.lm2#L109917)
- [`document\xml\xmlHashScan`](../../docs/core_catalog/bindings/document.lm2#L108610)
- [`document\xml\xmlHashScan3`](../../docs/core_catalog/bindings/document.lm2#L110207)
- [`document\xml\xmlHashScanFull`](../../docs/core_catalog/bindings/document.lm2#L108615)
- [`document\xml\xmlHashScanFull3`](../../docs/core_catalog/bindings/document.lm2#L110212)
- [`document\xml\xmlHashSize`](../../docs/core_catalog/bindings/document.lm2#L113847)
- [`document\xml\xmlHashUpdateEntry`](../../docs/core_catalog/bindings/document.lm2#L110292)
- [`document\xml\xmlHashUpdateEntry2`](../../docs/core_catalog/bindings/document.lm2#L109931)
- [`document\xml\xmlHashUpdateEntry3`](../../docs/core_catalog/bindings/document.lm2#L110463)

### Выделение и учёт памяти

| Аргументы | Назначение и использование |
| --- | --- |
| `size`, `ptr`, `freeFunc`, `mallocFunc`, `reallocFunc`, `strdupFunc`, `file`, `line` | Размер/адрес выделения и согласованный набор аллокаторов. File/line задают место выделения для учёта памяти. |

- [`document\xml\xmlCleanupMemory`](../../docs/core_catalog/bindings/document.lm2#L116125)
- [`document\xml\xmlGcMemGet`](../../docs/core_catalog/bindings/document.lm2#L113771)
- [`document\xml\xmlGcMemSetup`](../../docs/core_catalog/bindings/document.lm2#L110778)
- [`document\xml\xmlInitMemory`](../../docs/core_catalog/bindings/document.lm2#L116101)
- [`document\xml\xmlMallocAtomicLoc`](../../docs/core_catalog/bindings/document.lm2#L110635)
- [`document\xml\xmlMallocLoc`](../../docs/core_catalog/bindings/document.lm2#L110640)
- [`document\xml\xmlMemBlocks`](../../docs/core_catalog/bindings/document.lm2#L116105)
- [`document\xml\xmlMemDisplay`](../../docs/core_catalog/bindings/document.lm2#L113757)
- [`document\xml\xmlMemDisplayLast`](../../docs/core_catalog/bindings/document.lm2#L108348)
- [`document\xml\xmlMemFree`](../../docs/core_catalog/bindings/document.lm2#L114755)
- [`document\xml\xmlMemGet`](../../docs/core_catalog/bindings/document.lm2#L113784)
- [`document\xml\xmlMemMalloc`](../../docs/core_catalog/bindings/document.lm2#L116023)
- [`document\xml\xmlMemRealloc`](../../docs/core_catalog/bindings/document.lm2#L110522)
- [`document\xml\xmlMemSetup`](../../docs/core_catalog/bindings/document.lm2#L110791)
- [`document\xml\xmlMemShow`](../../docs/core_catalog/bindings/document.lm2#L107747)
- [`document\xml\xmlMemSize`](../../docs/core_catalog/bindings/document.lm2#L114760)
- [`document\xml\xmlMemStrdupLoc`](../../docs/core_catalog/bindings/document.lm2#L109243)
- [`document\xml\xmlMemUsed`](../../docs/core_catalog/bindings/document.lm2#L116107)
- [`document\xml\xmlMemoryStrdup`](../../docs/core_catalog/bindings/document.lm2#L115277)
- [`document\xml\xmlModuleFree`](../../docs/core_catalog/bindings/document.lm2#L114209)
- [`document\xml\xmlReallocLoc`](../../docs/core_catalog/bindings/document.lm2#L110536)

### Диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `handler`, `ctx`, `err`, `module`, `data`, `channel`, `from`, `to` | Ошибка, место копирования/результата и обработчик диагностики с пользовательским состоянием. Module выбирает загруженный модуль для служебных операций. |

- [`document\xml\xmlCopyError`](../../docs/core_catalog/bindings/document.lm2#L113795)
- [`document\xml\xmlFormatError`](../../docs/core_catalog/bindings/document.lm2#L108598)
- [`document\xml\xmlGetLastError`](../../docs/core_catalog/bindings/document.lm2#L110717)
- [`document\xml\xmlInitializeDict`](../../docs/core_catalog/bindings/document.lm2#L116103)
- [`document\xml\xmlModuleClose`](../../docs/core_catalog/bindings/document.lm2#L114204)
- [`document\xml\xmlModuleOpen`](../../docs/core_catalog/bindings/document.lm2#L107736)
- [`document\xml\xmlModuleSymbol`](../../docs/core_catalog/bindings/document.lm2#L114221)
- [`document\xml\xmlResetError`](../../docs/core_catalog/bindings/document.lm2#L113534)
- [`document\xml\xmlResetLastError`](../../docs/core_catalog/bindings/document.lm2#L116161)
- [`document\xml\xmlSetGenericErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L108360)
- [`document\xml\xmlSetStructuredErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L108365)
- [`document\xml\xmlThrDefSetGenericErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L108370)
- [`document\xml\xmlThrDefSetStructuredErrorFunc`](../../docs/core_catalog/bindings/document.lm2#L108375)

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
