# JSON data

JSON data — the cJSON, Jansson, jsmn and netCDF libraries.

[All operator groups](../operators.en.md)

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

- `document\json\NCJparse`
- `document\json\NCJparsen`
- `document\json\cJSON_Parse`
- `document\json\cJSON_ParseWithLength`
- `document\json\cJSON_ParseWithLengthOpts`
- `document\json\cJSON_ParseWithOpts`
- `document\json\jsmn_parse`
- `document\json\json_load_callback`
- `document\json\json_load_file`
- `document\json\json_loadb`
- `document\json\json_loadf`
- `document\json\json_loadfd`
- `document\json\json_loads`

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

- `document\json\cJSONUtils_SortObject`
- `document\json\cJSON_AddArrayToObject`
- `document\json\cJSON_AddBoolToObject`
- `document\json\cJSON_AddFalseToObject`
- `document\json\cJSON_AddItemReferenceToObject`
- `document\json\cJSON_AddItemToObject`
- `document\json\cJSON_AddItemToObjectCS`
- `document\json\cJSON_AddNullToObject`
- `document\json\cJSON_AddNumberToObject`
- `document\json\cJSON_AddObjectToObject`
- `document\json\cJSON_AddRawToObject`
- `document\json\cJSON_AddStringToObject`
- `document\json\cJSON_AddTrueToObject`
- `document\json\cJSON_CreateObject`
- `document\json\cJSON_CreateObjectReference`
- `document\json\cJSON_DeleteItemFromObject`
- `document\json\cJSON_DetachItemFromObject`
- `document\json\cJSON_IsObject`
- `document\json\cJSON_ReplaceItemInObject`
- `document\json\json_object`
- `document\json\json_object_set`
- `document\json\json_object_set_new`
- `document\json\json_object_set_new_nocheck`
- `document\json\json_object_set_nocheck`
- `document\json\json_object_setn`
- `document\json\json_object_setn_new`
- `document\json\json_object_setn_new_nocheck`
- `document\json\json_object_setn_nocheck`
- `document\json\json_object_update`
- `document\json\json_object_update_existing`
- `document\json\json_object_update_existing_new`
- `document\json\json_object_update_missing`
- `document\json\json_object_update_missing_new`
- `document\json\json_object_update_new`
- `document\json\json_object_update_recursive`

### Finding and iterating fields

- `document\json\cJSON_GetObjectItem`
- `document\json\cJSON_GetObjectItemCaseSensitive`
- `document\json\cJSON_HasObjectItem`
- `document\json\json_object_get`
- `document\json\json_object_getn`
- `document\json\json_object_iter`
- `document\json\json_object_iter_at`
- `document\json\json_object_iter_key`
- `document\json\json_object_iter_key_len`
- `document\json\json_object_iter_next`
- `document\json\json_object_iter_set`
- `document\json\json_object_iter_set_new`
- `document\json\json_object_iter_value`
- `document\json\json_object_key_to_iter`
- `document\json\json_object_size`

### Updating, detaching and deleting

- `document\json\cJSONUtils_FindPointerFromObjectTo`
- `document\json\cJSONUtils_SortObjectCaseSensitive`
- `document\json\cJSON_DeleteItemFromObjectCaseSensitive`
- `document\json\cJSON_DetachItemFromObjectCaseSensitive`
- `document\json\cJSON_ReplaceItemInObjectCaseSensitive`
- `document\json\json_object_clear`
- `document\json\json_object_del`
- `document\json\json_object_deln`
- `document\json\json_object_seed`

<a id="purpose-arrays"></a>
## Arrays and elements

An array stores ordered values. An index selects an element and size counts elements; insertion, replacement, detachment and deletion differ in how node ownership is handled.

- `document\json\cJSONUtils_AddPatchToArray`
- `document\json\cJSON_AddItemReferenceToArray`
- `document\json\cJSON_AddItemToArray`
- `document\json\cJSON_CreateArray`
- `document\json\cJSON_CreateArrayReference`
- `document\json\cJSON_CreateDoubleArray`
- `document\json\cJSON_CreateFloatArray`
- `document\json\cJSON_CreateIntArray`
- `document\json\cJSON_CreateStringArray`
- `document\json\cJSON_DeleteItemFromArray`
- `document\json\cJSON_DetachItemFromArray`
- `document\json\cJSON_DetachItemViaPointer`
- `document\json\cJSON_GetArrayItem`
- `document\json\cJSON_GetArraySize`
- `document\json\cJSON_InsertItemInArray`
- `document\json\cJSON_IsArray`
- `document\json\cJSON_ReplaceItemInArray`
- `document\json\cJSON_ReplaceItemViaPointer`
- `document\json\json_array`
- `document\json\json_array_append`
- `document\json\json_array_append_new`
- `document\json\json_array_clear`
- `document\json\json_array_extend`
- `document\json\json_array_get`
- `document\json\json_array_insert`
- `document\json\json_array_insert_new`
- `document\json\json_array_remove`
- `document\json\json_array_set`
- `document\json\json_array_set_new`
- `document\json\json_array_size`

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

