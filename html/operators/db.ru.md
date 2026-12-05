# Хранилища данных

Хранилища данных — библиотека Apache APR-util.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |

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

- [`db\apr_dbm_fetch`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4612) — Получить значение записи dbm по ключу.
- [`db\apr_dbm_firstkey`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4626) — Получить ключ первой записи dbm.
- [`db\apr_dbm_get_usednames`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4652) — Получить реальные имена файлов и пути, которые создал и использовал бы `apr_dbm_open()` для заданного пути.
- [`db\apr_dbm_get_usednames_ex`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4667) — Получить реальные имена файлов и пути, которые создал и использовал бы `apr_dbm_open()` для заданного пути.
- [`db\apr_dbm_geterror`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4683) — Получить дополнительные сведения об ошибке функции `apr_dbm`.
- [`db\apr_dbm_nextkey`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4698) — Получить ключ следующей записи dbm.
- [`db\apr_memcache_add_multget_key`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5189) — Добавить ключ в хеш-таблицу запроса multiget; создать её, если `*value` равен `NULL`.
- [`db\apr_memcache_find_server`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5286) — Найти объект сервера по имени узла и порту.
- [`db\apr_memcache_find_server_hash`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5300) — Выбрать сервер по хешу.
- [`db\apr_memcache_find_server_hash_default`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5313) — Выбрать сервер способом, совместимым со стандартным клиентом Perl.
- [`db\apr_memcache_getp`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5327) — Получить значение с сервера, выделив память в пуле `p`.
- [`db\apr_memcache_multgetp`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5401) — Получить несколько значений с сервера, выделив память в пуле `p`.
- [`db\apr_sdbm_fetch`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6252) — Получить значение записи sdbm по ключу.
- [`db\apr_sdbm_firstkey`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6266) — Получить ключ первой записи dbm.
- [`db\apr_sdbm_nextkey`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6292) — Получить ключ следующей записи sdbm.

<a id="purpose-write"></a>
## Запись и удаление

Запись связывает ключ со значением, удаление снимает эту связь. Локальные DBM-хранилища и сетевой memcache используют собственные дескрипторы и коды результата.

| Аргументы | Назначение и использование |
| --- | --- |
| `mc`, `dbm`, `db` | Дескриптор DBM/SDBM либо клиент и сервер memcache. Его получают при открытии хранилища или создании клиента. |
| `key`, `data_size` | Ключ выбирает запись; значение передаётся или возвращается отдельно. DBM datum хранит адрес и длину, memcache использует отдельный размер данных. |
| `baton` | Пул задаёт время жизни выделенных объектов, baton/cntxt передаёт пользовательское состояние обработчикам. |
| `timeout`, `flags` | Имя и тип хранилища, режим открытия и права доступа. Для memcache timeout/ttl задают срок хранения или время жизни соединений по конкретному вызову. |

- [`db\apr_dbm_delete`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4586) — Удалить запись dbm по ключу.
- [`db\apr_memcache_delete`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5246) — Удалить ключ с сервера.
- [`db\apr_memcache_set`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5452) — Записать значение по ключу на сервере.
- [`db\apr_sdbm_delete`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6239) — Удалить запись sdbm по ключу.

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

- [`db\apr_dbm_close`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4574) — Закрыть файл dbm, ранее открытый через `apr_dbm_open`.
- [`db\apr_dbm_exists`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4599) — Найти ключ в dbm.
- [`db\apr_dbm_freedatum`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4639) — Освободить всю память, связанную с `apr_datum_t`.
- [`db\apr_dbm_open`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4711) — Открыть файл dbm по имени.
- [`db\apr_dbm_open_ex`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4727) — Открыть файл dbm по имени и типу DBM.
- [`db\apr_dbm_store`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4744) — Сохранить значение записи dbm по ключу.
- [`db\apr_memcache_add`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5172) — Добавить значение по ключу на сервере.
- [`db\apr_memcache_add_server`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5203) — Добавить сервер в объект клиента.
- [`db\apr_memcache_create`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5216) — Создать объект клиента memcached.
- [`db\apr_memcache_decr`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5231)
- [`db\apr_memcache_disable_server`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5260)
- [`db\apr_memcache_enable_server`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5273) — Снова разрешить использование сервера.
- [`db\apr_memcache_hash`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5344) — Вычислить хеш CRC32 для распределения ключей между серверами.
- [`db\apr_memcache_hash_crc32`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5358)
- [`db\apr_memcache_hash_default`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5372) — Вычислить хеш, совместимый со стандартным клиентом Perl.
- [`db\apr_memcache_incr`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5386)
- [`db\apr_memcache_replace`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5416) — Заменить значение по ключу на сервере.
- [`db\apr_memcache_server_create`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5433) — Создать объект сервера.
- [`db\apr_memcache_stats`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5469) — Запросить статистику сервера.
- [`db\apr_memcache_version`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5483) — Запросить версию сервера.
- [`db\apr_sdbm_close`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6227) — Закрыть файл sdbm, ранее открытый через `apr_sdbm_open`.
- [`db\apr_sdbm_lock`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6279) — Заблокировать базу sdbm для согласованного выполнения нескольких операций.
- [`db\apr_sdbm_open`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6305) — Открыть базу sdbm по имени файла.
- [`db\apr_sdbm_rdonly`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6321)
- [`db\apr_sdbm_store`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6333) — Сохранить значение записи sdbm по ключу.
- [`db\apr_sdbm_unlock`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6348) — Снять блокировку sdbm, установленную через `apr_sdbm_lock`.

[Все группы операторов](../operators.ru.md)
