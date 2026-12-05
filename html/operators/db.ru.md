# Хранилища данных

Хранилища данных — библиотека Apache APR-util.

[Все группы операторов](../operators.ru.md)

Группа: `db`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |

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

- [`db\apr_dbm_fetch`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L277) — Получить значение записи dbm по ключу.
- [`db\apr_dbm_firstkey`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L278) — Получить ключ первой записи dbm.
- [`db\apr_dbm_get_usednames`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L280) — Получить реальные имена файлов и пути, которые создал и использовал бы `apr_dbm_open()` для заданного пути.
- [`db\apr_dbm_get_usednames_ex`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L281) — Получить реальные имена файлов и пути, которые создал и использовал бы `apr_dbm_open()` для заданного пути.
- [`db\apr_dbm_geterror`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L282) — Получить дополнительные сведения об ошибке функции `apr_dbm`.
- [`db\apr_dbm_nextkey`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L283) — Получить ключ следующей записи dbm.
- [`db\apr_memcache_add_multget_key`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L320) — Добавить ключ в хеш-таблицу запроса multiget; создать её, если `*value` равен `NULL`.
- [`db\apr_memcache_find_server`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L327) — Найти объект сервера по имени узла и порту.
- [`db\apr_memcache_find_server_hash`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L328) — Выбрать сервер по хешу.
- [`db\apr_memcache_find_server_hash_default`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L329) — Выбрать сервер способом, совместимым со стандартным клиентом Perl.
- [`db\apr_memcache_getp`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L330) — Получить значение с сервера, выделив память в пуле `p`.
- [`db\apr_memcache_multgetp`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L336) — Получить несколько значений с сервера, выделив память в пуле `p`.
- [`db\apr_sdbm_fetch`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L403) — Получить значение записи sdbm по ключу.
- [`db\apr_sdbm_firstkey`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L404) — Получить ключ первой записи dbm.
- [`db\apr_sdbm_nextkey`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L406) — Получить ключ следующей записи sdbm.

<a id="purpose-write"></a>
## Запись и удаление

- [`db\apr_dbm_delete`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L275) — Удалить запись dbm по ключу.
- [`db\apr_memcache_delete`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L324) — Удалить ключ с сервера.
- [`db\apr_memcache_set`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L340) — Записать значение по ключу на сервере.
- [`db\apr_sdbm_delete`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L402) — Удалить запись sdbm по ключу.

<a id="purpose-storage"></a>
## Открытие и параметры хранилища

- [`db\apr_dbm_close`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L274) — Закрыть файл dbm, ранее открытый через `apr_dbm_open`.
- [`db\apr_dbm_exists`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L276) — Найти ключ в dbm.
- [`db\apr_dbm_freedatum`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L279) — Освободить всю память, связанную с `apr_datum_t`.
- [`db\apr_dbm_open`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L284) — Открыть файл dbm по имени.
- [`db\apr_dbm_open_ex`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L285) — Открыть файл dbm по имени и типу DBM.
- [`db\apr_dbm_store`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L286) — Сохранить значение записи dbm по ключу.
- [`db\apr_memcache_add`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L319) — Добавить значение по ключу на сервере.
- [`db\apr_memcache_add_server`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L321) — Добавить сервер в объект клиента.
- [`db\apr_memcache_create`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L322) — Создать объект клиента memcached.
- [`db\apr_memcache_decr`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L323)
- [`db\apr_memcache_disable_server`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L325)
- [`db\apr_memcache_enable_server`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L326) — Снова разрешить использование сервера.
- [`db\apr_memcache_hash`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L331) — Вычислить хеш CRC32 для распределения ключей между серверами.
- [`db\apr_memcache_hash_crc32`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L332)
- [`db\apr_memcache_hash_default`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L333) — Вычислить хеш, совместимый со стандартным клиентом Perl.
- [`db\apr_memcache_incr`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L335)
- [`db\apr_memcache_replace`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L337) — Заменить значение по ключу на сервере.
- [`db\apr_memcache_server_create`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L338) — Создать объект сервера.
- [`db\apr_memcache_stats`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L341) — Запросить статистику сервера.
- [`db\apr_memcache_version`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L342) — Запросить версию сервера.
- [`db\apr_sdbm_close`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L401) — Закрыть файл sdbm, ранее открытый через `apr_sdbm_open`.
- [`db\apr_sdbm_lock`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L405) — Заблокировать базу sdbm для согласованного выполнения нескольких операций.
- [`db\apr_sdbm_open`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L407) — Открыть базу sdbm по имени файла.
- [`db\apr_sdbm_rdonly`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L408)
- [`db\apr_sdbm_store`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L409) — Сохранить значение записи sdbm по ключу.
- [`db\apr_sdbm_unlock`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L410) — Снять блокировку sdbm, установленную через `apr_sdbm_lock`.

[Все группы операторов](../operators.ru.md)
