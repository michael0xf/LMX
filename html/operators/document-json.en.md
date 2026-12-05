# JSON data

JSON data — the cJSON, Jansson, jsmn and netCDF libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\json`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Jansson | [Help](../../docs/core_catalog/bindings/acoustic_jansson.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L76936) | Parse, build and serialize JSON with reference-counted values. |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L78871) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| cJSON | [Help](../../docs/core_catalog/bindings/systems_cjson.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L75226) | JSON parsing and construction use an owned tree of cJSON nodes. |
| jsmn | [Help](../../docs/core_catalog/bindings/systems_jsmn.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L78818) | A small allocation-free JSON tokenizer whose tokens are offsets into the caller's original text. |

<a id="adapter-examples"></a>
## Adapter examples in LMX

- [Retrieving allocation and deallocation functions through `json_get_alloc_funcs`](../../docs/core_catalog/signatures/examples/callback_cells.lm2#L5)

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

- [`document\json\NCJparse`](../../docs/core_catalog/bindings/document.lm2#L79454)
- [`document\json\NCJparsen`](../../docs/core_catalog/bindings/document.lm2#L79455)
- [`document\json\Parse`](../../docs/core_catalog/bindings/document.lm2#L79459)
- [`document\json\ParseWithLength`](../../docs/core_catalog/bindings/document.lm2#L79460)
- [`document\json\ParseWithLengthOpts`](../../docs/core_catalog/bindings/document.lm2#L79461)
- [`document\json\ParseWithOpts`](../../docs/core_catalog/bindings/document.lm2#L79462)
- [`document\json\jsmn_parse`](../../docs/core_catalog/bindings/document.lm2#L79524)
- [`document\json\load_callback`](../../docs/core_catalog/bindings/document.lm2#L79525)
- [`document\json\load_file`](../../docs/core_catalog/bindings/document.lm2#L79526)
- [`document\json\loadb`](../../docs/core_catalog/bindings/document.lm2#L79527)
- [`document\json\loadf`](../../docs/core_catalog/bindings/document.lm2#L79528)
- [`document\json\loadfd`](../../docs/core_catalog/bindings/document.lm2#L79529)
- [`document\json\loads`](../../docs/core_catalog/bindings/document.lm2#L79530)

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

- [`document\json\cJSONUtils_SortObject`](../../docs/core_catalog/bindings/document.lm2#L79498)
- [`document\json\AddArrayToObject`](../../docs/core_catalog/bindings/document.lm2#L79376)
- [`document\json\AddBoolToObject`](../../docs/core_catalog/bindings/document.lm2#L79377)
- [`document\json\AddFalseToObject`](../../docs/core_catalog/bindings/document.lm2#L79378)
- [`document\json\AddItemReferenceToObject`](../../docs/core_catalog/bindings/document.lm2#L79380)
- [`document\json\AddItemToObject`](../../docs/core_catalog/bindings/document.lm2#L79382)
- [`document\json\AddItemToObjectCS`](../../docs/core_catalog/bindings/document.lm2#L79383)
- [`document\json\AddNullToObject`](../../docs/core_catalog/bindings/document.lm2#L79384)
- [`document\json\AddNumberToObject`](../../docs/core_catalog/bindings/document.lm2#L79385)
- [`document\json\AddObjectToObject`](../../docs/core_catalog/bindings/document.lm2#L79386)
- [`document\json\AddRawToObject`](../../docs/core_catalog/bindings/document.lm2#L79387)
- [`document\json\AddStringToObject`](../../docs/core_catalog/bindings/document.lm2#L79388)
- [`document\json\AddTrueToObject`](../../docs/core_catalog/bindings/document.lm2#L79389)
- [`document\json\CreateObject`](../../docs/core_catalog/bindings/document.lm2#L79400)
- [`document\json\CreateObjectReference`](../../docs/core_catalog/bindings/document.lm2#L79401)
- [`document\json\DeleteItemFromObject`](../../docs/core_catalog/bindings/document.lm2#L79409)
- [`document\json\DetachItemFromObject`](../../docs/core_catalog/bindings/document.lm2#L79412)
- [`document\json\IsObject`](../../docs/core_catalog/bindings/document.lm2#L79432)
- [`document\json\ReplaceItemInObject`](../../docs/core_catalog/bindings/document.lm2#L79468)
- [`document\json\object`](../../docs/core_catalog/bindings/document.lm2#L79534)
- [`document\json\object_set`](../../docs/core_catalog/bindings/document.lm2#L79550)
- [`document\json\object_set_new`](../../docs/core_catalog/bindings/document.lm2#L79551)
- [`document\json\object_set_new_nocheck`](../../docs/core_catalog/bindings/document.lm2#L79552)
- [`document\json\object_set_nocheck`](../../docs/core_catalog/bindings/document.lm2#L79553)
- [`document\json\object_setn`](../../docs/core_catalog/bindings/document.lm2#L79554)
- [`document\json\object_setn_new`](../../docs/core_catalog/bindings/document.lm2#L79555)
- [`document\json\object_setn_new_nocheck`](../../docs/core_catalog/bindings/document.lm2#L79556)
- [`document\json\object_setn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L79557)
- [`document\json\object_update`](../../docs/core_catalog/bindings/document.lm2#L79559)
- [`document\json\object_update_existing`](../../docs/core_catalog/bindings/document.lm2#L79560)
- [`document\json\object_update_existing_new`](../../docs/core_catalog/bindings/document.lm2#L79561)
- [`document\json\object_update_missing`](../../docs/core_catalog/bindings/document.lm2#L79562)
- [`document\json\object_update_missing_new`](../../docs/core_catalog/bindings/document.lm2#L79563)
- [`document\json\object_update_new`](../../docs/core_catalog/bindings/document.lm2#L79564)
- [`document\json\object_update_recursive`](../../docs/core_catalog/bindings/document.lm2#L79565)

### Finding and iterating fields

| Arguments | Meaning and use |
| --- | --- |
| `object`, `value` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `iter`, `key`, `string`, `key_len` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |

- [`document\json\GetObjectItem`](../../docs/core_catalog/bindings/document.lm2#L79420)
- [`document\json\GetObjectItemCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L79421)
- [`document\json\HasObjectItem`](../../docs/core_catalog/bindings/document.lm2#L79423)
- [`document\json\object_get`](../../docs/core_catalog/bindings/document.lm2#L79538)
- [`document\json\object_getn`](../../docs/core_catalog/bindings/document.lm2#L79539)
- [`document\json\object_iter`](../../docs/core_catalog/bindings/document.lm2#L79540)
- [`document\json\object_iter_at`](../../docs/core_catalog/bindings/document.lm2#L79541)
- [`document\json\object_iter_key`](../../docs/core_catalog/bindings/document.lm2#L79542)
- [`document\json\object_iter_key_len`](../../docs/core_catalog/bindings/document.lm2#L79543)
- [`document\json\object_iter_next`](../../docs/core_catalog/bindings/document.lm2#L79544)
- [`document\json\object_iter_set`](../../docs/core_catalog/bindings/document.lm2#L79545)
- [`document\json\object_iter_set_new`](../../docs/core_catalog/bindings/document.lm2#L79546)
- [`document\json\object_iter_value`](../../docs/core_catalog/bindings/document.lm2#L79547)
- [`document\json\object_key_to_iter`](../../docs/core_catalog/bindings/document.lm2#L79548)
- [`document\json\object_size`](../../docs/core_catalog/bindings/document.lm2#L79558)

### Updating, detaching and deleting

| Arguments | Meaning and use |
| --- | --- |
| `object`, `newitem`, `target` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `string`, `key`, `key_len` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |

- [`document\json\cJSONUtils_FindPointerFromObjectTo`](../../docs/core_catalog/bindings/document.lm2#L79489)
- [`document\json\cJSONUtils_SortObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L79499)
- [`document\json\DeleteItemFromObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L79410)
- [`document\json\DetachItemFromObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L79413)
- [`document\json\ReplaceItemInObjectCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L79469)
- [`document\json\object_clear`](../../docs/core_catalog/bindings/document.lm2#L79535)
- [`document\json\object_del`](../../docs/core_catalog/bindings/document.lm2#L79536)
- [`document\json\object_deln`](../../docs/core_catalog/bindings/document.lm2#L79537)
- [`document\json\object_seed`](../../docs/core_catalog/bindings/document.lm2#L79549)

<a id="purpose-arrays"></a>
## Arrays and elements

An array stores ordered values. An index selects an element and size counts elements; insertion, replacement, detachment and deletion differ in how node ownership is handled.

| Arguments | Meaning and use |
| --- | --- |
| `array`, `value`, `item`, `parent`, `newitem`, `child`, `replacement` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `index`, `which`, `count`, `ind` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |
| `numbers`, `strings` | A scalar, source text or value array used to create JSON. In NCJ, sort denotes the JSON node kind. |

- [`document\json\cJSONUtils_AddPatchToArray`](../../docs/core_catalog/bindings/document.lm2#L79486)
- [`document\json\AddItemReferenceToArray`](../../docs/core_catalog/bindings/document.lm2#L79379)
- [`document\json\AddItemToArray`](../../docs/core_catalog/bindings/document.lm2#L79381)
- [`document\json\CreateArray`](../../docs/core_catalog/bindings/document.lm2#L79391)
- [`document\json\CreateArrayReference`](../../docs/core_catalog/bindings/document.lm2#L79392)
- [`document\json\CreateDoubleArray`](../../docs/core_catalog/bindings/document.lm2#L79394)
- [`document\json\CreateFloatArray`](../../docs/core_catalog/bindings/document.lm2#L79396)
- [`document\json\CreateIntArray`](../../docs/core_catalog/bindings/document.lm2#L79397)
- [`document\json\CreateStringArray`](../../docs/core_catalog/bindings/document.lm2#L79404)
- [`document\json\DeleteItemFromArray`](../../docs/core_catalog/bindings/document.lm2#L79408)
- [`document\json\DetachItemFromArray`](../../docs/core_catalog/bindings/document.lm2#L79411)
- [`document\json\DetachItemViaPointer`](../../docs/core_catalog/bindings/document.lm2#L79414)
- [`document\json\GetArrayItem`](../../docs/core_catalog/bindings/document.lm2#L79416)
- [`document\json\GetArraySize`](../../docs/core_catalog/bindings/document.lm2#L79417)
- [`document\json\InsertItemInArray`](../../docs/core_catalog/bindings/document.lm2#L79425)
- [`document\json\IsArray`](../../docs/core_catalog/bindings/document.lm2#L79426)
- [`document\json\ReplaceItemInArray`](../../docs/core_catalog/bindings/document.lm2#L79467)
- [`document\json\ReplaceItemViaPointer`](../../docs/core_catalog/bindings/document.lm2#L79470)
- [`document\json\array`](../../docs/core_catalog/bindings/document.lm2#L79474)
- [`document\json\array_append`](../../docs/core_catalog/bindings/document.lm2#L79475)
- [`document\json\array_append_new`](../../docs/core_catalog/bindings/document.lm2#L79476)
- [`document\json\array_clear`](../../docs/core_catalog/bindings/document.lm2#L79477)
- [`document\json\array_extend`](../../docs/core_catalog/bindings/document.lm2#L79478)
- [`document\json\array_get`](../../docs/core_catalog/bindings/document.lm2#L79479)
- [`document\json\array_insert`](../../docs/core_catalog/bindings/document.lm2#L79480)
- [`document\json\array_insert_new`](../../docs/core_catalog/bindings/document.lm2#L79481)
- [`document\json\array_remove`](../../docs/core_catalog/bindings/document.lm2#L79482)
- [`document\json\array_set`](../../docs/core_catalog/bindings/document.lm2#L79483)
- [`document\json\array_set_new`](../../docs/core_catalog/bindings/document.lm2#L79484)
- [`document\json\array_size`](../../docs/core_catalog/bindings/document.lm2#L79485)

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

- [`document\json\NCJaddstring`](../../docs/core_catalog/bindings/document.lm2#L79437)
- [`document\json\NCJappendstring`](../../docs/core_catalog/bindings/document.lm2#L79440)
- [`document\json\NCJinsertstring`](../../docs/core_catalog/bindings/document.lm2#L79449)
- [`document\json\NCJnewstring`](../../docs/core_catalog/bindings/document.lm2#L79451)
- [`document\json\NCJnewstringn`](../../docs/core_catalog/bindings/document.lm2#L79452)
- [`document\json\CreateBool`](../../docs/core_catalog/bindings/document.lm2#L79393)
- [`document\json\CreateFalse`](../../docs/core_catalog/bindings/document.lm2#L79395)
- [`document\json\CreateNull`](../../docs/core_catalog/bindings/document.lm2#L79398)
- [`document\json\CreateNumber`](../../docs/core_catalog/bindings/document.lm2#L79399)
- [`document\json\CreateString`](../../docs/core_catalog/bindings/document.lm2#L79403)
- [`document\json\CreateStringReference`](../../docs/core_catalog/bindings/document.lm2#L79405)
- [`document\json\CreateTrue`](../../docs/core_catalog/bindings/document.lm2#L79406)
- [`document\json\GetNumberValue`](../../docs/core_catalog/bindings/document.lm2#L79419)
- [`document\json\GetStringValue`](../../docs/core_catalog/bindings/document.lm2#L79422)
- [`document\json\IsBool`](../../docs/core_catalog/bindings/document.lm2#L79427)
- [`document\json\IsFalse`](../../docs/core_catalog/bindings/document.lm2#L79428)
- [`document\json\IsInvalid`](../../docs/core_catalog/bindings/document.lm2#L79429)
- [`document\json\IsNull`](../../docs/core_catalog/bindings/document.lm2#L79430)
- [`document\json\IsNumber`](../../docs/core_catalog/bindings/document.lm2#L79431)
- [`document\json\IsRaw`](../../docs/core_catalog/bindings/document.lm2#L79433)
- [`document\json\IsString`](../../docs/core_catalog/bindings/document.lm2#L79434)
- [`document\json\IsTrue`](../../docs/core_catalog/bindings/document.lm2#L79435)
- [`document\json\SetNumberHelper`](../../docs/core_catalog/bindings/document.lm2#L79471)
- [`document\json\SetValuestring`](../../docs/core_catalog/bindings/document.lm2#L79472)
- [`document\json\false`](../../docs/core_catalog/bindings/document.lm2#L79513)
- [`document\json\integer`](../../docs/core_catalog/bindings/document.lm2#L79518)
- [`document\json\integer_set`](../../docs/core_catalog/bindings/document.lm2#L79519)
- [`document\json\integer_value`](../../docs/core_catalog/bindings/document.lm2#L79520)
- [`document\json\null`](../../docs/core_catalog/bindings/document.lm2#L79532)
- [`document\json\number_value`](../../docs/core_catalog/bindings/document.lm2#L79533)
- [`document\json\real`](../../docs/core_catalog/bindings/document.lm2#L79568)
- [`document\json\real_set`](../../docs/core_catalog/bindings/document.lm2#L79569)
- [`document\json\real_value`](../../docs/core_catalog/bindings/document.lm2#L79570)
- [`document\json\string`](../../docs/core_catalog/bindings/document.lm2#L79574)
- [`document\json\string_length`](../../docs/core_catalog/bindings/document.lm2#L79575)
- [`document\json\string_nocheck`](../../docs/core_catalog/bindings/document.lm2#L79576)
- [`document\json\string_set`](../../docs/core_catalog/bindings/document.lm2#L79577)
- [`document\json\string_set_nocheck`](../../docs/core_catalog/bindings/document.lm2#L79578)
- [`document\json\string_setn`](../../docs/core_catalog/bindings/document.lm2#L79579)
- [`document\json\string_setn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L79580)
- [`document\json\string_value`](../../docs/core_catalog/bindings/document.lm2#L79581)
- [`document\json\stringn`](../../docs/core_catalog/bindings/document.lm2#L79582)
- [`document\json\stringn_nocheck`](../../docs/core_catalog/bindings/document.lm2#L79583)
- [`document\json\true`](../../docs/core_catalog/bindings/document.lm2#L79584)

<a id="purpose-serialization"></a>
## JSON serialization and writing

Serialization converts a tree to JSON text. The result can be a new buffer, output written into supplied storage or a sequence of output-callback calls.

| Arguments | Meaning and use |
| --- | --- |
| `json`, `item`, `object`, `value` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `key` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |
| `flags`, `fmt`, `buffer`, `output`, `length`, `prebuffer`, `format`, `callback` | Parse/output mode, diagnostic error and a text buffer or callback. A Jansson callback receives user data; output/textp receives allocated text where specified. |

- [`document\json\NCJdump`](../../docs/core_catalog/bindings/document.lm2#L79446)
- [`document\json\NCJoverwrite`](../../docs/core_catalog/bindings/document.lm2#L79453)
- [`document\json\Print`](../../docs/core_catalog/bindings/document.lm2#L79463)
- [`document\json\PrintBuffered`](../../docs/core_catalog/bindings/document.lm2#L79464)
- [`document\json\PrintPreallocated`](../../docs/core_catalog/bindings/document.lm2#L79465)
- [`document\json\PrintUnformatted`](../../docs/core_catalog/bindings/document.lm2#L79466)
- [`document\json\dump_callback`](../../docs/core_catalog/bindings/document.lm2#L79505)
- [`document\json\dump_file`](../../docs/core_catalog/bindings/document.lm2#L79506)
- [`document\json\dumpb`](../../docs/core_catalog/bindings/document.lm2#L79507)
- [`document\json\dumpf`](../../docs/core_catalog/bindings/document.lm2#L79508)
- [`document\json\dumpfd`](../../docs/core_catalog/bindings/document.lm2#L79509)
- [`document\json\dumps`](../../docs/core_catalog/bindings/document.lm2#L79510)
- [`document\json\sprintf`](../../docs/core_catalog/bindings/document.lm2#L79573)
- [`document\json\vsprintf`](../../docs/core_catalog/bindings/document.lm2#L79588)
- [`document\json\NCJunparse`](../../docs/core_catalog/bindings/document.lm2#L79458)

<a id="purpose-resources"></a>
## Contexts, memory and comparison

Copying, comparison and cleanup operate on objects of the selected library. Allocator settings determine memory provenance; NCJ, cJSON and Jansson retain their own ownership rules.

### netCDF JSON helper values

| Arguments | Meaning and use |
| --- | --- |
| `object`, `json`, `value` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `key`, `n` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |
| `object`, `key`, `json`, `value`, `dict`, `clonep`, `valuep`, `outsort` | An NCJ value, dictionary key and locations for a node/copy/kind. Copying returns an independent representation through clonep. |

- [`document\json\NCJappend`](../../docs/core_catalog/bindings/document.lm2#L79438)
- [`document\json\NCJappendint`](../../docs/core_catalog/bindings/document.lm2#L79439)
- [`document\json\NCJclone`](../../docs/core_catalog/bindings/document.lm2#L79441)
- [`document\json\NCJcvt`](../../docs/core_catalog/bindings/document.lm2#L79442)
- [`document\json\NCJdictget`](../../docs/core_catalog/bindings/document.lm2#L79443)
- [`document\json\NCJdictlookup`](../../docs/core_catalog/bindings/document.lm2#L79444)
- [`document\json\NCJdictsort`](../../docs/core_catalog/bindings/document.lm2#L79445)
- [`document\json\NCJinsert`](../../docs/core_catalog/bindings/document.lm2#L79447)
- [`document\json\NCJinsertint`](../../docs/core_catalog/bindings/document.lm2#L79448)
- [`document\json\NCJnew`](../../docs/core_catalog/bindings/document.lm2#L79450)
- [`document\json\NCJreclaim`](../../docs/core_catalog/bindings/document.lm2#L79456)
- [`document\json\NCJtotext`](../../docs/core_catalog/bindings/document.lm2#L79457)

### Comparison, copying and JSON Patch

| Arguments | Meaning and use |
| --- | --- |
| `object`, `value`, `target`, `item` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `from`, `to`, `patches`, `patch`, `a`, `b`, `value1`, `value2` | Source/destination documents, a JSON Patch or two values to compare. Recurse selects deep copying; case_sensitive controls cJSON key comparison. |

- [`document\json\cJSONUtils_ApplyPatches`](../../docs/core_catalog/bindings/document.lm2#L79487)
- [`document\json\cJSONUtils_ApplyPatchesCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L79488)
- [`document\json\cJSONUtils_GenerateMergePatch`](../../docs/core_catalog/bindings/document.lm2#L79490)
- [`document\json\cJSONUtils_GenerateMergePatchCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L79491)
- [`document\json\cJSONUtils_GeneratePatches`](../../docs/core_catalog/bindings/document.lm2#L79492)
- [`document\json\cJSONUtils_GeneratePatchesCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L79493)
- [`document\json\cJSONUtils_MergePatch`](../../docs/core_catalog/bindings/document.lm2#L79496)
- [`document\json\cJSONUtils_MergePatchCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L79497)
- [`document\json\Compare`](../../docs/core_catalog/bindings/document.lm2#L79390)
- [`document\json\Duplicate`](../../docs/core_catalog/bindings/document.lm2#L79415)
- [`document\json\copy`](../../docs/core_catalog/bindings/document.lm2#L79500)
- [`document\json\deep_copy`](../../docs/core_catalog/bindings/document.lm2#L79503)
- [`document\json\equal`](../../docs/core_catalog/bindings/document.lm2#L79511)

### Memory, ownership and version information

| Arguments | Meaning and use |
| --- | --- |
| `json`, `object`, `item` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `fmt`, `malloc_fn`, `free_fn`, `error`, `flags`, `realloc_fn`, `pointer`, `hooks` | Compatible allocators and allocated memory, a pack/unpack format or a version triple to compare. |

- [`document\json\cJSONUtils_GetPointer`](../../docs/core_catalog/bindings/document.lm2#L79494)
- [`document\json\cJSONUtils_GetPointerCaseSensitive`](../../docs/core_catalog/bindings/document.lm2#L79495)
- [`document\json\CreateRaw`](../../docs/core_catalog/bindings/document.lm2#L79402)
- [`document\json\Delete`](../../docs/core_catalog/bindings/document.lm2#L79407)
- [`document\json\GetErrorPtr`](../../docs/core_catalog/bindings/document.lm2#L79418)
- [`document\json\InitHooks`](../../docs/core_catalog/bindings/document.lm2#L79424)
- [`document\json\Minify`](../../docs/core_catalog/bindings/document.lm2#L79436)
- [`document\json\Version`](../../docs/core_catalog/bindings/document.lm2#L79473)
- [`document\json\free`](../../docs/core_catalog/bindings/document.lm2#L79514)
- [`document\json\malloc`](../../docs/core_catalog/bindings/document.lm2#L79531)
- [`document\json\jansson_version_cmp`](../../docs/core_catalog/bindings/document.lm2#L79521)
- [`document\json\jansson_version_str`](../../docs/core_catalog/bindings/document.lm2#L79522)
- [`document\json\jsmn_init`](../../docs/core_catalog/bindings/document.lm2#L79523) — Create JSON parser over an array of tokens
- [`document\json\decref`](../../docs/core_catalog/bindings/document.lm2#L79501)
- [`document\json\decrefp`](../../docs/core_catalog/bindings/document.lm2#L79502)
- [`document\json\delete`](../../docs/core_catalog/bindings/document.lm2#L79504)
- [`document\json\error_code`](../../docs/core_catalog/bindings/document.lm2#L79512)
- [`document\json\get_alloc_funcs`](../../docs/core_catalog/bindings/document.lm2#L79515)
- [`document\json\get_alloc_funcs2`](../../docs/core_catalog/bindings/document.lm2#L79516)
- [`document\json\incref`](../../docs/core_catalog/bindings/document.lm2#L79517)
- [`document\json\pack`](../../docs/core_catalog/bindings/document.lm2#L79566)
- [`document\json\pack_ex`](../../docs/core_catalog/bindings/document.lm2#L79567)
- [`document\json\set_alloc_funcs`](../../docs/core_catalog/bindings/document.lm2#L79571)
- [`document\json\set_alloc_funcs2`](../../docs/core_catalog/bindings/document.lm2#L79572)
- [`document\json\unpack`](../../docs/core_catalog/bindings/document.lm2#L79585)
- [`document\json\unpack_ex`](../../docs/core_catalog/bindings/document.lm2#L79586)
- [`document\json\vpack_ex`](../../docs/core_catalog/bindings/document.lm2#L79587)
- [`document\json\vunpack_ex`](../../docs/core_catalog/bindings/document.lm2#L79589)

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
