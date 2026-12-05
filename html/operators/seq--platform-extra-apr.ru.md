# APR

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)

Группа: `seq`.

<a id="library-platform-extra-apr"></a>
## APR

Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. Хеш-таблицы принадлежат пулу.

[Справка библиотеки](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/platform_extra_apr.lm3) · [Каталог операций](../../docs/core_catalog/catalog/platform_extra_apr.lmx)

### Пример

Подсчёт двух разных ключей после вставки alpha и beta в новую хеш-таблицу APR.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_platform_extra_apr\capi_3abbbeae1e474cb4(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_ht` | An apr\_hash\_t from a live APR pool, containing distinct keys alpha and beta with nonnull values. |

Условия примера:

- Initialize APR and a pool, create a hash, and use APR\_HASH\_KEY\_STRING or the correct explicit key lengths. Keep the key strings and values live.
- APR hash insertion borrows key/value storage; destroying the owner pool releases the hash. A null value means deletion, so the fixture uses nonnull values.

В проверке примера ожидается: `2`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `apr_hash.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\apr_hash_clear`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L202) | Clear any key/value pairs in the hash table. `APR_DECLARE ( void ) apr_hash_clear ( apr_hash_t * ht )` |
| [`seq\apr_hash_copy`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L96) | Make a copy of a hash table `APR_DECLARE ( apr_hash_t * ) apr_hash_copy ( apr_pool_t * pool , const apr_hash_t * h )` |
| [`seq\apr_hash_count`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L196) | Get the number of key/value pairs in the hash table. `APR_DECLARE ( unsigned int ) apr_hash_count ( apr_hash_t * ht )` |
| [`seq\apr_hash_do`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L269) | Iterate over a hash table running the provided function once for every element in the hash table. `APR_DECLARE ( int ) apr_hash_do ( apr_hash_do_callback_fn_t * comp , void * rec , const apr_hash_t * ht )` |
| [`seq\apr_hash_first`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L148) | Start iterating over the entries in a hash table. `APR_DECLARE ( apr_hash_index_t * ) apr_hash_first ( apr_pool_t * p , apr_hash_t * ht )` |
| [`seq\apr_hash_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L118) | Look up the value associated with a key in a hash table. `APR_DECLARE ( void * ) apr_hash_get ( apr_hash_t * ht , const void * key , apr_ssize_t klen )` |
| [`seq\apr_hash_make`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L78) | Create a hash table. `APR_DECLARE ( apr_hash_t * ) apr_hash_make ( apr_pool_t * pool )` |
| [`seq\apr_hash_make_custom`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L86) | Create a hash table with a custom hash function `APR_DECLARE ( apr_hash_t * ) apr_hash_make_custom ( apr_pool_t * pool , apr_hashfunc_t hash_func )` |
| [`seq\apr_hash_merge`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L231) | Merge two hash tables into one new hash table. `APR_DECLARE ( apr_hash_t * ) apr_hash_merge ( apr_pool_t * p , const apr_hash_t * h1 , const apr_hash_t * h2 , void * ( * merger ) ( apr_pool_t * p , const void * key , apr_ssize_t klen , const void * h1_val , const void * h2_val , const void * data ) , const void * data )` |
| [`seq\apr_hash_next`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L156) | Continue iterating over the entries in a hash table. `APR_DECLARE ( apr_hash_index_t * ) apr_hash_next ( apr_hash_index_t * hi )` |
| [`seq\apr_hash_overlay`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L213) | Merge two hash tables into one new hash table. `APR_DECLARE ( apr_hash_t * ) apr_hash_overlay ( apr_pool_t * p , const apr_hash_t * overlay , const apr_hash_t * base )` |
| [`seq\apr_hash_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L108) | Associate a value with a key in a hash table. `APR_DECLARE ( void ) apr_hash_set ( apr_hash_t * ht , const void * key , apr_ssize_t klen , const void * val )` |
| [`seq\apr_hash_this`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L167) | Get the current entry's details from the iteration state. `APR_DECLARE ( void ) apr_hash_this ( apr_hash_index_t * hi , const void * * key , apr_ssize_t * klen , void * * val )` |
| [`seq\apr_hash_this_key`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L175) | Get the current entry's key from the iteration state. `APR_DECLARE ( const void * ) apr_hash_this_key ( apr_hash_index_t * hi )` |
| [`seq\apr_hash_this_key_len`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L182) | Get the current entry's key length from the iteration state. `APR_DECLARE ( apr_ssize_t ) apr_hash_this_key_len ( apr_hash_index_t * hi )` |
| [`seq\apr_hash_this_val`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L189) | Get the current entry's value from the iteration state. `APR_DECLARE ( void * ) apr_hash_this_val ( apr_hash_index_t * hi )` |
| [`seq\apr_hashfunc_default`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L70) | The default hash function. `APR_DECLARE_NONSTD ( unsigned int ) apr_hashfunc_default ( const char * key , apr_ssize_t * klen )` |

#### `apr_tables.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\apr_array_append`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L206) | Append one array to the end of another, creating a new array in the process. `APR_DECLARE ( apr_array_header_t * ) apr_array_append ( apr_pool_t * p , const apr_array_header_t * first , const apr_array_header_t * second )` |
| [`seq\apr_array_cat`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L174) | Concatenate two arrays together. `APR_DECLARE ( void ) apr_array_cat ( apr_array_header_t * dst , const apr_array_header_t * src )` |
| [`seq\apr_array_clear`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L166) | Remove all elements from an array. `APR_DECLARE ( void ) apr_array_clear ( apr_array_header_t * arr )` |
| [`seq\apr_array_copy`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L186) | Copy the entire array. `APR_DECLARE ( apr_array_header_t * ) apr_array_copy ( apr_pool_t * p , const apr_array_header_t * arr )` |
| [`seq\apr_array_copy_hdr`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L196) | Copy the headers of the array, and arrange for the elements to be copied if and only if the code subsequently does a push or arraycat. `APR_DECLARE ( apr_array_header_t * ) apr_array_copy_hdr ( apr_pool_t * p , const apr_array_header_t * arr )` |
| [`seq\apr_array_make`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L121) | `APR_DECLARE ( apr_array_header_t * ) apr_array_make ( apr_pool_t * p , int nelts , int elt_size )` |
| [`seq\apr_array_pop`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L158) | Remove an element from an array (as a first-in, last-out stack). `APR_DECLARE ( void * ) apr_array_pop ( apr_array_header_t * arr )` |
| [`seq\apr_array_pstrcat`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L221) | Generate a new string from the apr\_pool\_t containing the concatenated sequence of substrings referenced as elements within the array. `APR_DECLARE ( char * ) apr_array_pstrcat ( apr_pool_t * p , const apr_array_header_t * arr , const char sep )` |
| [`seq\apr_array_push`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L131) | Add a new element to an array (as a first-in, last-out stack). `APR_DECLARE ( void * ) apr_array_push ( apr_array_header_t * arr )` |
| [`seq\apr_is_empty_array`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L112) | Determine if the array is empty (either NULL or having no elements). `APR_DECLARE ( int ) apr_is_empty_array ( const apr_array_header_t * a )` |
| [`seq\apr_is_empty_table`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L105) | Determine if the table is empty (either NULL or having no elements). `APR_DECLARE ( int ) apr_is_empty_table ( const apr_table_t * t )` |
| [`seq\apr_table_add`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L347) | Add data to a table, regardless of whether there is another element with the same key. `APR_DECLARE ( void ) apr_table_add ( apr_table_t * t , const char * key , const char * val )` |
| [`seq\apr_table_addn`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L360) | Add data to a table, regardless of whether there is another element with the same key. `APR_DECLARE ( void ) apr_table_addn ( apr_table_t * t , const char * key , const char * val )` |
| [`seq\apr_table_clear`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L259) | Delete all of the elements from a table. `APR_DECLARE ( void ) apr_table_clear ( apr_table_t * t )` |
| [`seq\apr_table_clone`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L252) | Create a new table whose contents are deep copied from the given table. `APR_DECLARE ( apr_table_t * ) apr_table_clone ( apr_pool_t * p , const apr_table_t * t )` |
| [`seq\apr_table_compress`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L499) | Eliminate redundant entries in a table by either overwriting or merging duplicates. `APR_DECLARE ( void ) apr_table_compress ( apr_table_t * t , unsigned flags )` |
| [`seq\apr_table_copy`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L241) | Create a new table and copy another table into it. `APR_DECLARE ( apr_table_t * ) apr_table_copy ( apr_pool_t * p , const apr_table_t * t )` |
| [`seq\apr_table_do`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L407) | Iterate over a table running the provided function once for every element in the table. `APR_DECLARE_NONSTD ( int ) apr_table_do ( apr_table_do_callback_fn_t * comp , void * rec , const apr_table_t * t , ... ) __attribute__ ( ( sentinel ) )` |
| [`seq\apr_table_elts`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L98) | Get the elements from a table. `APR_DECLARE ( const apr_array_header_t * ) apr_table_elts ( const apr_table_t * t )` |
| [`seq\apr_table_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L268) | Get the value associated with a given key from the table. `APR_DECLARE ( const char * ) apr_table_get ( const apr_table_t * t , const char * key )` |
| [`seq\apr_table_getm`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L279) | Get values associated with a given key from the table. `APR_DECLARE ( const char * ) apr_table_getm ( apr_pool_t * p , const apr_table_t * t , const char * key )` |
| [`seq\apr_table_make`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L232) | Make a new table. `APR_DECLARE ( apr_table_t * ) apr_table_make ( apr_pool_t * p , int nelts )` |
| [`seq\apr_table_merge`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L323) | Add data to a table by merging the value with data that has already been stored. `APR_DECLARE ( void ) apr_table_merge ( apr_table_t * t , const char * key , const char * val )` |
| [`seq\apr_table_mergen`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L335) | Add data to a table by merging the value with data that has already been stored. `APR_DECLARE ( void ) apr_table_mergen ( apr_table_t * t , const char * key , const char * val )` |
| [`seq\apr_table_overlap`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L485) | Conceptually, apr\_table\_overlap does this: `APR_DECLARE ( void ) apr_table_overlap ( apr_table_t * a , const apr_table_t * b , unsigned flags )` |
| [`seq\apr_table_overlay`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L370) | Merge two tables into one new table. `APR_DECLARE ( apr_table_t * ) apr_table_overlay ( apr_pool_t * p , const apr_table_t * overlay , const apr_table_t * base )` |
| [`seq\apr_table_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L291) | Add a key/value pair to a table. `APR_DECLARE ( void ) apr_table_set ( apr_table_t * t , const char * key , const char * val )` |
| [`seq\apr_table_setn`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L304) | Add a key/value pair to a table. `APR_DECLARE ( void ) apr_table_setn ( apr_table_t * t , const char * key , const char * val )` |
| [`seq\apr_table_unset`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L312) | Remove data from the table. `APR_DECLARE ( void ) apr_table_unset ( apr_table_t * t , const char * key )` |
| [`seq\apr_table_vdo`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L433) | Iterate over a table running the provided function once for every element in the table. `APR_DECLARE ( int ) apr_table_vdo ( apr_table_do_callback_fn_t * comp , void * rec , const apr_table_t * t , va_list vp )` |

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)