- `document\json\NCJaddstring`
- `document\json\NCJappendstring`
- `document\json\NCJinsertstring`
- `document\json\NCJnewstring`
- `document\json\NCJnewstringn`
- `document\json\cJSON_CreateBool`
- `document\json\cJSON_CreateFalse`
- `document\json\cJSON_CreateNull`
- `document\json\cJSON_CreateNumber`
- `document\json\cJSON_CreateString`
- `document\json\cJSON_CreateStringReference`
- `document\json\cJSON_CreateTrue`
- `document\json\cJSON_GetNumberValue`
- `document\json\cJSON_GetStringValue`
- `document\json\cJSON_IsBool`
- `document\json\cJSON_IsFalse`
- `document\json\cJSON_IsInvalid`
- `document\json\cJSON_IsNull`
- `document\json\cJSON_IsNumber`
- `document\json\cJSON_IsRaw`
- `document\json\cJSON_IsString`
- `document\json\cJSON_IsTrue`
- `document\json\cJSON_SetNumberHelper`
- `document\json\cJSON_SetValuestring`
- `document\json\json_false`
- `document\json\json_integer`
- `document\json\json_integer_set`
- `document\json\json_integer_value`
- `document\json\json_null`
- `document\json\json_number_value`
- `document\json\json_real`
- `document\json\json_real_set`
- `document\json\json_real_value`
- `document\json\json_string`
- `document\json\json_string_length`
- `document\json\json_string_nocheck`
- `document\json\json_string_set`
- `document\json\json_string_set_nocheck`
- `document\json\json_string_setn`
- `document\json\json_string_setn_nocheck`
- `document\json\json_string_value`
- `document\json\json_stringn`
- `document\json\json_stringn_nocheck`
- `document\json\json_true`

<a id="purpose-serialization"></a>
## JSON serialization and writing

Serialization converts a tree to JSON text. The result can be a new buffer, output written into supplied storage or a sequence of output-callback calls.

- `document\json\NCJdump`
- `document\json\NCJoverwrite`
- `document\json\cJSON_Print`
- `document\json\cJSON_PrintBuffered`
- `document\json\cJSON_PrintPreallocated`
- `document\json\cJSON_PrintUnformatted`
- `document\json\json_dump_callback`
- `document\json\json_dump_file`
- `document\json\json_dumpb`
- `document\json\json_dumpf`
- `document\json\json_dumpfd`
- `document\json\json_dumps`
- `document\json\json_sprintf`
- `document\json\json_vsprintf`
- `document\json\NCJunparse`

<a id="purpose-resources"></a>
## Contexts, memory and comparison

Copying, comparison and cleanup operate on objects of the selected library. Allocator settings determine memory provenance; NCJ, cJSON and Jansson retain their own ownership rules.

### netCDF JSON helper values

- `document\json\NCJappend`
- `document\json\NCJappendint`
- `document\json\NCJclone`
- `document\json\NCJcvt`
- `document\json\NCJdictget`
- `document\json\NCJdictlookup`
- `document\json\NCJdictsort`
- `document\json\NCJinsert`
- `document\json\NCJinsertint`
- `document\json\NCJnew`
- `document\json\NCJreclaim`
- `document\json\NCJtotext`

### Comparison, copying and JSON Patch

- `document\json\cJSONUtils_ApplyPatches`
- `document\json\cJSONUtils_ApplyPatchesCaseSensitive`
- `document\json\cJSONUtils_GenerateMergePatch`
- `document\json\cJSONUtils_GenerateMergePatchCaseSensitive`
- `document\json\cJSONUtils_GeneratePatches`
- `document\json\cJSONUtils_GeneratePatchesCaseSensitive`
- `document\json\cJSONUtils_MergePatch`
- `document\json\cJSONUtils_MergePatchCaseSensitive`
- `document\json\cJSON_Compare`
- `document\json\cJSON_Duplicate`
- `document\json\json_copy`
- `document\json\json_deep_copy`
- `document\json\json_equal`

### Memory, ownership and version information

- `document\json\cJSONUtils_GetPointer`
- `document\json\cJSONUtils_GetPointerCaseSensitive`
- `document\json\cJSON_CreateRaw`
- `document\json\cJSON_Delete`
- `document\json\cJSON_GetErrorPtr`
- `document\json\cJSON_InitHooks`
- `document\json\cJSON_Minify`
- `document\json\cJSON_Version`
- `document\json\cJSON_free`
- `document\json\cJSON_malloc`
- `document\json\jansson_version_cmp`
- `document\json\jansson_version_str`
- `document\json\jsmn_init` — Create JSON parser over an array of tokens
- `document\json\json_decref`
- `document\json\json_decrefp`
- `document\json\json_delete`
- `document\json\json_error_code`
- `document\json\json_get_alloc_funcs`
- `document\json\json_get_alloc_funcs2`
- `document\json\json_incref`
- `document\json\json_pack`
- `document\json\json_pack_ex`
- `document\json\json_set_alloc_funcs`
- `document\json\json_set_alloc_funcs2`
- `document\json\json_unpack`
- `document\json\json_unpack_ex`
- `document\json\json_vpack_ex`
- `document\json\json_vunpack_ex`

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
