# Хранилища данных

[Все группы операторов](../operators.ru.md)

Группа: `db`.

## Связанные группы

- [Документные базы данных](db-document.ru.md) — `db\document`.
- [Базы данных во flash-памяти](db-flash.ru.md) — `db\flash`.
- [Redis](db-redis.ru.md) — `db\redis`.
- [SQL](db-sql.ru.md) — `db\sql`.
- [Векторный поиск в SQL](db-sql-vector.ru.md) — `db\sql\vector`.

<a id="library-platform-extra-apr-util"></a>
## APR-util

Дополнительные утилиты APR, включая Base64 с явным расчётом выходного буфера.

[Справка библиотеки](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) · [Каталог операций](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `apr_dbm.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\apr_dbm_close`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L119) | Close a dbm file previously opened by apr\_dbm\_open `APU_DECLARE ( void ) apr_dbm_close ( apr_dbm_t * dbm )` |
| [`db\apr_dbm_delete`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L144) | Delete a dbm record value by key `APU_DECLARE ( apr_status_t ) apr_dbm_delete ( apr_dbm_t * dbm , apr_datum_t key )` |
| [`db\apr_dbm_exists`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L151) | Search for a key within the dbm `APU_DECLARE ( int ) apr_dbm_exists ( apr_dbm_t * dbm , apr_datum_t key )` |
| [`db\apr_dbm_fetch`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L127) | Fetch a dbm record value by key `APU_DECLARE ( apr_status_t ) apr_dbm_fetch ( apr_dbm_t * dbm , apr_datum_t key , apr_datum_t * pvalue )` |
| [`db\apr_dbm_firstkey`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L158) | Retrieve the first record key from a dbm `APU_DECLARE ( apr_status_t ) apr_dbm_firstkey ( apr_dbm_t * dbm , apr_datum_t * pkey )` |
| [`db\apr_dbm_freedatum`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L172) | Proactively toss any memory associated with the apr\_datum\_t. `APU_DECLARE ( void ) apr_dbm_freedatum ( apr_dbm_t * dbm , apr_datum_t data )` |
| [`db\apr_dbm_get_usednames`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L217) | If the specified file/path were passed to apr\_dbm\_open(), return the actual file/path names which would be (created and) used. `APU_DECLARE ( void ) apr_dbm_get_usednames ( apr_pool_t * pool , const char * pathname , const char * * used1 , const char * * used2 )` |
| [`db\apr_dbm_get_usednames_ex`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L199) | If the specified file/path were passed to apr\_dbm\_open(), return the actual file/path names which would be (created and) used. `APU_DECLARE ( apr_status_t ) apr_dbm_get_usednames_ex ( apr_pool_t * pool , const char * type , const char * pathname , const char * * used1 , const char * * used2 )` |
| [`db\apr_dbm_geterror`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L183) | Report more information when an apr\_dbm function fails. `APU_DECLARE ( char * ) apr_dbm_geterror ( apr_dbm_t * dbm , int * errcode , char * errbuf , apr_size_t errbufsize )` |
| [`db\apr_dbm_nextkey`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L165) | Retrieve the next record key from a dbm `APU_DECLARE ( apr_status_t ) apr_dbm_nextkey ( apr_dbm_t * dbm , apr_datum_t * pkey )` |
| [`db\apr_dbm_open`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L111) | Open a dbm file by file name `APU_DECLARE ( apr_status_t ) apr_dbm_open ( apr_dbm_t * * dbm , const char * name , apr_int32_t mode , apr_fileperms_t perm , apr_pool_t * cntxt )` |
| [`db\apr_dbm_open_ex`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L89) | Open a dbm file by file name and type of DBM `APU_DECLARE ( apr_status_t ) apr_dbm_open_ex ( apr_dbm_t * * dbm , const char * type , const char * name , apr_int32_t mode , apr_fileperms_t perm , apr_pool_t * cntxt )` |
| [`db\apr_dbm_store`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L135) | Store a dbm record value by key `APU_DECLARE ( apr_status_t ) apr_dbm_store ( apr_dbm_t * dbm , apr_datum_t key , apr_datum_t value )` |

