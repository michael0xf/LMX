# JSON data

JSON data — the cJSON, Jansson, jsmn and netCDF libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\json`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Jansson | [Help](../../docs/core_catalog/bindings/acoustic_jansson.help.lmx) | [Adapters](../../docs/core_catalog/bindings/acoustic_jansson.lm3) | Parse, build and serialize JSON with reference-counted values. |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| cJSON | [Help](../../docs/core_catalog/bindings/systems_cjson.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_cjson.lm3) | JSON parsing and construction use an owned tree of cJSON nodes. |
| jsmn | [Help](../../docs/core_catalog/bindings/systems_jsmn.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_jsmn.lm3) | A small allocation-free JSON tokenizer whose tokens are offsets into the caller's original text. |

<a id="adapter-examples"></a>
## Adapter examples in LMX

- [Retrieving allocation and deallocation functions through `json_get_alloc_funcs`](../../docs/core_catalog/signatures/examples/callback_cells.lm3#L5)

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

- [`document\json\NCJparse`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4867)
- [`document\json\NCJparsen`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4881)
- [`document\json\cJSON_Parse`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1786)
- [`document\json\cJSON_ParseWithLength`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1798)
- [`document\json\cJSON_ParseWithLengthOpts`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1811)
- [`document\json\cJSON_ParseWithOpts`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1826)
- [`document\json\jsmn_parse`](../../docs/core_catalog/bindings/systems_jsmn.lm3#L39)
- [`document\json\json_load_callback`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1317)
- [`document\json\json_load_file`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1332)
- [`document\json\json_loadb`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1346)
- [`document\json\json_loadf`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1361)
- [`document\json\json_loadfd`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1375)
- [`document\json\json_loads`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1389)

<a id="example-capi_b68087f984a35ebb"></a>
### Example: `document\json\jsmn_parse`

Tokenize the seven-byte JSON object {"a":1}; expect object, key and primitive tokens.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_systems_jsmn\capi_b68087f984a35ebb(request := activeRequest)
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

[LMX example](../../docs/core_catalog/bindings/systems_jsmn.help.lmx#L71) · [LMX test](../../docs/core_catalog/bindings/systems_jsmn.help.lmx#L133)

<a id="purpose-objects"></a>
## Objects and fields

An object maps string keys to values. In cJSON, AddItem transfers node ownership to the container, while AddItemReference adds a reference. In Jansson, _new variants take reference ownership, and lookup normally returns a borrowed reference.

### Creating and populating objects

| Arguments | Meaning and use |
| --- | --- |
| `object`, `value`, `item`, `child`, `newitem` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `name`, `key`, `string`, `key_len` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |
| `number`, `boolean`, `raw` | A scalar, source text or value array used to create JSON. In NCJ, sort denotes the JSON node kind. |

- [`document\json\cJSONUtils_SortObject`](../../docs/core_catalog/bindings/systems_cjson.lm3#L995)
- [`document\json\cJSON_AddArrayToObject`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1019)
- [`document\json\cJSON_AddBoolToObject`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1032)
- [`document\json\cJSON_AddFalseToObject`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1046)
- [`document\json\cJSON_AddItemReferenceToObject`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1072)
- [`document\json\cJSON_AddItemToObject`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1099)
- [`document\json\cJSON_AddItemToObjectCS`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1113)
- [`document\json\cJSON_AddNullToObject`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1127)
- [`document\json\cJSON_AddNumberToObject`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1140)
- [`document\json\cJSON_AddObjectToObject`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1154)
- [`document\json\cJSON_AddRawToObject`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1167)
- [`document\json\cJSON_AddStringToObject`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1181)
- [`document\json\cJSON_AddTrueToObject`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1195)
- [`document\json\cJSON_CreateObject`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1330)
- [`document\json\cJSON_CreateObjectReference`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1341)
- [`document\json\cJSON_DeleteItemFromObject`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1438)
- [`document\json\cJSON_DetachItemFromObject`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1477)
- [`document\json\cJSON_IsObject`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1726)
- [`document\json\cJSON_ReplaceItemInObject`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1907)
- [`document\json\json_object`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1426)
- [`document\json\json_object_set`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1617)
- [`document\json\json_object_set_new`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1631)
- [`document\json\json_object_set_new_nocheck`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1645)
- [`document\json\json_object_set_nocheck`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1659)
- [`document\json\json_object_setn`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1673)
- [`document\json\json_object_setn_new`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1688)
- [`document\json\json_object_setn_new_nocheck`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1703)
- [`document\json\json_object_setn_nocheck`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1718)
- [`document\json\json_object_update`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1745)
- [`document\json\json_object_update_existing`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1758)
- [`document\json\json_object_update_existing_new`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1771)
- [`document\json\json_object_update_missing`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1784)
- [`document\json\json_object_update_missing_new`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1797)
- [`document\json\json_object_update_new`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1810)
- [`document\json\json_object_update_recursive`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1823)

### Finding and iterating fields

| Arguments | Meaning and use |
| --- | --- |
| `object`, `value` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `iter`, `key`, `string`, `key_len` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |

- [`document\json\cJSON_GetObjectItem`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1577)
- [`document\json\cJSON_GetObjectItemCaseSensitive`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1590)
- [`document\json\cJSON_HasObjectItem`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1615)
- [`document\json\json_object_get`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1476)
- [`document\json\json_object_getn`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1489)
- [`document\json\json_object_iter`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1503)
- [`document\json\json_object_iter_at`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1515)
- [`document\json\json_object_iter_key`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1528)
- [`document\json\json_object_iter_key_len`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1540)
- [`document\json\json_object_iter_next`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1552)
- [`document\json\json_object_iter_set`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1565)
- [`document\json\json_object_iter_set_new`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1579)
- [`document\json\json_object_iter_value`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1593)
- [`document\json\json_object_key_to_iter`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1605)
- [`document\json\json_object_size`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1733)

### Updating, detaching and deleting

| Arguments | Meaning and use |
| --- | --- |
| `object`, `newitem`, `target` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `string`, `key`, `key_len` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |

- [`document\json\cJSONUtils_FindPointerFromObjectTo`](../../docs/core_catalog/bindings/systems_cjson.lm3#L878)
- [`document\json\cJSONUtils_SortObjectCaseSensitive`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1007)
- [`document\json\cJSON_DeleteItemFromObjectCaseSensitive`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1451)
- [`document\json\cJSON_DetachItemFromObjectCaseSensitive`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1490)
- [`document\json\cJSON_ReplaceItemInObjectCaseSensitive`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1921)
- [`document\json\json_object_clear`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1437)
- [`document\json\json_object_del`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1449)
- [`document\json\json_object_deln`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1462)
- [`document\json\json_object_seed`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L884)

<a id="purpose-arrays"></a>
## Arrays and elements

An array stores ordered values. An index selects an element and size counts elements; insertion, replacement, detachment and deletion differ in how node ownership is handled.

| Arguments | Meaning and use |
| --- | --- |
| `array`, `value`, `item`, `parent`, `newitem`, `child`, `replacement` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `index`, `which`, `count`, `ind` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |
| `numbers`, `strings` | A scalar, source text or value array used to create JSON. In NCJ, sort denotes the JSON node kind. |

- [`document\json\cJSONUtils_AddPatchToArray`](../../docs/core_catalog/bindings/systems_cjson.lm3#L837)
- [`document\json\cJSON_AddItemReferenceToArray`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1059)
- [`document\json\cJSON_AddItemToArray`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1086)
- [`document\json\cJSON_CreateArray`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1222)
- [`document\json\cJSON_CreateArrayReference`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1233)
- [`document\json\cJSON_CreateDoubleArray`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1257)
- [`document\json\cJSON_CreateFloatArray`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1281)
- [`document\json\cJSON_CreateIntArray`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1294)
- [`document\json\cJSON_CreateStringArray`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1377)
- [`document\json\cJSON_DeleteItemFromArray`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1425)
- [`document\json\cJSON_DetachItemFromArray`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1464)
- [`document\json\cJSON_DetachItemViaPointer`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1503)
- [`document\json\cJSON_GetArrayItem`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1529)
- [`document\json\cJSON_GetArraySize`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1542)
- [`document\json\cJSON_InsertItemInArray`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1640)
- [`document\json\cJSON_IsArray`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1654)
- [`document\json\cJSON_ReplaceItemInArray`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1893)
- [`document\json\cJSON_ReplaceItemViaPointer`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1935)
- [`document\json\json_array`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L904)
- [`document\json\json_array_append`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L915)
- [`document\json\json_array_append_new`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L928)
- [`document\json\json_array_clear`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L941)
- [`document\json\json_array_extend`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L953)
- [`document\json\json_array_get`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L966)
- [`document\json\json_array_insert`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L979)
- [`document\json\json_array_insert_new`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L993)
- [`document\json\json_array_remove`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1007)
- [`document\json\json_array_set`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1020)
- [`document\json\json_array_set_new`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1034)
- [`document\json\json_array_size`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1048)

<a id="example-capi_7996a557560719f4"></a>
### Example: `document\json\cJSON_GetArraySize`

Parse [1,2,3] and count the three child items.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_systems_cjson\capi_7996a557560719f4(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_array` | A nonnull cJSON array returned by a successful parse of the complete JSON text [1,2,3]. |

