# Хранилища данных

Хранилища данных — библиотека Apache APR-util.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L10) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |

## Связанные группы

- [Документные базы данных](db-document.ru.md) — `db\document`.
- [Базы данных во flash-памяти](db-flash.ru.md) — `db\flash`.
- [Работа с Redis](db-redis.ru.md) — `db\redis`.
- [Базы данных SQL](db-sql.ru.md) — `db\sql`.
- [Векторный поиск в SQL](db-sql-vector.ru.md) — `db\sql\vector`.

## Содержание

- [Поиск и чтение записей](#purpose-read)
- [Запись и удаление](#purpose-write)
- [Открытие и параметры хранилища](#purpose-storage)

<a id="purpose-read"></a>
## Поиск и чтение записей

DBM и SDBM ищут запись по ключу и позволяют обходить ключи. Memcache читает значения с сервера, в том числе несколько ключей одним запросом; результат и его время жизни определяются используемым API.

| Аргументы | Назначение и использование |
| --- | --- |
| `mc`, `dbm`, `db` | Дескриптор DBM/SDBM либо клиент и сервер memcache. Его получают при открытии хранилища или создании клиента. |
| `key`, `pkey`, `values`, `value`, `pvalue` | Ключ выбирает запись; значение передаётся или возвращается отдельно. DBM datum хранит адрес и длину, memcache использует отдельный размер данных. |
| `pool`, `data_pool`, `baton`, `p`, `temp_pool` | Пул задаёт время жизни выделенных объектов, baton/cntxt передаёт пользовательское состояние обработчикам. |
| `pathname`, `type`, `flags` | Имя и тип хранилища, режим открытия и права доступа. Для memcache timeout/ttl задают срок хранения или время жизни соединений по конкретному вызову. |
| `host`, `port`, `errcode`, `errbuf`, `errbufsize` | Адрес сервера и пределы пула соединений; stats принимает статистику. Диагностика возвращается кодом и текстовым буфером заданной ёмкости. |

- [`db\dbm_fetch`](../../docs/core_catalog/bindings/db.lm2#L112)

  Fetch a dbm record value by key

  **Форма вызова:**

  ```lm2
  db\apr_util\dbm_fetch(dbm := input_dbm; key := input_key; pvalue := input_pvalue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_dbm.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L121) · [apr_dbm.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_7f2bb196cb2228e3).

- [`db\dbm_firstkey`](../../docs/core_catalog/bindings/db.lm2#L125)

  Retrieve the first record key from a dbm

  **Форма вызова:**

  ```lm2
  db\apr_util\dbm_firstkey(dbm := input_dbm; pkey := input_pkey)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_dbm.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L153) · [apr_dbm.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L158)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_512008832dec1efe).

- [`db\dbm_get_usednames`](../../docs/core_catalog/bindings/db.lm2#L489)

  If the specified file/path were passed to apr_dbm_open(), return the actual file/path names which would be (created and) used. At most, two files may be used; used2 may be NULL if only one file is used. The dbm file(s) don't need to exist. This function only manipulates the pathnames.

  **Форма вызова:**

  ```lm2
  db\apr_util\dbm_get_usednames(pool := input_pool; pathname := input_pathname; used1 := input_used1; used2 := input_used2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_dbm.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L205) · [apr_dbm.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_d05e60315cfecc43).

- [`db\dbm_get_usednames_ex`](../../docs/core_catalog/bindings/db.lm2#L445)

  If the specified file/path were passed to apr_dbm_open(), return the actual file/path names which would be (created and) used. At most, two files may be used; used2 may be NULL if only one file is used. The dbm file(s) don't need to exist. This function only manipulates the pathnames.

  **Результат:** An error if the specified type is invalid.

  **Форма вызова:**

  ```lm2
  db\apr_util\dbm_get_usednames_ex(pool := input_pool; type := input_type; pathname := input_pathname; used1 := input_used1; used2 := input_used2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_dbm.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L185) · [apr_dbm.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_97f5c7a50d6273a9).

- [`db\dbm_geterror`](../../docs/core_catalog/bindings/db.lm2#L150)

  Report more information when an apr_dbm function fails.

  **Результат:** The errbuf parameter, for convenience.

  **Форма вызова:**

  ```lm2
  db\apr_util\dbm_geterror(dbm := input_dbm; errcode := input_errcode; errbuf := input_errbuf; errbufsize := input_errbufsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_dbm.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L174) · [apr_dbm.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L183)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_0f108be064c1a753).

- [`db\dbm_nextkey`](../../docs/core_catalog/bindings/db.lm2#L132)

  Retrieve the next record key from a dbm

  **Форма вызова:**

  ```lm2
  db\apr_util\dbm_nextkey(dbm := input_dbm; pkey := input_pkey)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_dbm.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L160) · [apr_dbm.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_0e2e91b990ac8996).

- [`db\memcache_add_multget_key`](../../docs/core_catalog/bindings/db.lm2#L422)

  Add a key to a hash for a multiget query if the hash (*value) is NULL it will be created

  **Форма вызова:**

  ```lm2
  db\apr_util\memcache_add_multget_key(data_pool := input_data_pool; key := input_key; values := input_values)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_memcache.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L255) · [apr_memcache.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L263)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_dc65b67bace5e8c0).

- [`db\memcache_find_server`](../../docs/core_catalog/bindings/db.lm2#L305)

  Finds a Server object based on a hostname/port pair

  **Результат:** Server with matching Hostname and Port, or NULL if none was found.

  **Форма вызова:**

  ```lm2
  db\apr_util\memcache_find_server(mc := input_mc; host := input_host; port := input_port)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_memcache.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L176) · [apr_memcache.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L183)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_456f4df0fd1e0324).

- [`db\memcache_find_server_hash`](../../docs/core_catalog/bindings/db.lm2#L194)

  Picks a server based on a hash

  **Результат:** server that controls specified hash

  **Форма вызова:**

  ```lm2
  db\apr_util\memcache_find_server_hash(mc := input_mc; hash := input_hash)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_memcache.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L147) · [apr_memcache.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_2b6d3fc64f9f5bce).

- [`db\memcache_find_server_hash_default`](../../docs/core_catalog/bindings/db.lm2#L46)

  server selection compatible with the standard Perl Client.

  **Форма вызова:**

  ```lm2
  db\apr_util\memcache_find_server_hash_default(baton := input_baton; mc := input_mc; hash := input_hash)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_memcache.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L157) · [apr_memcache.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L160)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_9d170f44d549ae52).

- [`db\memcache_getp`](../../docs/core_catalog/bindings/db.lm2#L373)

  Gets a value from the server, allocating the value out of p

  **Форма вызова:**

  ```lm2
  db\apr_util\memcache_getp(mc := input_mc; p := input_p; key := input_key; baton := input_baton; len := input_len; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_memcache.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L237) · [apr_memcache.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L247)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_7faa0608d08e93a9).

- [`db\memcache_multgetp`](../../docs/core_catalog/bindings/db.lm2#L391)

  Gets multiple values from the server, allocating the values out of p

  **Форма вызова:**

  ```lm2
  db\apr_util\memcache_multgetp(mc := input_mc; temp_pool := input_temp_pool; data_pool := input_data_pool; values := input_values)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_memcache.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L267) · [apr_memcache.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L277)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_b2fee75698c739e2).