#### `apr_memcache.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\apr_memcache_add`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L309) | Adds value by key on the server `APU_DECLARE ( apr_status_t ) apr_memcache_add ( apr_memcache_t * mc , const char * key , char * baton , const apr_size_t data_size , apr_uint32_t timeout , apr_uint16_t flags )` |
| [`db\apr_memcache_add_multget_key`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L263) | Add a key to a hash for a multiget query if the hash (\*value) is NULL it will be created `APU_DECLARE ( void ) apr_memcache_add_multget_key ( apr_pool_t * data_pool , const char * key , apr_hash_t * * values )` |
| [`db\apr_memcache_add_server`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L172) | Adds a server to a client object `APU_DECLARE ( apr_status_t ) apr_memcache_add_server ( apr_memcache_t * mc , apr_memcache_server_t * server )` |
| [`db\apr_memcache_create`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L232) | Creates a new memcached client object `APU_DECLARE ( apr_status_t ) apr_memcache_create ( apr_pool_t * p , apr_uint16_t max_servers , apr_uint32_t flags , apr_memcache_t * * mc )` |
| [`db\apr_memcache_decr`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L362) | `APU_DECLARE ( apr_status_t ) apr_memcache_decr ( apr_memcache_t * mc , const char * key , apr_int32_t n , apr_uint32_t * new_value )` |
| [`db\apr_memcache_delete`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L339) | Deletes a key from a server `APU_DECLARE ( apr_status_t ) apr_memcache_delete ( apr_memcache_t * mc , const char * key , apr_uint32_t timeout )` |
| [`db\apr_memcache_disable_server`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L201) | `APU_DECLARE ( apr_status_t ) apr_memcache_disable_server ( apr_memcache_t * mc , apr_memcache_server_t * ms )` |
| [`db\apr_memcache_enable_server`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L192) | Enables a Server for use again `APU_DECLARE ( apr_status_t ) apr_memcache_enable_server ( apr_memcache_t * mc , apr_memcache_server_t * ms )` |
| [`db\apr_memcache_find_server`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L183) | Finds a Server object based on a hostname/port pair `APU_DECLARE ( apr_memcache_server_t * ) apr_memcache_find_server ( apr_memcache_t * mc , const char * host , apr_port_t port )` |
| [`db\apr_memcache_find_server_hash`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L154) | Picks a server based on a hash `APU_DECLARE ( apr_memcache_server_t * ) apr_memcache_find_server_hash ( apr_memcache_t * mc , const apr_uint32_t hash )` |
| [`db\apr_memcache_find_server_hash_default`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L160) | server selection compatible with the standard Perl Client. `APU_DECLARE ( apr_memcache_server_t * ) apr_memcache_find_server_hash_default ( void * baton , apr_memcache_t * mc , const apr_uint32_t hash )` |
| [`db\apr_memcache_getp`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L247) | Gets a value from the server, allocating the value out of p `APU_DECLARE ( apr_status_t ) apr_memcache_getp ( apr_memcache_t * mc , apr_pool_t * p , const char * key , char * * baton , apr_size_t * len , apr_uint16_t * flags )` |
| [`db\apr_memcache_hash`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L129) | Creates a crc32 hash used to split keys between servers `APU_DECLARE ( apr_uint32_t ) apr_memcache_hash ( apr_memcache_t * mc , const char * data , const apr_size_t data_len )` |
| [`db\apr_memcache_hash_crc32`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L136) | `APU_DECLARE ( apr_uint32_t ) apr_memcache_hash_crc32 ( void * baton , const char * data , const apr_size_t data_len )` |
| [`db\apr_memcache_hash_default`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L143) | hash compatible with the standard Perl Client. `APU_DECLARE ( apr_uint32_t ) apr_memcache_hash_default ( void * baton , const char * data , const apr_size_t data_len )` |
| [`db\apr_memcache_incr`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L350) | `APU_DECLARE ( apr_status_t ) apr_memcache_incr ( apr_memcache_t * mc , const char * key , apr_int32_t n , apr_uint32_t * nv )` |
| [`db\apr_memcache_multgetp`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L277) | Gets multiple values from the server, allocating the values out of p `APU_DECLARE ( apr_status_t ) apr_memcache_multgetp ( apr_memcache_t * mc , apr_pool_t * temp_pool , apr_pool_t * data_pool , apr_hash_t * values )` |
| [`db\apr_memcache_replace`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L327) | Replaces value by key on the server `APU_DECLARE ( apr_status_t ) apr_memcache_replace ( apr_memcache_t * mc , const char * key , char * baton , const apr_size_t data_size , apr_uint32_t timeout , apr_uint16_t flags )` |
| [`db\apr_memcache_server_create`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L217) | Creates a new Server Object `APU_DECLARE ( apr_status_t ) apr_memcache_server_create ( apr_pool_t * p , const char * host , apr_port_t port , apr_uint32_t min , apr_uint32_t smax , apr_uint32_t max , apr_uint32_t ttl , apr_memcache_server_t * * ns )` |
| [`db\apr_memcache_set`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L291) | Sets a value by key on the server `APU_DECLARE ( apr_status_t ) apr_memcache_set ( apr_memcache_t * mc , const char * key , char * baton , const apr_size_t data_size , apr_uint32_t timeout , apr_uint16_t flags )` |
| [`db\apr_memcache_stats`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L433) | Query a server for statistics `APU_DECLARE ( apr_status_t ) apr_memcache_stats ( apr_memcache_server_t * ms , apr_pool_t * p , apr_memcache_stats_t * * stats )` |
| [`db\apr_memcache_version`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L374) | Query a server's version `APU_DECLARE ( apr_status_t ) apr_memcache_version ( apr_memcache_server_t * ms , apr_pool_t * p , char * * baton )` |

