# JSON data

JSON data — the cJSON, Jansson, jsmn and netCDF libraries.

[All operator groups](../operators.en.md)

Group: `document\json`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| Jansson | [Help](../../docs/core_catalog/bindings/acoustic_jansson.help.lmx) | [Adapters](../../docs/core_catalog/bindings/acoustic_jansson.lm3) | [Catalog](../../docs/core_catalog/catalog/acoustic_jansson.lmx) |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3) | [Catalog](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx) |
| cJSON | [Help](../../docs/core_catalog/bindings/systems_cjson.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_cjson.lm3) | [Catalog](../../docs/core_catalog/catalog/systems_cjson.lmx) |
| jsmn | [Help](../../docs/core_catalog/bindings/systems_jsmn.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_jsmn.lm3) | [Catalog](../../docs/core_catalog/catalog/systems_jsmn.lmx) |

## Contents

- [JSON parsing and reading](#purpose-parsing)
- [Objects and fields](#purpose-objects)
- [Arrays and elements](#purpose-arrays)
- [Values and types](#purpose-values)
- [JSON serialization and writing](#purpose-serialization)
- [Contexts, memory and comparison](#purpose-resources)

<a id="purpose-parsing"></a>
## JSON parsing and reading

- [`document\json\NCJparse`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L113)
- [`document\json\NCJparsen`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L114)
- [`document\json\NCJunparse`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L124)
- [`document\json\cJSON_Parse`](../../docs/core_catalog/catalog/systems_cjson.lmx#L124)
- [`document\json\cJSON_ParseWithLength`](../../docs/core_catalog/catalog/systems_cjson.lmx#L125)
- [`document\json\cJSON_ParseWithLengthOpts`](../../docs/core_catalog/catalog/systems_cjson.lmx#L126)
- [`document\json\cJSON_ParseWithOpts`](../../docs/core_catalog/catalog/systems_cjson.lmx#L127)
- [`document\json\jsmn_parse`](../../docs/core_catalog/catalog/systems_jsmn.lmx#L45)
- [`document\json\json_load_callback`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L102)
- [`document\json\json_load_file`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L104)
- [`document\json\json_loadb`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L105)
- [`document\json\json_loadf`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L106)
- [`document\json\json_loadfd`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L107)
- [`document\json\json_loads`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L108)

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

[Example and result check](../../docs/core_catalog/bindings/systems_jsmn.help.lmx)

<a id="purpose-objects"></a>
## Objects and fields

- [`document\json\cJSONUtils_FindPointerFromObjectTo`](../../docs/core_catalog/catalog/systems_cjson.lmx#L51)
- [`document\json\cJSONUtils_SortObject`](../../docs/core_catalog/catalog/systems_cjson.lmx#L60)
- [`document\json\cJSONUtils_SortObjectCaseSensitive`](../../docs/core_catalog/catalog/systems_cjson.lmx#L61)
- [`document\json\cJSON_AddArrayToObject`](../../docs/core_catalog/catalog/systems_cjson.lmx#L62)
- [`document\json\cJSON_AddBoolToObject`](../../docs/core_catalog/catalog/systems_cjson.lmx#L63)
- [`document\json\cJSON_AddFalseToObject`](../../docs/core_catalog/catalog/systems_cjson.lmx#L64)
- [`document\json\cJSON_AddItemReferenceToObject`](../../docs/core_catalog/catalog/systems_cjson.lmx#L66)
- [`document\json\cJSON_AddItemToObject`](../../docs/core_catalog/catalog/systems_cjson.lmx#L68)
- [`document\json\cJSON_AddItemToObjectCS`](../../docs/core_catalog/catalog/systems_cjson.lmx#L69)
- [`document\json\cJSON_AddNullToObject`](../../docs/core_catalog/catalog/systems_cjson.lmx#L70)
- [`document\json\cJSON_AddNumberToObject`](../../docs/core_catalog/catalog/systems_cjson.lmx#L71)
- [`document\json\cJSON_AddObjectToObject`](../../docs/core_catalog/catalog/systems_cjson.lmx#L72)
- [`document\json\cJSON_AddRawToObject`](../../docs/core_catalog/catalog/systems_cjson.lmx#L73)
- [`document\json\cJSON_AddStringToObject`](../../docs/core_catalog/catalog/systems_cjson.lmx#L74)
- [`document\json\cJSON_AddTrueToObject`](../../docs/core_catalog/catalog/systems_cjson.lmx#L75)
- [`document\json\cJSON_CreateObject`](../../docs/core_catalog/catalog/systems_cjson.lmx#L87)
- [`document\json\cJSON_CreateObjectReference`](../../docs/core_catalog/catalog/systems_cjson.lmx#L88)
- [`document\json\cJSON_DeleteItemFromObject`](../../docs/core_catalog/catalog/systems_cjson.lmx#L96)
- [`document\json\cJSON_DeleteItemFromObjectCaseSensitive`](../../docs/core_catalog/catalog/systems_cjson.lmx#L97)
- [`document\json\cJSON_DetachItemFromObject`](../../docs/core_catalog/catalog/systems_cjson.lmx#L99)
- [`document\json\cJSON_DetachItemFromObjectCaseSensitive`](../../docs/core_catalog/catalog/systems_cjson.lmx#L100)
- [`document\json\cJSON_GetObjectItem`](../../docs/core_catalog/catalog/systems_cjson.lmx#L107)
- [`document\json\cJSON_GetObjectItemCaseSensitive`](../../docs/core_catalog/catalog/systems_cjson.lmx#L108)
- [`document\json\cJSON_HasObjectItem`](../../docs/core_catalog/catalog/systems_cjson.lmx#L110)
- [`document\json\cJSON_IsObject`](../../docs/core_catalog/catalog/systems_cjson.lmx#L119)
- [`document\json\cJSON_ReplaceItemInObject`](../../docs/core_catalog/catalog/systems_cjson.lmx#L133)
- [`document\json\cJSON_ReplaceItemInObjectCaseSensitive`](../../docs/core_catalog/catalog/systems_cjson.lmx#L134)
- [`document\json\json_object`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L112)
- [`document\json\json_object_clear`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L113)
- [`document\json\json_object_del`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L114)
- [`document\json\json_object_deln`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L115)
- [`document\json\json_object_get`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L118)
- [`document\json\json_object_getn`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L119)
- [`document\json\json_object_iter`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L120)
- [`document\json\json_object_iter_at`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L121)
- [`document\json\json_object_iter_key`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L122)
- [`document\json\json_object_iter_key_len`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L123)
- [`document\json\json_object_iter_next`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L124)
- [`document\json\json_object_iter_set`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L125)
- [`document\json\json_object_iter_set_new`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L126)
- [`document\json\json_object_iter_value`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L127)
- [`document\json\json_object_key_to_iter`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L128)
- [`document\json\json_object_seed`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L131)
- [`document\json\json_object_set`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L132)
- [`document\json\json_object_set_new`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L133)
- [`document\json\json_object_set_new_nocheck`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L134)
- [`document\json\json_object_set_nocheck`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L135)
- [`document\json\json_object_setn`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L136)
- [`document\json\json_object_setn_new`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L137)
- [`document\json\json_object_setn_new_nocheck`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L138)
- [`document\json\json_object_setn_nocheck`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L139)
- [`document\json\json_object_size`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L140)
- [`document\json\json_object_update`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L141)
- [`document\json\json_object_update_existing`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L142)
- [`document\json\json_object_update_existing_new`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L143)
- [`document\json\json_object_update_missing`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L144)
- [`document\json\json_object_update_missing_new`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L145)
- [`document\json\json_object_update_new`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L146)
- [`document\json\json_object_update_recursive`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L147)

<a id="purpose-arrays"></a>
## Arrays and elements

- [`document\json\cJSONUtils_AddPatchToArray`](../../docs/core_catalog/catalog/systems_cjson.lmx#L48)
- [`document\json\cJSON_AddItemReferenceToArray`](../../docs/core_catalog/catalog/systems_cjson.lmx#L65)
- [`document\json\cJSON_AddItemToArray`](../../docs/core_catalog/catalog/systems_cjson.lmx#L67)
- [`document\json\cJSON_CreateArray`](../../docs/core_catalog/catalog/systems_cjson.lmx#L78)
- [`document\json\cJSON_CreateArrayReference`](../../docs/core_catalog/catalog/systems_cjson.lmx#L79)
- [`document\json\cJSON_CreateDoubleArray`](../../docs/core_catalog/catalog/systems_cjson.lmx#L81)
- [`document\json\cJSON_CreateFloatArray`](../../docs/core_catalog/catalog/systems_cjson.lmx#L83)
- [`document\json\cJSON_CreateIntArray`](../../docs/core_catalog/catalog/systems_cjson.lmx#L84)
- [`document\json\cJSON_CreateStringArray`](../../docs/core_catalog/catalog/systems_cjson.lmx#L91)
- [`document\json\cJSON_DeleteItemFromArray`](../../docs/core_catalog/catalog/systems_cjson.lmx#L95)
- [`document\json\cJSON_DetachItemFromArray`](../../docs/core_catalog/catalog/systems_cjson.lmx#L98)
- [`document\json\cJSON_DetachItemViaPointer`](../../docs/core_catalog/catalog/systems_cjson.lmx#L101)
- [`document\json\cJSON_GetArrayItem`](../../docs/core_catalog/catalog/systems_cjson.lmx#L103)
- [`document\json\cJSON_GetArraySize`](../../docs/core_catalog/catalog/systems_cjson.lmx#L104)
- [`document\json\cJSON_InsertItemInArray`](../../docs/core_catalog/catalog/systems_cjson.lmx#L112)
- [`document\json\cJSON_IsArray`](../../docs/core_catalog/catalog/systems_cjson.lmx#L113)
- [`document\json\cJSON_ReplaceItemInArray`](../../docs/core_catalog/catalog/systems_cjson.lmx#L132)
- [`document\json\cJSON_ReplaceItemViaPointer`](../../docs/core_catalog/catalog/systems_cjson.lmx#L135)
- [`document\json\json_array`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L56)
- [`document\json\json_array_append`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L57)
- [`document\json\json_array_append_new`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L58)
- [`document\json\json_array_clear`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L59)
- [`document\json\json_array_extend`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L60)
- [`document\json\json_array_get`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L62)
- [`document\json\json_array_insert`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L63)
- [`document\json\json_array_insert_new`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L64)
- [`document\json\json_array_remove`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L65)
- [`document\json\json_array_set`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L66)
- [`document\json\json_array_set_new`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L67)
- [`document\json\json_array_size`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L68)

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

[Example and result check](../../docs/core_catalog/bindings/systems_cjson.help.lmx)

<a id="purpose-values"></a>
## Values and types

- [`document\json\NCJaddstring`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L88)
- [`document\json\NCJappendstring`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L91)
- [`document\json\NCJinsertstring`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L106)
- [`document\json\NCJnewstring`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L110)
- [`document\json\NCJnewstringn`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L111)
- [`document\json\cJSON_CreateBool`](../../docs/core_catalog/catalog/systems_cjson.lmx#L80)
- [`document\json\cJSON_CreateFalse`](../../docs/core_catalog/catalog/systems_cjson.lmx#L82)
- [`document\json\cJSON_CreateNull`](../../docs/core_catalog/catalog/systems_cjson.lmx#L85)
- [`document\json\cJSON_CreateNumber`](../../docs/core_catalog/catalog/systems_cjson.lmx#L86)
- [`document\json\cJSON_CreateString`](../../docs/core_catalog/catalog/systems_cjson.lmx#L90)
- [`document\json\cJSON_CreateStringReference`](../../docs/core_catalog/catalog/systems_cjson.lmx#L92)
- [`document\json\cJSON_CreateTrue`](../../docs/core_catalog/catalog/systems_cjson.lmx#L93)
- [`document\json\cJSON_GetNumberValue`](../../docs/core_catalog/catalog/systems_cjson.lmx#L106)
- [`document\json\cJSON_GetStringValue`](../../docs/core_catalog/catalog/systems_cjson.lmx#L109)
- [`document\json\cJSON_IsBool`](../../docs/core_catalog/catalog/systems_cjson.lmx#L114)
- [`document\json\cJSON_IsFalse`](../../docs/core_catalog/catalog/systems_cjson.lmx#L115)
- [`document\json\cJSON_IsInvalid`](../../docs/core_catalog/catalog/systems_cjson.lmx#L116)
- [`document\json\cJSON_IsNull`](../../docs/core_catalog/catalog/systems_cjson.lmx#L117)
- [`document\json\cJSON_IsNumber`](../../docs/core_catalog/catalog/systems_cjson.lmx#L118)
- [`document\json\cJSON_IsRaw`](../../docs/core_catalog/catalog/systems_cjson.lmx#L120)
- [`document\json\cJSON_IsString`](../../docs/core_catalog/catalog/systems_cjson.lmx#L121)
- [`document\json\cJSON_IsTrue`](../../docs/core_catalog/catalog/systems_cjson.lmx#L122)
- [`document\json\cJSON_SetNumberHelper`](../../docs/core_catalog/catalog/systems_cjson.lmx#L138)
- [`document\json\cJSON_SetValuestring`](../../docs/core_catalog/catalog/systems_cjson.lmx#L140)
- [`document\json\json_false`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L84)
- [`document\json\json_integer`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L89)
- [`document\json\json_integer_set`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L90)
- [`document\json\json_integer_value`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L91)
- [`document\json\json_null`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L110)
- [`document\json\json_number_value`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L111)
- [`document\json\json_real`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L150)
- [`document\json\json_real_set`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L151)
- [`document\json\json_real_value`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L152)
- [`document\json\json_string`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L157)
- [`document\json\json_string_length`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L158)
- [`document\json\json_string_nocheck`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L159)
- [`document\json\json_string_set`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L160)
- [`document\json\json_string_set_nocheck`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L161)
- [`document\json\json_string_setn`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L162)
- [`document\json\json_string_setn_nocheck`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L163)
- [`document\json\json_string_value`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L164)
- [`document\json\json_stringn`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L165)
- [`document\json\json_stringn_nocheck`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L166)
- [`document\json\json_true`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L167)

<a id="purpose-serialization"></a>
## JSON serialization and writing

- [`document\json\NCJdump`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L103)
- [`document\json\NCJoverwrite`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L112)
- [`document\json\cJSON_Print`](../../docs/core_catalog/catalog/systems_cjson.lmx#L128)
- [`document\json\cJSON_PrintBuffered`](../../docs/core_catalog/catalog/systems_cjson.lmx#L129)
- [`document\json\cJSON_PrintPreallocated`](../../docs/core_catalog/catalog/systems_cjson.lmx#L130)
- [`document\json\cJSON_PrintUnformatted`](../../docs/core_catalog/catalog/systems_cjson.lmx#L131)
- [`document\json\json_dump_callback`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L75)
- [`document\json\json_dump_file`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L77)
- [`document\json\json_dumpb`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L78)
- [`document\json\json_dumpf`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L79)
- [`document\json\json_dumpfd`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L80)
- [`document\json\json_dumps`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L81)
- [`document\json\json_sprintf`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L156)
- [`document\json\json_vsprintf`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L172)

<a id="purpose-resources"></a>
## Contexts, memory and comparison

- [`document\json\NCJappend`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L89)
- [`document\json\NCJappendint`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L90)
- [`document\json\NCJclone`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L94)
- [`document\json\NCJcvt`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L96)
- [`document\json\NCJdictget`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L97)
- [`document\json\NCJdictlookup`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L100)
- [`document\json\NCJdictsort`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L101)
- [`document\json\NCJinsert`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L104)
- [`document\json\NCJinsertint`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L105)
- [`document\json\NCJnew`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L109)
- [`document\json\NCJreclaim`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L115)
- [`document\json\NCJtotext`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L123)
- [`document\json\cJSONUtils_ApplyPatches`](../../docs/core_catalog/catalog/systems_cjson.lmx#L49)
- [`document\json\cJSONUtils_ApplyPatchesCaseSensitive`](../../docs/core_catalog/catalog/systems_cjson.lmx#L50)
- [`document\json\cJSONUtils_GenerateMergePatch`](../../docs/core_catalog/catalog/systems_cjson.lmx#L52)
- [`document\json\cJSONUtils_GenerateMergePatchCaseSensitive`](../../docs/core_catalog/catalog/systems_cjson.lmx#L53)
- [`document\json\cJSONUtils_GeneratePatches`](../../docs/core_catalog/catalog/systems_cjson.lmx#L54)
- [`document\json\cJSONUtils_GeneratePatchesCaseSensitive`](../../docs/core_catalog/catalog/systems_cjson.lmx#L55)
- [`document\json\cJSONUtils_GetPointer`](../../docs/core_catalog/catalog/systems_cjson.lmx#L56)
- [`document\json\cJSONUtils_GetPointerCaseSensitive`](../../docs/core_catalog/catalog/systems_cjson.lmx#L57)
- [`document\json\cJSONUtils_MergePatch`](../../docs/core_catalog/catalog/systems_cjson.lmx#L58)
- [`document\json\cJSONUtils_MergePatchCaseSensitive`](../../docs/core_catalog/catalog/systems_cjson.lmx#L59)
- [`document\json\cJSON_Compare`](../../docs/core_catalog/catalog/systems_cjson.lmx#L77)
- [`document\json\cJSON_CreateRaw`](../../docs/core_catalog/catalog/systems_cjson.lmx#L89)
- [`document\json\cJSON_Delete`](../../docs/core_catalog/catalog/systems_cjson.lmx#L94)
- [`document\json\cJSON_Duplicate`](../../docs/core_catalog/catalog/systems_cjson.lmx#L102)
- [`document\json\cJSON_GetErrorPtr`](../../docs/core_catalog/catalog/systems_cjson.lmx#L105)
- [`document\json\cJSON_InitHooks`](../../docs/core_catalog/catalog/systems_cjson.lmx#L111)
- [`document\json\cJSON_Minify`](../../docs/core_catalog/catalog/systems_cjson.lmx#L123)
- [`document\json\cJSON_Version`](../../docs/core_catalog/catalog/systems_cjson.lmx#L141)
- [`document\json\cJSON_free`](../../docs/core_catalog/catalog/systems_cjson.lmx#L142)
- [`document\json\cJSON_malloc`](../../docs/core_catalog/catalog/systems_cjson.lmx#L143)
- [`document\json\jansson_version_cmp`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L54)
- [`document\json\jansson_version_str`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L55)
- [`document\json\jsmn_init`](../../docs/core_catalog/catalog/systems_jsmn.lmx#L44) — Create JSON parser over an array of tokens
- [`document\json\json_copy`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L70)
- [`document\json\json_decref`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L71)
- [`document\json\json_decrefp`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L72)
- [`document\json\json_deep_copy`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L73)
- [`document\json\json_delete`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L74)
- [`document\json\json_equal`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L82)
- [`document\json\json_error_code`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L83)
- [`document\json\json_get_alloc_funcs`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L86)
- [`document\json\json_get_alloc_funcs2`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L87)
- [`document\json\json_incref`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L88)
- [`document\json\json_pack`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L148)
- [`document\json\json_pack_ex`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L149)
- [`document\json\json_set_alloc_funcs`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L154)
- [`document\json\json_set_alloc_funcs2`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L155)
- [`document\json\json_unpack`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L169)
- [`document\json\json_unpack_ex`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L170)
- [`document\json\json_vpack_ex`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L171)
- [`document\json\json_vunpack_ex`](../../docs/core_catalog/catalog/acoustic_jansson.lmx#L173)

<a id="example-capi_49f65f3906c14e7d"></a>
### Example: `document\json\jansson_version_cmp`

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

[Example and result check](../../docs/core_catalog/bindings/acoustic_jansson.help.lmx)

[All operator groups](../operators.en.md)
