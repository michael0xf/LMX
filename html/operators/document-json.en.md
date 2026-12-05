# JSON data

JSON data — the cJSON, Jansson, jsmn and netCDF libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\json`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Jansson | [Help](../../docs/core_catalog/bindings/acoustic_jansson.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L69502) | Parse, build and serialize JSON with reference-counted values. |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L71239) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| cJSON | [Help](../../docs/core_catalog/bindings/systems_cjson.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L67976) | JSON parsing and construction use an owned tree of cJSON nodes. |
| jsmn | [Help](../../docs/core_catalog/bindings/systems_jsmn.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L71190) | A small allocation-free JSON tokenizer whose tokens are offsets into the caller's original text. |

<a id="adapter-examples"></a>
## Adapter examples in LMX

- [Retrieving allocation and deallocation functions through `json_get_alloc_funcs`](../../docs/core_catalog/signatures/examples/callback_cells.lm2#L4)

## Contents

- [JSON parsing and reading](#purpose-parsing)
- [Objects and fields](#purpose-objects)
- [Arrays and elements](#purpose-arrays)
- [Values and types](#purpose-values)
- [JSON serialization and writing](#purpose-serialization)
- [Contexts, memory and comparison](#purpose-resources)

<a id="purpose-parsing"></a>
## JSON parsing and reading

Jansson and cJSON build value trees. jsmn returns tokens containing offsets into the original text, which must remain available while tokens are read. NCJ supports netCDF's JSON representation.

| Arguments | Meaning and use |
| --- | --- |
| `value`, `input`, `text`, `len`, `buffer_length`, `require_null_terminated`, `return_parse_end`, `js` | JSON text and its length; return_parse_end receives the stopping position, and require_null_terminated requires string termination after JSON. Jsmn uses parser and a supplied tokens array of num_tokens entries. |
| `flags`, `error`, `buffer`, `buflen`, `callback`, `data`, `path` | Parse/output mode, diagnostic error and a text buffer or callback. A Jansson callback receives user data; output/textp receives allocated text where specified. |

- [`document\json\NCJparse`](../../docs/core_catalog/bindings/document.lm2#L71384)
- [`document\json\NCJparsen`](../../docs/core_catalog/bindings/document.lm2#L71398)
- [`document\json\Parse`](../../docs/core_catalog/bindings/document.lm2#L68701)
- [`document\json\ParseWithLength`](../../docs/core_catalog/bindings/document.lm2#L68183)
- [`document\json\ParseWithLengthOpts`](../../docs/core_catalog/bindings/document.lm2#L68197)
- [`document\json\ParseWithOpts`](../../docs/core_catalog/bindings/document.lm2#L68157)
- [`document\json\jsmn_parse`](../../docs/core_catalog/bindings/document.lm2#L71200)
- [`document\json\load_callback`](../../docs/core_catalog/bindings/document.lm2#L69535)
- [`document\json\load_file`](../../docs/core_catalog/bindings/document.lm2#L69868)
- [`document\json\loadb`](../../docs/core_catalog/bindings/document.lm2#L69910)
- [`document\json\loadf`](../../docs/core_catalog/bindings/document.lm2#L69851)
- [`document\json\loadfd`](../../docs/core_catalog/bindings/document.lm2#L69521)
- [`document\json\loads`](../../docs/core_catalog/bindings/document.lm2#L69856)

<a id="example-capi_b68087f984a35ebb"></a>
### Example: `document\json\jsmn_parse`

Tokenize the seven-byte JSON object {"a":1}; expect object, key and primitive tokens.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\json\jsmn\prepared\jsmn_parse(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_parser` | A jsmn_parser freshly initialized by jsmn_init. |
| `arg_js` | A readable buffer containing exactly the seven UTF-8 bytes of {"a":1}. |
| `arg_len` | `7` — Input byte count, excluding any NUL terminator. |
| `arg_tokens` | An admitted writable array of at least three jsmntok_t objects with the selected JSMN_PARENT_LINKS layout. |
| `arg_num_tokens` | `3` — Token capacity. |

Conditions of this example:

- The parser does not allocate or copy text. Keep the original bytes and token array live while consumers interpret token start/end offsets.

The example check expects: `3`.

