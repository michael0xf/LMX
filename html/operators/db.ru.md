# Хранилища данных

Хранилища данных — библиотека Apache APR-util.

[Все группы операторов](../operators.ru.md)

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

- `db\apr_dbm_fetch` — Получить значение записи dbm по ключу.
- `db\apr_dbm_firstkey` — Получить ключ первой записи dbm.
- `db\apr_dbm_get_usednames` — Получить реальные имена файлов и пути, которые создал и использовал бы `apr_dbm_open()` для заданного пути.
- `db\apr_dbm_get_usednames_ex` — Получить реальные имена файлов и пути, которые создал и использовал бы `apr_dbm_open()` для заданного пути.
- `db\apr_dbm_geterror` — Получить дополнительные сведения об ошибке функции `apr_dbm`.
- `db\apr_dbm_nextkey` — Получить ключ следующей записи dbm.
- `db\apr_memcache_add_multget_key` — Добавить ключ в хеш-таблицу запроса multiget; создать её, если `*value` равен `NULL`.
- `db\apr_memcache_find_server` — Найти объект сервера по имени узла и порту.
- `db\apr_memcache_find_server_hash` — Выбрать сервер по хешу.
- `db\apr_memcache_find_server_hash_default` — Выбрать сервер способом, совместимым со стандартным клиентом Perl.
- `db\apr_memcache_getp` — Получить значение с сервера, выделив память в пуле `p`.
- `db\apr_memcache_multgetp` — Получить несколько значений с сервера, выделив память в пуле `p`.
- `db\apr_sdbm_fetch` — Получить значение записи sdbm по ключу.
- `db\apr_sdbm_firstkey` — Получить ключ первой записи dbm.
- `db\apr_sdbm_nextkey` — Получить ключ следующей записи sdbm.

<a id="purpose-write"></a>
## Запись и удаление

Запись связывает ключ со значением, удаление снимает эту связь. Локальные DBM-хранилища и сетевой memcache используют собственные дескрипторы и коды результата.

- `db\apr_dbm_delete` — Удалить запись dbm по ключу.
- `db\apr_memcache_delete` — Удалить ключ с сервера.
- `db\apr_memcache_set` — Записать значение по ключу на сервере.
- `db\apr_sdbm_delete` — Удалить запись sdbm по ключу.

<a id="purpose-storage"></a>
## Открытие и параметры хранилища

Для DBM открывают файл хранилища, для memcache создают клиент и добавляют серверы. Счётчики, статистика и выбор сервера дополняют операции чтения и записи.

- `db\apr_dbm_close` — Закрыть файл dbm, ранее открытый через `apr_dbm_open`.
- `db\apr_dbm_exists` — Найти ключ в dbm.
- `db\apr_dbm_freedatum` — Освободить всю память, связанную с `apr_datum_t`.
- `db\apr_dbm_open` — Открыть файл dbm по имени.
- `db\apr_dbm_open_ex` — Открыть файл dbm по имени и типу DBM.
- `db\apr_dbm_store` — Сохранить значение записи dbm по ключу.
- `db\apr_memcache_add` — Добавить значение по ключу на сервере.
- `db\apr_memcache_add_server` — Добавить сервер в объект клиента.
- `db\apr_memcache_create` — Создать объект клиента memcached.
- `db\apr_memcache_decr`
- `db\apr_memcache_disable_server`
- `db\apr_memcache_enable_server` — Снова разрешить использование сервера.
- `db\apr_memcache_hash` — Вычислить хеш CRC32 для распределения ключей между серверами.
- `db\apr_memcache_hash_crc32`
- `db\apr_memcache_hash_default` — Вычислить хеш, совместимый со стандартным клиентом Perl.
- `db\apr_memcache_incr`
- `db\apr_memcache_replace` — Заменить значение по ключу на сервере.
- `db\apr_memcache_server_create` — Создать объект сервера.
- `db\apr_memcache_stats` — Запросить статистику сервера.
- `db\apr_memcache_version` — Запросить версию сервера.
- `db\apr_sdbm_close` — Закрыть файл sdbm, ранее открытый через `apr_sdbm_open`.
- `db\apr_sdbm_lock` — Заблокировать базу sdbm для согласованного выполнения нескольких операций.
- `db\apr_sdbm_open` — Открыть базу sdbm по имени файла.
- `db\apr_sdbm_rdonly`
- `db\apr_sdbm_store` — Сохранить значение записи sdbm по ключу.
- `db\apr_sdbm_unlock` — Снять блокировку sdbm, установленную через `apr_sdbm_lock`.

[Все группы операторов](../operators.ru.md)