Conditions of this example:

- The fixture checks parsing and the array kind before admitting the request.
- The root owns its array children. Delete the root once with cJSON_Delete after the accessor returns; do not independently delete owned children.

The example check expects: `3`.

[LMX example](../../docs/core_catalog/bindings/systems_cjson.help.lmx#L49) · [LMX test](../../docs/core_catalog/bindings/systems_cjson.help.lmx#L66)

<a id="purpose-values"></a>
## Values and types

JSON distinguishes numbers, strings, booleans and null. Check the type before reading; string length describes its data rather than the quoted JSON representation.

| Arguments | Meaning and use |
| --- | --- |
| `value`, `item`, `object`, `json` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `string`, `key` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |
| `len`, `sort`, `integer`, `real`, `number`, `boolean`, `valuestring` | A scalar, source text or value array used to create JSON. In NCJ, sort denotes the JSON node kind. |

- [`document\json\NCJaddstring`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4635)
- [`document\json\NCJappendstring`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4675)
- [`document\json\NCJinsertstring`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4797)
- [`document\json\NCJnewstring`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4824)
- [`document\json\NCJnewstringn`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4838)
- [`document\json\cJSON_CreateBool`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1245)
- [`document\json\cJSON_CreateFalse`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1270)
- [`document\json\cJSON_CreateNull`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1307)
- [`document\json\cJSON_CreateNumber`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1318)
- [`document\json\cJSON_CreateString`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1365)
- [`document\json\cJSON_CreateStringReference`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1390)
- [`document\json\cJSON_CreateTrue`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1402)
- [`document\json\cJSON_GetNumberValue`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1565)
- [`document\json\cJSON_GetStringValue`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1603)
- [`document\json\cJSON_IsBool`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1666)
- [`document\json\cJSON_IsFalse`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1678)
- [`document\json\cJSON_IsInvalid`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1690)
- [`document\json\cJSON_IsNull`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1702)
- [`document\json\cJSON_IsNumber`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1714)
- [`document\json\cJSON_IsRaw`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1738)
- [`document\json\cJSON_IsString`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1750)
- [`document\json\cJSON_IsTrue`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1762)
- [`document\json\cJSON_SetNumberHelper`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1949)
- [`document\json\cJSON_SetValuestring`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1962)
- [`document\json\json_false`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1230)
- [`document\json\json_integer`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1280)
- [`document\json\json_integer_set`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1292)
- [`document\json\json_integer_value`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1305)
- [`document\json\json_null`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1403)
- [`document\json\json_number_value`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1414)
- [`document\json\json_real`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1864)
- [`document\json\json_real_set`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1876)
- [`document\json\json_real_value`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1889)
- [`document\json\json_string`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1941)
- [`document\json\json_string_length`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1953)
- [`document\json\json_string_nocheck`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1965)
- [`document\json\json_string_set`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1977)
- [`document\json\json_string_set_nocheck`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1990)
- [`document\json\json_string_setn`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L2003)
- [`document\json\json_string_setn_nocheck`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L2017)
- [`document\json\json_string_value`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L2031)
- [`document\json\json_stringn`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L2043)
- [`document\json\json_stringn_nocheck`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L2056)
- [`document\json\json_true`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L2069)

<a id="purpose-serialization"></a>
## JSON serialization and writing

Serialization converts a tree to JSON text. The result can be a new buffer, output written into supplied storage or a sequence of output-callback calls.

| Arguments | Meaning and use |
| --- | --- |
| `json`, `item`, `object`, `value` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `key` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |
| `flags`, `fmt`, `buffer`, `output`, `length`, `prebuffer`, `format`, `callback` | Parse/output mode, diagnostic error and a text buffer or callback. A Jansson callback receives user data; output/textp receives allocated text where specified. |

- [`document\json\NCJdump`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4755)
- [`document\json\NCJoverwrite`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4853)
- [`document\json\cJSON_Print`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1840)
- [`document\json\cJSON_PrintBuffered`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1852)
- [`document\json\cJSON_PrintPreallocated`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1866)
- [`document\json\cJSON_PrintUnformatted`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1881)
- [`document\json\json_dump_callback`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1120)
- [`document\json\json_dump_file`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1135)
- [`document\json\json_dumpb`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1149)
- [`document\json\json_dumpf`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1164)
- [`document\json\json_dumpfd`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1178)
- [`document\json\json_dumps`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1192)
- [`document\json\json_sprintf`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1928)
- [`document\json\json_vsprintf`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L2125)
- [`document\json\NCJunparse`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4921)

<a id="purpose-resources"></a>
## Contexts, memory and comparison

Copying, comparison and cleanup operate on objects of the selected library. Allocator settings determine memory provenance; NCJ, cJSON and Jansson retain their own ownership rules.

### netCDF JSON helper values

| Arguments | Meaning and use |
| --- | --- |
| `object`, `json`, `value` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `key`, `n` | An object key with its length, or an array index/count. Iter retains the current field-iteration position. |
| `object`, `key`, `json`, `value`, `dict`, `clonep`, `valuep`, `outsort` | An NCJ value, dictionary key and locations for a node/copy/kind. Copying returns an independent representation through clonep. |

- [`document\json\NCJappend`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4649)
- [`document\json\NCJappendint`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4662)
- [`document\json\NCJclone`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4689)
- [`document\json\NCJcvt`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4702)
- [`document\json\NCJdictget`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4716)
- [`document\json\NCJdictlookup`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4730)
- [`document\json\NCJdictsort`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4743)
- [`document\json\NCJinsert`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4769)
- [`document\json\NCJinsertint`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4783)
- [`document\json\NCJnew`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4811)
- [`document\json\NCJreclaim`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4896)
- [`document\json\NCJtotext`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L4908)

### Comparison, copying and JSON Patch

| Arguments | Meaning and use |
| --- | --- |
| `object`, `value`, `target`, `item` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `from`, `to`, `patches`, `patch`, `a`, `b`, `value1`, `value2` | Source/destination documents, a JSON Patch or two values to compare. Recurse selects deep copying; case_sensitive controls cJSON key comparison. |

- [`document\json\cJSONUtils_ApplyPatches`](../../docs/core_catalog/bindings/systems_cjson.lm3#L852)
- [`document\json\cJSONUtils_ApplyPatchesCaseSensitive`](../../docs/core_catalog/bindings/systems_cjson.lm3#L865)
- [`document\json\cJSONUtils_GenerateMergePatch`](../../docs/core_catalog/bindings/systems_cjson.lm3#L891)
- [`document\json\cJSONUtils_GenerateMergePatchCaseSensitive`](../../docs/core_catalog/bindings/systems_cjson.lm3#L904)
- [`document\json\cJSONUtils_GeneratePatches`](../../docs/core_catalog/bindings/systems_cjson.lm3#L917)
- [`document\json\cJSONUtils_GeneratePatchesCaseSensitive`](../../docs/core_catalog/bindings/systems_cjson.lm3#L930)
- [`document\json\cJSONUtils_MergePatch`](../../docs/core_catalog/bindings/systems_cjson.lm3#L969)
- [`document\json\cJSONUtils_MergePatchCaseSensitive`](../../docs/core_catalog/bindings/systems_cjson.lm3#L982)
- [`document\json\cJSON_Compare`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1208)
- [`document\json\cJSON_Duplicate`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1516)
- [`document\json\json_copy`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1060)
- [`document\json\json_deep_copy`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1096)
- [`document\json\json_equal`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1205)

### Memory, ownership and version information

| Arguments | Meaning and use |
| --- | --- |
| `json`, `object`, `item` | The JSON value/container acted on by the method. Add/replace takes a new node, get accesses an existing one and detach removes it from its container. |
| `fmt`, `malloc_fn`, `free_fn`, `error`, `flags`, `realloc_fn`, `pointer`, `hooks` | Compatible allocators and allocated memory, a pack/unpack format or a version triple to compare. |

- [`document\json\cJSONUtils_GetPointer`](../../docs/core_catalog/bindings/systems_cjson.lm3#L943)
- [`document\json\cJSONUtils_GetPointerCaseSensitive`](../../docs/core_catalog/bindings/systems_cjson.lm3#L956)
- [`document\json\cJSON_CreateRaw`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1353)
- [`document\json\cJSON_Delete`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1413)
- [`document\json\cJSON_GetErrorPtr`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1554)
- [`document\json\cJSON_InitHooks`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1628)
- [`document\json\cJSON_Minify`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1774)
- [`document\json\cJSON_Version`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1975)
- [`document\json\cJSON_free`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1986)
- [`document\json\cJSON_malloc`](../../docs/core_catalog/bindings/systems_cjson.lm3#L1998)
- [`document\json\jansson_version_cmp`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L874)
- [`document\json\jansson_version_str`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L893)
- [`document\json\jsmn_init`](../../docs/core_catalog/bindings/systems_jsmn.lm3#L27) — Create JSON parser over an array of tokens
- [`document\json\json_decref`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1072)
- [`document\json\json_decrefp`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1084)
- [`document\json\json_delete`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1108)
- [`document\json\json_error_code`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1218)
- [`document\json\json_get_alloc_funcs`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1241)
- [`document\json\json_get_alloc_funcs2`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1254)
- [`document\json\json_incref`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1268)
- [`document\json\json_pack`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1836)
- [`document\json\json_pack_ex`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1849)
- [`document\json\json_set_alloc_funcs`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1901)
- [`document\json\json_set_alloc_funcs2`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L1914)
- [`document\json\json_unpack`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L2080)
- [`document\json\json_unpack_ex`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L2094)
- [`document\json\json_vpack_ex`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L2110)
- [`document\json\json_vunpack_ex`](../../docs/core_catalog/bindings/acoustic_jansson.lm3#L2138)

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
            return: C99Direct_capi_49f65f3906c14e7d\invoke(major := major; minor := minor; micro := micro)
```

The example check expects: `0`.

[LMX example](../../docs/core_catalog/bindings/acoustic_jansson.help.lmx#L43) · [LMX test](../../docs/core_catalog/bindings/acoustic_jansson.help.lmx#L59)

The help tests cover these input values:

| Arguments | Result |
| --- | --- |
| `major := 2, minor := 15, micro := 1` | `0` |
| `major := 2, minor := 15, micro := 0` | `1` |

[All operator groups](../operators.en.md)
