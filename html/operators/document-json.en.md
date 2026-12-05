# JSON

[All operator groups](../operators.en.md)

Group: `document\json`.

## Libraries

- [Jansson](#library-acoustic-jansson)
- [netCDF](#library-scientific-formats-netcdf)
- [cjson](#library-systems-cjson)
- [jsmn](#library-systems-jsmn)

<a id="library-acoustic-jansson"></a>
## Jansson

Parse, build and serialize JSON with reference-counted values. New references must be released with json_decref; borrowed references remain owned by their parent.

[Library help](../../docs/core_catalog/bindings/acoustic_jansson.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/acoustic_jansson.lm3) · [Operation catalog](../../docs/core_catalog/catalog/acoustic_jansson.lmx)

### Example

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

[Example, result check and source references](../../docs/core_catalog/bindings/acoustic_jansson.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`document\json\jansson_version_cmp`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L419) | `int jansson_version_cmp ( int major , int minor , int micro )` |
| [`document\json\jansson_version_str`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L418) | `const char * jansson_version_str ( void )` |
| [`document\json\json_array`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L96) | `json_t * json_array ( void )` |
| [`document\json\json_array_append`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L303) | `static JSON_INLINE int json_array_append ( json_t * array , json_t * value )` |
| [`document\json\json_array_append_new`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L293) | `int json_array_append_new ( json_t * array , json_t * value )` |
| [`document\json\json_array_clear`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L296) | `int json_array_clear ( json_t * array )` |
| [`document\json\json_array_extend`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L297) | `int json_array_extend ( json_t * array , json_t * other )` |
| [`document\json\json_array_get`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L290) | `json_t * json_array_get ( const json_t * array , size_t index ) JANSSON_ATTRS ( ( warn_unused_result ) )` |
| [`document\json\json_array_insert`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L307) | `static JSON_INLINE int json_array_insert ( json_t * array , size_t ind , json_t * value )` |
| [`document\json\json_array_insert_new`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L294) | `int json_array_insert_new ( json_t * array , size_t index , json_t * value )` |
| [`document\json\json_array_remove`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L295) | `int json_array_remove ( json_t * array , size_t index )` |
| [`document\json\json_array_set`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L299) | `static JSON_INLINE int json_array_set ( json_t * array , size_t ind , json_t * value )` |
| [`document\json\json_array_set_new`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L292) | `int json_array_set_new ( json_t * array , size_t index , json_t * value )` |
| [`document\json\json_array_size`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L289) | `size_t json_array_size ( const json_t * array )` |
| [`document\json\json_copy`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L353) | `json_t * json_copy ( json_t * value ) JANSSON_ATTRS ( ( warn_unused_result ) )` |
| [`document\json\json_decref`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L131) | `static JSON_INLINE void json_decref ( json_t * json )` |
| [`document\json\json_decrefp`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L137) | `static JSON_INLINE void json_decrefp ( json_t * * json )` |
| [`document\json\json_deep_copy`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L354) | `json_t * json_deep_copy ( const json_t * value ) JANSSON_ATTRS ( ( warn_unused_result ) )` |
| [`document\json\json_delete`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L129) | `void json_delete ( json_t * json )` |
| [`document\json\json_dump_callback`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L399) | `int json_dump_callback ( const json_t * json , json_dump_callback_t callback , void * data , size_t flags )` |
| [`document\json\json_dump_file`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L398) | `int json_dump_file ( const json_t * json , const char * path , size_t flags )` |
| [`document\json\json_dumpb`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L395) | `size_t json_dumpb ( const json_t * json , char * buffer , size_t size , size_t flags )` |
| [`document\json\json_dumpf`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L396) | `int json_dumpf ( const json_t * json , FILE * output , size_t flags )` |
| [`document\json\json_dumpfd`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L397) | `int json_dumpfd ( const json_t * json , int output , size_t flags )` |
| [`document\json\json_dumps`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L394) | `char * json_dumps ( const json_t * json , size_t flags ) JANSSON_ATTRS ( ( warn_unused_result ) )` |
| [`document\json\json_equal`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L349) | `int json_equal ( const json_t * value1 , const json_t * value2 )` |
| [`document\json\json_error_code`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L181) | `static JSON_INLINE enum json_error_code json_error_code ( const json_error_t * e )` |
| [`document\json\json_false`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L104) | `json_t * json_false ( void )` |
| [`document\json\json_get_alloc_funcs`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L409) | `void json_get_alloc_funcs ( json_malloc_t * malloc_fn , json_free_t * free_fn )` |
| [`document\json\json_get_alloc_funcs2`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L413) | `void json_get_alloc_funcs2 ( json_malloc_t * malloc_fn , json_realloc_t * realloc_fn , json_free_t * free_fn )` |
| [`document\json\json_incref`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L122) | `static JSON_INLINE json_t * json_incref ( json_t * json )` |
| [`document\json\json_integer`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L101) | `json_t * json_integer ( json_int_t value )` |
| [`document\json\json_integer_set`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L321) | `int json_integer_set ( json_t * integer , json_int_t value )` |
| [`document\json\json_integer_value`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L313) | `json_int_t json_integer_value ( const json_t * integer )` |
| [`document\json\json_load_callback`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L376) | `json_t * json_load_callback ( json_load_callback_t callback , void * data , size_t flags , json_error_t * error ) JANSSON_ATTRS ( ( warn_unused_result ) )` |
| [`document\json\json_load_file`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L374) | `json_t * json_load_file ( const char * path , size_t flags , json_error_t * error ) JANSSON_ATTRS ( ( warn_unused_result ) )` |
| [`document\json\json_loadb`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L368) | `json_t * json_loadb ( const char * buffer , size_t buflen , size_t flags , json_error_t * error ) JANSSON_ATTRS ( ( warn_unused_result ) )` |
| [`document\json\json_loadf`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L370) | `json_t * json_loadf ( FILE * input , size_t flags , json_error_t * error ) JANSSON_ATTRS ( ( warn_unused_result ) )` |
| [`document\json\json_loadfd`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L372) | `json_t * json_loadfd ( int input , size_t flags , json_error_t * error ) JANSSON_ATTRS ( ( warn_unused_result ) )` |
| [`document\json\json_loads`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L366) | `json_t * json_loads ( const char * input , size_t flags , json_error_t * error ) JANSSON_ATTRS ( ( warn_unused_result ) )` |
| [`document\json\json_null`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L106) | `json_t * json_null ( void )` |
| [`document\json\json_number_value`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L315) | `double json_number_value ( const json_t * json )` |
| [`document\json\json_object`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L95) | `json_t * json_object ( void )` |
| [`document\json\json_object_clear`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L200) | `int json_object_clear ( json_t * object )` |
| [`document\json\json_object_del`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L198) | `int json_object_del ( json_t * object , const char * key )` |
| [`document\json\json_object_deln`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L199) | `int json_object_deln ( json_t * object , const char * key , size_t key_len )` |
| [`document\json\json_object_get`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L189) | `json_t * json_object_get ( const json_t * object , const char * key ) JANSSON_ATTRS ( ( warn_unused_result ) )` |
| [`document\json\json_object_getn`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L191) | `json_t * json_object_getn ( const json_t * object , const char * key , size_t key_len ) JANSSON_ATTRS ( ( warn_unused_result ) )` |
| [`document\json\json_object_iter`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L205) | `void * json_object_iter ( json_t * object )` |
| [`document\json\json_object_iter_at`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L206) | `void * json_object_iter_at ( json_t * object , const char * key )` |
| [`document\json\json_object_iter_key`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L209) | `const char * json_object_iter_key ( void * iter )` |
| [`document\json\json_object_iter_key_len`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L210) | `size_t json_object_iter_key_len ( void * iter )` |
| [`document\json\json_object_iter_next`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L208) | `void * json_object_iter_next ( json_t * object , void * iter )` |
| [`document\json\json_object_iter_set`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L267) | `static JSON_INLINE int json_object_iter_set ( json_t * object , void * iter , json_t * value )` |
| [`document\json\json_object_iter_set_new`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L212) | `int json_object_iter_set_new ( json_t * object , void * iter , json_t * value )` |
| [`document\json\json_object_iter_value`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L211) | `json_t * json_object_iter_value ( void * iter )` |
| [`document\json\json_object_key_to_iter`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L207) | `void * json_object_key_to_iter ( const char * key )` |
| [`document\json\json_object_seed`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L187) | `void json_object_seed ( size_t seed )` |
| [`document\json\json_object_set`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L248) | `static JSON_INLINE int json_object_set ( json_t * object , const char * key , json_t * value )` |
| [`document\json\json_object_set_new`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L193) | `int json_object_set_new ( json_t * object , const char * key , json_t * value )` |
| [`document\json\json_object_set_new_nocheck`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L195) | `int json_object_set_new_nocheck ( json_t * object , const char * key , json_t * value )` |
| [`document\json\json_object_set_nocheck`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L257) | `static JSON_INLINE int json_object_set_nocheck ( json_t * object , const char * key , json_t * value )` |
| [`document\json\json_object_setn`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L252) | `static JSON_INLINE int json_object_setn ( json_t * object , const char * key , size_t key_len , json_t * value )` |
| [`document\json\json_object_setn_new`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L194) | `int json_object_setn_new ( json_t * object , const char * key , size_t key_len , json_t * value )` |
| [`document\json\json_object_setn_new_nocheck`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L196) | `int json_object_setn_new_nocheck ( json_t * object , const char * key , size_t key_len , json_t * value )` |
| [`document\json\json_object_setn_nocheck`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L262) | `static JSON_INLINE int json_object_setn_nocheck ( json_t * object , const char * key , size_t key_len , json_t * value )` |
| [`document\json\json_object_size`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L188) | `size_t json_object_size ( const json_t * object )` |
| [`document\json\json_object_update`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L201) | `int json_object_update ( json_t * object , json_t * other )` |
| [`document\json\json_object_update_existing`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L202) | `int json_object_update_existing ( json_t * object , json_t * other )` |
| [`document\json\json_object_update_existing_new`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L277) | `static JSON_INLINE int json_object_update_existing_new ( json_t * object , json_t * other )` |
| [`document\json\json_object_update_missing`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L203) | `int json_object_update_missing ( json_t * object , json_t * other )` |
| [`document\json\json_object_update_missing_new`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L283) | `static JSON_INLINE int json_object_update_missing_new ( json_t * object , json_t * other )` |
| [`document\json\json_object_update_new`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L271) | `static JSON_INLINE int json_object_update_new ( json_t * object , json_t * other )` |
| [`document\json\json_object_update_recursive`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L204) | `int json_object_update_recursive ( json_t * object , json_t * other )` |
| [`document\json\json_pack`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L326) | `json_t * json_pack ( const char * fmt , ... ) JANSSON_ATTRS ( ( warn_unused_result ) )` |
| [`document\json\json_pack_ex`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L327) | `json_t * json_pack_ex ( json_error_t * error , size_t flags , const char * fmt , ... ) JANSSON_ATTRS ( ( warn_unused_result ) )` |
| [`document\json\json_real`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L102) | `json_t * json_real ( double value )` |
| [`document\json\json_real_set`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L322) | `int json_real_set ( json_t * real , double value )` |
| [`document\json\json_real_value`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L314) | `double json_real_value ( const json_t * real )` |
| [`document\json\json_set_alloc_funcs`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L408) | `void json_set_alloc_funcs ( json_malloc_t malloc_fn , json_free_t free_fn )` |
| [`document\json\json_set_alloc_funcs2`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L411) | `void json_set_alloc_funcs2 ( json_malloc_t malloc_fn , json_realloc_t realloc_fn , json_free_t free_fn )` |
| [`document\json\json_sprintf`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L342) | `json_t * json_sprintf ( const char * fmt , ... ) JANSSON_ATTRS ( ( warn_unused_result , format ( printf , 1 , 2 ) ) )` |
| [`document\json\json_string`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L97) | `json_t * json_string ( const char * value )` |
| [`document\json\json_string_length`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L312) | `size_t json_string_length ( const json_t * string )` |
| [`document\json\json_string_nocheck`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L99) | `json_t * json_string_nocheck ( const char * value )` |
| [`document\json\json_string_set`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L317) | `int json_string_set ( json_t * string , const char * value )` |
| [`document\json\json_string_set_nocheck`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L319) | `int json_string_set_nocheck ( json_t * string , const char * value )` |
| [`document\json\json_string_setn`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L318) | `int json_string_setn ( json_t * string , const char * value , size_t len )` |
| [`document\json\json_string_setn_nocheck`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L320) | `int json_string_setn_nocheck ( json_t * string , const char * value , size_t len )` |
| [`document\json\json_string_value`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L311) | `const char * json_string_value ( const json_t * string )` |
| [`document\json\json_stringn`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L98) | `json_t * json_stringn ( const char * value , size_t len )` |
| [`document\json\json_stringn_nocheck`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L100) | `json_t * json_stringn_nocheck ( const char * value , size_t len )` |
| [`document\json\json_true`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L103) | `json_t * json_true ( void )` |
| [`document\json\json_unpack`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L335) | `int json_unpack ( json_t * root , const char * fmt , ... )` |
| [`document\json\json_unpack_ex`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L336) | `int json_unpack_ex ( json_t * root , json_error_t * error , size_t flags , const char * fmt , ... )` |
| [`document\json\json_vpack_ex`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L329) | `json_t * json_vpack_ex ( json_error_t * error , size_t flags , const char * fmt , va_list ap ) JANSSON_ATTRS ( ( warn_unused_result ) )` |
| [`document\json\json_vsprintf`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L344) | `json_t * json_vsprintf ( const char * fmt , va_list ap ) JANSSON_ATTRS ( ( warn_unused_result , format ( printf , 1 , 0 ) ) )` |
| [`document\json\json_vunpack_ex`](../../third_party/lmx_c99_compact/vendor/jansson/src/jansson.h#L337) | `int json_vunpack_ex ( json_t * root , json_error_t * error , size_t flags , const char * fmt , va_list ap )` |

<a id="library-scientific-formats-netcdf"></a>
## netCDF

Scientific array datasets use integer IDs for files, dimensions and named variables. Native errors are returned as signed status codes.

[Library help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3) · [Operation catalog](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`document\json\NCJaddstring`](../../third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L99) | `OPTEXPORT int NCJaddstring ( NCjson * json , int sort , const char * s )` |
| [`document\json\NCJappend`](../../third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L102) | `OPTEXPORT int NCJappend ( NCjson * object , NCjson * value )` |
| [`document\json\NCJappendint`](../../third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L108) | `OPTEXPORT int NCJappendint ( NCjson * object , long long n )` |
| [`document\json\NCJappendstring`](../../third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L105) | `OPTEXPORT int NCJappendstring ( NCjson * object , int sort , const char * s )` |
| [`document\json\NCJclone`](../../third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L126) | `OPTEXPORT int NCJclone ( const NCjson * json , NCjson * * clonep )` |
| [`document\json\NCJcvt`](../../third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L96) | `OPTEXPORT int NCJcvt ( const NCjson * value , int outsort , struct NCJconst * output )` |
| [`document\json\NCJdictget`](../../third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L90) | `OPTEXPORT int NCJdictget ( const NCjson * dict , const char * key , const NCjson * * valuep )` |
| [`document\json\NCJdictlookup`](../../third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L93) | `OPTEXPORT NCjson * NCJdictlookup ( const NCjson * dict , const char * key )` |
| [`document\json\NCJdictsort`](../../third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L137) | `extern void NCJdictsort ( NCjson * jdict )` |
| [`document\json\NCJdump`](../../third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L131) | `OPTEXPORT void NCJdump ( const NCjson * json , unsigned flags , FILE * )` |
| [`document\json\NCJinsert`](../../third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L111) | `OPTEXPORT int NCJinsert ( NCjson * object , const char * key , NCjson * jvalue )` |
| [`document\json\NCJinsertint`](../../third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L120) | `OPTEXPORT int NCJinsertint ( NCjson * object , const char * key , long long n )` |
| [`document\json\NCJinsertstring`](../../third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L114) | `OPTEXPORT int NCJinsertstring ( NCjson * object , const char * key , const char * value )` |
| [`document\json\NCJnew`](../../third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L81) | `OPTEXPORT int NCJnew ( int sort , NCjson * * objectp )` |
| [`document\json\NCJnewstring`](../../third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L84) | `OPTEXPORT int NCJnewstring ( int sort , const char * value , NCjson * * jsonp )` |
| [`document\json\NCJnewstringn`](../../third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L87) | `OPTEXPORT int NCJnewstringn ( int sort , size_t len , const char * value , NCjson * * jsonp )` |
| [`document\json\NCJoverwrite`](../../third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L117) | `OPTEXPORT int NCJoverwrite ( NCjson * object , const char * key , NCjson * value )` |
| [`document\json\NCJparse`](../../third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L72) | `OPTEXPORT int NCJparse ( const char * text , unsigned flags , NCjson * * jsonp )` |
| [`document\json\NCJparsen`](../../third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L75) | `OPTEXPORT int NCJparsen ( size_t len , const char * text , unsigned flags , NCjson * * jsonp )` |
| [`document\json\NCJreclaim`](../../third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L78) | `OPTEXPORT void NCJreclaim ( NCjson * json )` |
| [`document\json\NCJtotext`](../../third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L134) | `OPTEXPORT const char * NCJtotext ( const NCjson * json , unsigned flags )` |
| [`document\json\NCJunparse`](../../third_party/lmx_c99_compact/vendor/netcdf/include/ncjson.h#L123) | `OPTEXPORT int NCJunparse ( const NCjson * json , unsigned flags , char * * textp )` |

<a id="library-systems-cjson"></a>
## cjson

JSON parsing and construction use an owned tree of cJSON nodes.

[Library help](../../docs/core_catalog/bindings/systems_cjson.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/systems_cjson.lm3) · [Operation catalog](../../docs/core_catalog/catalog/systems_cjson.lmx)

### Example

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
| `arg_array` | A nonnull cJSON array returned by a successful parse of the complete JSON text \[1,2,3\]. |

Conditions of this example:

- The fixture checks parsing and the array kind before admitting the request.
- The root owns its array children. Delete the root once with cJSON\_Delete after the accessor returns; do not independently delete owned children.

The example check expects: `3`.

[Example, result check and source references](../../docs/core_catalog/bindings/systems_cjson.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

#### `cjson/cJSON.h`

| Operation | Reference and C signature |
| --- | --- |
| [`document\json\cJSON_AddArrayToObject`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L278) | `CJSON_PUBLIC ( cJSON * ) cJSON_AddArrayToObject ( cJSON * const object , const char * const name )` |
| [`document\json\cJSON_AddBoolToObject`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L273) | `CJSON_PUBLIC ( cJSON * ) cJSON_AddBoolToObject ( cJSON * const object , const char * const name , const cJSON_bool boolean )` |
| [`document\json\cJSON_AddFalseToObject`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L272) | `CJSON_PUBLIC ( cJSON * ) cJSON_AddFalseToObject ( cJSON * const object , const char * const name )` |
| [`document\json\cJSON_AddItemReferenceToArray`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L235) | `CJSON_PUBLIC ( cJSON_bool ) cJSON_AddItemReferenceToArray ( cJSON * array , cJSON * item )` |
| [`document\json\cJSON_AddItemReferenceToObject`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L236) | `CJSON_PUBLIC ( cJSON_bool ) cJSON_AddItemReferenceToObject ( cJSON * object , const char * string , cJSON * item )` |
| [`document\json\cJSON_AddItemToArray`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L228) | `CJSON_PUBLIC ( cJSON_bool ) cJSON_AddItemToArray ( cJSON * array , cJSON * item )` |
| [`document\json\cJSON_AddItemToObject`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L229) | `CJSON_PUBLIC ( cJSON_bool ) cJSON_AddItemToObject ( cJSON * object , const char * string , cJSON * item )` |
| [`document\json\cJSON_AddItemToObjectCS`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L233) | `CJSON_PUBLIC ( cJSON_bool ) cJSON_AddItemToObjectCS ( cJSON * object , const char * string , cJSON * item )` |
| [`document\json\cJSON_AddNullToObject`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L270) | `CJSON_PUBLIC ( cJSON * ) cJSON_AddNullToObject ( cJSON * const object , const char * const name )` |
| [`document\json\cJSON_AddNumberToObject`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L274) | `CJSON_PUBLIC ( cJSON * ) cJSON_AddNumberToObject ( cJSON * const object , const char * const name , const double number )` |
| [`document\json\cJSON_AddObjectToObject`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L277) | `CJSON_PUBLIC ( cJSON * ) cJSON_AddObjectToObject ( cJSON * const object , const char * const name )` |
| [`document\json\cJSON_AddRawToObject`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L276) | `CJSON_PUBLIC ( cJSON * ) cJSON_AddRawToObject ( cJSON * const object , const char * const name , const char * const raw )` |
| [`document\json\cJSON_AddStringToObject`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L275) | `CJSON_PUBLIC ( cJSON * ) cJSON_AddStringToObject ( cJSON * const object , const char * const name , const char * const string )` |
| [`document\json\cJSON_AddTrueToObject`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L271) | `CJSON_PUBLIC ( cJSON * ) cJSON_AddTrueToObject ( cJSON * const object , const char * const name )` |
| [`document\json\cJSON_Compare`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L261) | `CJSON_PUBLIC ( cJSON_bool ) cJSON_Compare ( const cJSON * const a , const cJSON * const b , const cJSON_bool case_sensitive )` |
| [`document\json\cJSON_CreateArray`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L209) | `CJSON_PUBLIC ( cJSON * ) cJSON_CreateArray ( void )` |
| [`document\json\cJSON_CreateArrayReference`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L218) | `CJSON_PUBLIC ( cJSON * ) cJSON_CreateArrayReference ( const cJSON * child )` |
| [`document\json\cJSON_CreateBool`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L204) | `CJSON_PUBLIC ( cJSON * ) cJSON_CreateBool ( cJSON_bool boolean )` |
| [`document\json\cJSON_CreateDoubleArray`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L224) | `CJSON_PUBLIC ( cJSON * ) cJSON_CreateDoubleArray ( const double * numbers , int count )` |
| [`document\json\cJSON_CreateFalse`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L203) | `CJSON_PUBLIC ( cJSON * ) cJSON_CreateFalse ( void )` |
| [`document\json\cJSON_CreateFloatArray`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L223) | `CJSON_PUBLIC ( cJSON * ) cJSON_CreateFloatArray ( const float * numbers , int count )` |
| [`document\json\cJSON_CreateIntArray`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L222) | `CJSON_PUBLIC ( cJSON * ) cJSON_CreateIntArray ( const int * numbers , int count )` |
| [`document\json\cJSON_CreateNull`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L201) | `CJSON_PUBLIC ( cJSON * ) cJSON_CreateNull ( void )` |
| [`document\json\cJSON_CreateNumber`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L205) | `CJSON_PUBLIC ( cJSON * ) cJSON_CreateNumber ( double num )` |
| [`document\json\cJSON_CreateObject`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L210) | `CJSON_PUBLIC ( cJSON * ) cJSON_CreateObject ( void )` |
| [`document\json\cJSON_CreateObjectReference`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L217) | `CJSON_PUBLIC ( cJSON * ) cJSON_CreateObjectReference ( const cJSON * child )` |
| [`document\json\cJSON_CreateRaw`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L208) | `CJSON_PUBLIC ( cJSON * ) cJSON_CreateRaw ( const char * raw )` |
| [`document\json\cJSON_CreateString`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L206) | `CJSON_PUBLIC ( cJSON * ) cJSON_CreateString ( const char * string )` |
| [`document\json\cJSON_CreateStringArray`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L225) | `CJSON_PUBLIC ( cJSON * ) cJSON_CreateStringArray ( const char * const * strings , int count )` |
| [`document\json\cJSON_CreateStringReference`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L214) | `CJSON_PUBLIC ( cJSON * ) cJSON_CreateStringReference ( const char * string )` |
| [`document\json\cJSON_CreateTrue`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L202) | `CJSON_PUBLIC ( cJSON * ) cJSON_CreateTrue ( void )` |
| [`document\json\cJSON_Delete`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L171) | `CJSON_PUBLIC ( void ) cJSON_Delete ( cJSON * item )` |
| [`document\json\cJSON_DeleteItemFromArray`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L241) | `CJSON_PUBLIC ( void ) cJSON_DeleteItemFromArray ( cJSON * array , int which )` |
| [`document\json\cJSON_DeleteItemFromObject`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L244) | `CJSON_PUBLIC ( void ) cJSON_DeleteItemFromObject ( cJSON * object , const char * string )` |
| [`document\json\cJSON_DeleteItemFromObjectCaseSensitive`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L245) | `CJSON_PUBLIC ( void ) cJSON_DeleteItemFromObjectCaseSensitive ( cJSON * object , const char * string )` |
| [`document\json\cJSON_DetachItemFromArray`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L240) | `CJSON_PUBLIC ( cJSON * ) cJSON_DetachItemFromArray ( cJSON * array , int which )` |
| [`document\json\cJSON_DetachItemFromObject`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L242) | `CJSON_PUBLIC ( cJSON * ) cJSON_DetachItemFromObject ( cJSON * object , const char * string )` |
| [`document\json\cJSON_DetachItemFromObjectCaseSensitive`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L243) | `CJSON_PUBLIC ( cJSON * ) cJSON_DetachItemFromObjectCaseSensitive ( cJSON * object , const char * string )` |
| [`document\json\cJSON_DetachItemViaPointer`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L239) | `CJSON_PUBLIC ( cJSON * ) cJSON_DetachItemViaPointer ( cJSON * parent , cJSON * const item )` |
| [`document\json\cJSON_Duplicate`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L255) | `CJSON_PUBLIC ( cJSON * ) cJSON_Duplicate ( const cJSON * item , cJSON_bool recurse )` |
| [`document\json\cJSON_GetArrayItem`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L176) | `CJSON_PUBLIC ( cJSON * ) cJSON_GetArrayItem ( const cJSON * array , int index )` |
| [`document\json\cJSON_GetArraySize`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L174) | `CJSON_PUBLIC ( int ) cJSON_GetArraySize ( const cJSON * array )` |
| [`document\json\cJSON_GetErrorPtr`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L182) | `CJSON_PUBLIC ( const char * ) cJSON_GetErrorPtr ( void )` |
| [`document\json\cJSON_GetNumberValue`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L186) | `CJSON_PUBLIC ( double ) cJSON_GetNumberValue ( const cJSON * const item )` |
| [`document\json\cJSON_GetObjectItem`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L178) | `CJSON_PUBLIC ( cJSON * ) cJSON_GetObjectItem ( const cJSON * const object , const char * const string )` |
| [`document\json\cJSON_GetObjectItemCaseSensitive`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L179) | `CJSON_PUBLIC ( cJSON * ) cJSON_GetObjectItemCaseSensitive ( const cJSON * const object , const char * const string )` |
| [`document\json\cJSON_GetStringValue`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L185) | `CJSON_PUBLIC ( char * ) cJSON_GetStringValue ( const cJSON * const item )` |
| [`document\json\cJSON_HasObjectItem`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L180) | `CJSON_PUBLIC ( cJSON_bool ) cJSON_HasObjectItem ( const cJSON * object , const char * string )` |
| [`document\json\cJSON_InitHooks`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L150) | `CJSON_PUBLIC ( void ) cJSON_InitHooks ( cJSON_Hooks * hooks )` |
| [`document\json\cJSON_InsertItemInArray`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L248) | `CJSON_PUBLIC ( cJSON_bool ) cJSON_InsertItemInArray ( cJSON * array , int which , cJSON * newitem )` |
| [`document\json\cJSON_IsArray`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L196) | `CJSON_PUBLIC ( cJSON_bool ) cJSON_IsArray ( const cJSON * const item )` |
| [`document\json\cJSON_IsBool`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L192) | `CJSON_PUBLIC ( cJSON_bool ) cJSON_IsBool ( const cJSON * const item )` |
| [`document\json\cJSON_IsFalse`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L190) | `CJSON_PUBLIC ( cJSON_bool ) cJSON_IsFalse ( const cJSON * const item )` |
| [`document\json\cJSON_IsInvalid`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L189) | `CJSON_PUBLIC ( cJSON_bool ) cJSON_IsInvalid ( const cJSON * const item )` |
| [`document\json\cJSON_IsNull`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L193) | `CJSON_PUBLIC ( cJSON_bool ) cJSON_IsNull ( const cJSON * const item )` |
| [`document\json\cJSON_IsNumber`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L194) | `CJSON_PUBLIC ( cJSON_bool ) cJSON_IsNumber ( const cJSON * const item )` |
| [`document\json\cJSON_IsObject`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L197) | `CJSON_PUBLIC ( cJSON_bool ) cJSON_IsObject ( const cJSON * const item )` |
| [`document\json\cJSON_IsRaw`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L198) | `CJSON_PUBLIC ( cJSON_bool ) cJSON_IsRaw ( const cJSON * const item )` |
| [`document\json\cJSON_IsString`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L195) | `CJSON_PUBLIC ( cJSON_bool ) cJSON_IsString ( const cJSON * const item )` |
| [`document\json\cJSON_IsTrue`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L191) | `CJSON_PUBLIC ( cJSON_bool ) cJSON_IsTrue ( const cJSON * const item )` |
| [`document\json\cJSON_Minify`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L266) | `CJSON_PUBLIC ( void ) cJSON_Minify ( char * json )` |
| [`document\json\cJSON_Parse`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L154) | `CJSON_PUBLIC ( cJSON * ) cJSON_Parse ( const char * value )` |
| [`document\json\cJSON_ParseWithLength`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L155) | `CJSON_PUBLIC ( cJSON * ) cJSON_ParseWithLength ( const char * value , size_t buffer_length )` |
| [`document\json\cJSON_ParseWithLengthOpts`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L159) | `CJSON_PUBLIC ( cJSON * ) cJSON_ParseWithLengthOpts ( const char * value , size_t buffer_length , const char * * return_parse_end , cJSON_bool require_null_terminated )` |
| [`document\json\cJSON_ParseWithOpts`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L158) | `CJSON_PUBLIC ( cJSON * ) cJSON_ParseWithOpts ( const char * value , const char * * return_parse_end , cJSON_bool require_null_terminated )` |
| [`document\json\cJSON_Print`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L162) | `CJSON_PUBLIC ( char * ) cJSON_Print ( const cJSON * item )` |
| [`document\json\cJSON_PrintBuffered`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L166) | `CJSON_PUBLIC ( char * ) cJSON_PrintBuffered ( const cJSON * item , int prebuffer , cJSON_bool fmt )` |
| [`document\json\cJSON_PrintPreallocated`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L169) | `CJSON_PUBLIC ( cJSON_bool ) cJSON_PrintPreallocated ( cJSON * item , char * buffer , const int length , const cJSON_bool format )` |
| [`document\json\cJSON_PrintUnformatted`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L164) | `CJSON_PUBLIC ( char * ) cJSON_PrintUnformatted ( const cJSON * item )` |
| [`document\json\cJSON_ReplaceItemInArray`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L250) | `CJSON_PUBLIC ( cJSON_bool ) cJSON_ReplaceItemInArray ( cJSON * array , int which , cJSON * newitem )` |
| [`document\json\cJSON_ReplaceItemInObject`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L251) | `CJSON_PUBLIC ( cJSON_bool ) cJSON_ReplaceItemInObject ( cJSON * object , const char * string , cJSON * newitem )` |
| [`document\json\cJSON_ReplaceItemInObjectCaseSensitive`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L252) | `CJSON_PUBLIC ( cJSON_bool ) cJSON_ReplaceItemInObjectCaseSensitive ( cJSON * object , const char * string , cJSON * newitem )` |
| [`document\json\cJSON_ReplaceItemViaPointer`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L249) | `CJSON_PUBLIC ( cJSON_bool ) cJSON_ReplaceItemViaPointer ( cJSON * const parent , cJSON * const item , cJSON * replacement )` |
| [`document\json\cJSON_SetNumberHelper`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L283) | `CJSON_PUBLIC ( double ) cJSON_SetNumberHelper ( cJSON * object , double number )` |
| [`document\json\cJSON_SetValuestring`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L286) | `CJSON_PUBLIC ( char * ) cJSON_SetValuestring ( cJSON * object , const char * valuestring )` |
| [`document\json\cJSON_Version`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L147) | `CJSON_PUBLIC ( const char * ) cJSON_Version ( void )` |
| [`document\json\cJSON_free`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L300) | `CJSON_PUBLIC ( void ) cJSON_free ( void * object )` |
| [`document\json\cJSON_malloc`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON.h#L299) | `CJSON_PUBLIC ( void * ) cJSON_malloc ( size_t size )` |

#### `cjson/cJSON_Utils.h`

| Operation | Reference and C signature |
| --- | --- |
| [`document\json\cJSONUtils_AddPatchToArray`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON_Utils.h#L42) | `CJSON_PUBLIC ( void ) cJSONUtils_AddPatchToArray ( cJSON * const array , const char * const operation , const char * const path , const cJSON * const value )` |
| [`document\json\cJSONUtils_ApplyPatches`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON_Utils.h#L44) | `CJSON_PUBLIC ( int ) cJSONUtils_ApplyPatches ( cJSON * const object , const cJSON * const patches )` |
| [`document\json\cJSONUtils_ApplyPatchesCaseSensitive`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON_Utils.h#L45) | `CJSON_PUBLIC ( int ) cJSONUtils_ApplyPatchesCaseSensitive ( cJSON * const object , const cJSON * const patches )` |
| [`document\json\cJSONUtils_FindPointerFromObjectTo`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON_Utils.h#L78) | `CJSON_PUBLIC ( char * ) cJSONUtils_FindPointerFromObjectTo ( const cJSON * const object , const cJSON * const target )` |
| [`document\json\cJSONUtils_GenerateMergePatch`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON_Utils.h#L74) | `CJSON_PUBLIC ( cJSON * ) cJSONUtils_GenerateMergePatch ( cJSON * const from , cJSON * const to )` |
| [`document\json\cJSONUtils_GenerateMergePatchCaseSensitive`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON_Utils.h#L75) | `CJSON_PUBLIC ( cJSON * ) cJSONUtils_GenerateMergePatchCaseSensitive ( cJSON * const from , cJSON * const to )` |
| [`document\json\cJSONUtils_GeneratePatches`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON_Utils.h#L39) | `CJSON_PUBLIC ( cJSON * ) cJSONUtils_GeneratePatches ( cJSON * const from , cJSON * const to )` |
| [`document\json\cJSONUtils_GeneratePatchesCaseSensitive`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON_Utils.h#L40) | `CJSON_PUBLIC ( cJSON * ) cJSONUtils_GeneratePatchesCaseSensitive ( cJSON * const from , cJSON * const to )` |
| [`document\json\cJSONUtils_GetPointer`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON_Utils.h#L34) | `CJSON_PUBLIC ( cJSON * ) cJSONUtils_GetPointer ( cJSON * const object , const char * pointer )` |
| [`document\json\cJSONUtils_GetPointerCaseSensitive`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON_Utils.h#L35) | `CJSON_PUBLIC ( cJSON * ) cJSONUtils_GetPointerCaseSensitive ( cJSON * const object , const char * pointer )` |
| [`document\json\cJSONUtils_MergePatch`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON_Utils.h#L70) | `CJSON_PUBLIC ( cJSON * ) cJSONUtils_MergePatch ( cJSON * target , const cJSON * const patch )` |
| [`document\json\cJSONUtils_MergePatchCaseSensitive`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON_Utils.h#L71) | `CJSON_PUBLIC ( cJSON * ) cJSONUtils_MergePatchCaseSensitive ( cJSON * target , const cJSON * const patch )` |
| [`document\json\cJSONUtils_SortObject`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON_Utils.h#L81) | `CJSON_PUBLIC ( void ) cJSONUtils_SortObject ( cJSON * const object )` |
| [`document\json\cJSONUtils_SortObjectCaseSensitive`](../../third_party/lmx_c99_compact/vendor/cjson/cJSON_Utils.h#L82) | `CJSON_PUBLIC ( void ) cJSONUtils_SortObjectCaseSensitive ( cJSON * const object )` |

<a id="library-systems-jsmn"></a>
## jsmn

A small allocation-free JSON tokenizer whose tokens are offsets into the caller's original text.

[Library help](../../docs/core_catalog/bindings/systems_jsmn.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/systems_jsmn.lm3) · [Operation catalog](../../docs/core_catalog/catalog/systems_jsmn.lmx)

### Example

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
| `arg_parser` | A jsmn\_parser freshly initialized by jsmn\_init. |
| `arg_js` | A readable buffer containing exactly the seven UTF-8 bytes of {"a":1}. |
| `arg_len` | `7` — Input byte count, excluding any NUL terminator. |
| `arg_tokens` | An admitted writable array of at least three jsmntok\_t objects with the selected JSMN\_PARENT\_LINKS layout. |
| `arg_num_tokens` | `3` — Token capacity. |

Conditions of this example:

- The parser does not allocate or copy text. Keep the original bytes and token array live while consumers interpret token start/end offsets.

The example check expects: `3`.

[Example, result check and source references](../../docs/core_catalog/bindings/systems_jsmn.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`document\json\jsmn_init`](../../third_party/lmx_c99_compact/vendor/jsmn/jsmn.h#L92) | Create JSON parser over an array of tokens `JSMN_API void jsmn_init ( jsmn_parser * parser )` |
| [`document\json\jsmn_parse`](../../third_party/lmx_c99_compact/vendor/jsmn/jsmn.h#L99) | `JSMN_API int jsmn_parse ( jsmn_parser * parser , const char * js , const size_t len , jsmntok_t * tokens , const unsigned int num_tokens )` |

[All operator groups](../operators.en.md)
