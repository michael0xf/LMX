# BSON

[Все группы операторов](../operators.ru.md)

Группа: `document\bson`.

<a id="library-databases-mongo-c-driver"></a>
## MongoDB C Driver

Построение BSON-документов и клиентский API MongoDB. BSON-значения и клиентские дескрипторы имеют явных владельцев и требования инициализации.

[Справка библиотеки](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3) · [Каталог операций](../../docs/core_catalog/catalog/databases_mongo_c_driver.lmx)

### Пример

Чтение старшей части версии библиотеки BSON.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_databases_mongo_c_driver\capi_198a741c0cd2d423(request := activeRequest)
```

В проверке примера ожидается: `2`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `mongo_c_driver/src/libbson/src/bson/bson-bcon.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\bson\bson_bcon_magic`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-bcon.h#L241) | `BSON_EXPORT ( const char * ) bson_bcon_magic ( void ) BSON_GNUC_PURE` |
| [`document\bson\bson_bcone_magic`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-bcon.h#L243) | `BSON_EXPORT ( const char * ) bson_bcone_magic ( void ) BSON_GNUC_PURE` |

#### `mongo_c_driver/src/libbson/src/bson/bson-clock.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\bson\bson_get_monotonic_time`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-clock.h#L33) | `BSON_BEGIN_DECLS BSON_EXPORT ( int64_t ) bson_get_monotonic_time ( void )` |
| [`document\bson\bson_gettimeofday`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-clock.h#L35) | `BSON_EXPORT ( int ) bson_gettimeofday ( struct timeval * tv )` |

#### `mongo_c_driver/src/libbson/src/bson/bson-context.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\bson\bson_context_destroy`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-context.h#L50) | Destroy and free a bson\_context\_t created by bson\_context\_new() `BSON_EXPORT ( void ) bson_context_destroy ( bson_context_t * context )` |
| [`document\bson\bson_context_get_default`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-context.h#L58) | Obtain a pointer to the application-default bson\_context\_t `BSON_EXPORT ( bson_context_t * ) bson_context_get_default ( void )` |
| [`document\bson\bson_context_new`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-context.h#L44) | Initialize a new context with the given flags `BSON_BEGIN_DECLS BSON_EXPORT ( bson_context_t * ) bson_context_new ( bson_context_flags_t flags )` |

#### `mongo_c_driver/src/libbson/src/bson/bson-decimal128.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\bson\bson_decimal128_from_string`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-decimal128.h#L54) | `BSON_EXPORT ( bool ) bson_decimal128_from_string ( const char * string , bson_decimal128_t * dec )` |
| [`document\bson\bson_decimal128_from_string_w_len`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-decimal128.h#L57) | `BSON_EXPORT ( bool ) bson_decimal128_from_string_w_len ( const char * string , int len , bson_decimal128_t * dec )` |
| [`document\bson\bson_decimal128_to_string`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-decimal128.h#L49) | `BSON_BEGIN_DECLS BSON_EXPORT ( void ) bson_decimal128_to_string ( const bson_decimal128_t * dec , char * str )` |

#### `mongo_c_driver/src/libbson/src/bson/bson-iter.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\bson\bson_iter_array`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L121) | `BSON_EXPORT ( void ) bson_iter_array ( const bson_iter_t * iter , uint32_t * array_len , const uint8_t * * array )` |
| [`document\bson\bson_iter_as_bool`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L476) | `BSON_EXPORT ( bool ) bson_iter_as_bool ( const bson_iter_t * iter )` |
| [`document\bson\bson_iter_as_double`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L176) | `BSON_EXPORT ( double ) bson_iter_as_double ( const bson_iter_t * iter )` |
| [`document\bson\bson_iter_as_int64`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L253) | `BSON_EXPORT ( int64_t ) bson_iter_as_int64 ( const bson_iter_t * iter )` |
| [`document\bson\bson_iter_binary`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L125) | `BSON_EXPORT ( void ) bson_iter_binary ( const bson_iter_t * iter , bson_subtype_t * subtype , uint32_t * binary_len , const uint8_t * * binary )` |
| [`document\bson\bson_iter_binary_equal`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L134) | `BSON_EXPORT ( bool ) bson_iter_binary_equal ( const bson_iter_t * iter_a , const bson_iter_t * iter_b )` |
| [`document\bson\bson_iter_binary_subtype`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L131) | `BSON_EXPORT ( bson_subtype_t ) bson_iter_binary_subtype ( const bson_iter_t * iter )` |
| [`document\bson\bson_iter_bool`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L452) | `BSON_EXPORT ( bool ) bson_iter_bool ( const bson_iter_t * iter )` |
| [`document\bson\bson_iter_bool_unsafe`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L464) | Similar to bson\_iter\_bool() but performs no integrity checking. `static BSON_INLINE bool bson_iter_bool_unsafe ( const bson_iter_t * iter )` |
| [`document\bson\bson_iter_code`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L138) | `BSON_EXPORT ( const char * ) bson_iter_code ( const bson_iter_t * iter , uint32_t * length )` |
| [`document\bson\bson_iter_code_unsafe`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L151) | Like bson\_iter\_code() but performs no integrity checks. `static BSON_INLINE const char * bson_iter_code_unsafe ( const bson_iter_t * iter , uint32_t * length )` |
| [`document\bson\bson_iter_codewscope`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L161) | `BSON_EXPORT ( const char * ) bson_iter_codewscope ( const bson_iter_t * iter , uint32_t * length , uint32_t * scope_len , const uint8_t * * scope )` |
| [`document\bson\bson_iter_date_time`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L399) | `BSON_EXPORT ( int64_t ) bson_iter_date_time ( const bson_iter_t * iter )` |
| [`document\bson\bson_iter_dbpointer`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L165) | `BSON_EXPORT ( void ) bson_iter_dbpointer ( const bson_iter_t * iter , uint32_t * collection_len , const char * * collection , const bson_oid_t * * oid )` |
| [`document\bson\bson_iter_decimal128`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L322) | `BSON_EXPORT ( bool ) bson_iter_decimal128 ( const bson_iter_t * iter , bson_decimal128_t * dec )` |
| [`document\bson\bson_iter_decimal128_unsafe`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L334) | Similar to bson\_iter\_decimal128() but performs no integrity checks. `static BSON_INLINE void bson_iter_decimal128_unsafe ( const bson_iter_t * iter , bson_decimal128_t * dec )` |
| [`document\bson\bson_iter_document`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L169) | `BSON_EXPORT ( void ) bson_iter_document ( const bson_iter_t * iter , uint32_t * document_len , const uint8_t * * document )` |
| [`document\bson\bson_iter_double`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L173) | `BSON_EXPORT ( double ) bson_iter_double ( const bson_iter_t * iter )` |
| [`document\bson\bson_iter_double_unsafe`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L187) | Similar to bson\_iter\_double() but does not perform an integrity checking. `static BSON_INLINE double bson_iter_double_unsafe ( const bson_iter_t * iter )` |
| [`document\bson\bson_iter_dup_utf8`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L395) | `BSON_EXPORT ( char * ) bson_iter_dup_utf8 ( const bson_iter_t * iter , uint32_t * length )` |
| [`document\bson\bson_iter_find`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L281) | `BSON_EXPORT ( bool ) bson_iter_find ( bson_iter_t * iter , const char * key )` |
| [`document\bson\bson_iter_find_case`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L289) | `BSON_EXPORT ( bool ) bson_iter_find_case ( bson_iter_t * iter , const char * key )` |
| [`document\bson\bson_iter_find_descendant`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L293) | `BSON_EXPORT ( bool ) bson_iter_find_descendant ( bson_iter_t * iter , const char * dotkey , bson_iter_t * descendant )` |
| [`document\bson\bson_iter_find_w_len`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L285) | `BSON_EXPORT ( bool ) bson_iter_find_w_len ( bson_iter_t * iter , const char * key , int keylen )` |
| [`document\bson\bson_iter_init`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L199) | `BSON_EXPORT ( bool ) bson_iter_init ( bson_iter_t * iter , const bson_t * bson )` |
| [`document\bson\bson_iter_init_find`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L206) | `BSON_EXPORT ( bool ) bson_iter_init_find ( bson_iter_t * iter , const bson_t * bson , const char * key )` |
| [`document\bson\bson_iter_init_find_case`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L214) | `BSON_EXPORT ( bool ) bson_iter_init_find_case ( bson_iter_t * iter , const bson_t * bson , const char * key )` |
| [`document\bson\bson_iter_init_find_w_len`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L210) | `BSON_EXPORT ( bool ) bson_iter_init_find_w_len ( bson_iter_t * iter , const bson_t * bson , const char * key , int keylen )` |
| [`document\bson\bson_iter_init_from_data`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L202) | `BSON_EXPORT ( bool ) bson_iter_init_from_data ( bson_iter_t * iter , const uint8_t * data , size_t length )` |
| [`document\bson\bson_iter_init_from_data_at_offset`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L217) | `BSON_EXPORT ( bool ) bson_iter_init_from_data_at_offset ( bson_iter_t * iter , const uint8_t * data , size_t length , uint32_t offset , uint32_t keylen )` |
| [`document\bson\bson_iter_int32`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L221) | `BSON_EXPORT ( int32_t ) bson_iter_int32 ( const bson_iter_t * iter )` |
| [`document\bson\bson_iter_int32_unsafe`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L233) | Similar to bson\_iter\_int32() but with no integrity checking. `static BSON_INLINE int32_t bson_iter_int32_unsafe ( const bson_iter_t * iter )` |
| [`document\bson\bson_iter_int64`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L249) | `BSON_EXPORT ( int64_t ) bson_iter_int64 ( const bson_iter_t * iter )` |
| [`document\bson\bson_iter_int64_unsafe`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L265) | Similar to bson\_iter\_int64() but without integrity checking. `static BSON_INLINE int64_t bson_iter_int64_unsafe ( const bson_iter_t * iter )` |
| [`document\bson\bson_iter_key`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L350) | `BSON_EXPORT ( const char * ) bson_iter_key ( const bson_iter_t * iter )` |
| [`document\bson\bson_iter_key_len`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L353) | `BSON_EXPORT ( uint32_t ) bson_iter_key_len ( const bson_iter_t * iter )` |
| [`document\bson\bson_iter_key_unsafe`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L365) | Similar to bson\_iter\_key() but performs no integrity checking. `static BSON_INLINE const char * bson_iter_key_unsafe ( const bson_iter_t * iter )` |
| [`document\bson\bson_iter_next`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L297) | `BSON_EXPORT ( bool ) bson_iter_next ( bson_iter_t * iter )` |
| [`document\bson\bson_iter_offset`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L548) | `BSON_EXPORT ( uint32_t ) bson_iter_offset ( bson_iter_t * iter )` |
| [`document\bson\bson_iter_oid`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L301) | `BSON_EXPORT ( const bson_oid_t * ) bson_iter_oid ( const bson_iter_t * iter )` |
| [`document\bson\bson_iter_oid_unsafe`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L313) | Similar to bson\_iter\_oid() but performs no integrity checks. `static BSON_INLINE const bson_oid_t * bson_iter_oid_unsafe ( const bson_iter_t * iter )` |
| [`document\bson\bson_iter_overwrite_binary`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L128) | `BSON_EXPORT ( void ) bson_iter_overwrite_binary ( bson_iter_t * iter , bson_subtype_t subtype , uint32_t * binary_len , uint8_t * * binary )` |
| [`document\bson\bson_iter_overwrite_bool`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L529) | `BSON_EXPORT ( void ) bson_iter_overwrite_bool ( bson_iter_t * iter , bool value )` |
| [`document\bson\bson_iter_overwrite_date_time`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L541) | `BSON_EXPORT ( void ) bson_iter_overwrite_date_time ( bson_iter_t * iter , int64_t value )` |
| [`document\bson\bson_iter_overwrite_decimal128`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L525) | `BSON_EXPORT ( void ) bson_iter_overwrite_decimal128 ( bson_iter_t * iter , const bson_decimal128_t * value )` |
| [`document\bson\bson_iter_overwrite_double`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L521) | `BSON_EXPORT ( void ) bson_iter_overwrite_double ( bson_iter_t * iter , double value )` |
| [`document\bson\bson_iter_overwrite_int32`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L513) | `BSON_EXPORT ( void ) bson_iter_overwrite_int32 ( bson_iter_t * iter , int32_t value )` |
| [`document\bson\bson_iter_overwrite_int64`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L517) | `BSON_EXPORT ( void ) bson_iter_overwrite_int64 ( bson_iter_t * iter , int64_t value )` |
| [`document\bson\bson_iter_overwrite_oid`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L533) | `BSON_EXPORT ( void ) bson_iter_overwrite_oid ( bson_iter_t * iter , const bson_oid_t * value )` |
| [`document\bson\bson_iter_overwrite_timestamp`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L537) | `BSON_EXPORT ( void ) bson_iter_overwrite_timestamp ( bson_iter_t * iter , uint32_t timestamp , uint32_t increment )` |
| [`document\bson\bson_iter_recurse`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L509) | `BSON_EXPORT ( bool ) bson_iter_recurse ( const bson_iter_t * iter , bson_iter_t * child )` |
| [`document\bson\bson_iter_regex`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L480) | `BSON_EXPORT ( const char * ) bson_iter_regex ( const bson_iter_t * iter , const char * * options )` |
| [`document\bson\bson_iter_symbol`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L484) | `BSON_EXPORT ( const char * ) bson_iter_symbol ( const bson_iter_t * iter , uint32_t * length )` |
| [`document\bson\bson_iter_time_t`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L403) | `BSON_EXPORT ( time_t ) bson_iter_time_t ( const bson_iter_t * iter )` |
| [`document\bson\bson_iter_time_t_unsafe`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L416) | Similar to bson\_iter\_time\_t() but performs no integrity checking. `static BSON_INLINE time_t bson_iter_time_t_unsafe ( const bson_iter_t * iter )` |
| [`document\bson\bson_iter_timestamp`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L448) | `BSON_EXPORT ( void ) bson_iter_timestamp ( const bson_iter_t * iter , uint32_t * timestamp , uint32_t * increment )` |
| [`document\bson\bson_iter_timeval`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L423) | `BSON_EXPORT ( void ) bson_iter_timeval ( const bson_iter_t * iter , struct timeval * tv )` |
| [`document\bson\bson_iter_timeval_unsafe`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L434) | Similar to bson\_iter\_timeval() but performs no integrity checking. `static BSON_INLINE void bson_iter_timeval_unsafe ( const bson_iter_t * iter , struct timeval * tv )` |
| [`document\bson\bson_iter_type`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L488) | `BSON_EXPORT ( bson_type_t ) bson_iter_type ( const bson_iter_t * iter )` |
| [`document\bson\bson_iter_type_unsafe`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L500) | Similar to bson\_iter\_type() but performs no integrity checking. `static BSON_INLINE bson_type_t bson_iter_type_unsafe ( const bson_iter_t * iter )` |
| [`document\bson\bson_iter_utf8`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L374) | `BSON_EXPORT ( const char * ) bson_iter_utf8 ( const bson_iter_t * iter , uint32_t * length )` |
| [`document\bson\bson_iter_utf8_len_unsafe`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L104) | Returns the length of a string currently pointed to by @iter. `static BSON_INLINE uint32_t bson_iter_utf8_len_unsafe ( const bson_iter_t * iter )` |
| [`document\bson\bson_iter_utf8_unsafe`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L385) | Similar to bson\_iter\_utf8() but performs no integrity checking. `static BSON_INLINE const char * bson_iter_utf8_unsafe ( const bson_iter_t * iter , size_t * length )` |
| [`document\bson\bson_iter_value`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L92) | `BSON_BEGIN_DECLS BSON_EXPORT ( const bson_value_t * ) bson_iter_value ( bson_iter_t * iter )` |
| [`document\bson\bson_iter_visit_all`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-iter.h#L545) | `BSON_EXPORT ( bool ) bson_iter_visit_all ( bson_iter_t * iter , const bson_visitor_t * visitor , void * data )` |

#### `mongo_c_driver/src/libbson/src/bson/bson-json.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\bson\bson_json_data_reader_ingest`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-json.h#L85) | `BSON_EXPORT ( void ) bson_json_data_reader_ingest ( bson_json_reader_t * reader , const uint8_t * data , size_t len )` |
| [`document\bson\bson_json_data_reader_new`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-json.h#L83) | `BSON_EXPORT ( bson_json_reader_t * ) bson_json_data_reader_new ( bool allow_multiple , size_t size )` |
| [`document\bson\bson_json_opts_destroy`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-json.h#L63) | `BSON_EXPORT ( void ) bson_json_opts_destroy ( bson_json_opts_t * opts )` |
| [`document\bson\bson_json_opts_new`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-json.h#L61) | `BSON_EXPORT ( bson_json_opts_t * ) bson_json_opts_new ( bson_json_mode_t mode , int32_t max_len )` |
| [`document\bson\bson_json_opts_set_outermost_array`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-json.h#L65) | `BSON_EXPORT ( void ) bson_json_opts_set_outermost_array ( bson_json_opts_t * opts , bool is_outermost_array )` |
| [`document\bson\bson_json_reader_destroy`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-json.h#L79) | `BSON_EXPORT ( void ) bson_json_reader_destroy ( bson_json_reader_t * reader )` |
| [`document\bson\bson_json_reader_new`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-json.h#L72) | `BSON_EXPORT ( bson_json_reader_t * ) bson_json_reader_new ( void * data , bson_json_reader_cb cb , bson_json_destroy_cb dcb , bool allow_multiple , size_t buf_size )` |
| [`document\bson\bson_json_reader_new_from_fd`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-json.h#L75) | `BSON_EXPORT ( bson_json_reader_t * ) bson_json_reader_new_from_fd ( int fd , bool close_on_destroy )` |
| [`document\bson\bson_json_reader_new_from_file`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-json.h#L77) | `BSON_EXPORT ( bson_json_reader_t * ) bson_json_reader_new_from_file ( const char * filename , bson_error_t * error )` |
| [`document\bson\bson_json_reader_read`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-json.h#L81) | `BSON_EXPORT ( int ) bson_json_reader_read ( bson_json_reader_t * reader , bson_t * bson , bson_error_t * error )` |

#### `mongo_c_driver/src/libbson/src/bson/bson-keys.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\bson\bson_uint32_to_string`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-keys.h#L32) | `BSON_BEGIN_DECLS BSON_EXPORT ( size_t ) bson_uint32_to_string ( uint32_t value , const char * * strptr , char * str , size_t size )` |

#### `mongo_c_driver/src/libbson/src/bson/bson-oid.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\bson\bson_oid_compare`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-oid.h#L36) | `BSON_BEGIN_DECLS BSON_EXPORT ( int ) bson_oid_compare ( const bson_oid_t * oid1 , const bson_oid_t * oid2 )` |
| [`document\bson\bson_oid_compare_unsafe`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-oid.h#L71) | Performs a qsort() style comparison between @oid1 and @oid2. `static BSON_INLINE int bson_oid_compare_unsafe ( const bson_oid_t * oid1 , const bson_oid_t * oid2 )` |
| [`document\bson\bson_oid_copy`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-oid.h#L38) | `BSON_EXPORT ( void ) bson_oid_copy ( const bson_oid_t * src , bson_oid_t * dst )` |
| [`document\bson\bson_oid_copy_unsafe`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-oid.h#L135) | Copies the contents of @src into @dst. `static BSON_INLINE void bson_oid_copy_unsafe ( const bson_oid_t * src , bson_oid_t * dst )` |
| [`document\bson\bson_oid_equal`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-oid.h#L40) | `BSON_EXPORT ( bool ) bson_oid_equal ( const bson_oid_t * oid1 , const bson_oid_t * oid2 )` |
| [`document\bson\bson_oid_equal_unsafe`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-oid.h#L90) | Checks the equality of @oid1 and @oid2. `static BSON_INLINE bool bson_oid_equal_unsafe ( const bson_oid_t * oid1 , const bson_oid_t * oid2 )` |
| [`document\bson\bson_oid_get_time_t`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-oid.h#L44) | `BSON_EXPORT ( time_t ) bson_oid_get_time_t ( const bson_oid_t * oid )` |
| [`document\bson\bson_oid_get_time_t_unsafe`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-oid.h#L232) | Fetches the time @oid was generated. `static BSON_INLINE time_t bson_oid_get_time_t_unsafe ( const bson_oid_t * oid )` |
| [`document\bson\bson_oid_hash`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-oid.h#L46) | `BSON_EXPORT ( uint32_t ) bson_oid_hash ( const bson_oid_t * oid )` |
| [`document\bson\bson_oid_hash_unsafe`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-oid.h#L109) | This function performs a DJB style hash upon the bytes contained in @oid. `static BSON_INLINE uint32_t bson_oid_hash_unsafe ( const bson_oid_t * oid )` |
| [`document\bson\bson_oid_init`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-oid.h#L48) | `BSON_EXPORT ( void ) bson_oid_init ( bson_oid_t * oid , bson_context_t * context )` |
| [`document\bson\bson_oid_init_from_data`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-oid.h#L50) | `BSON_EXPORT ( void ) bson_oid_init_from_data ( bson_oid_t * oid , const uint8_t * data )` |
| [`document\bson\bson_oid_init_from_string`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-oid.h#L52) | `BSON_EXPORT ( void ) bson_oid_init_from_string ( bson_oid_t * oid , const char * str )` |
| [`document\bson\bson_oid_init_from_string_unsafe`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-oid.h#L211) | Parses a string containing 24 hexadecimal encoded bytes into a bson\_oid\_t. `static BSON_INLINE void bson_oid_init_from_string_unsafe ( bson_oid_t * oid , const char * str )` |
| [`document\bson\bson_oid_is_valid`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-oid.h#L42) | `BSON_EXPORT ( bool ) bson_oid_is_valid ( const char * str , size_t length )` |
| [`document\bson\bson_oid_parse_hex_char`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-oid.h#L152) | This function contains a jump table to return the integer value for a character containing a hexadecimal value (0-9, a-f, A-F). `static BSON_INLINE uint8_t bson_oid_parse_hex_char ( char hex )` |
| [`document\bson\bson_oid_to_string`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-oid.h#L54) | `BSON_EXPORT ( void ) bson_oid_to_string ( const bson_oid_t * oid , char str [ 25 ] )` |

#### `mongo_c_driver/src/libbson/src/bson/bson-reader.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\bson\bson_reader_destroy`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-reader.h#L99) | `BSON_EXPORT ( void ) bson_reader_destroy ( bson_reader_t * reader )` |
| [`document\bson\bson_reader_new_from_data`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-reader.h#L97) | `BSON_EXPORT ( bson_reader_t * ) bson_reader_new_from_data ( const uint8_t * data , size_t length )` |
| [`document\bson\bson_reader_new_from_fd`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-reader.h#L93) | `BSON_EXPORT ( bson_reader_t * ) bson_reader_new_from_fd ( int fd , bool close_on_destroy )` |
| [`document\bson\bson_reader_new_from_file`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-reader.h#L95) | `BSON_EXPORT ( bson_reader_t * ) bson_reader_new_from_file ( const char * path , bson_error_t * error )` |
| [`document\bson\bson_reader_new_from_handle`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-reader.h#L91) | `BSON_EXPORT ( bson_reader_t * ) bson_reader_new_from_handle ( void * handle , bson_reader_read_func_t rf , bson_reader_destroy_func_t df )` |
| [`document\bson\bson_reader_read`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-reader.h#L105) | `BSON_EXPORT ( const bson_t * ) bson_reader_read ( bson_reader_t * reader , bool * reached_eof )` |
| [`document\bson\bson_reader_reset`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-reader.h#L109) | `BSON_EXPORT ( void ) bson_reader_reset ( bson_reader_t * reader )` |
| [`document\bson\bson_reader_set_destroy_func`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-reader.h#L103) | `BSON_EXPORT ( void ) bson_reader_set_destroy_func ( bson_reader_t * reader , bson_reader_destroy_func_t func )` |
| [`document\bson\bson_reader_set_read_func`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-reader.h#L101) | `BSON_EXPORT ( void ) bson_reader_set_read_func ( bson_reader_t * reader , bson_reader_read_func_t func )` |
| [`document\bson\bson_reader_tell`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-reader.h#L107) | `BSON_EXPORT ( off_t ) bson_reader_tell ( bson_reader_t * reader )` |

#### `mongo_c_driver/src/libbson/src/bson/bson-string.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\bson\bson_ascii_strtoll`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-string.h#L60) | `BSON_EXPORT ( int64_t ) bson_ascii_strtoll ( const char * str , char * * endptr , int base )` |
| [`document\bson\bson_isspace`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-string.h#L66) | `BSON_EXPORT ( bool ) bson_isspace ( int c )` |
| [`document\bson\bson_snprintf`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-string.h#L51) | `BSON_EXPORT ( int ) bson_snprintf ( char * str , size_t size , const char * format , ... ) BSON_GNUC_PRINTF ( 3 , 4 )` |
| [`document\bson\bson_strcasecmp`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-string.h#L63) | `BSON_EXPORT ( int ) bson_strcasecmp ( const char * s1 , const char * s2 )` |
| [`document\bson\bson_strdup`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-string.h#L33) | `BSON_BEGIN_DECLS BSON_EXPORT ( char * ) bson_strdup ( const char * str )` |
| [`document\bson\bson_strdup_printf`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-string.h#L36) | `BSON_EXPORT ( char * ) bson_strdup_printf ( const char * format , ... ) BSON_GNUC_PRINTF ( 1 , 2 )` |
| [`document\bson\bson_strdupv_printf`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-string.h#L39) | `BSON_EXPORT ( char * ) bson_strdupv_printf ( const char * format , va_list args ) BSON_GNUC_PRINTF ( 1 , 0 )` |
| [`document\bson\bson_strfreev`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-string.h#L54) | `BSON_EXPORT ( void ) bson_strfreev ( char * * strv )` |
| [`document\bson\bson_strncpy`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-string.h#L45) | `BSON_EXPORT ( void ) bson_strncpy ( char * dst , const char * src , size_t size )` |
| [`document\bson\bson_strndup`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-string.h#L42) | `BSON_EXPORT ( char * ) bson_strndup ( const char * str , size_t n_bytes )` |
| [`document\bson\bson_strnlen`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-string.h#L57) | `BSON_EXPORT ( size_t ) bson_strnlen ( const char * s , size_t maxlen )` |
| [`document\bson\bson_vsnprintf`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-string.h#L48) | `BSON_EXPORT ( int ) bson_vsnprintf ( char * str , size_t size , const char * format , va_list ap ) BSON_GNUC_PRINTF ( 3 , 0 )` |

#### `mongo_c_driver/src/libbson/src/bson/bson-types.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\bson\bson_is_power_of_two`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-types.h#L466) | `static BSON_INLINE bool bson_is_power_of_two ( uint32_t v )` |
| [`document\bson\bson_next_power_of_two`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-types.h#L448) | Determines the next larger power of two for the value of @v in a constant number of operations. `static BSON_INLINE size_t bson_next_power_of_two ( size_t v )` |

#### `mongo_c_driver/src/libbson/src/bson/bson-utf8.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\bson\bson_utf8_escape_for_json`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-utf8.h#L34) | `BSON_EXPORT ( char * ) bson_utf8_escape_for_json ( const char * utf8 , ssize_t utf8_len )` |
| [`document\bson\bson_utf8_from_unichar`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-utf8.h#L40) | `BSON_EXPORT ( void ) bson_utf8_from_unichar ( bson_unichar_t unichar , char utf8 [ 6 ] , uint32_t * len )` |
| [`document\bson\bson_utf8_get_char`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-utf8.h#L36) | `BSON_EXPORT ( bson_unichar_t ) bson_utf8_get_char ( const char * utf8 )` |
| [`document\bson\bson_utf8_next_char`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-utf8.h#L38) | `BSON_EXPORT ( const char * ) bson_utf8_next_char ( const char * utf8 )` |
| [`document\bson\bson_utf8_validate`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-utf8.h#L32) | `BSON_BEGIN_DECLS BSON_EXPORT ( bool ) bson_utf8_validate ( const char * utf8 , size_t utf8_len , bool allow_null )` |

#### `mongo_c_driver/src/libbson/src/bson/bson-value.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\bson\bson_value_copy`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-value.h#L32) | `BSON_BEGIN_DECLS BSON_EXPORT ( void ) bson_value_copy ( const bson_value_t * src , bson_value_t * dst )` |
| [`document\bson\bson_value_destroy`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-value.h#L34) | `BSON_EXPORT ( void ) bson_value_destroy ( bson_value_t * value )` |

#### `mongo_c_driver/src/libbson/src/bson/bson-vector.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\bson\bson_append_array_from_vector_float32`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L247) | `BSON_EXPORT ( bool ) bson_append_array_from_vector_float32 ( bson_t * bson , const char * key , int key_length , bson_vector_float32_const_view_t view )` |
| [`document\bson\bson_append_array_from_vector_int8`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L241) | `BSON_EXPORT ( bool ) bson_append_array_from_vector_int8 ( bson_t * bson , const char * key , int key_length , bson_vector_int8_const_view_t view )` |
| [`document\bson\bson_append_array_from_vector_packed_bit`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L256) | `BSON_EXPORT ( bool ) bson_append_array_from_vector_packed_bit ( bson_t * bson , const char * key , int key_length , bson_vector_packed_bit_const_view_t view )` |
| [`document\bson\bson_append_vector_float32_from_array`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L226) | `BSON_EXPORT ( bool ) bson_append_vector_float32_from_array ( bson_t * bson , const char * key , int key_length , const bson_iter_t * iter , bson_error_t * error )` |
| [`document\bson\bson_append_vector_float32_uninit`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L204) | `BSON_EXPORT ( bool ) bson_append_vector_float32_uninit ( bson_t * bson , const char * key , int key_length , size_t element_count , bson_vector_float32_view_t * view_out )` |
| [`document\bson\bson_append_vector_int8_from_array`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L219) | `BSON_EXPORT ( bool ) bson_append_vector_int8_from_array ( bson_t * bson , const char * key , int key_length , const bson_iter_t * iter , bson_error_t * error )` |
| [`document\bson\bson_append_vector_int8_uninit`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L197) | `BSON_EXPORT ( bool ) bson_append_vector_int8_uninit ( bson_t * bson , const char * key , int key_length , size_t element_count , bson_vector_int8_view_t * view_out )` |
| [`document\bson\bson_append_vector_packed_bit_from_array`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L233) | `BSON_EXPORT ( bool ) bson_append_vector_packed_bit_from_array ( bson_t * bson , const char * key , int key_length , const bson_iter_t * iter , bson_error_t * error )` |
| [`document\bson\bson_append_vector_packed_bit_uninit`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L211) | `BSON_EXPORT ( bool ) bson_append_vector_packed_bit_uninit ( bson_t * bson , const char * key , int key_length , size_t element_count , bson_vector_packed_bit_view_t * view_out )` |
| [`document\bson\bson_array_builder_append_vector_elements`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L193) | `BSON_EXPORT ( bool ) bson_array_builder_append_vector_elements ( struct _bson_array_builder_t * builder , const bson_iter_t * iter )` |
| [`document\bson\bson_array_builder_append_vector_float32_elements`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L185) | `BSON_EXPORT ( bool ) bson_array_builder_append_vector_float32_elements ( struct _bson_array_builder_t * builder , bson_vector_float32_const_view_t view )` |
| [`document\bson\bson_array_builder_append_vector_int8_elements`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L181) | `BSON_EXPORT ( bool ) bson_array_builder_append_vector_int8_elements ( struct _bson_array_builder_t * builder , bson_vector_int8_const_view_t view )` |
| [`document\bson\bson_array_builder_append_vector_packed_bit_elements`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L189) | `BSON_EXPORT ( bool ) bson_array_builder_append_vector_packed_bit_elements ( struct _bson_array_builder_t * builder , bson_vector_packed_bit_const_view_t view )` |
| [`document\bson\bson_vector_binary_view_impl_as_const`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L67) | `static BSON_INLINE bson_vector_binary_const_view_impl_t bson_vector_binary_view_impl_as_const ( bson_vector_binary_view_impl_t view )` |
| [`document\bson\bson_vector_float32_binary_data_length`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L290) | `static BSON_INLINE uint32_t bson_vector_float32_binary_data_length ( size_t element_count )` |
| [`document\bson\bson_vector_float32_const_view_from_iter`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L171) | `BSON_EXPORT ( bool ) bson_vector_float32_const_view_from_iter ( bson_vector_float32_const_view_t * view_out , const bson_iter_t * iter )` |
| [`document\bson\bson_vector_float32_const_view_init`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L146) | `BSON_EXPORT ( bool ) bson_vector_float32_const_view_init ( bson_vector_float32_const_view_t * view_out , const uint8_t * binary_data , uint32_t binary_data_len )` |
| [`document\bson\bson_vector_float32_const_view_length`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L322) | `static BSON_INLINE size_t bson_vector_float32_const_view_length ( bson_vector_float32_const_view_t view )` |
| [`document\bson\bson_vector_float32_const_view_read`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L427) | `static BSON_INLINE bool bson_vector_float32_const_view_read ( bson_vector_float32_const_view_t view , float * BSON_RESTRICT values_out , size_t element_count , size_t vector_offset_elements )` |
| [`document\bson\bson_vector_float32_view_as_const`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L117) | `static BSON_INLINE bson_vector_float32_const_view_t bson_vector_float32_view_as_const ( bson_vector_float32_view_t view )` |
| [`document\bson\bson_vector_float32_view_from_iter`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L168) | `BSON_EXPORT ( bool ) bson_vector_float32_view_from_iter ( bson_vector_float32_view_t * view_out , bson_iter_t * iter )` |
| [`document\bson\bson_vector_float32_view_init`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L142) | `BSON_EXPORT ( bool ) bson_vector_float32_view_init ( bson_vector_float32_view_t * view_out , uint8_t * binary_data , uint32_t binary_data_len )` |
| [`document\bson\bson_vector_float32_view_length`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L328) | `static BSON_INLINE size_t bson_vector_float32_view_length ( bson_vector_float32_view_t view )` |
| [`document\bson\bson_vector_float32_view_read`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L454) | `static BSON_INLINE bool bson_vector_float32_view_read ( bson_vector_float32_view_t view , float * BSON_RESTRICT values_out , size_t element_count , size_t vector_offset_elements )` |
| [`document\bson\bson_vector_float32_view_write`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L464) | `static BSON_INLINE bool bson_vector_float32_view_write ( bson_vector_float32_view_t view , const float * BSON_RESTRICT values , size_t element_count , size_t vector_offset_elements )` |
| [`document\bson\bson_vector_int8_binary_data_length`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L283) | `static BSON_INLINE uint32_t bson_vector_int8_binary_data_length ( size_t element_count )` |
| [`document\bson\bson_vector_int8_const_view_from_iter`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L165) | `BSON_EXPORT ( bool ) bson_vector_int8_const_view_from_iter ( bson_vector_int8_const_view_t * view_out , const bson_iter_t * iter )` |
| [`document\bson\bson_vector_int8_const_view_init`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L137) | `BSON_EXPORT ( bool ) bson_vector_int8_const_view_init ( bson_vector_int8_const_view_t * view_out , const uint8_t * binary_data , uint32_t binary_data_len )` |
| [`document\bson\bson_vector_int8_const_view_length`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L310) | `static BSON_INLINE size_t bson_vector_int8_const_view_length ( bson_vector_int8_const_view_t view )` |
| [`document\bson\bson_vector_int8_const_view_pointer`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L266) | `static BSON_INLINE const int8_t * bson_vector_int8_const_view_pointer ( bson_vector_int8_const_view_t view )` |
| [`document\bson\bson_vector_int8_const_view_read`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L380) | `static BSON_INLINE bool bson_vector_int8_const_view_read ( bson_vector_int8_const_view_t view , int8_t * BSON_RESTRICT values_out , size_t element_count , size_t vector_offset_elements )` |
| [`document\bson\bson_vector_int8_view_as_const`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L109) | `static BSON_INLINE bson_vector_int8_const_view_t bson_vector_int8_view_as_const ( bson_vector_int8_view_t view )` |
| [`document\bson\bson_vector_int8_view_from_iter`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L162) | `BSON_EXPORT ( bool ) bson_vector_int8_view_from_iter ( bson_vector_int8_view_t * view_out , bson_iter_t * iter )` |
| [`document\bson\bson_vector_int8_view_init`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L134) | `BSON_EXPORT ( bool ) bson_vector_int8_view_init ( bson_vector_int8_view_t * view_out , uint8_t * binary_data , uint32_t binary_data_len )` |
| [`document\bson\bson_vector_int8_view_length`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L316) | `static BSON_INLINE size_t bson_vector_int8_view_length ( bson_vector_int8_view_t view )` |
| [`document\bson\bson_vector_int8_view_pointer`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L274) | `static BSON_INLINE int8_t * bson_vector_int8_view_pointer ( bson_vector_int8_view_t view )` |
| [`document\bson\bson_vector_int8_view_read`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L397) | `static BSON_INLINE bool bson_vector_int8_view_read ( bson_vector_int8_view_t view , int8_t * BSON_RESTRICT values_out , size_t element_count , uint32_t vector_offset_elements )` |
| [`document\bson\bson_vector_int8_view_write`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L407) | `static BSON_INLINE bool bson_vector_int8_view_write ( bson_vector_int8_view_t view , const int8_t * BSON_RESTRICT values , size_t element_count , size_t vector_offset_elements )` |
| [`document\bson\bson_vector_packed_bit_binary_data_length`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L299) | `static BSON_INLINE uint32_t bson_vector_packed_bit_binary_data_length ( size_t element_count )` |
| [`document\bson\bson_vector_packed_bit_const_view_from_iter`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L177) | `BSON_EXPORT ( bool ) bson_vector_packed_bit_const_view_from_iter ( bson_vector_packed_bit_const_view_t * view_out , const bson_iter_t * iter )` |
| [`document\bson\bson_vector_packed_bit_const_view_init`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L156) | `BSON_EXPORT ( bool ) bson_vector_packed_bit_const_view_init ( bson_vector_packed_bit_const_view_t * view_out , const uint8_t * binary_data , uint32_t binary_data_len )` |
| [`document\bson\bson_vector_packed_bit_const_view_length`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L367) | `static BSON_INLINE size_t bson_vector_packed_bit_const_view_length ( bson_vector_packed_bit_const_view_t view )` |
| [`document\bson\bson_vector_packed_bit_const_view_length_bytes`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L334) | `static BSON_INLINE size_t bson_vector_packed_bit_const_view_length_bytes ( bson_vector_packed_bit_const_view_t view )` |
| [`document\bson\bson_vector_packed_bit_const_view_padding`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L353) | `static BSON_INLINE size_t bson_vector_packed_bit_const_view_padding ( bson_vector_packed_bit_const_view_t view )` |
| [`document\bson\bson_vector_packed_bit_const_view_read_packed`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L491) | `static BSON_INLINE bool bson_vector_packed_bit_const_view_read_packed ( bson_vector_packed_bit_const_view_t view , uint8_t * BSON_RESTRICT packed_values_out , size_t byte_count , size_t vector_offset_bytes )` |
| [`document\bson\bson_vector_packed_bit_const_view_unpack_bool`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L545) | `static BSON_INLINE bool bson_vector_packed_bit_const_view_unpack_bool ( bson_vector_packed_bit_const_view_t view , bool * BSON_RESTRICT unpacked_values_out , size_t element_count , size_t vector_offset_elements )` |
| [`document\bson\bson_vector_packed_bit_view_as_const`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L125) | `static BSON_INLINE bson_vector_packed_bit_const_view_t bson_vector_packed_bit_view_as_const ( bson_vector_packed_bit_view_t view )` |
| [`document\bson\bson_vector_packed_bit_view_from_iter`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L174) | `BSON_EXPORT ( bool ) bson_vector_packed_bit_view_from_iter ( bson_vector_packed_bit_view_t * view_out , bson_iter_t * iter )` |
| [`document\bson\bson_vector_packed_bit_view_init`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L151) | `BSON_EXPORT ( bool ) bson_vector_packed_bit_view_init ( bson_vector_packed_bit_view_t * view_out , uint8_t * binary_data , uint32_t binary_data_len )` |
| [`document\bson\bson_vector_packed_bit_view_length`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L373) | `static BSON_INLINE size_t bson_vector_packed_bit_view_length ( bson_vector_packed_bit_view_t view )` |
| [`document\bson\bson_vector_packed_bit_view_length_bytes`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L340) | `static BSON_INLINE size_t bson_vector_packed_bit_view_length_bytes ( bson_vector_packed_bit_view_t view )` |
| [`document\bson\bson_vector_packed_bit_view_pack_bool`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L577) | `static BSON_INLINE bool bson_vector_packed_bit_view_pack_bool ( bson_vector_packed_bit_view_t view , const bool * BSON_RESTRICT unpacked_values , size_t element_count , size_t vector_offset_elements )` |
| [`document\bson\bson_vector_packed_bit_view_padding`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L361) | `static BSON_INLINE size_t bson_vector_packed_bit_view_padding ( bson_vector_packed_bit_view_t view )` |
| [`document\bson\bson_vector_packed_bit_view_read_packed`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L508) | `static BSON_INLINE bool bson_vector_packed_bit_view_read_packed ( bson_vector_packed_bit_view_t view , uint8_t * BSON_RESTRICT packed_values_out , size_t byte_count , size_t vector_offset_bytes )` |
| [`document\bson\bson_vector_packed_bit_view_unpack_bool`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L567) | `static BSON_INLINE bool bson_vector_packed_bit_view_unpack_bool ( bson_vector_packed_bit_view_t view , bool * BSON_RESTRICT unpacked_values_out , size_t element_count , size_t vector_offset_elements )` |
| [`document\bson\bson_vector_packed_bit_view_write_packed`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L518) | `static BSON_INLINE bool bson_vector_packed_bit_view_write_packed ( bson_vector_packed_bit_view_t view , const uint8_t * BSON_RESTRICT packed_values , size_t byte_count , size_t vector_offset_bytes )` |
| [`document\bson\bson_vector_padding_from_header_byte_1`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-vector.h#L347) | `static BSON_INLINE size_t bson_vector_padding_from_header_byte_1 ( uint8_t byte_1 )` |

#### `mongo_c_driver/src/libbson/src/bson/bson-version-functions.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\bson\bson_check_version`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-version-functions.h#L37) | `BSON_EXPORT ( bool ) bson_check_version ( int required_major , int required_minor , int required_micro )` |
| [`document\bson\bson_get_major_version`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-version-functions.h#L29) | `BSON_BEGIN_DECLS BSON_EXPORT ( int ) bson_get_major_version ( void )` |
| [`document\bson\bson_get_micro_version`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-version-functions.h#L33) | `BSON_EXPORT ( int ) bson_get_micro_version ( void )` |
| [`document\bson\bson_get_minor_version`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-version-functions.h#L31) | `BSON_EXPORT ( int ) bson_get_minor_version ( void )` |
| [`document\bson\bson_get_version`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-version-functions.h#L35) | `BSON_EXPORT ( const char * ) bson_get_version ( void )` |

#### `mongo_c_driver/src/libbson/src/bson/bson-writer.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\bson\bson_writer_begin`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-writer.h#L49) | `BSON_EXPORT ( bool ) bson_writer_begin ( bson_writer_t * writer , bson_t * * bson )` |
| [`document\bson\bson_writer_destroy`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-writer.h#L45) | `BSON_EXPORT ( void ) bson_writer_destroy ( bson_writer_t * writer )` |
| [`document\bson\bson_writer_end`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-writer.h#L51) | `BSON_EXPORT ( void ) bson_writer_end ( bson_writer_t * writer )` |
| [`document\bson\bson_writer_get_length`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-writer.h#L47) | `BSON_EXPORT ( size_t ) bson_writer_get_length ( bson_writer_t * writer )` |
| [`document\bson\bson_writer_new`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-writer.h#L43) | `BSON_EXPORT ( bson_writer_t * ) bson_writer_new ( uint8_t * * buf , size_t * buflen , size_t offset , bson_realloc_func realloc_func , void * realloc_func_ctx )` |
| [`document\bson\bson_writer_rollback`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-writer.h#L53) | `BSON_EXPORT ( void ) bson_writer_rollback ( bson_writer_t * writer )` |

#### `mongo_c_driver/src/libbson/src/bson/bson.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\bson\bson_append_array`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L592) | Appends a BSON array to @bson. `BSON_EXPORT ( bool ) bson_append_array ( bson_t * bson , const char * key , int key_length , const bson_t * array )` |
| [`document\bson\bson_append_array_begin`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L846) | `BSON_GNUC_DEPRECATED_FOR ( bson_append_array_builder_begin or bson_append_array_unsafe_begin ) BSON_EXPORT ( bool ) bson_append_array_begin ( bson_t * bson , const char * key , int key_length , bson_t * child )` |
| [`document\bson\bson_append_array_builder_begin`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L1257) | `BSON_EXPORT ( bool ) bson_append_array_builder_begin ( bson_t * bson , const char * key , int key_length , bson_array_builder_t * * child )` |
| [`document\bson\bson_append_array_builder_end`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L1265) | `BSON_EXPORT ( bool ) bson_append_array_builder_end ( bson_t * bson , bson_array_builder_t * child )` |
| [`document\bson\bson_append_array_end`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L866) | Finishes the appending of a array to a @bson. @child is considered disposed after this call and should not be used any further. `BSON_EXPORT ( bool ) bson_append_array_end ( bson_t * bson , bson_t * child )` |
| [`document\bson\bson_append_array_from_vector`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L611) | If @iter points to a supported vector type, converts the vector to a BSON array appended to @bson. `BSON_EXPORT ( bool ) bson_append_array_from_vector ( bson_t * bson , const char * key , int key_length , const bson_iter_t * iter )` |
| [`document\bson\bson_append_array_unsafe_begin`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L851) | `BSON_EXPORT ( bool ) bson_append_array_unsafe_begin ( bson_t * bson , const char * key , int key_length , bson_t * child )` |
| [`document\bson\bson_append_binary`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L632) | Appends a binary buffer to the BSON document. `BSON_EXPORT ( bool ) bson_append_binary ( bson_t * bson , const char * key , int key_length , bson_subtype_t subtype , const uint8_t * binary , uint32_t length )` |
| [`document\bson\bson_append_binary_uninit`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L655) | `BSON_EXPORT ( bool ) bson_append_binary_uninit ( bson_t * bson , const char * key , int key_length , bson_subtype_t subtype , uint8_t * * binary , uint32_t length )` |
| [`document\bson\bson_append_bool`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L678) | Appends a new field to @bson of type BSON\_TYPE\_BOOL. `BSON_EXPORT ( bool ) bson_append_bool ( bson_t * bson , const char * key , int key_length , bool value )` |
| [`document\bson\bson_append_code`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L697) | Appends a field of type BSON\_TYPE\_CODE to the BSON document. @javascript should contain a script in javascript to be executed. `BSON_EXPORT ( bool ) bson_append_code ( bson_t * bson , const char * key , int key_length , const char * javascript )` |
| [`document\bson\bson_append_code_with_scope`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L717) | Appends a field of type BSON\_TYPE\_CODEWSCOPE to the BSON document. @javascript should contain a script in javascript to be executed. `BSON_EXPORT ( bool ) bson_append_code_with_scope ( bson_t * bson , const char * key , int key_length , const char * javascript , const bson_t * scope )` |
| [`document\bson\bson_append_date_time`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L1184) | Appends a new field to @bson of type BSON\_TYPE\_DATE\_TIME. `BSON_EXPORT ( bool ) bson_append_date_time ( bson_t * bson , const char * key , int key_length , int64_t value )` |
| [`document\bson\bson_append_dbpointer`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L738) | `BSON_EXPORT ( bool ) bson_append_dbpointer ( bson_t * bson , const char * key , int key_length , const char * collection , const bson_oid_t * oid )` |
| [`document\bson\bson_append_decimal128`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L916) | Appends a new field of type BSON\_TYPE\_DECIMAL128 to @bson. `BSON_EXPORT ( bool ) bson_append_decimal128 ( bson_t * bson , const char * key , int key_length , const bson_decimal128_t * value )` |
| [`document\bson\bson_append_document`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L774) | Appends a new field to @bson of the type BSON\_TYPE\_DOCUMENT. `BSON_EXPORT ( bool ) bson_append_document ( bson_t * bson , const char * key , int key_length , const bson_t * value )` |
| [`document\bson\bson_append_document_begin`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L799) | Appends a new field named @key to @bson. `BSON_EXPORT ( bool ) bson_append_document_begin ( bson_t * bson , const char * key , int key_length , bson_t * child )` |
| [`document\bson\bson_append_document_end`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L817) | Finishes the appending of a document to a @bson. @child is considered disposed after this call and should not be used any further. `BSON_EXPORT ( bool ) bson_append_document_end ( bson_t * bson , bson_t * child )` |
| [`document\bson\bson_append_double`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L755) | Appends a new field to @bson of the type BSON\_TYPE\_DOUBLE. `BSON_EXPORT ( bool ) bson_append_double ( bson_t * bson , const char * key , int key_length , double value )` |
| [`document\bson\bson_append_int32`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L880) | Appends a new field of type BSON\_TYPE\_INT32 to @bson. `BSON_EXPORT ( bool ) bson_append_int32 ( bson_t * bson , const char * key , int key_length , int32_t value )` |
| [`document\bson\bson_append_int64`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L898) | Appends a new field of type BSON\_TYPE\_INT64 to @bson. `BSON_EXPORT ( bool ) bson_append_int64 ( bson_t * bson , const char * key , int key_length , int64_t value )` |
| [`document\bson\bson_append_iter`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L936) | Appends a new field to @bson that is equivalent to the field currently pointed to by @iter. `BSON_EXPORT ( bool ) bson_append_iter ( bson_t * bson , const char * key , int key_length , const bson_iter_t * iter )` |
| [`document\bson\bson_append_maxkey`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L976) | Appends a new field of type BSON\_TYPE\_MAXKEY to @bson. `BSON_EXPORT ( bool ) bson_append_maxkey ( bson_t * bson , const char * key , int key_length )` |
| [`document\bson\bson_append_minkey`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L956) | Appends a new field of type BSON\_TYPE\_MINKEY to @bson. `BSON_EXPORT ( bool ) bson_append_minkey ( bson_t * bson , const char * key , int key_length )` |
| [`document\bson\bson_append_now_utc`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L1203) | Appends a BSON\_TYPE\_DATE\_TIME field to @bson using the current time in UTC as the field value. `BSON_EXPORT ( bool ) bson_append_now_utc ( bson_t * bson , const char * key , int key_length )` |
| [`document\bson\bson_append_null`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L993) | Appends a new field to @bson with NULL for the value. `BSON_EXPORT ( bool ) bson_append_null ( bson_t * bson , const char * key , int key_length )` |
| [`document\bson\bson_append_oid`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L1012) | Appends a new field to the @bson of type BSON\_TYPE\_OID using the contents of @oid. `BSON_EXPORT ( bool ) bson_append_oid ( bson_t * bson , const char * key , int key_length , const bson_oid_t * oid )` |
| [`document\bson\bson_append_regex`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L1043) | Appends a new field to @bson of type BSON\_TYPE\_REGEX. @regex should be the regex string. @options should contain the options for the regex. `BSON_EXPORT ( bool ) bson_append_regex ( bson_t * bson , const char * key , int key_length , const char * regex , const char * options )` |
| [`document\bson\bson_append_regex_w_len`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L1076) | `BSON_EXPORT ( bool ) bson_append_regex_w_len ( bson_t * bson , const char * key , int key_length , const char * regex , int regex_length , const char * options )` |
| [`document\bson\bson_append_symbol`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L1125) | `BSON_EXPORT ( bool ) bson_append_symbol ( bson_t * bson , const char * key , int key_length , const char * value , int length )` |
| [`document\bson\bson_append_time_t`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L1146) | Appends a BSON\_TYPE\_DATE\_TIME field to @bson using the time\_t @value for the number of seconds since UNIX epoch in UTC. `BSON_EXPORT ( bool ) bson_append_time_t ( bson_t * bson , const char * key , int key_length , time_t value )` |
| [`document\bson\bson_append_timestamp`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L1227) | Appends a field of type BSON\_TYPE\_TIMESTAMP to @bson. `BSON_EXPORT ( bool ) bson_append_timestamp ( bson_t * bson , const char * key , int key_length , uint32_t timestamp , uint32_t increment )` |
| [`document\bson\bson_append_timeval`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L1165) | Appends a BSON\_TYPE\_DATE\_TIME field to @bson using the struct timeval provided. `BSON_EXPORT ( bool ) bson_append_timeval ( bson_t * bson , const char * key , int key_length , struct timeval * value )` |
| [`document\bson\bson_append_undefined`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L1246) | `BSON_EXPORT ( bool ) bson_append_undefined ( bson_t * bson , const char * key , int key_length )` |
| [`document\bson\bson_append_utf8`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L1101) | Appends a new field to @bson using @key as the key and @value as the UTF-8 encoded value. `BSON_EXPORT ( bool ) bson_append_utf8 ( bson_t * bson , const char * key , int key_length , const char * value , int length )` |
| [`document\bson\bson_append_value`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L572) | `BSON_EXPORT ( bool ) bson_append_value ( bson_t * bson , const char * key , int key_length , const bson_value_t * value )` |
| [`document\bson\bson_array_as_canonical_extended_json`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L551) | `BSON_EXPORT ( char * ) bson_array_as_canonical_extended_json ( const bson_t * bson , size_t * length )` |
| [`document\bson\bson_array_as_legacy_extended_json`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L541) | `BSON_EXPORT ( char * ) bson_array_as_legacy_extended_json ( const bson_t * bson , size_t * length )` |
| [`document\bson\bson_array_as_relaxed_extended_json`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L546) | `BSON_EXPORT ( char * ) bson_array_as_relaxed_extended_json ( const bson_t * bson , size_t * length )` |
| [`document\bson\bson_array_builder_append_array`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L597) | `BSON_EXPORT ( bool ) bson_array_builder_append_array ( bson_array_builder_t * bab , const bson_t * array )` |
| [`document\bson\bson_array_builder_append_array_builder_begin`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L1262) | `BSON_EXPORT ( bool ) bson_array_builder_append_array_builder_begin ( bson_array_builder_t * bab , bson_array_builder_t * * child )` |
| [`document\bson\bson_array_builder_append_array_builder_end`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L1268) | `BSON_EXPORT ( bool ) bson_array_builder_append_array_builder_end ( bson_array_builder_t * bab , bson_array_builder_t * child )` |
| [`document\bson\bson_array_builder_append_array_from_vector`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L616) | `BSON_EXPORT ( bool ) bson_array_builder_append_array_from_vector ( bson_array_builder_t * bab , const bson_iter_t * iter )` |
| [`document\bson\bson_array_builder_append_binary`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L638) | `BSON_EXPORT ( bool ) bson_array_builder_append_binary ( bson_array_builder_t * bab , bson_subtype_t subtype , const uint8_t * binary , uint32_t length )` |
| [`document\bson\bson_array_builder_append_binary_uninit`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L662) | `BSON_EXPORT ( bool ) bson_array_builder_append_binary_uninit ( bson_array_builder_t * bab , bson_subtype_t subtype , uint8_t * * binary , uint32_t length )` |
| [`document\bson\bson_array_builder_append_bool`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L683) | `BSON_EXPORT ( bool ) bson_array_builder_append_bool ( bson_array_builder_t * bab , bool value )` |
| [`document\bson\bson_array_builder_append_code`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L702) | `BSON_EXPORT ( bool ) bson_array_builder_append_code ( bson_array_builder_t * bab , const char * javascript )` |
| [`document\bson\bson_array_builder_append_code_with_scope`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L723) | `BSON_EXPORT ( bool ) bson_array_builder_append_code_with_scope ( bson_array_builder_t * bab , const char * javascript , const bson_t * scope )` |
| [`document\bson\bson_array_builder_append_date_time`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L1189) | `BSON_EXPORT ( bool ) bson_array_builder_append_date_time ( bson_array_builder_t * bab , int64_t value )` |
| [`document\bson\bson_array_builder_append_dbpointer`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L743) | `BSON_EXPORT ( bool ) bson_array_builder_append_dbpointer ( bson_array_builder_t * bab , const char * collection , const bson_oid_t * oid )` |
| [`document\bson\bson_array_builder_append_decimal128`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L921) | `BSON_EXPORT ( bool ) bson_array_builder_append_decimal128 ( bson_array_builder_t * bab , const bson_decimal128_t * value )` |
| [`document\bson\bson_array_builder_append_document`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L779) | `BSON_EXPORT ( bool ) bson_array_builder_append_document ( bson_array_builder_t * bab , const bson_t * value )` |
| [`document\bson\bson_array_builder_append_document_begin`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L804) | `BSON_EXPORT ( bool ) bson_array_builder_append_document_begin ( bson_array_builder_t * bab , bson_t * child )` |
| [`document\bson\bson_array_builder_append_document_end`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L820) | `BSON_EXPORT ( bool ) bson_array_builder_append_document_end ( bson_array_builder_t * bab , bson_t * child )` |
| [`document\bson\bson_array_builder_append_double`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L760) | `BSON_EXPORT ( bool ) bson_array_builder_append_double ( bson_array_builder_t * bab , double value )` |
| [`document\bson\bson_array_builder_append_int32`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L885) | `BSON_EXPORT ( bool ) bson_array_builder_append_int32 ( bson_array_builder_t * bab , int32_t value )` |
| [`document\bson\bson_array_builder_append_int64`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L903) | `BSON_EXPORT ( bool ) bson_array_builder_append_int64 ( bson_array_builder_t * bab , int64_t value )` |
| [`document\bson\bson_array_builder_append_iter`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L941) | `BSON_EXPORT ( bool ) bson_array_builder_append_iter ( bson_array_builder_t * bab , const bson_iter_t * iter )` |
| [`document\bson\bson_array_builder_append_maxkey`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L981) | `BSON_EXPORT ( bool ) bson_array_builder_append_maxkey ( bson_array_builder_t * bab )` |
| [`document\bson\bson_array_builder_append_minkey`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L961) | `BSON_EXPORT ( bool ) bson_array_builder_append_minkey ( bson_array_builder_t * bab )` |
| [`document\bson\bson_array_builder_append_now_utc`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L1208) | `BSON_EXPORT ( bool ) bson_array_builder_append_now_utc ( bson_array_builder_t * bab )` |
| [`document\bson\bson_array_builder_append_null`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L998) | `BSON_EXPORT ( bool ) bson_array_builder_append_null ( bson_array_builder_t * bab )` |
| [`document\bson\bson_array_builder_append_oid`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L1017) | `BSON_EXPORT ( bool ) bson_array_builder_append_oid ( bson_array_builder_t * bab , const bson_oid_t * oid )` |
| [`document\bson\bson_array_builder_append_regex`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L1048) | `BSON_EXPORT ( bool ) bson_array_builder_append_regex ( bson_array_builder_t * bab , const char * regex , const char * options )` |
| [`document\bson\bson_array_builder_append_regex_w_len`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L1080) | `BSON_EXPORT ( bool ) bson_array_builder_append_regex_w_len ( bson_array_builder_t * bab , const char * regex , int regex_length , const char * options )` |
| [`document\bson\bson_array_builder_append_symbol`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L1130) | `BSON_EXPORT ( bool ) bson_array_builder_append_symbol ( bson_array_builder_t * bab , const char * value , int length )` |
| [`document\bson\bson_array_builder_append_time_t`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L1151) | `BSON_EXPORT ( bool ) bson_array_builder_append_time_t ( bson_array_builder_t * bab , time_t value )` |
| [`document\bson\bson_array_builder_append_timestamp`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L1232) | `BSON_EXPORT ( bool ) bson_array_builder_append_timestamp ( bson_array_builder_t * bab , uint32_t timestamp , uint32_t increment )` |
| [`document\bson\bson_array_builder_append_timeval`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L1170) | `BSON_EXPORT ( bool ) bson_array_builder_append_timeval ( bson_array_builder_t * bab , struct timeval * value )` |
| [`document\bson\bson_array_builder_append_undefined`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L1251) | `BSON_EXPORT ( bool ) bson_array_builder_append_undefined ( bson_array_builder_t * bab )` |
| [`document\bson\bson_array_builder_append_utf8`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L1106) | `BSON_EXPORT ( bool ) bson_array_builder_append_utf8 ( bson_array_builder_t * bab , const char * value , int length )` |
| [`document\bson\bson_array_builder_append_value`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L577) | `BSON_EXPORT ( bool ) bson_array_builder_append_value ( bson_array_builder_t * bab , const bson_value_t * value )` |
| [`document\bson\bson_array_builder_build`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L566) | bson\_array\_builder\_build initializes and moves BSON data to \`out\`. \`bab\` may be reused and will start appending a new array at index "0". `BSON_EXPORT ( bool ) bson_array_builder_build ( bson_array_builder_t * bab , bson_t * out )` |
| [`document\bson\bson_array_builder_destroy`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L569) | `BSON_EXPORT ( void ) bson_array_builder_destroy ( bson_array_builder_t * bab )` |
| [`document\bson\bson_array_builder_new`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L561) | bson\_array\_builder\_new may be used to build a top-level BSON array. `BSON_EXPORT ( bson_array_builder_t * ) bson_array_builder_new ( void )` |
| [`document\bson\bson_as_canonical_extended_json`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L496) | Creates a new string containing @bson in canonical extended JSON format, conforming to the MongoDB Extended JSON Spec: `BSON_EXPORT ( char * ) bson_as_canonical_extended_json ( const bson_t * bson , size_t * length )` |
| [`document\bson\bson_as_json_with_opts`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L474) | Creates a new string containing @bson in the selected JSON format, conforming to the MongoDB Extended JSON Spec: `BSON_EXPORT ( char * ) bson_as_json_with_opts ( const bson_t * bson , size_t * length , const bson_json_opts_t * opts )` |
| [`document\bson\bson_as_legacy_extended_json`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L514) | Creates a new string containing @bson in libbson's legacy JSON format. `BSON_EXPORT ( char * ) bson_as_legacy_extended_json ( const bson_t * bson , size_t * length )` |
| [`document\bson\bson_as_relaxed_extended_json`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L536) | Creates a new string containing @bson in relaxed extended JSON format, conforming to the MongoDB Extended JSON Spec: `BSON_EXPORT ( char * ) bson_as_relaxed_extended_json ( const bson_t * bson , size_t * length )` |
| [`document\bson\bson_compare`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L392) | Compares @bson to @other in a qsort() style comparison. `BSON_EXPORT ( int ) bson_compare ( const bson_t * bson , const bson_t * other )` |
| [`document\bson\bson_concat`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L1254) | `BSON_EXPORT ( bool ) bson_concat ( bson_t * dst , const bson_t * src )` |
| [`document\bson\bson_copy`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L277) | Copies @bson into a newly allocated bson\_t. `BSON_EXPORT ( bson_t * ) bson_copy ( const bson_t * bson )` |
| [`document\bson\bson_copy_to`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L288) | Initializes @dst and copies the content from @src into @dst. `BSON_EXPORT ( void ) bson_copy_to ( const bson_t * src , bson_t * dst )` |
| [`document\bson\bson_copy_to_excluding_noinit`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L299) | Does not call bson\_init() on the dst. `BSON_EXPORT ( void ) bson_copy_to_excluding_noinit ( const bson_t * src , bson_t * dst , const char * first_exclude , ... ) BSON_GNUC_NULL_TERMINATED` |
| [`document\bson\bson_copy_to_excluding_noinit_va`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L302) | `BSON_EXPORT ( void ) bson_copy_to_excluding_noinit_va ( const bson_t * src , bson_t * dst , const char * first_exclude , va_list args )` |
| [`document\bson\bson_count_keys`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L363) | Counts the number of elements found in @bson. `BSON_EXPORT ( uint32_t ) bson_count_keys ( const bson_t * bson )` |
| [`document\bson\bson_destroy`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L312) | Frees the resources associated with @bson. `BSON_EXPORT ( void ) bson_destroy ( bson_t * bson )` |
| [`document\bson\bson_destroy_with_steal`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L341) | Destroys @bson similar to calling bson\_destroy() except that the underlying buffer will be returned and ownership transferred to the caller if @steal is non-zero. `BSON_EXPORT ( uint8_t * ) bson_destroy_with_steal ( bson_t * bson , bool steal , uint32_t * length )` |
| [`document\bson\bson_equal`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L404) | Checks to see if @bson and @other are equal. `BSON_EXPORT ( bool ) bson_equal ( const bson_t * bson , const bson_t * other )` |
| [`document\bson\bson_get_data`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L353) | Fetched the data buffer for @bson of @bson->len bytes in length. `BSON_EXPORT ( const uint8_t * ) bson_get_data ( const bson_t * bson )` |
| [`document\bson\bson_has_field`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L378) | Checks to see if @bson contains a field named @key. `BSON_EXPORT ( bool ) bson_has_field ( const bson_t * bson , const char * key )` |
| [`document\bson\bson_init`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L205) | Initializes a bson\_t for use. `BSON_EXPORT ( void ) bson_init ( bson_t * b )` |
| [`document\bson\bson_init_from_json`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L172) | `BSON_EXPORT ( bool ) bson_init_from_json ( bson_t * bson , const char * data , ssize_t len , bson_error_t * error )` |
| [`document\bson\bson_init_static`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L188) | Initializes a bson\_t using @data and @length. `BSON_EXPORT ( bool ) bson_init_static ( bson_t * b , const uint8_t * data , size_t length )` |
| [`document\bson\bson_new`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L164) | Allocates a new bson\_t structure. `BSON_BEGIN_DECLS BSON_EXPORT ( bson_t * ) bson_new ( void )` |
| [`document\bson\bson_new_from_buffer`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L251) | Creates a new bson\_t structure using the data provided. @buf should contain a bson document, or null pointer should be passed for new allocations. `BSON_EXPORT ( bson_t * ) bson_new_from_buffer ( uint8_t * * buf , size_t * buf_len , bson_realloc_func realloc_func , void * realloc_func_ctx )` |
| [`document\bson\bson_new_from_data`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L234) | Creates a new bson\_t structure using the data provided. @data should contain at least @length bytes that can be copied into the new bson\_t structure. `BSON_EXPORT ( bson_t * ) bson_new_from_data ( const uint8_t * data , size_t length )` |
| [`document\bson\bson_new_from_json`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L168) | `BSON_EXPORT ( bson_t * ) bson_new_from_json ( const uint8_t * data , ssize_t len , bson_error_t * error )` |
| [`document\bson\bson_reinit`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L218) | This is equivalent to calling bson\_destroy() and bson\_init() on a #bson\_t. `BSON_EXPORT ( void ) bson_reinit ( bson_t * b )` |
| [`document\bson\bson_reserve_buffer`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L315) | `BSON_EXPORT ( uint8_t * ) bson_reserve_buffer ( bson_t * bson , uint32_t total_size )` |
| [`document\bson\bson_sized_new`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L264) | This will allocate a new bson\_t with enough bytes to hold a buffer sized @size. @size must be smaller than INT\_MAX bytes. `BSON_EXPORT ( bson_t * ) bson_sized_new ( size_t size )` |
| [`document\bson\bson_steal`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L318) | `BSON_EXPORT ( bool ) bson_steal ( bson_t * dst , bson_t * src )` |
| [`document\bson\bson_validate`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L418) | Validates a BSON document by walking through the document and inspecting the fields for valid content. `BSON_EXPORT ( bool ) bson_validate ( const bson_t * bson , bson_validate_flags_t flags , size_t * offset )` |
| [`document\bson\bson_validate_with_error`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L432) | Validates a BSON document by walking through the document and inspecting the fields for valid content. `BSON_EXPORT ( bool ) bson_validate_with_error ( const bson_t * bson , bson_validate_flags_t flags , bson_error_t * error )` |
| [`document\bson\bson_validate_with_error_and_offset`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson.h#L448) | Validates a BSON document by walking through the document and inspecting the fields for valid content. `BSON_EXPORT ( bool ) bson_validate_with_error_and_offset ( const bson_t * bson , bson_validate_flags_t flags , size_t * offset , bson_error_t * error )` |

#### `mongo_c_driver/src/libbson/src/bson/error.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\bson\bson_error_clear`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/error.h#L60) | Reset the content of a bson\_error\_t to indicate no error. `static inline void bson_error_clear ( bson_error_t * error )` |
| [`document\bson\bson_set_error`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/error.h#L45) | `BSON_EXPORT ( void ) bson_set_error ( bson_error_t * error , uint32_t domain , uint32_t code , const char * format , ... ) BSON_GNUC_PRINTF ( 4 , 5 )` |
| [`document\bson\bson_strerror_r`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/error.h#L48) | `BSON_EXPORT ( char * ) bson_strerror_r ( int err_code , char * buf , size_t buflen )` |

#### `mongo_c_driver/src/libbson/src/bson/memory.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\bson\bson_aligned_alloc`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/memory.h#L47) | `BSON_EXPORT ( void * ) bson_aligned_alloc ( size_t alignment , size_t num_bytes )` |
| [`document\bson\bson_aligned_alloc0`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/memory.h#L49) | `BSON_EXPORT ( void * ) bson_aligned_alloc0 ( size_t alignment , size_t num_bytes )` |
| [`document\bson\bson_array_alloc`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/memory.h#L51) | `BSON_EXPORT ( void * ) bson_array_alloc ( size_t num_elems , size_t elem_size )` |
| [`document\bson\bson_array_alloc0`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/memory.h#L53) | `BSON_EXPORT ( void * ) bson_array_alloc0 ( size_t num_elems , size_t elem_size )` |
| [`document\bson\bson_free`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/memory.h#L59) | `BSON_EXPORT ( void ) bson_free ( void * mem )` |
| [`document\bson\bson_malloc`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/memory.h#L43) | `BSON_EXPORT ( void * ) bson_malloc ( size_t num_bytes )` |
| [`document\bson\bson_malloc0`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/memory.h#L45) | `BSON_EXPORT ( void * ) bson_malloc0 ( size_t num_bytes )` |
| [`document\bson\bson_mem_restore_vtable`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/memory.h#L41) | `BSON_EXPORT ( void ) bson_mem_restore_vtable ( void )` |
| [`document\bson\bson_mem_set_vtable`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/memory.h#L39) | `BSON_EXPORT ( void ) bson_mem_set_vtable ( const bson_mem_vtable_t * vtable )` |
| [`document\bson\bson_realloc`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/memory.h#L55) | `BSON_EXPORT ( void * ) bson_realloc ( void * mem , size_t num_bytes )` |
| [`document\bson\bson_realloc_ctx`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/memory.h#L57) | `BSON_EXPORT ( void * ) bson_realloc_ctx ( void * mem , size_t num_bytes , void * ctx )` |
| [`document\bson\bson_zero_free`](../../third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/memory.h#L61) | `BSON_EXPORT ( void ) bson_zero_free ( void * mem , size_t size )` |

[Все группы операторов](../operators.ru.md)
