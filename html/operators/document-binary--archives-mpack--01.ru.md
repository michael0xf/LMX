# mpack — mpack/src/mpack/mpack-common.h … mpack/src/mpack/mpack-expect.h

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Группа: `document\binary`.

<a id="library-archives-mpack"></a>
## mpack

Чтение и запись MessagePack, теги и деревья. Тег описывает значение; хранилище reader/tree освобождается по соответствующему контракту destroy.

[Справка библиотеки](../../docs/core_catalog/bindings/archives_mpack.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/archives_mpack.lm3) · [Каталог операций](../../docs/core_catalog/catalog/archives_mpack.lmx)

### Пример

Чтение числа элементов из корректного тега массива.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_archives_mpack\capi_16462462601c975c(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `tag` | An mpack\_tag\_t made by mpack\_tag\_array(3), with type mpack\_type\_array. |

Условия примера:

- Admit the exact tag layout; the function asserts the array tag kind, so a different tag kind is not a valid fixture.

В проверке примера ожидается: `3`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/archives_mpack.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `mpack/src/mpack/mpack-common.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\binary\mpack_error_to_string`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L178) | Converts an MPack error to a string. `const char * mpack_error_to_string ( mpack_error_t error )` |
| [`document\binary\mpack_load_double`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L961) | `MPACK_INLINE double mpack_load_double ( const char * p )` |
| [`document\binary\mpack_load_float`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L948) | `MPACK_INLINE float mpack_load_float ( const char * p )` |
| [`document\binary\mpack_load_i16`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L939) | `MPACK_INLINE int16_t mpack_load_i16 ( const char * p )` |
| [`document\binary\mpack_load_i32`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L940) | `MPACK_INLINE int32_t mpack_load_i32 ( const char * p )` |
| [`document\binary\mpack_load_i64`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L941) | `MPACK_INLINE int64_t mpack_load_i64 ( const char * p )` |
| [`document\binary\mpack_load_i8`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L938) | `MPACK_INLINE int8_t mpack_load_i8 ( const char * p )` |
| [`document\binary\mpack_load_u16`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L851) | `MPACK_INLINE uint16_t mpack_load_u16 ( const char * p )` |
| [`document\binary\mpack_load_u32`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L862) | `MPACK_INLINE uint32_t mpack_load_u32 ( const char * p )` |
| [`document\binary\mpack_load_u64`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L875) | `MPACK_INLINE uint64_t mpack_load_u64 ( const char * p )` |
| [`document\binary\mpack_load_u8`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L847) | `MPACK_INLINE uint8_t mpack_load_u8 ( const char * p )` |
| [`document\binary\mpack_print_append`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L728) | `void mpack_print_append ( mpack_print_t * print , const char * data , size_t count )` |
| [`document\binary\mpack_print_append_cstr`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L730) | `MPACK_INLINE void mpack_print_append_cstr ( mpack_print_t * print , const char * cstr )` |
| [`document\binary\mpack_print_file_callback`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L736) | `void mpack_print_file_callback ( void * context , const char * data , size_t count )` |
| [`document\binary\mpack_print_flush`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L734) | `void mpack_print_flush ( mpack_print_t * print )` |
| [`document\binary\mpack_shorten_raw_double_to_float`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L1007) | Performs a manual shortening conversion on the raw 64-bit representation of a double. `MPACK_INLINE float mpack_shorten_raw_double_to_float ( uint64_t d )` |
| [`document\binary\mpack_store_double`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L986) | `MPACK_INLINE void mpack_store_double ( char * p , double value )` |
| [`document\binary\mpack_store_float`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L974) | `MPACK_INLINE void mpack_store_float ( char * p , float value )` |
| [`document\binary\mpack_store_i16`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L943) | `MPACK_INLINE void mpack_store_i16 ( char * p , int16_t val )` |
| [`document\binary\mpack_store_i32`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L944) | `MPACK_INLINE void mpack_store_i32 ( char * p , int32_t val )` |
| [`document\binary\mpack_store_i64`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L945) | `MPACK_INLINE void mpack_store_i64 ( char * p , int64_t val )` |
| [`document\binary\mpack_store_i8`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L942) | `MPACK_INLINE void mpack_store_i8 ( char * p , int8_t val )` |
| [`document\binary\mpack_store_u16`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L897) | `MPACK_INLINE void mpack_store_u16 ( char * p , uint16_t val )` |
| [`document\binary\mpack_store_u32`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L908) | `MPACK_INLINE void mpack_store_u32 ( char * p , uint32_t val )` |
| [`document\binary\mpack_store_u64`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L921) | `MPACK_INLINE void mpack_store_u64 ( char * p , uint64_t val )` |
| [`document\binary\mpack_store_u8`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L892) | `MPACK_INLINE void mpack_store_u8 ( char * p , uint8_t val )` |
| [`document\binary\mpack_str_check_no_null`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L1177) | `bool mpack_str_check_no_null ( const char * str , size_t bytes )` |
| [`document\binary\mpack_tag_array`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L806) | `MPACK_INLINE mpack_tag_t mpack_tag_array ( int32_t count )` |
| [`document\binary\mpack_tag_array_count`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L536) | Gets the number of elements in an array tag. `MPACK_INLINE uint32_t mpack_tag_array_count ( mpack_tag_t * tag )` |
| [`document\binary\mpack_tag_bin`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L821) | `MPACK_INLINE mpack_tag_t mpack_tag_bin ( int32_t length )` |
| [`document\binary\mpack_tag_bin_length`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L575) | Gets the length in bytes of a bin-type tag. `MPACK_INLINE uint32_t mpack_tag_bin_length ( mpack_tag_t * tag )` |
| [`document\binary\mpack_tag_bool`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L767) | `MPACK_INLINE mpack_tag_t mpack_tag_bool ( bool value )` |
| [`document\binary\mpack_tag_bool_value`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L443) | Gets the boolean value of a bool-type tag. `MPACK_INLINE bool mpack_tag_bool_value ( mpack_tag_t * tag )` |
| [`document\binary\mpack_tag_bytes`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L623) | Gets the length in bytes of a str-, bin- or ext-type tag. `MPACK_INLINE uint32_t mpack_tag_bytes ( mpack_tag_t * tag )` |
| [`document\binary\mpack_tag_cmp`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L666) | Compares two tags with an arbitrary fixed ordering. `int mpack_tag_cmp ( mpack_tag_t left , mpack_tag_t right )` |
| [`document\binary\mpack_tag_debug_describe`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L707) | Generates a debug string description of the given tag into the given buffer. `void mpack_tag_debug_describe ( mpack_tag_t tag , char * buffer , size_t buffer_size )` |
| [`document\binary\mpack_tag_debug_pseudo_json`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L698) | Generates a json-like debug description of the given tag into the given buffer. `void mpack_tag_debug_pseudo_json ( mpack_tag_t tag , char * buffer , size_t buffer_size , const char * prefix , size_t prefix_size )` |
| [`document\binary\mpack_tag_double`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L800) | `MPACK_INLINE mpack_tag_t mpack_tag_double ( double value )` |
| [`document\binary\mpack_tag_equal`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L684) | Compares two tags for equality. `MPACK_INLINE bool mpack_tag_equal ( mpack_tag_t left , mpack_tag_t right )` |
| [`document\binary\mpack_tag_ext`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L827) | `MPACK_INLINE mpack_tag_t mpack_tag_ext ( int8_t exttype , int32_t length )` |
| [`document\binary\mpack_tag_ext_exttype`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L606) | Gets the extension type (exttype) of an ext-type tag. `MPACK_INLINE int8_t mpack_tag_ext_exttype ( mpack_tag_t * tag )` |
| [`document\binary\mpack_tag_ext_length`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L591) | Gets the length in bytes of an ext-type tag. `MPACK_INLINE uint32_t mpack_tag_ext_length ( mpack_tag_t * tag )` |
| [`document\binary\mpack_tag_false`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L777) | `MPACK_INLINE mpack_tag_t mpack_tag_false ( void )` |
| [`document\binary\mpack_tag_float`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L793) | `MPACK_INLINE mpack_tag_t mpack_tag_float ( float value )` |
| [`document\binary\mpack_tag_int`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L782) | `MPACK_INLINE mpack_tag_t mpack_tag_int ( int64_t value )` |
| [`document\binary\mpack_tag_int_value`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L461) | Gets the signed integer value of an int-type tag. `MPACK_INLINE int64_t mpack_tag_int_value ( mpack_tag_t * tag )` |
| [`document\binary\mpack_tag_make_array`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L374) | Generates an array tag. `MPACK_INLINE mpack_tag_t mpack_tag_make_array ( uint32_t count )` |
| [`document\binary\mpack_tag_make_bin`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L398) | Generates a bin tag. `MPACK_INLINE mpack_tag_t mpack_tag_make_bin ( uint32_t length )` |
| [`document\binary\mpack_tag_make_bool`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L306) | Generates a bool tag. `MPACK_INLINE mpack_tag_t mpack_tag_make_bool ( bool value )` |
| [`document\binary\mpack_tag_make_ext`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L411) | Generates an ext tag. `MPACK_INLINE mpack_tag_t mpack_tag_make_ext ( int8_t exttype , uint32_t length )` |
| [`document\binary\mpack_tag_make_false`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L322) | Generates a bool tag with value false. `MPACK_INLINE mpack_tag_t mpack_tag_make_false ( void )` |
| [`document\binary\mpack_tag_make_int`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L330) | Generates a signed int tag. `MPACK_INLINE mpack_tag_t mpack_tag_make_int ( int64_t value )` |
| [`document\binary\mpack_tag_make_map`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L382) | Generates a map tag. `MPACK_INLINE mpack_tag_t mpack_tag_make_map ( uint32_t count )` |
| [`document\binary\mpack_tag_make_nil`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L299) | Generates a nil tag. `MPACK_INLINE mpack_tag_t mpack_tag_make_nil ( void )` |
| [`document\binary\mpack_tag_make_raw_double`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L364) | Generates a double tag from a raw uint64\_t. `MPACK_INLINE mpack_tag_t mpack_tag_make_double ( double value ) MPACK_INLINE mpack_tag_t mpack_tag_make_raw_double ( uint64_t value )` |
| [`document\binary\mpack_tag_make_raw_float`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L350) | Generates a float tag from a raw uint32\_t. `MPACK_INLINE mpack_tag_t mpack_tag_make_float ( float value ) MPACK_INLINE mpack_tag_t mpack_tag_make_raw_float ( uint32_t value )` |
| [`document\binary\mpack_tag_make_str`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L390) | Generates a str tag. `MPACK_INLINE mpack_tag_t mpack_tag_make_str ( uint32_t length )` |
| [`document\binary\mpack_tag_make_true`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L314) | Generates a bool tag with value true. `MPACK_INLINE mpack_tag_t mpack_tag_make_true ( void )` |
| [`document\binary\mpack_tag_make_uint`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L338) | Generates an unsigned int tag. `MPACK_INLINE mpack_tag_t mpack_tag_make_uint ( uint64_t value )` |
| [`document\binary\mpack_tag_map`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L811) | `MPACK_INLINE mpack_tag_t mpack_tag_map ( int32_t count )` |
| [`document\binary\mpack_tag_map_count`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L549) | Gets the number of key-value pairs in a map tag. `MPACK_INLINE uint32_t mpack_tag_map_count ( mpack_tag_t * tag )` |
| [`document\binary\mpack_tag_nil`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L762) | `MPACK_INLINE mpack_tag_t mpack_tag_nil ( void )` |
| [`document\binary\mpack_tag_raw_double_value`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L521) | `MPACK_INLINE double mpack_tag_double_value ( mpack_tag_t * tag ) uint64_t mpack_tag_raw_double_value ( mpack_tag_t * tag )` |
| [`document\binary\mpack_tag_raw_float_value`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L499) | `MPACK_INLINE float mpack_tag_float_value ( mpack_tag_t * tag ) uint32_t mpack_tag_raw_float_value ( mpack_tag_t * tag )` |
| [`document\binary\mpack_tag_str`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L816) | `MPACK_INLINE mpack_tag_t mpack_tag_str ( int32_t length )` |
| [`document\binary\mpack_tag_str_length`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L562) | Gets the length in bytes of a str-type tag. `MPACK_INLINE uint32_t mpack_tag_str_length ( mpack_tag_t * tag )` |
| [`document\binary\mpack_tag_true`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L772) | `MPACK_INLINE mpack_tag_t mpack_tag_true ( void )` |
| [`document\binary\mpack_tag_type`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L432) | Gets the type of a tag. `MPACK_INLINE mpack_type_t mpack_tag_type ( mpack_tag_t * tag )` |
| [`document\binary\mpack_tag_uint`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L787) | `MPACK_INLINE mpack_tag_t mpack_tag_uint ( uint64_t value )` |
| [`document\binary\mpack_tag_uint_value`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L479) | Gets the unsigned integer value of a uint-type tag. `MPACK_INLINE uint64_t mpack_tag_uint_value ( mpack_tag_t * tag )` |
| [`document\binary\mpack_track_bytes`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L1146) | `mpack_error_t mpack_track_bytes ( mpack_track_t * track , bool read , size_t count )` |
| [`document\binary\mpack_track_check_empty`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L1148) | `mpack_error_t mpack_track_check_empty ( mpack_track_t * track )` |
| [`document\binary\mpack_track_destroy`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L1149) | `mpack_error_t mpack_track_destroy ( mpack_track_t * track , bool cancel )` |
| [`document\binary\mpack_track_element`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L1144) | `mpack_error_t mpack_track_element ( mpack_track_t * track , bool read )` |
| [`document\binary\mpack_track_grow`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L1139) | `mpack_error_t mpack_track_grow ( mpack_track_t * track )` |
| [`document\binary\mpack_track_init`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L1138) | `mpack_error_t mpack_track_init ( mpack_track_t * track )` |
| [`document\binary\mpack_track_peek_element`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L1145) | `mpack_error_t mpack_track_peek_element ( mpack_track_t * track , bool read )` |
| [`document\binary\mpack_track_pop`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L1142) | `mpack_error_t mpack_track_pop ( mpack_track_t * track , mpack_type_t type )` |
| [`document\binary\mpack_track_pop_builder`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L1143) | `mpack_error_t mpack_track_pop_builder ( mpack_track_t * track , mpack_type_t type )` |
| [`document\binary\mpack_track_push`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L1140) | `mpack_error_t mpack_track_push ( mpack_track_t * track , mpack_type_t type , uint32_t count )` |
| [`document\binary\mpack_track_push_builder`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L1141) | `mpack_error_t mpack_track_push_builder ( mpack_track_t * track , mpack_type_t type )` |
| [`document\binary\mpack_track_str_bytes_all`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L1147) | `mpack_error_t mpack_track_str_bytes_all ( mpack_track_t * track , bool read , size_t count )` |
| [`document\binary\mpack_type_to_string`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L214) | Converts an MPack type to a string. `const char * mpack_type_to_string ( mpack_type_t type )` |
| [`document\binary\mpack_utf8_check`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L1167) | `bool mpack_utf8_check ( const char * str , size_t bytes )` |
| [`document\binary\mpack_utf8_check_no_null`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-common.h#L1172) | `bool mpack_utf8_check_no_null ( const char * str , size_t bytes )` |

#### `mpack/src/mpack/mpack-expect.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\binary\mpack_expect_array`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L773) | Reads the start of an array, returning its element count. `uint32_t mpack_expect_array ( mpack_reader_t * reader )` |
| [`document\binary\mpack_expect_array_alloc_impl`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L914) | `void * mpack_expect_array_alloc_impl ( mpack_reader_t * reader , size_t element_size , uint32_t max_count , uint32_t * out_count , bool allow_nil )` |
| [`document\binary\mpack_expect_array_match`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L814) | Reads the start of an array of the exact size given. `void mpack_expect_array_match ( mpack_reader_t * reader , uint32_t count )` |
| [`document\binary\mpack_expect_array_max`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L801) | Reads the start of an array with a number of elements at most max\_count, returning its element count. `MPACK_INLINE uint32_t mpack_expect_array_max ( mpack_reader_t * reader , uint32_t max_count )` |
| [`document\binary\mpack_expect_array_max_or_nil`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L852) | Reads a nil node or the start of an array with a number of elements at most max\_count, returning whether an array was read and placing its number of key/value pairs in count. `bool mpack_expect_array_max_or_nil ( mpack_reader_t * reader , uint32_t max_count , uint32_t * count )` |
| [`document\binary\mpack_expect_array_or_nil`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L837) | Reads a nil node or the start of an array, returning whether an array was read and placing its number of elements in count. `bool mpack_expect_array_or_nil ( mpack_reader_t * reader , uint32_t * count )` |
| [`document\binary\mpack_expect_array_range`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L787) | Reads the start of an array with a number of elements in the given range, returning its element count. `uint32_t mpack_expect_array_range ( mpack_reader_t * reader , uint32_t min_count , uint32_t max_count )` |
| [`document\binary\mpack_expect_bin`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L1102) | Reads the start of a binary blob, returning its size in bytes. `uint32_t mpack_expect_bin ( mpack_reader_t * reader )` |
| [`document\binary\mpack_expect_bin_alloc`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L1164) | Reads a binary blob with the given total maximum size, allocating storage for it. `char * mpack_expect_bin_alloc ( mpack_reader_t * reader , size_t maxsize , size_t * size )` |
| [`document\binary\mpack_expect_bin_buf`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L1147) | Reads a binary blob into the given buffer, returning its size in bytes. `size_t mpack_expect_bin_buf ( mpack_reader_t * reader , char * buf , size_t size )` |
| [`document\binary\mpack_expect_bin_max`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L1115) | Reads the start of a binary blob, raising an error if its length is not at most the given number of bytes. `MPACK_INLINE uint32_t mpack_expect_bin_max ( mpack_reader_t * reader , uint32_t maxsize )` |
| [`document\binary\mpack_expect_bin_size`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L1135) | Reads the start of a binary blob, raising an error if its length is not exactly the given number of bytes. `MPACK_INLINE void mpack_expect_bin_size ( mpack_reader_t * reader , uint32_t count )` |
| [`document\binary\mpack_expect_bin_size_buf`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L1159) | Reads a binary blob with the exact given size into the given buffer. `void mpack_expect_bin_size_buf ( mpack_reader_t * reader , char * buf , uint32_t size )` |
| [`document\binary\mpack_expect_bool`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L585) | `bool mpack_expect_bool ( mpack_reader_t * reader )` |
| [`document\binary\mpack_expect_cstr`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L1017) | Reads a string into the given buffer, ensures it has no null bytes, and adds a null-terminator at the end. `void mpack_expect_cstr ( mpack_reader_t * reader , char * buf , size_t size )` |
| [`document\binary\mpack_expect_cstr_alloc`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L1045) | Reads a string with the given total maximum size (including space for a null-terminator), allocates storage for it, ensures it has no null-bytes, and adds a null-terminator at the end. `char * mpack_expect_cstr_alloc ( mpack_reader_t * reader , size_t maxsize )` |
| [`document\binary\mpack_expect_cstr_match`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L1079) | Reads a string, ensuring it exactly matches the given null-terminated string. `MPACK_INLINE void mpack_expect_cstr_match ( mpack_reader_t * reader , const char * cstr )` |
| [`document\binary\mpack_expect_double`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L172) | Reads a number, returning the value as a double. `double mpack_expect_double ( mpack_reader_t * reader )` |
| [`document\binary\mpack_expect_double_range`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L485) | Reads a number, ensuring that it falls within the given range and returning the value as a double. `double mpack_expect_double_range ( mpack_reader_t * reader , double min_value , double max_value )` |
| [`document\binary\mpack_expect_double_strict`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L192) | `double mpack_expect_double_strict ( mpack_reader_t * reader )` |
| [`document\binary\mpack_expect_enum`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L1381) | Expects a string matching one of the strings in the given array, returning its array index. `size_t mpack_expect_enum ( mpack_reader_t * reader , const char * strings [ ] , size_t count )` |
| [`document\binary\mpack_expect_enum_optional`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L1416) | Expects a string matching one of the strings in the given array returning its array index, or count if no strings match. `size_t mpack_expect_enum_optional ( mpack_reader_t * reader , const char * strings [ ] , size_t count )` |
| [`document\binary\mpack_expect_ext`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L1200) | Reads the start of an extension blob, returning its size in bytes and placing the type into type. `uint32_t mpack_expect_ext ( mpack_reader_t * reader , int8_t * type )` |
| [`document\binary\mpack_expect_ext_alloc`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L1318) | Reads an extension blob with the given total maximum size, allocating storage for it, and placing the type into type. `char * mpack_expect_ext_alloc ( mpack_reader_t * reader , int8_t * type , size_t maxsize , size_t * size )` |
| [`document\binary\mpack_expect_ext_buf`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L1292) | Reads an extension blob into the given buffer, returning its size in bytes and placing the type into type. `size_t mpack_expect_ext_buf ( mpack_reader_t * reader , int8_t * type , char * buf , size_t size )` |
| [`document\binary\mpack_expect_ext_max`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L1228) | Reads the start of an extension blob, raising an error if its length is not at most the given number of bytes and placing the type into type. `MPACK_INLINE uint32_t mpack_expect_ext_max ( mpack_reader_t * reader , int8_t * type , uint32_t maxsize )` |
| [`document\binary\mpack_expect_ext_size`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L1263) | Reads the start of an extension blob, raising an error if its length is not exactly the given number of bytes and placing the type into type. `MPACK_INLINE void mpack_expect_ext_size ( mpack_reader_t * reader , int8_t * type , uint32_t count )` |
| [`document\binary\mpack_expect_false`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L595) | Reads a boolean, raising mpack\_error\_type if its value is not false. `void mpack_expect_false ( mpack_reader_t * reader )` |
| [`document\binary\mpack_expect_float`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L159) | Reads a number, returning the value as a float. `float mpack_expect_float ( mpack_reader_t * reader )` |
| [`document\binary\mpack_expect_float_range`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L471) | Reads a number, ensuring that it falls within the given range and returning the value as a float. `float mpack_expect_float_range ( mpack_reader_t * reader , float min_value , float max_value )` |
| [`document\binary\mpack_expect_float_strict`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L182) | `float mpack_expect_float_strict ( mpack_reader_t * reader )` |
| [`document\binary\mpack_expect_i16`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L127) | Reads a 16-bit signed integer. `int16_t mpack_expect_i16 ( mpack_reader_t * reader )` |
| [`document\binary\mpack_expect_i16_max`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L418) | Reads a 16-bit signed integer, ensuring that it is at least zero and at most max\_value. `MPACK_INLINE int16_t mpack_expect_i16_max ( mpack_reader_t * reader , int16_t max_value )` |
| [`document\binary\mpack_expect_i16_range`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L358) | Reads a 16-bit signed integer, ensuring that it falls within the given range. `int16_t mpack_expect_i16_range ( mpack_reader_t * reader , int16_t min_value , int16_t max_value )` |
| [`document\binary\mpack_expect_i32`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L137) | Reads a 32-bit signed integer. `int32_t mpack_expect_i32 ( mpack_reader_t * reader )` |
| [`document\binary\mpack_expect_i32_max`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L431) | Reads a 32-bit signed integer, ensuring that it is at least zero and at most max\_value. `MPACK_INLINE int32_t mpack_expect_i32_max ( mpack_reader_t * reader , int32_t max_value )` |
| [`document\binary\mpack_expect_i32_range`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L368) | Reads a 32-bit signed integer, ensuring that it falls within the given range. `int32_t mpack_expect_i32_range ( mpack_reader_t * reader , int32_t min_value , int32_t max_value )` |
| [`document\binary\mpack_expect_i64`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L147) | Reads a 64-bit signed integer. `int64_t mpack_expect_i64 ( mpack_reader_t * reader )` |
| [`document\binary\mpack_expect_i64_max`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L444) | Reads a 64-bit signed integer, ensuring that it is at least zero and at most max\_value. `MPACK_INLINE int64_t mpack_expect_i64_max ( mpack_reader_t * reader , int64_t max_value )` |
| [`document\binary\mpack_expect_i64_range`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L378) | Reads a 64-bit signed integer, ensuring that it falls within the given range. `int64_t mpack_expect_i64_range ( mpack_reader_t * reader , int64_t min_value , int64_t max_value )` |
| [`document\binary\mpack_expect_i8`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L117) | Reads an 8-bit signed integer. `int8_t mpack_expect_i8 ( mpack_reader_t * reader )` |
| [`document\binary\mpack_expect_i8_max`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L405) | Reads an 8-bit signed integer, ensuring that it is at least zero and at most max\_value. `MPACK_INLINE int8_t mpack_expect_i8_max ( mpack_reader_t * reader , int8_t max_value )` |
| [`document\binary\mpack_expect_i8_range`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L348) | Reads an 8-bit signed integer, ensuring that it falls within the given range. `int8_t mpack_expect_i8_range ( mpack_reader_t * reader , int8_t min_value , int8_t max_value )` |
| [`document\binary\mpack_expect_int`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L528) | Reads a signed int. `MPACK_INLINE int mpack_expect_int ( mpack_reader_t * reader )` |
| [`document\binary\mpack_expect_int_match`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L564) | Reads a signed integer, ensuring that it exactly matches the given value. `void mpack_expect_int_match ( mpack_reader_t * reader , int64_t value )` |
| [`document\binary\mpack_expect_int_max`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L456) | Reads an int, ensuring that it is at least zero and at most max\_value. `MPACK_INLINE int mpack_expect_int_max ( mpack_reader_t * reader , int max_value )` |
| [`document\binary\mpack_expect_int_range`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L388) | Reads a signed integer, ensuring that it falls within the given range. `MPACK_INLINE int mpack_expect_int_range ( mpack_reader_t * reader , int min_value , int max_value )` |
| [`document\binary\mpack_expect_key_cstr`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L1471) | Expects a string map key matching one of the strings in the given key list, marking it as found in the given bool array and returning its index. `size_t mpack_expect_key_cstr ( mpack_reader_t * reader , const char * keys [ ] , bool found [ ] , size_t count )` |
| [`document\binary\mpack_expect_key_uint`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L1443) | Expects an unsigned integer map key between 0 and count-1, marking it as found in the given bool array and returning it. `size_t mpack_expect_key_uint ( mpack_reader_t * reader , bool found [ ] , size_t count )` |
| [`document\binary\mpack_expect_map`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L653) | Reads the start of a map, returning its element count. `uint32_t mpack_expect_map ( mpack_reader_t * reader )` |
| [`document\binary\mpack_expect_map_match`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L709) | Reads the start of a map of the exact size given. `void mpack_expect_map_match ( mpack_reader_t * reader , uint32_t count )` |
| [`document\binary\mpack_expect_map_max`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L691) | Reads the start of a map with a number of elements at most max\_count, returning its element count. `MPACK_INLINE uint32_t mpack_expect_map_max ( mpack_reader_t * reader , uint32_t max_count )` |
| [`document\binary\mpack_expect_map_max_or_nil`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L756) | Reads a nil node or the start of a map with a number of elements at most max\_count, returning whether a map was read and placing its number of key/value pairs in count. `bool mpack_expect_map_max_or_nil ( mpack_reader_t * reader , uint32_t max_count , uint32_t * count )` |
| [`document\binary\mpack_expect_map_or_nil`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L736) | Reads a nil node or the start of a map, returning whether a map was read and placing its number of key/value pairs in count. `bool mpack_expect_map_or_nil ( mpack_reader_t * reader , uint32_t * count )` |
| [`document\binary\mpack_expect_map_range`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L672) | Reads the start of a map with a number of elements in the given range, returning its element count. `uint32_t mpack_expect_map_range ( mpack_reader_t * reader , uint32_t min_count , uint32_t max_count )` |
| [`document\binary\mpack_expect_nil`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L578) | Reads a nil, raising mpack\_error\_type if the value is not nil. `void mpack_expect_nil ( mpack_reader_t * reader )` |
| [`document\binary\mpack_expect_raw_double`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L212) | Reads a double as a raw uint64\_t. `uint64_t mpack_expect_raw_double ( mpack_reader_t * reader )` |
| [`document\binary\mpack_expect_raw_float`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L202) | Reads a float as a raw uint32\_t. `uint32_t mpack_expect_raw_float ( mpack_reader_t * reader )` |
| [`document\binary\mpack_expect_str`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L936) | Reads the start of a string, returning its size in bytes. `uint32_t mpack_expect_str ( mpack_reader_t * reader )` |
| [`document\binary\mpack_expect_str_buf`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L947) | Reads a string of at most the given size, writing it into the given buffer and returning its size in bytes. `size_t mpack_expect_str_buf ( mpack_reader_t * reader , char * buf , size_t bufsize )` |
| [`document\binary\mpack_expect_str_length`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L997) | Reads the start of a string, raising an error if its length is not exactly the given number of bytes (not including any null-terminator.) `MPACK_INLINE void mpack_expect_str_length ( mpack_reader_t * reader , uint32_t count )` |
| [`document\binary\mpack_expect_str_match`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L1008) | Reads a string, ensuring it exactly matches the given string. `void mpack_expect_str_match ( mpack_reader_t * reader , const char * str , size_t length )` |
| [`document\binary\mpack_expect_str_max`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L977) | Reads the start of a string, raising an error if its length is not at most the given number of bytes (not including any null-terminator.) `MPACK_INLINE uint32_t mpack_expect_str_max ( mpack_reader_t * reader , uint32_t maxsize )` |
| [`document\binary\mpack_expect_tag`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L1347) | Reads a MessagePack object header (an MPack tag), expecting it to exactly match the given tag. `void mpack_expect_tag ( mpack_reader_t * reader , mpack_tag_t tag )` |
| [`document\binary\mpack_expect_timestamp`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L612) | `mpack_timestamp_t mpack_expect_timestamp ( mpack_reader_t * reader )` |
| [`document\binary\mpack_expect_timestamp_truncate`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L619) | Reads a timestamp in seconds, truncating the nanoseconds (if any). `int64_t mpack_expect_timestamp_truncate ( mpack_reader_t * reader )` |
| [`document\binary\mpack_expect_true`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L590) | Reads a boolean, raising mpack\_error\_type if its value is not true. `void mpack_expect_true ( mpack_reader_t * reader )` |
| [`document\binary\mpack_expect_u16`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L87) | Reads a 16-bit unsigned integer. `uint16_t mpack_expect_u16 ( mpack_reader_t * reader )` |
| [`document\binary\mpack_expect_u16_max`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L300) | Reads a 16-bit unsigned integer, ensuring that it is at most max\_value. `MPACK_INLINE uint16_t mpack_expect_u16_max ( mpack_reader_t * reader , uint16_t max_value )` |
| [`document\binary\mpack_expect_u16_range`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L242) | Reads a 16-bit unsigned integer, ensuring that it falls within the given range. `uint16_t mpack_expect_u16_range ( mpack_reader_t * reader , uint16_t min_value , uint16_t max_value )` |
| [`document\binary\mpack_expect_u32`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L97) | Reads a 32-bit unsigned integer. `uint32_t mpack_expect_u32 ( mpack_reader_t * reader )` |
| [`document\binary\mpack_expect_u32_max`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L312) | Reads a 32-bit unsigned integer, ensuring that it is at most max\_value. `MPACK_INLINE uint32_t mpack_expect_u32_max ( mpack_reader_t * reader , uint32_t max_value )` |
| [`document\binary\mpack_expect_u32_range`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L252) | Reads a 32-bit unsigned integer, ensuring that it falls within the given range. `uint32_t mpack_expect_u32_range ( mpack_reader_t * reader , uint32_t min_value , uint32_t max_value )` |
| [`document\binary\mpack_expect_u64`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L107) | Reads a 64-bit unsigned integer. `uint64_t mpack_expect_u64 ( mpack_reader_t * reader )` |
| [`document\binary\mpack_expect_u64_max`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L324) | Reads a 64-bit unsigned integer, ensuring that it is at most max\_value. `MPACK_INLINE uint64_t mpack_expect_u64_max ( mpack_reader_t * reader , uint64_t max_value )` |
| [`document\binary\mpack_expect_u64_range`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L262) | Reads a 64-bit unsigned integer, ensuring that it falls within the given range. `uint64_t mpack_expect_u64_range ( mpack_reader_t * reader , uint64_t min_value , uint64_t max_value )` |
| [`document\binary\mpack_expect_u8`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L77) | Reads an 8-bit unsigned integer. `MPACK_SILENCE_WARNINGS_BEGIN MPACK_EXTERN_C_BEGIN uint8_t mpack_expect_u8 ( mpack_reader_t * reader )` |
| [`document\binary\mpack_expect_u8_max`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L288) | Reads an 8-bit unsigned integer, ensuring that it is at most max\_value. `MPACK_INLINE uint8_t mpack_expect_u8_max ( mpack_reader_t * reader , uint8_t max_value )` |
| [`document\binary\mpack_expect_u8_range`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L232) | Reads an 8-bit unsigned integer, ensuring that it falls within the given range. `uint8_t mpack_expect_u8_range ( mpack_reader_t * reader , uint8_t min_value , uint8_t max_value )` |
| [`document\binary\mpack_expect_uint`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L509) | Reads an unsigned int. `MPACK_INLINE unsigned int mpack_expect_uint ( mpack_reader_t * reader )` |
| [`document\binary\mpack_expect_uint_match`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L556) | Reads an unsigned integer, ensuring that it exactly matches the given value. `void mpack_expect_uint_match ( mpack_reader_t * reader , uint64_t value )` |
| [`document\binary\mpack_expect_uint_max`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L336) | Reads an unsigned integer, ensuring that it is at most max\_value. `MPACK_INLINE unsigned int mpack_expect_uint_max ( mpack_reader_t * reader , unsigned int max_value )` |
| [`document\binary\mpack_expect_uint_range`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L272) | Reads an unsigned integer, ensuring that it falls within the given range. `MPACK_INLINE unsigned int mpack_expect_uint_range ( mpack_reader_t * reader , unsigned int min_value , unsigned int max_value )` |
| [`document\binary\mpack_expect_utf8`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L964) | Reads a string into the given buffer, ensuring it is a valid UTF-8 string and returning its size in bytes. `size_t mpack_expect_utf8 ( mpack_reader_t * reader , char * buf , size_t bufsize )` |
| [`document\binary\mpack_expect_utf8_cstr`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L1030) | Reads a string into the given buffer, ensures it is a valid UTF-8 string without NUL characters, and adds a null-terminator at the end. `void mpack_expect_utf8_cstr ( mpack_reader_t * reader , char * buf , size_t size )` |
| [`document\binary\mpack_expect_utf8_cstr_alloc`](../../third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-expect.h#L1069) | Reads a string with the given total maximum size (including space for a null-terminator), allocates storage for it, ensures it is valid UTF-8 with no null-bytes, and adds a null-terminator at the end. `char * mpack_expect_utf8_cstr_alloc ( mpack_reader_t * reader , size_t maxsize )` |

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