#### `apr_sdbm.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`db\apr_sdbm_close`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L94) | Close an sdbm file previously opened by apr\_sdbm\_open `APU_DECLARE ( apr_status_t ) apr_sdbm_close ( apr_sdbm_t * db )` |
| [`db\apr_sdbm_delete`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L149) | Delete an sdbm record value by key `APU_DECLARE ( apr_status_t ) apr_sdbm_delete ( apr_sdbm_t * db , const apr_sdbm_datum_t key )` |
| [`db\apr_sdbm_fetch`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L125) | Fetch an sdbm record value by key `APU_DECLARE ( apr_status_t ) apr_sdbm_fetch ( apr_sdbm_t * db , apr_sdbm_datum_t * value , apr_sdbm_datum_t key )` |
| [`db\apr_sdbm_firstkey`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L161) | Retrieve the first record key from a dbm `APU_DECLARE ( apr_status_t ) apr_sdbm_firstkey ( apr_sdbm_t * db , apr_sdbm_datum_t * key )` |
| [`db\apr_sdbm_lock`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L111) | Lock an sdbm database for concurency of multiple operations `APU_DECLARE ( apr_status_t ) apr_sdbm_lock ( apr_sdbm_t * db , int type )` |
| [`db\apr_sdbm_nextkey`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L168) | Retrieve the next record key from an sdbm `APU_DECLARE ( apr_status_t ) apr_sdbm_nextkey ( apr_sdbm_t * db , apr_sdbm_datum_t * key )` |
| [`db\apr_sdbm_open`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L86) | Open an sdbm database by file name `APU_DECLARE ( apr_status_t ) apr_sdbm_open ( apr_sdbm_t * * db , const char * name , apr_int32_t mode , apr_fileperms_t perms , apr_pool_t * p )` |
| [`db\apr_sdbm_rdonly`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L174) | `APU_DECLARE ( int ) apr_sdbm_rdonly ( apr_sdbm_t * db )` |
| [`db\apr_sdbm_store`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L140) | Store an sdbm record value by key `APU_DECLARE ( apr_status_t ) apr_sdbm_store ( apr_sdbm_t * db , apr_sdbm_datum_t key , apr_sdbm_datum_t value , int opt )` |
| [`db\apr_sdbm_unlock`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L117) | Release an sdbm lock previously aquired by apr\_sdbm\_lock `APU_DECLARE ( apr_status_t ) apr_sdbm_unlock ( apr_sdbm_t * db )` |

[Все группы операторов](../operators.ru.md)