- [`db\sdbm_fetch`](../../docs/core_catalog/bindings/db.lm2#L573)

  Fetch an sdbm record value by key

  **Форма вызова:**

  ```lm2
  db\apr_util\sdbm_fetch(db := input_db; value := input_value; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_sdbm.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L119) · [apr_sdbm.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L125)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_03c75b7017e169b0).

- [`db\sdbm_firstkey`](../../docs/core_catalog/bindings/db.lm2#L551)

  Retrieve the first record key from a dbm The keys returned are not ordered. To traverse the list of keys for an sdbm opened with APR_SHARELOCK, the caller must use apr_sdbm_lock prior to retrieving the first record, and hold the lock until after the last call to apr_sdbm_nextkey.

  **Форма вызова:**

  ```lm2
  db\apr_util\sdbm_firstkey(db := input_db; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_sdbm.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L152) · [apr_sdbm.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_95d188689366ea65).

- [`db\sdbm_nextkey`](../../docs/core_catalog/bindings/db.lm2#L558)

  Retrieve the next record key from an sdbm

  **Форма вызова:**

  ```lm2
  db\apr_util\sdbm_nextkey(db := input_db; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_sdbm.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L163) · [apr_sdbm.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_9d0f48b2143b074c).

<a id="purpose-write"></a>
## Запись и удаление

Запись связывает ключ со значением, удаление снимает эту связь. Локальные DBM-хранилища и сетевой memcache используют собственные дескрипторы и коды результата.

| Аргументы | Назначение и использование |
| --- | --- |
| `mc`, `dbm`, `db` | Дескриптор DBM/SDBM либо клиент и сервер memcache. Его получают при открытии хранилища или создании клиента. |
| `key`, `data_size` | Ключ выбирает запись; значение передаётся или возвращается отдельно. DBM datum хранит адрес и длину, memcache использует отдельный размер данных. |
| `baton` | Пул задаёт время жизни выделенных объектов, baton/cntxt передаёт пользовательское состояние обработчикам. |
| `timeout`, `flags` | Имя и тип хранилища, режим открытия и права доступа. Для memcache timeout/ttl задают срок хранения или время жизни соединений по конкретному вызову. |

- [`db\dbm_delete`](../../docs/core_catalog/bindings/db.lm2#L70)

  Delete a dbm record value by key It is not an error to delete a non-existent record.

  **Форма вызова:**

  ```lm2
  db\apr_util\dbm_delete(dbm := input_dbm; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_dbm.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L138) · [apr_dbm.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_24b7bb54c796a78b).

- [`db\memcache_delete`](../../docs/core_catalog/bindings/db.lm2#L320)

  Deletes a key from a server

  **Форма вызова:**

  ```lm2
  db\apr_util\memcache_delete(mc := input_mc; key := input_key; timeout := input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_memcache.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L333) · [apr_memcache.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L339)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_7da03f3e2e1c21e3).

- [`db\memcache_set`](../../docs/core_catalog/bindings/db.lm2#L289)

  Sets a value by key on the server

  **Форма вызова:**

  ```lm2
  db\apr_util\memcache_set(mc := input_mc; key := input_key; baton := input_baton; data_size := input_data_size; timeout := input_timeout; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_memcache.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L282) · [apr_memcache.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L291)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_7c4ba6470f4f3f72).

- [`db\sdbm_delete`](../../docs/core_catalog/bindings/db.lm2#L520)

  Delete an sdbm record value by key It is not an error to delete a non-existent record.

  **Форма вызова:**

  ```lm2
  db\apr_util\sdbm_delete(db := input_db; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_sdbm.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L143) · [apr_sdbm.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L149)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_51e17f8493138e3d).

<a id="purpose-storage"></a>
## Открытие и параметры хранилища

Для DBM открывают файл хранилища, для memcache создают клиент и добавляют серверы. Счётчики, статистика и выбор сервера дополняют операции чтения и записи.

| Аргументы | Назначение и использование |
| --- | --- |
| `mc`, `dbm`, `db`, `ms`, `server` | Дескриптор DBM/SDBM либо клиент и сервер memcache. Его получают при открытии хранилища или создании клиента. |
| `key`, `data`, `data_len`, `value`, `data_size` | Ключ выбирает запись; значение передаётся или возвращается отдельно. DBM datum хранит адрес и длину, memcache использует отдельный размер данных. |
| `p`, `baton`, `cntxt` | Пул задаёт время жизни выделенных объектов, baton/cntxt передаёт пользовательское состояние обработчикам. |
| `name`, `mode`, `flags`, `type`, `perm`, `timeout`, `perms`, `ttl` | Имя и тип хранилища, режим открытия и права доступа. Для memcache timeout/ttl задают срок хранения или время жизни соединений по конкретному вызову. |
| `n`, `host`, `port`, `min`, `smax`, `max`, `max_servers`, `stats` | Адрес сервера и пределы пула соединений; stats принимает статистику. Диагностика возвращается кодом и текстовым буфером заданной ёмкости. |

- [`db\dbm_close`](../../docs/core_catalog/bindings/db.lm2#L655)

  Close a dbm file previously opened by apr_dbm_open

  **Форма вызова:**

  ```lm2
  db\apr_util\dbm_close(dbm := input_dbm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_dbm.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L115) · [apr_dbm.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_7026fee57f8e0ae9).

- [`db\dbm_exists`](../../docs/core_catalog/bindings/db.lm2#L82)

  Search for a key within the dbm

  **Форма вызова:**

  ```lm2
  db\apr_util\dbm_exists(dbm := input_dbm; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_dbm.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L146) · [apr_dbm.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_edb335f19c671368).

- [`db\dbm_freedatum`](../../docs/core_catalog/bindings/db.lm2#L58)

  Proactively toss any memory associated with the apr_datum_t.

  **Форма вызова:**

  ```lm2
  db\apr_util\dbm_freedatum(dbm := input_dbm; data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_dbm.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L167) · [apr_dbm.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_606fbf4113556aaa).

- [`db\dbm_open`](../../docs/core_catalog/bindings/db.lm2#L622)

  Open a dbm file by file name The dbm name may not be a true file name, as many dbm packages append suffixes for seperate data and index files.

  **Форма вызова:**

  ```lm2
  db\apr_util\dbm_open(dbm := input_dbm; name := input_name; mode := input_mode; perm := input_perm; cntxt := input_cntxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_dbm.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L95) · [apr_dbm.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_fdf570a0e1102c99).

- [`db\dbm_open_ex`](../../docs/core_catalog/bindings/db.lm2#L600)

  Open a dbm file by file name and type of DBM The dbm name may not be a true file name, as many dbm packages append suffixes for seperate data and index files. In apr-util 0.9 and 1.x, the type arg was case insensitive. This was highly inefficient, and as of 2.x the dbm name must be provided in the correct case (lower case for all bundled providers)

  **Форма вызова:**

  ```lm2
  db\apr_util\dbm_open_ex(dbm := input_dbm; type := input_type; name := input_name; mode := input_mode; perm := input_perm; cntxt := input_cntxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_dbm.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L61) · [apr_dbm.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_44e6098ad66969fb).

- [`db\dbm_store`](../../docs/core_catalog/bindings/db.lm2#L97)

  Store a dbm record value by key

  **Форма вызова:**

  ```lm2
  db\apr_util\dbm_store(dbm := input_dbm; key := input_key; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_dbm.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L129) · [apr_dbm.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_759a2985990f25c3).

- [`db\memcache_add`](../../docs/core_catalog/bindings/db.lm2#L266)

  Adds value by key on the server

  **Результат:** APR_SUCCESS if the key was added, APR_EEXIST if the key
  already exists on the server.

  **Форма вызова:**

  ```lm2
  db\apr_util\memcache_add(mc := input_mc; key := input_key; baton := input_baton; data_size := input_data_size; timeout := input_timeout; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_memcache.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L298) · [apr_memcache.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L309)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_95b2ceac299340d7).

- [`db\memcache_add_server`](../../docs/core_catalog/bindings/db.lm2#L352)

  Adds a server to a client object Adding servers is not thread safe, and should be done once at startup.

  **Форма вызова:**

  ```lm2
  db\apr_util\memcache_add_server(mc := input_mc; server := input_server)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_memcache.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L164) · [apr_memcache.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_92aa75cf9e6612c8).

- [`db\memcache_create`](../../docs/core_catalog/bindings/db.lm2#L408)

  Creates a new memcached client object

  **Форма вызова:**

  ```lm2
  db\apr_util\memcache_create(p := input_p; max_servers := input_max_servers; flags := input_flags; mc := input_mc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_memcache.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L225) · [apr_memcache.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_64982c7826ce7213).

- [`db\memcache_decr`](../../docs/core_catalog/bindings/db.lm2#L228)

  Decrements a value

  **Форма вызова:**

  ```lm2
  db\apr_util\memcache_decr(mc := input_mc; key := input_key; n := input_n; new_value := input_new_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_memcache.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L355) · [apr_memcache.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L362)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_603189dd797aa704).

- [`db\memcache_disable_server`](../../docs/core_catalog/bindings/db.lm2#L333)

  Disable a Server

  **Форма вызова:**

  ```lm2
  db\apr_util\memcache_disable_server(mc := input_mc; ms := input_ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_memcache.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L196) · [apr_memcache.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L201)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_77abd9a50fb77688).

- [`db\memcache_enable_server`](../../docs/core_catalog/bindings/db.lm2#L340)

  Enables a Server for use again

  **Форма вызова:**

  ```lm2
  db\apr_util\memcache_enable_server(mc := input_mc; ms := input_ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_memcache.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L187) · [apr_memcache.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L192)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_29c17075638c577f).

- [`db\memcache_hash`](../../docs/core_catalog/bindings/db.lm2#L211)

  Creates a crc32 hash used to split keys between servers The crc32 hash is not compatible with old memcached clients.

  **Результат:** crc32 hash of data

  **Форма вызова:**

  ```lm2
  db\apr_util\memcache_hash(mc := input_mc; data := input_data; data_len := input_data_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_memcache.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L121) · [apr_memcache.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_8c3eacb21d55add6).

- [`db\memcache_hash_crc32`](../../docs/core_catalog/bindings/db.lm2#L23)

  Pure CRC32 Hash. Used by some clients.

  **Форма вызова:**

  ```lm2
  db\apr_util\memcache_hash_crc32(baton := input_baton; data := input_data; data_len := input_data_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_memcache.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L133) · [apr_memcache.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_794037e333283ba7).

- [`db\memcache_hash_default`](../../docs/core_catalog/bindings/db.lm2#L31)

  hash compatible with the standard Perl Client.

  **Форма вызова:**

  ```lm2
  db\apr_util\memcache_hash_default(baton := input_baton; data := input_data; data_len := input_data_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_memcache.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L140) · [apr_memcache.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_f9653edc442fba7e).

- [`db\memcache_incr`](../../docs/core_catalog/bindings/db.lm2#L244)

  Increments a value

  **Форма вызова:**

  ```lm2
  db\apr_util\memcache_incr(mc := input_mc; key := input_key; n := input_n; nv := input_nv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_memcache.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L343) · [apr_memcache.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L350)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_85cb906e34078fa8).

- [`db\memcache_replace`](../../docs/core_catalog/bindings/db.lm2#L278)

  Replaces value by key on the server

  **Результат:** APR_SUCCESS if the key was added, APR_EEXIST if the key
  did not exist on the server.

  **Форма вызова:**

  ```lm2
  db\apr_util\memcache_replace(mc := input_mc; key := input_key; baton := input_baton; data_size := input_data_size; timeout := input_timeout; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_memcache.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L316) · [apr_memcache.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L327)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_72ee629275c2064b).

- [`db\memcache_server_create`](../../docs/core_catalog/bindings/db.lm2#L470)

  Creates a new Server Object min, smax, and max are only used when APR_HAS_THREADS

  **Форма вызова:**

  ```lm2
  db\apr_util\memcache_server_create(p := input_p; host := input_host; port := input_port; min := input_min; smax := input_smax; max := input_max; ttl := input_ttl; ns := input_ns)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_memcache.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L204) · [apr_memcache.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_6b395613eb883ed7).

- [`db\memcache_stats`](../../docs/core_catalog/bindings/db.lm2#L165)

  Query a server for statistics

  **Форма вызова:**

  ```lm2
  db\apr_util\memcache_stats(ms := input_ms; p := input_p; stats := input_stats)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_memcache.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L427) · [apr_memcache.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L433)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_8980fbd56ecd6fa2).

- [`db\memcache_version`](../../docs/core_catalog/bindings/db.lm2#L180)

  Query a server's version

  **Форма вызова:**

  ```lm2
  db\apr_util\memcache_version(ms := input_ms; p := input_p; baton := input_baton)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_memcache.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L367) · [apr_memcache.h:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L374)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_04c4c2555bbefdf2).

- [`db\sdbm_close`](../../docs/core_catalog/bindings/db.lm2#L666)

  Close an sdbm file previously opened by apr_sdbm_open

  **Форма вызова:**

  ```lm2
  db\apr_util\sdbm_close(db := input_db)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_sdbm.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L90) · [apr_sdbm.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_b3631c9a235488a1).

- [`db\sdbm_lock`](../../docs/core_catalog/bindings/db.lm2#L536)

  Lock an sdbm database for concurency of multiple operations Calls to apr_sdbm_lock may be nested. All apr_sdbm functions perform implicit locking. Since an APR_FLOCK_SHARED lock cannot be portably promoted to an APR_FLOCK_EXCLUSIVE lock, apr_sdbm_store and apr_sdbm_delete calls will fail if an APR_FLOCK_SHARED lock is held. The apr_sdbm_lock call requires the database to be opened with the APR_SHARELOCK mode value.

  **Форма вызова:**

  ```lm2
  db\apr_util\sdbm_lock(db := input_db; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_sdbm.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L96) · [apr_sdbm.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_1a689573b3ef2860).

- [`db\sdbm_open`](../../docs/core_catalog/bindings/db.lm2#L645)

  Open an sdbm database by file name The sdbm name is not a true file name, as sdbm appends suffixes for seperate data and index files.

  **Форма вызова:**

  ```lm2
  db\apr_util\sdbm_open(db := input_db; name := input_name; mode := input_mode; perms := input_perms; p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_sdbm.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L68) · [apr_sdbm.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_6bb49cc1a685f934).

- [`db\sdbm_rdonly`](../../docs/core_catalog/bindings/db.lm2#L682)

  Returns true if the sdbm database opened for read-only access

  **Форма вызова:**

  ```lm2
  db\apr_util\sdbm_rdonly(db := input_db)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_sdbm.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L170) · [apr_sdbm.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_abf2b51056f12322).

- [`db\sdbm_store`](../../docs/core_catalog/bindings/db.lm2#L507)

  Store an sdbm record value by key

  **Форма вызова:**

  ```lm2
  db\apr_util\sdbm_store(db := input_db; key := input_key; value := input_value; opt := input_opt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_sdbm.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L129) · [apr_sdbm.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_eef53e8a725c1929).

- [`db\sdbm_unlock`](../../docs/core_catalog/bindings/db.lm2#L672)

  Release an sdbm lock previously aquired by apr_sdbm_lock

  **Форма вызова:**

  ```lm2
  db\apr_util\sdbm_unlock(db := input_db)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_sdbm.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L113) · [apr_sdbm.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_a72d9ada74410c64).

[Все группы операторов](../operators.ru.md)
