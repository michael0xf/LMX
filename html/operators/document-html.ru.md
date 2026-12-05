# Документы HTML

Документы HTML — библиотеки Hubbub и libxml2.

[Все группы операторов](../operators.ru.md)

Группа: `document\html`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| Hubbub | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.lm3) | [Каталог](../../docs/core_catalog/catalog/netsurf_extra_libhubbub.lmx) |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) | [Каталог](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx) |

## Содержание

- [Разбор HTML](#purpose-parsing)
- [Вывод HTML](#purpose-serialization)
- [Дерево, элементы и свойства](#purpose-tree)

<a id="purpose-parsing"></a>
## Разбор HTML

- [`document\html\htmlAttrAllowed`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L219)
- [`document\html\htmlAutoCloseTag`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L220)
- [`document\html\htmlCreateFileParserCtxt`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L221)
- [`document\html\htmlCreateMemoryParserCtxt`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L222)
- [`document\html\htmlCreatePushParserCtxt`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L223)
- [`document\html\htmlCtxtParseDocument`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L224)
- [`document\html\htmlCtxtReadDoc`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L225)
- [`document\html\htmlCtxtReadFd`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L226)
- [`document\html\htmlCtxtReadFile`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L227)
- [`document\html\htmlCtxtReadIO`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L228)
- [`document\html\htmlCtxtReadMemory`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L229)
- [`document\html\htmlCtxtReset`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L230)
- [`document\html\htmlCtxtSetOptions`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L231)
- [`document\html\htmlCtxtUseOptions`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L232)
- [`document\html\htmlElementAllowedHere`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L240)
- [`document\html\htmlElementStatusHere`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L242)
- [`document\html\htmlEncodeEntities`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L243)
- [`document\html\htmlEntityLookup`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L244)
- [`document\html\htmlEntityValueLookup`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L245)
- [`document\html\htmlFreeParserCtxt`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L246)
- [`document\html\htmlHandleOmittedElem`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L248)
- [`document\html\htmlInitAutoClose`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L249)
- [`document\html\htmlIsAutoClosed`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L250)
- [`document\html\htmlIsScriptAttribute`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L252)
- [`document\html\htmlNewParserCtxt`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L255)
- [`document\html\htmlNewSAXParserCtxt`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L256)
- [`document\html\htmlNodeStatus`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L262)
- [`document\html\htmlParseCharRef`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L263)
- [`document\html\htmlParseChunk`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L264)
- [`document\html\htmlParseDoc`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L265)
- [`document\html\htmlParseDocument`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L266)
- [`document\html\htmlParseElement`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L267)
- [`document\html\htmlParseEntityRef`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L268)
- [`document\html\htmlParseFile`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L269)
- [`document\html\htmlReadDoc`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L270)
- [`document\html\htmlReadFd`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L271)
- [`document\html\htmlReadFile`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L272)
- [`document\html\htmlReadIO`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L273)
- [`document\html\htmlReadMemory`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L274)
- [`document\html\htmlSAXParseDoc`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L276)
- [`document\html\htmlSAXParseFile`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L277)
- [`document\html\htmlTagLookup`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L282)
- [`document\html\htmlUTF8ToHtml`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L283)
- [`document\html\hubbub_parser_completed`](../../docs/core_catalog/catalog/netsurf_extra_libhubbub.lmx#L44)
- [`document\html\hubbub_parser_create`](../../docs/core_catalog/catalog/netsurf_extra_libhubbub.lmx#L45)
- [`document\html\hubbub_parser_destroy`](../../docs/core_catalog/catalog/netsurf_extra_libhubbub.lmx#L46)
- [`document\html\hubbub_parser_insert_chunk`](../../docs/core_catalog/catalog/netsurf_extra_libhubbub.lmx#L47) — Вставить блок данных во входной поток парсера hubbub.
- [`document\html\hubbub_parser_parse_chunk`](../../docs/core_catalog/catalog/netsurf_extra_libhubbub.lmx#L48)
- [`document\html\hubbub_parser_read_charset`](../../docs/core_catalog/catalog/netsurf_extra_libhubbub.lmx#L49)
- [`document\html\hubbub_parser_setopt`](../../docs/core_catalog/catalog/netsurf_extra_libhubbub.lmx#L50)

<a id="example-capi_4cd886a8d69706ad"></a>
### Пример: `document\html\hubbub_parser_completed`

Завершение разбора <p>LMX</p> с получением ровно одного токена EOF.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_netsurf_extra_libhubbub\capi_4cd886a8d69706ad(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `parser` | Живой UTF-8-парсер hubbub с допустимым обработчиком токенов, установленным через `HUBBUB_PARSER_TOKEN_HANDLER`, после успешной передачи точных байтов `<p>LMX</p>`. Завершение ещё не вызывалось. |

Условия примера:

- Синхронный обработчик немедленно записывает данные токена и возвращает `HUBBUB_OK`; заимствованные указатели сохраняются только на время их допустимого использования внутри callback.
- Требуется чтение порядкового значения `hubbub_error`. Парсер и состояние обработчика должны оставаться живыми; после проверок уничтожьте парсер.

В проверке примера ожидается: `0`.

[Пример и проверка результата](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.help.lmx)

<a id="purpose-serialization"></a>
## Вывод HTML

- [`document\html\htmlDocContentDumpFormatOutput`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L235)
- [`document\html\htmlDocContentDumpOutput`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L236)
- [`document\html\htmlDocDump`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L237)
- [`document\html\htmlDocDumpMemory`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L238)
- [`document\html\htmlDocDumpMemoryFormat`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L239)
- [`document\html\htmlNodeDump`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L257)
- [`document\html\htmlNodeDumpFile`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L258)
- [`document\html\htmlNodeDumpFileFormat`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L259)
- [`document\html\htmlNodeDumpFormatOutput`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L260)
- [`document\html\htmlNodeDumpOutput`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L261)
- [`document\html\htmlSaveFile`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L278)
- [`document\html\htmlSaveFileEnc`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L279)
- [`document\html\htmlSaveFileFormat`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L280)

<a id="purpose-tree"></a>
## Дерево, элементы и свойства

- [`document\html\htmlDefaultSAXHandlerInit`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L233)
- [`document\html\htmlGetMetaEncoding`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L247)
- [`document\html\htmlIsBooleanAttr`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L251)
- [`document\html\htmlNewDoc`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L253)
- [`document\html\htmlNewDocNoDtD`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L254)
- [`document\html\htmlSetMetaEncoding`](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx#L281)
- [`document\html\hubbub_error_to_string`](../../docs/core_catalog/catalog/netsurf_extra_libhubbub.lmx#L43)

[Все группы операторов](../operators.ru.md)