[LMX example](../../docs/core_catalog/bindings/systems_jsmn.help.lmx#L73) · [LMX test](../../docs/core_catalog/bindings/systems_jsmn.help.lmx#L134)

<a id="purpose-objects"></a>
## Objects and fields

An object maps string keys to values. In cJSON, AddItem transfers node ownership to the container, while AddItemReference adds a reference. In Jansson, _new variants take reference ownership, and lookup normally returns a borrowed reference.

### Creating and populating objects

| Arguments | Meaning and use |
| --- | --- |
| `object`, `value`, `item`, `child`, `newitem` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `name`, `key`, `string`, `key_len` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |
| `number`, `boolean`, `raw` | A scalar, source text or value array used to create JSON. In NCJ, sort denotes the JSON node kind. |

- [`document\json\cJSONUtils_SortObject`](../../docs/core_catalog/bindings/document.lm2#L68428)
- [`document\json\AddArrayToObject`](../../docs/core_catalog/bindings/document.lm2#L68449)
- [`document\json\AddBoolToObject`](../../docs/core_catalog/bindings/document.lm2#L68145)
- [`document\json\AddFalseToObject`](../../docs/core_catalog/bindings/document.lm2#L68454)
- [`document\json\AddItemReferenceToObject`](../../docs/core_catalog/bindings/document.lm2#L68578)
- [`document\json\AddItemToObject`](../../docs/core_catalog/bindings/document.lm2#L68583)
- [`document\json\AddItemToObjectCS`](../../docs/core_catalog/bindings/document.lm2#L68588)
- [`document\json\AddNullToObject`](../../docs/core_catalog/bindings/document.lm2#L68459)
- [`document\json\AddNumberToObject`](../../docs/core_catalog/bindings/document.lm2#L68120)
- [`document\json\AddObjectToObject`](../../docs/core_catalog/bindings/document.lm2#L68464)
- [`document\json\AddRawToObject`](../../docs/core_catalog/bindings/document.lm2#L68481)
- [`document\json\AddStringToObject`](../../docs/core_catalog/bindings/document.lm2#L68493)
- [`document\json\AddTrueToObject`](../../docs/core_catalog/bindings/document.lm2#L68469)
- [`document\json\CreateObject`](../../docs/core_catalog/bindings/document.lm2#L68222)
- [`document\json\CreateObjectReference`](../../docs/core_catalog/bindings/document.lm2#L68292)
- [`document\json\DeleteItemFromObject`](../../docs/core_catalog/bindings/document.lm2#L68536)
- [`document\json\DetachItemFromObject`](../../docs/core_catalog/bindings/document.lm2#L68546)
- [`document\json\IsObject`](../../docs/core_catalog/bindings/document.lm2#L68383)
- [`document\json\ReplaceItemInObject`](../../docs/core_catalog/bindings/document.lm2#L68600)
- [`document\json\object`](../../docs/core_catalog/bindings/document.lm2#L69940)
- [`document\json\object_set`](../../docs/core_catalog/bindings/document.lm2#L70207)
- [`document\json\object_set_new`](../../docs/core_catalog/bindings/document.lm2#L70212)
- [`document\json\object_set_new_nocheck`](../../docs/core_catalog/bindings/document.lm2#L70217)
- [`document\json\object_set_nocheck`](../../docs/core_catalog/bindings/document.lm2#L70222)
- [`document\json\object_setn`](../../docs/core_catalog/bindings/document.lm2#L69719)
- [`document\json\object_setn_new`](../../docs/core_catalog/bindings/document.lm2#L69724)
- [`document\json\object_setn_new_nocheck`](../../docs/core_catalog/bindings/document.lm2#L69729)
- [`document\json\object_setn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L69734)
- [`document\json\object_update`](../../docs/core_catalog/bindings/document.lm2#L70233)
- [`document\json\object_update_existing`](../../docs/core_catalog/bindings/document.lm2#L70238)
- [`document\json\object_update_existing_new`](../../docs/core_catalog/bindings/document.lm2#L70243)
- [`document\json\object_update_missing`](../../docs/core_catalog/bindings/document.lm2#L70248)
- [`document\json\object_update_missing_new`](../../docs/core_catalog/bindings/document.lm2#L70253)
- [`document\json\object_update_new`](../../docs/core_catalog/bindings/document.lm2#L70258)
- [`document\json\object_update_recursive`](../../docs/core_catalog/bindings/document.lm2#L70263)

### Finding and iterating fields

| Arguments | Meaning and use |
| --- | --- |
| `object`, `value` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `iter`, `key`, `string`, `key_len` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |

- [`document\json\GetObjectItem`](../../docs/core_catalog/bindings/document.lm2#L68556)
- [`document\json\GetObjectItemCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L68561)
- [`document\json\HasObjectItem`](../../docs/core_catalog/bindings/document.lm2#L68566)
- [`document\json\object_get`](../../docs/core_catalog/bindings/document.lm2#L70190)
- [`document\json\object_getn`](../../docs/core_catalog/bindings/document.lm2#L69658)
- [`document\json\object_iter`](../../docs/core_catalog/bindings/document.lm2#L70141)
- [`document\json\object_iter_at`](../../docs/core_catalog/bindings/document.lm2#L70195)
- [`document\json\object_iter_key`](../../docs/core_catalog/bindings/document.lm2#L70053)
- [`document\json\object_iter_key_len`](../../docs/core_catalog/bindings/document.lm2#L70058)
- [`document\json\object_iter_next`](../../docs/core_catalog/bindings/document.lm2#L70157)
- [`document\json\object_iter_set`](../../docs/core_catalog/bindings/document.lm2#L70169)
- [`document\json\object_iter_set_new`](../../docs/core_catalog/bindings/document.lm2#L70174)
- [`document\json\object_iter_value`](../../docs/core_catalog/bindings/document.lm2#L70063)
- [`document\json\object_key_to_iter`](../../docs/core_catalog/bindings/document.lm2#L70103)
- [`document\json\object_size`](../../docs/core_catalog/bindings/document.lm2#L70146)

### Updating, detaching and deleting

| Arguments | Meaning and use |
| --- | --- |
| `object`, `newitem`, `target` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `string`, `key`, `key_len` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |

- [`document\json\cJSONUtils_FindPointerFromObjectTo`](../../docs/core_catalog/bindings/document.lm2#L68616)
- [`document\json\cJSONUtils_SortObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L68433)
- [`document\json\DeleteItemFromObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L68541)
- [`document\json\DetachItemFromObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L68551)
- [`document\json\ReplaceItemInObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L68605)
- [`document\json\object_clear`](../../docs/core_catalog/bindings/document.lm2#L70136)
- [`document\json\object_del`](../../docs/core_catalog/bindings/document.lm2#L70185)
- [`document\json\object_deln`](../../docs/core_catalog/bindings/document.lm2#L69653)
- [`document\json\object_seed`](../../docs/core_catalog/bindings/document.lm2#L71034)

<a id="purpose-arrays"></a>
## Arrays and elements

An array stores ordered values. An index selects an element and size counts elements; insertion, replacement, detachment and deletion differ in how node ownership is handled.

| Arguments | Meaning and use |
| --- | --- |
| `array`, `value`, `item`, `parent`, `newitem`, `child`, `replacement` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `index`, `which`, `count`, `ind` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |
| `numbers`, `strings` | A scalar, source text or value array used to create JSON. In NCJ, sort denotes the JSON node kind. |

- [`document\json\cJSONUtils_AddPatchToArray`](../../docs/core_catalog/bindings/document.lm2#L68277)
- [`document\json\AddItemReferenceToArray`](../../docs/core_catalog/bindings/document.lm2#L68259)
- [`document\json\AddItemToArray`](../../docs/core_catalog/bindings/document.lm2#L68264)
- [`document\json\CreateArray`](../../docs/core_catalog/bindings/document.lm2#L68207)
- [`document\json\CreateArrayReference`](../../docs/core_catalog/bindings/document.lm2#L68287)
- [`document\json\CreateDoubleArray`](../../docs/core_catalog/bindings/document.lm2#L68055)
- [`document\json\CreateFloatArray`](../../docs/core_catalog/bindings/document.lm2#L68060)
- [`document\json\CreateIntArray`](../../docs/core_catalog/bindings/document.lm2#L68065)
- [`document\json\CreateStringArray`](../../docs/core_catalog/bindings/document.lm2#L68076)
- [`document\json\DeleteItemFromArray`](../../docs/core_catalog/bindings/document.lm2#L68028)
- [`document\json\DetachItemFromArray`](../../docs/core_catalog/bindings/document.lm2#L68033)
- [`document\json\DetachItemViaPointer`](../../docs/core_catalog/bindings/document.lm2#L68638)
- [`document\json\GetArrayItem`](../../docs/core_catalog/bindings/document.lm2#L68017)
- [`document\json\GetArraySize`](../../docs/core_catalog/bindings/document.lm2#L68248)
- [`document\json\InsertItemInArray`](../../docs/core_catalog/bindings/document.lm2#L68102)
- [`document\json\IsArray`](../../docs/core_catalog/bindings/document.lm2#L68353)
- [`document\json\ReplaceItemInArray`](../../docs/core_catalog/bindings/document.lm2#L68107)
- [`document\json\ReplaceItemViaPointer`](../../docs/core_catalog/bindings/document.lm2#L68650)
- [`document\json\array`](../../docs/core_catalog/bindings/document.lm2#L69920)
- [`document\json\array_append`](../../docs/core_catalog/bindings/document.lm2#L70018)
- [`document\json\array_append_new`](../../docs/core_catalog/bindings/document.lm2#L70023)
- [`document\json\array_clear`](../../docs/core_catalog/bindings/document.lm2#L69991)
- [`document\json\array_extend`](../../docs/core_catalog/bindings/document.lm2#L70007)
- [`document\json\array_get`](../../docs/core_catalog/bindings/document.lm2#L69772)
- [`document\json\array_insert`](../../docs/core_catalog/bindings/document.lm2#L69817)
- [`document\json\array_insert_new`](../../docs/core_catalog/bindings/document.lm2#L69834)
- [`document\json\array_remove`](../../docs/core_catalog/bindings/document.lm2#L69777)
- [`document\json\array_set`](../../docs/core_catalog/bindings/document.lm2#L69822)
- [`document\json\array_set_new`](../../docs/core_catalog/bindings/document.lm2#L69839)
- [`document\json\array_size`](../../docs/core_catalog/bindings/document.lm2#L69996)

<a id="example-capi_7996a557560719f4"></a>
### Example: `document\json\GetArraySize`

Parse [1,2,3] and count the three child items.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\json\cjson\prepared\GetArraySize(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_array` | A nonnull cJSON array returned by a successful parse of the complete JSON text [1,2,3]. |

Conditions of this example:

- The fixture checks parsing and the array kind before admitting the request.
- The root owns its array children. Delete the root once with cJSON_Delete after the accessor returns; do not independently delete owned children.

The example check expects: `3`.

[LMX example](../../docs/core_catalog/bindings/systems_cjson.help.lmx#L51) · [LMX test](../../docs/core_catalog/bindings/systems_cjson.help.lmx#L67)

<a id="purpose-values"></a>
## Values and types

JSON distinguishes numbers, strings, booleans and null. Check the type before reading; string length describes its data rather than the quoted JSON representation.

| Arguments | Meaning and use |
| --- | --- |
| `value`, `item`, `object`, `json` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `string`, `key` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |
| `len`, `sort`, `integer`, `real`, `number`, `boolean`, `valuestring` | A scalar, source text or value array used to create JSON. In NCJ, sort denotes the JSON node kind. |

- [`document\json\NCJaddstring`](../../docs/core_catalog/bindings/document.lm2#L71286)
- [`document\json\NCJappendstring`](../../docs/core_catalog/bindings/document.lm2#L71298)
- [`document\json\NCJinsertstring`](../../docs/core_catalog/bindings/document.lm2#L71477)
- [`document\json\NCJnewstring`](../../docs/core_catalog/bindings/document.lm2#L71259)
- [`document\json\NCJnewstringn`](../../docs/core_catalog/bindings/document.lm2#L71273)
- [`document\json\CreateBool`](../../docs/core_catalog/bindings/document.lm2#L67993)
- [`document\json\CreateFalse`](../../docs/core_catalog/bindings/document.lm2#L68212)
- [`document\json\CreateNull`](../../docs/core_catalog/bindings/document.lm2#L68217)
- [`document\json\CreateNumber`](../../docs/core_catalog/bindings/document.lm2#L67982)
- [`document\json\CreateString`](../../docs/core_catalog/bindings/document.lm2#L68670)
- [`document\json\CreateStringReference`](../../docs/core_catalog/bindings/document.lm2#L68675)
- [`document\json\CreateTrue`](../../docs/core_catalog/bindings/document.lm2#L68227)
- [`document\json\GetNumberValue`](../../docs/core_catalog/bindings/document.lm2#L68343)
- [`document\json\GetStringValue`](../../docs/core_catalog/bindings/document.lm2#L68348)
- [`document\json\IsBool`](../../docs/core_catalog/bindings/document.lm2#L68358)
- [`document\json\IsFalse`](../../docs/core_catalog/bindings/document.lm2#L68363)
- [`document\json\IsInvalid`](../../docs/core_catalog/bindings/document.lm2#L68368)
- [`document\json\IsNull`](../../docs/core_catalog/bindings/document.lm2#L68373)
- [`document\json\IsNumber`](../../docs/core_catalog/bindings/document.lm2#L68378)
- [`document\json\IsRaw`](../../docs/core_catalog/bindings/document.lm2#L68388)
- [`document\json\IsString`](../../docs/core_catalog/bindings/document.lm2#L68393)
- [`document\json\IsTrue`](../../docs/core_catalog/bindings/document.lm2#L68398)
- [`document\json\SetNumberHelper`](../../docs/core_catalog/bindings/document.lm2#L68005)
- [`document\json\SetValuestring`](../../docs/core_catalog/bindings/document.lm2#L68627)
- [`document\json\false`](../../docs/core_catalog/bindings/document.lm2#L69925)
- [`document\json\integer`](../../docs/core_catalog/bindings/document.lm2#L69980)
- [`document\json\integer_set`](../../docs/core_catalog/bindings/document.lm2#L69603)
- [`document\json\integer_value`](../../docs/core_catalog/bindings/document.lm2#L70043)
- [`document\json\null`](../../docs/core_catalog/bindings/document.lm2#L69935)
- [`document\json\number_value`](../../docs/core_catalog/bindings/document.lm2#L70093)
- [`document\json\real`](../../docs/core_catalog/bindings/document.lm2#L69508)
- [`document\json\real_set`](../../docs/core_catalog/bindings/document.lm2#L69564)
- [`document\json\real_value`](../../docs/core_catalog/bindings/document.lm2#L70273)
- [`document\json\string`](../../docs/core_catalog/bindings/document.lm2#L70324)
- [`document\json\string_length`](../../docs/core_catalog/bindings/document.lm2#L70283)
- [`document\json\string_nocheck`](../../docs/core_catalog/bindings/document.lm2#L70329)
- [`document\json\string_set`](../../docs/core_catalog/bindings/document.lm2#L70299)
- [`document\json\string_set_nocheck`](../../docs/core_catalog/bindings/document.lm2#L70304)
- [`document\json\string_setn`](../../docs/core_catalog/bindings/document.lm2#L69670)
- [`document\json\string_setn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L69675)
- [`document\json\string_value`](../../docs/core_catalog/bindings/document.lm2#L70288)
- [`document\json\stringn`](../../docs/core_catalog/bindings/document.lm2#L69799)
- [`document\json\stringn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L69804)
- [`document\json\true`](../../docs/core_catalog/bindings/document.lm2#L69945)

<a id="purpose-serialization"></a>
## JSON serialization and writing

Serialization converts a tree to JSON text. The result can be a new buffer, output written into supplied storage or a sequence of output-callback calls.

| Arguments | Meaning and use |
| --- | --- |
| `json`, `item`, `object`, `value` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `key` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |
| `flags`, `fmt`, `buffer`, `output`, `length`, `prebuffer`, `format`, `callback` | Parse/output mode, diagnostic error and a text buffer or callback. A Jansson callback receives user data; output/textp receives allocated text where specified. |

- [`document\json\NCJdump`](../../docs/core_catalog/bindings/document.lm2#L71360)
- [`document\json\NCJoverwrite`](../../docs/core_catalog/bindings/document.lm2#L71482)
- [`document\json\Print`](../../docs/core_catalog/bindings/document.lm2#L68403)
- [`document\json\PrintBuffered`](../../docs/core_catalog/bindings/document.lm2#L68089)
- [`document\json\PrintPreallocated`](../../docs/core_catalog/bindings/document.lm2#L68171)
- [`document\json\PrintUnformatted`](../../docs/core_catalog/bindings/document.lm2#L68408)
- [`document\json\dump_callback`](../../docs/core_catalog/bindings/document.lm2#L69591)
- [`document\json\dump_file`](../../docs/core_catalog/bindings/document.lm2#L69641)
- [`document\json\dumpb`](../../docs/core_catalog/bindings/document.lm2#L69748)
- [`document\json\dumpf`](../../docs/core_catalog/bindings/document.lm2#L69629)
- [`document\json\dumpfd`](../../docs/core_catalog/bindings/document.lm2#L69577)
- [`document\json\dumps`](../../docs/core_catalog/bindings/document.lm2#L69788)
- [`document\json\sprintf`](../../docs/core_catalog/bindings/document.lm2#L69552)
- [`document\json\vsprintf`](../../docs/core_catalog/bindings/document.lm2#L69760)
- [`document\json\NCJunparse`](../../docs/core_catalog/bindings/document.lm2#L71372)

<a id="purpose-resources"></a>
## Contexts, memory and comparison

Copying, comparison and cleanup operate on objects of the selected library. Allocator settings determine memory provenance; NCJ, cJSON and Jansson retain their own ownership rules.

### netCDF JSON helper values

| Arguments | Meaning and use |
| --- | --- |
| `object`, `json`, `value` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `key`, `n` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |
| `object`, `key`, `json`, `value`, `dict`, `clonep`, `valuep`, `outsort` | An NCJ value, dictionary key and locations for a node/copy/kind. Copying returns an independent representation through clonep. |

- [`document\json\NCJappend`](../../docs/core_catalog/bindings/document.lm2#L71493)
- [`document\json\NCJappendint`](../../docs/core_catalog/bindings/document.lm2#L71322)
- [`document\json\NCJclone`](../../docs/core_catalog/bindings/document.lm2#L71453)
- [`document\json\NCJcvt`](../../docs/core_catalog/bindings/document.lm2#L71310)
- [`document\json\NCJdictget`](../../docs/core_catalog/bindings/document.lm2#L71422)
- [`document\json\NCJdictlookup`](../../docs/core_catalog/bindings/document.lm2#L71410)
- [`document\json\NCJdictsort`](../../docs/core_catalog/bindings/document.lm2#L71432)
- [`document\json\NCJinsert`](../../docs/core_catalog/bindings/document.lm2#L71465)
- [`document\json\NCJinsertint`](../../docs/core_catalog/bindings/document.lm2#L71335)
- [`document\json\NCJnew`](../../docs/core_catalog/bindings/document.lm2#L71246)
- [`document\json\NCJreclaim`](../../docs/core_catalog/bindings/document.lm2#L71442)
- [`document\json\NCJtotext`](../../docs/core_catalog/bindings/document.lm2#L71347)

### Comparison, copying and JSON Patch

| Arguments | Meaning and use |
| --- | --- |
| `object`, `value`, `target`, `item` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `from`, `to`, `patches`, `patch`, `a`, `b`, `value1`, `value2` | Source/destination documents, a JSON Patch or two values to compare. Recurse selects deep copying; case_sensitive controls cJSON key comparison. |

- [`document\json\cJSONUtils_ApplyPatches`](../../docs/core_catalog/bindings/document.lm2#L68504)
- [`document\json\cJSONUtils_ApplyPatchesCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L68509)
- [`document\json\cJSONUtils_GenerateMergePatch`](../../docs/core_catalog/bindings/document.lm2#L68303)
- [`document\json\cJSONUtils_GenerateMergePatchCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L68308)
- [`document\json\cJSONUtils_GeneratePatches`](../../docs/core_catalog/bindings/document.lm2#L68313)
- [`document\json\cJSONUtils_GeneratePatchesCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L68318)
- [`document\json\cJSONUtils_MergePatch`](../../docs/core_catalog/bindings/document.lm2#L68686)
- [`document\json\cJSONUtils_MergePatchCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L68691)
- [`document\json\Compare`](../../docs/core_catalog/bindings/document.lm2#L68133)
- [`document\json\Duplicate`](../../docs/core_catalog/bindings/document.lm2#L68044)
- [`document\json\copy`](../../docs/core_catalog/bindings/document.lm2#L70314)
- [`document\json\deep_copy`](../../docs/core_catalog/bindings/document.lm2#L70319)
- [`document\json\equal`](../../docs/core_catalog/bindings/document.lm2#L70340)

### Memory, ownership and version information

| Arguments | Meaning and use |
| --- | --- |
| `json`, `object`, `item` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `fmt`, `malloc_fn`, `free_fn`, `error`, `flags`, `realloc_fn`, `pointer`, `hooks` | Compatible allocators and allocated memory, a pack/unpack format or a version triple to compare. |

- [`document\json\cJSONUtils_GetPointer`](../../docs/core_catalog/bindings/document.lm2#L68520)
- [`document\json\cJSONUtils_GetPointerCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L68525)
- [`document\json\CreateRaw`](../../docs/core_catalog/bindings/document.lm2#L68660)
- [`document\json\Delete`](../../docs/core_catalog/bindings/document.lm2#L68338)
- [`document\json\GetErrorPtr`](../../docs/core_catalog/bindings/document.lm2#L68232)
- [`document\json\InitHooks`](../../docs/core_catalog/bindings/document.lm2#L68328)
- [`document\json\Minify`](../../docs/core_catalog/bindings/document.lm2#L68418)
- [`document\json\Version`](../../docs/core_catalog/bindings/document.lm2#L68237)
- [`document\json\free`](../../docs/core_catalog/bindings/document.lm2#L68438)
- [`document\json\malloc`](../../docs/core_catalog/bindings/document.lm2#L68712)
- [`document\json\jansson_version_cmp`](../../docs/core_catalog/bindings/document.lm2#L70352)
- [`document\json\jansson_version_str`](../../docs/core_catalog/bindings/document.lm2#L69930)
- [`document\json\jsmn_init`](../../docs/core_catalog/bindings/document.lm2#L71211) — Create JSON parser over an array of tokens
- [`document\json\decref`](../../docs/core_catalog/bindings/document.lm2#L70073)
- [`document\json\decrefp`](../../docs/core_catalog/bindings/document.lm2#L70078)
- [`document\json\delete`](../../docs/core_catalog/bindings/document.lm2#L70083)
- [`document\json\error_code`](../../docs/core_catalog/bindings/document.lm2#L70033)
- [`document\json\get_alloc_funcs`](../../docs/core_catalog/bindings/document.lm2#L70114)
- [`document\json\get_alloc_funcs2`](../../docs/core_catalog/bindings/document.lm2#L70126)
- [`document\json\incref`](../../docs/core_catalog/bindings/document.lm2#L70088)
- [`document\json\pack`](../../docs/core_catalog/bindings/document.lm2#L69547)
- [`document\json\pack_ex`](../../docs/core_catalog/bindings/document.lm2#L69882)
- [`document\json\set_alloc_funcs`](../../docs/core_catalog/bindings/document.lm2#L69957)
- [`document\json\set_alloc_funcs2`](../../docs/core_catalog/bindings/document.lm2#L69969)
- [`document\json\unpack`](../../docs/core_catalog/bindings/document.lm2#L69616)
- [`document\json\unpack_ex`](../../docs/core_catalog/bindings/document.lm2#L69705)
- [`document\json\vpack_ex`](../../docs/core_catalog/bindings/document.lm2#L69896)
- [`document\json\vunpack_ex`](../../docs/core_catalog/bindings/document.lm2#L69690)

<a id="example-capi_49f65f3906c14e7d"></a>
#### Example: `document\json\jansson_version_cmp`

Compare the pinned Jansson version with 2.15.1.

```lmx
Examples:
    usage:
        int: major 2
        int: minor 15
        int: micro 1
        return: int
        run:
            return: document\json\jansson_version_cmp(major := major; minor := minor; micro := micro)
```

The example check expects: `0`.

[LMX example](../../docs/core_catalog/bindings/acoustic_jansson.help.lmx#L45) · [LMX test](../../docs/core_catalog/bindings/acoustic_jansson.help.lmx#L61)

The help tests cover these input values:

| Arguments | Result |
| --- | --- |
| `major := 2, minor := 15, micro := 1` | `0` |
| `major := 2, minor := 15, micro := 0` | `1` |

[All operator groups](../operators.en.md)
