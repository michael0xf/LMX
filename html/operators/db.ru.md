# Хранилища данных

Хранилища данных — библиотека Apache APR-util.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L11) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |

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

- [`db\dbm_fetch`](../../docs/core_catalog/bindings/db.lm2#L38162) — Получить значение записи dbm по ключу.
- [`db\dbm_firstkey`](../../docs/core_catalog/bindings/db.lm2#L38163) — Получить ключ первой записи dbm.
- [`db\dbm_get_usednames`](../../docs/core_catalog/bindings/db.lm2#L38165) — Получить реальные имена файлов и пути, которые создал и использовал бы `apr_dbm_open()` для заданного пути.
- [`db\dbm_get_usednames_ex`](../../docs/core_catalog/bindings/db.lm2#L38166) — Получить реальные имена файлов и пути, которые создал и использовал бы `apr_dbm_open()` для заданного пути.
- [`db\dbm_geterror`](../../docs/core_catalog/bindings/db.lm2#L38167) — Получить дополнительные сведения об ошибке функции `apr_dbm`.
- [`db\dbm_nextkey`](../../docs/core_catalog/bindings/db.lm2#L38168) — Получить ключ следующей записи dbm.
- [`db\memcache_add_multget_key`](../../docs/core_catalog/bindings/db.lm2#L38173) — Добавить ключ в хеш-таблицу запроса multiget; создать её, если `*value` равен `NULL`.
- [`db\memcache_find_server`](../../docs/core_catalog/bindings/db.lm2#L38180) — Найти объект сервера по имени узла и порту.
- [`db\memcache_find_server_hash`](../../docs/core_catalog/bindings/db.lm2#L38181) — Выбрать сервер по хешу.
- [`db\memcache_find_server_hash_default`](../../docs/core_catalog/bindings/db.lm2#L38182) — Выбрать сервер способом, совместимым со стандартным клиентом Perl.
- [`db\memcache_getp`](../../docs/core_catalog/bindings/db.lm2#L38183) — Получить значение с сервера, выделив память в пуле `p`.
- [`db\memcache_multgetp`](../../docs/core_catalog/bindings/db.lm2#L38188) — Получить несколько значений с сервера, выделив память в пуле `p`.
- [`db\sdbm_fetch`](../../docs/core_catalog/bindings/db.lm2#L38196) — Получить значение записи sdbm по ключу.
- [`db\sdbm_firstkey`](../../docs/core_catalog/bindings/db.lm2#L38197) — Получить ключ первой записи dbm.
- [`db\sdbm_nextkey`](../../docs/core_catalog/bindings/db.lm2#L38199) — Получить ключ следующей записи sdbm.

<a id="purpose-write"></a>
## Запись и удаление

Запись связывает ключ со значением, удаление снимает эту связь. Локальные DBM-хранилища и сетевой memcache используют собственные дескрипторы и коды результата.

| Аргументы | Назначение и использование |
| --- | --- |
| `mc`, `dbm`, `db` | Дескриптор DBM/SDBM либо клиент и сервер memcache. Его получают при открытии хранилища или создании клиента. |
| `key`, `data_size` | Ключ выбирает запись; значение передаётся или возвращается отдельно. DBM datum хранит адрес и длину, memcache использует отдельный размер данных. |
| `baton` | Пул задаёт время жизни выделенных объектов, baton/cntxt передаёт пользовательское состояние обработчикам. |
| `timeout`, `flags` | Имя и тип хранилища, режим открытия и права доступа. Для memcache timeout/ttl задают срок хранения или время жизни соединений по конкретному вызову. |

- [`db\dbm_delete`](../../docs/core_catalog/bindings/db.lm2#L38160) — Удалить запись dbm по ключу.
- [`db\memcache_delete`](../../docs/core_catalog/bindings/db.lm2#L38177) — Удалить ключ с сервера.
- [`db\memcache_set`](../../docs/core_catalog/bindings/db.lm2#L38191) — Записать значение по ключу на сервере.
- [`db\sdbm_delete`](../../docs/core_catalog/bindings/db.lm2#L38195) — Удалить запись sdbm по ключу.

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

- [`db\dbm_close`](../../docs/core_catalog/bindings/db.lm2#L38159) — Закрыть файл dbm, ранее открытый через `apr_dbm_open`.
- [`db\dbm_exists`](../../docs/core_catalog/bindings/db.lm2#L38161) — Найти ключ в dbm.
- [`db\dbm_freedatum`](../../docs/core_catalog/bindings/db.lm2#L38164) — Освободить всю память, связанную с `apr_datum_t`.
- [`db\dbm_open`](../../docs/core_catalog/bindings/db.lm2#L38169) — Открыть файл dbm по имени.
- [`db\dbm_open_ex`](../../docs/core_catalog/bindings/db.lm2#L38170) — Открыть файл dbm по имени и типу DBM.
- [`db\dbm_store`](../../docs/core_catalog/bindings/db.lm2#L38171) — Сохранить значение записи dbm по ключу.
- [`db\memcache_add`](../../docs/core_catalog/bindings/db.lm2#L38172) — Добавить значение по ключу на сервере.
- [`db\memcache_add_server`](../../docs/core_catalog/bindings/db.lm2#L38174) — Добавить сервер в объект клиента.
- [`db\memcache_create`](../../docs/core_catalog/bindings/db.lm2#L38175) — Создать объект клиента memcached.
- [`db\memcache_decr`](../../docs/core_catalog/bindings/db.lm2#L38176)
- [`db\memcache_disable_server`](../../docs/core_catalog/bindings/db.lm2#L38178)
- [`db\memcache_enable_server`](../../docs/core_catalog/bindings/db.lm2#L38179) — Снова разрешить использование сервера.
- [`db\memcache_hash`](../../docs/core_catalog/bindings/db.lm2#L38184) — Вычислить хеш CRC32 для распределения ключей между серверами.
- [`db\memcache_hash_crc32`](../../docs/core_catalog/bindings/db.lm2#L38185)
- [`db\memcache_hash_default`](../../docs/core_catalog/bindings/db.lm2#L38186) — Вычислить хеш, совместимый со стандартным клиентом Perl.
- [`db\memcache_incr`](../../docs/core_catalog/bindings/db.lm2#L38187)
- [`db\memcache_replace`](../../docs/core_catalog/bindings/db.lm2#L38189) — Заменить значение по ключу на сервере.
- [`db\memcache_server_create`](../../docs/core_catalog/bindings/db.lm2#L38190) — Создать объект сервера.
- [`db\memcache_stats`](../../docs/core_catalog/bindings/db.lm2#L38192) — Запросить статистику сервера.
- [`db\memcache_version`](../../docs/core_catalog/bindings/db.lm2#L38193) — Запросить версию сервера.
- [`db\sdbm_close`](../../docs/core_catalog/bindings/db.lm2#L38194) — Закрыть файл sdbm, ранее открытый через `apr_sdbm_open`.
- [`db\sdbm_lock`](../../docs/core_catalog/bindings/db.lm2#L38198) — Заблокировать базу sdbm для согласованного выполнения нескольких операций.
- [`db\sdbm_open`](../../docs/core_catalog/bindings/db.lm2#L38200) — Открыть базу sdbm по имени файла.
- [`db\sdbm_rdonly`](../../docs/core_catalog/bindings/db.lm2#L38201)
- [`db\sdbm_store`](../../docs/core_catalog/bindings/db.lm2#L38202) — Сохранить значение записи sdbm по ключу.
- [`db\sdbm_unlock`](../../docs/core_catalog/bindings/db.lm2#L38203) — Снять блокировку sdbm, установленную через `apr_sdbm_lock`.

[Все группы операторов](../operators.ru.md)
