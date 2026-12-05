# Хранилища данных

Хранилища данных — библиотека Apache APR-util.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L8) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |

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

- [`db\dbm_fetch`](../../docs/core_catalog/bindings/db.lm2#L119) — Получить значение записи dbm по ключу.
- [`db\dbm_firstkey`](../../docs/core_catalog/bindings/db.lm2#L397) — Получить ключ первой записи dbm.
- [`db\dbm_get_usednames`](../../docs/core_catalog/bindings/db.lm2#L494) — Получить реальные имена файлов и пути, которые создал и использовал бы `apr_dbm_open()` для заданного пути.
- [`db\dbm_get_usednames_ex`](../../docs/core_catalog/bindings/db.lm2#L508) — Получить реальные имена файлов и пути, которые создал и использовал бы `apr_dbm_open()` для заданного пути.
- [`db\dbm_geterror`](../../docs/core_catalog/bindings/db.lm2#L211) — Получить дополнительные сведения об ошибке функции `apr_dbm`.
- [`db\dbm_nextkey`](../../docs/core_catalog/bindings/db.lm2#L402) — Получить ключ следующей записи dbm.
- [`db\memcache_add_multget_key`](../../docs/core_catalog/bindings/db.lm2#L340) — Добавить ключ в хеш-таблицу запроса multiget; создать её, если `*value` равен `NULL`.
- [`db\memcache_find_server`](../../docs/core_catalog/bindings/db.lm2#L185) — Найти объект сервера по имени узла и порту.
- [`db\memcache_find_server_hash`](../../docs/core_catalog/bindings/db.lm2#L65) — Выбрать сервер по хешу.
- [`db\memcache_find_server_hash_default`](../../docs/core_catalog/bindings/db.lm2#L149) — Выбрать сервер способом, совместимым со стандартным клиентом Perl.
- [`db\memcache_getp`](../../docs/core_catalog/bindings/db.lm2#L433) — Получить значение с сервера, выделив память в пуле `p`.
- [`db\memcache_multgetp`](../../docs/core_catalog/bindings/db.lm2#L457) — Получить несколько значений с сервера, выделив память в пуле `p`.
- [`db\sdbm_fetch`](../../docs/core_catalog/bindings/db.lm2#L161) — Получить значение записи sdbm по ключу.
- [`db\sdbm_firstkey`](../../docs/core_catalog/bindings/db.lm2#L371) — Получить ключ первой записи dbm.
- [`db\sdbm_nextkey`](../../docs/core_catalog/bindings/db.lm2#L376) — Получить ключ следующей записи sdbm.

<a id="purpose-write"></a>
## Запись и удаление

Запись связывает ключ со значением, удаление снимает эту связь. Локальные DBM-хранилища и сетевой memcache используют собственные дескрипторы и коды результата.

| Аргументы | Назначение и использование |
| --- | --- |
| `mc`, `dbm`, `db` | Дескриптор DBM/SDBM либо клиент и сервер memcache. Его получают при открытии хранилища или создании клиента. |
| `key`, `data_size` | Ключ выбирает запись; значение передаётся или возвращается отдельно. DBM datum хранит адрес и длину, memcache использует отдельный размер данных. |
| `baton` | Пул задаёт время жизни выделенных объектов, baton/cntxt передаёт пользовательское состояние обработчикам. |
| `timeout`, `flags` | Имя и тип хранилища, режим открытия и права доступа. Для memcache timeout/ttl задают срок хранения или время жизни соединений по конкретному вызову. |

- [`db\dbm_delete`](../../docs/core_catalog/bindings/db.lm2#L49) — Удалить запись dbm по ключу.
- [`db\memcache_delete`](../../docs/core_catalog/bindings/db.lm2#L197) — Удалить ключ с сервера.
- [`db\memcache_set`](../../docs/core_catalog/bindings/db.lm2#L300) — Записать значение по ключу на сервере.
- [`db\sdbm_delete`](../../docs/core_catalog/bindings/db.lm2#L27) — Удалить запись sdbm по ключу.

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

- [`db\dbm_close`](../../docs/core_catalog/bindings/db.lm2#L386) — Закрыть файл dbm, ранее открытый через `apr_dbm_open`.
- [`db\dbm_exists`](../../docs/core_catalog/bindings/db.lm2#L54) — Найти ключ в dbm.
- [`db\dbm_freedatum`](../../docs/core_catalog/bindings/db.lm2#L38) — Освободить всю память, связанную с `apr_datum_t`.
- [`db\dbm_open`](../../docs/core_catalog/bindings/db.lm2#L256) — Открыть файл dbm по имени.
- [`db\dbm_open_ex`](../../docs/core_catalog/bindings/db.lm2#L227) — Открыть файл dbm по имени и типу DBM.
- [`db\dbm_store`](../../docs/core_catalog/bindings/db.lm2#L106) — Сохранить значение записи dbm по ключу.
- [`db\memcache_add`](../../docs/core_catalog/bindings/db.lm2#L290) — Добавить значение по ключу на сервере.
- [`db\memcache_add_server`](../../docs/core_catalog/bindings/db.lm2#L444) — Добавить сервер в объект клиента.
- [`db\memcache_create`](../../docs/core_catalog/bindings/db.lm2#L93) — Создать объект клиента memcached.
- [`db\memcache_decr`](../../docs/core_catalog/bindings/db.lm2#L314)
- [`db\memcache_disable_server`](../../docs/core_catalog/bindings/db.lm2#L413)
- [`db\memcache_enable_server`](../../docs/core_catalog/bindings/db.lm2#L418) — Снова разрешить использование сервера.
- [`db\memcache_hash`](../../docs/core_catalog/bindings/db.lm2#L173) — Вычислить хеш CRC32 для распределения ключей между серверами.
- [`db\memcache_hash_crc32`](../../docs/core_catalog/bindings/db.lm2#L132)
- [`db\memcache_hash_default`](../../docs/core_catalog/bindings/db.lm2#L137) — Вычислить хеш, совместимый со стандартным клиентом Perl.
- [`db\memcache_incr`](../../docs/core_catalog/bindings/db.lm2#L327)
- [`db\memcache_replace`](../../docs/core_catalog/bindings/db.lm2#L295) — Заменить значение по ключу на сервере.
- [`db\memcache_server_create`](../../docs/core_catalog/bindings/db.lm2#L274) — Создать объект сервера.
- [`db\memcache_stats`](../../docs/core_catalog/bindings/db.lm2#L481) — Запросить статистику сервера.
- [`db\memcache_version`](../../docs/core_catalog/bindings/db.lm2#L469) — Запросить версию сервера.
- [`db\sdbm_close`](../../docs/core_catalog/bindings/db.lm2#L350) — Закрыть файл sdbm, ранее открытый через `apr_sdbm_open`.
- [`db\sdbm_lock`](../../docs/core_catalog/bindings/db.lm2#L15) — Заблокировать базу sdbm для согласованного выполнения нескольких операций.
- [`db\sdbm_open`](../../docs/core_catalog/bindings/db.lm2#L242) — Открыть базу sdbm по имени файла.
- [`db\sdbm_rdonly`](../../docs/core_catalog/bindings/db.lm2#L355)
- [`db\sdbm_store`](../../docs/core_catalog/bindings/db.lm2#L79) — Сохранить значение записи sdbm по ключу.
- [`db\sdbm_unlock`](../../docs/core_catalog/bindings/db.lm2#L360) — Снять блокировку sdbm, установленную через `apr_sdbm_lock`.

[Все группы операторов](../operators.ru.md)
