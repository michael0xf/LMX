# Хранилища данных

Хранилища данных — библиотека Apache APR-util.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L10) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |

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

- [`db\dbm_fetch`](../../docs/core_catalog/bindings/db.lm2#L306)

  Получить значение record dbm по ключу

  **Форма вызова [`apr_dbm_fetch`](../../docs/core_catalog/bindings/db.lm2#L306):**

  ```lm2
  db\apr_util\dbm_fetch(input_dbm input_key input_pvalue)
  ```

  **Реализация C:** [apr_dbm.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-220)

  Источник: [apr_dbm.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-121) · [Адаптер LMX: db.lm2:296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-296) · [apr_dbm.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-127) · [Адаптер LMX: db.lm2:296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-296)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_7f2bb196cb2228e3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\dbm_firstkey`](../../docs/core_catalog/bindings/db.lm2#L319)

  Получить первый ключ record из базы данных

  **Форма вызова [`apr_dbm_firstkey`](../../docs/core_catalog/bindings/db.lm2#L319):**

  ```lm2
  db\apr_util\dbm_firstkey(input_dbm input_pkey)
  ```

  **Реализация C:** [apr_dbm.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-242)

  Источник: [apr_dbm.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-153) · [Адаптер LMX: db.lm2:311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-311) · [apr_dbm.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-158) · [Адаптер LMX: db.lm2:311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-311)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_512008832dec1efe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\dbm_get_usednames`](../../docs/core_catalog/bindings/db.lm2#L662)

  Если указанный файл/путь был передан в apr_dbm_open(), верните фактические имена файлов/путей, которые будут (созданы и) использованы. Можно использовать максимум два файла; used2 может быть NULL, если используется только один файл. Файл(ы) dbm не обязательно должны существовать. Эта function управляет только путями.

  **Форма вызова [`apr_dbm_get_usednames`](../../docs/core_catalog/bindings/db.lm2#L662):**

  ```lm2
  db\apr_util\dbm_get_usednames(input_pool input_pathname input_used1 input_used2)
  ```

  **Реализация C:** [apr_dbm.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-288)

  Источник: [apr_dbm.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-205) · [Адаптер LMX: db.lm2:649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-649) · [apr_dbm.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-217) · [Адаптер LMX: db.lm2:649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-649)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_d05e60315cfecc43).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\dbm_get_usednames_ex`](../../docs/core_catalog/bindings/db.lm2#L644)

  Если указанный файл/путь был передан в apr_dbm_open(), верните фактические имена файлов/путей, которые будут (созданы и) использованы. Можно использовать максимум два файла; used2 может быть NULL, если используется только один файл. Файл(ы) dbm не обязательно должны существовать. Эта function управляет только путями.

  **Результат:** Ошибка, если указанный type недействителен.

  **Форма вызова [`apr_dbm_get_usednames_ex`](../../docs/core_catalog/bindings/db.lm2#L644):**

  ```lm2
  db\apr_util\dbm_get_usednames_ex(input_pool input_type input_pathname input_used1 input_used2)
  ```

  **Реализация C:** [apr_dbm.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-272)

  Источник: [apr_dbm.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-185) · [Адаптер LMX: db.lm2:628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-628) · [apr_dbm.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-199) · [Адаптер LMX: db.lm2:628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-628)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_97f5c7a50d6273a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\dbm_geterror`](../../docs/core_catalog/bindings/db.lm2#L344)

  Сообщайте дополнительную информацию в случае сбоя function apr_dbm.

  **Результат:** parameter errbuf для удобства.

  **Форма вызова [`apr_dbm_geterror`](../../docs/core_catalog/bindings/db.lm2#L344):**

  ```lm2
  db\apr_util\dbm_geterror(input_dbm input_errcode input_errbuf input_errbufsize)
  ```

  **Реализация C:** [apr_dbm.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-257)

  Источник: [apr_dbm.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-174) · [Адаптер LMX: db.lm2:331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-331) · [apr_dbm.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-183) · [Адаптер LMX: db.lm2:331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-331)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_0f108be064c1a753).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\dbm_nextkey`](../../docs/core_catalog/bindings/db.lm2#L326)

  Получить следующий ключ record из базы данных

  **Форма вызова [`apr_dbm_nextkey`](../../docs/core_catalog/bindings/db.lm2#L326):**

  ```lm2
  db\apr_util\dbm_nextkey(input_dbm input_pkey)
  ```

  **Реализация C:** [apr_dbm.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-247)

  Источник: [apr_dbm.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-160) · [Адаптер LMX: db.lm2:311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-311) · [apr_dbm.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-165) · [Адаптер LMX: db.lm2:311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-311)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_0e2e91b990ac8996).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_add_multget_key`](../../docs/core_catalog/bindings/db.lm2#L676)

  Добавьте ключ в хэш для запроса multiget, если хэш (*значение) равен NULL, он будет создан.

  **Форма вызова [`apr_memcache_add_multget_key`](../../docs/core_catalog/bindings/db.lm2#L676):**

  ```lm2
  db\apr_util\memcache_add_multget_key(input_data_pool input_key input_values)
  ```

  **Реализация C:** [apr_memcache.c:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-1147)

  Источник: [apr_memcache.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-255) · [Адаптер LMX: db.lm2:667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-667) · [apr_memcache.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-263) · [Адаптер LMX: db.lm2:667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-667)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_dc65b67bace5e8c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_find_server`](../../docs/core_catalog/bindings/db.lm2#L437)

  Находит object сервера на основе пары имя хоста/порт.

  **Результат:** Сервер с совпадающим именем хоста и портом или NULL, если ничего не найдено.

  **Форма вызова [`apr_memcache_find_server`](../../docs/core_catalog/bindings/db.lm2#L437):**

  ```lm2
  db\apr_util\memcache_find_server(input_mc input_host input_port)
  ```

  **Реализация C:** [apr_memcache.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-210)

  Источник: [apr_memcache.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-176) · [Адаптер LMX: db.lm2:426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-426) · [apr_memcache.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-183) · [Адаптер LMX: db.lm2:426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-426)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_456f4df0fd1e0324).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_find_server_hash`](../../docs/core_catalog/bindings/db.lm2#L388)

  Выбирает сервер на основе хеша

  **Результат:** сервер, который контролирует указанный хэш

  **Форма вызова [`apr_memcache_find_server_hash`](../../docs/core_catalog/bindings/db.lm2#L388):**

  ```lm2
  db\apr_util\memcache_find_server_hash(input_mc input_hash)
  ```

  <a id="worked-capi_2b6d3fc64f9f5bce"></a>
  **Пример на LMX · `apr_memcache_find_server_hash`**

  Сохраним адрес, возвращённый `memcache_find_server_hash`, и проверим его перед обращением к данным.

  ```lm2
  @db\apr_util\apr_memcache_server_t: address := db\apr_util\memcache_find_server_hash(mc hash)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: apr_memcache_hash

  </details>

  **Реализация C:** [apr_memcache.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-149)

  Источник: [apr_memcache.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-147) · [Адаптер LMX: db.lm2:379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-379) · [apr_memcache.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-154) · [Адаптер LMX: db.lm2:379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-379)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_2b6d3fc64f9f5bce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_find_server_hash_default`](../../docs/core_catalog/bindings/db.lm2#L241)

  выбор сервера, совместимого со стандартным клиентом Perl.

  **Форма вызова [`apr_memcache_find_server_hash_default`](../../docs/core_catalog/bindings/db.lm2#L241):**

  ```lm2
  db\apr_util\memcache_find_server_hash_default(input_baton input_mc input_hash)
  ```

  **Реализация C:** [apr_memcache.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-160)

  Источник: [apr_memcache.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-157) · [Адаптер LMX: db.lm2:230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-230) · [apr_memcache.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-160) · [Адаптер LMX: db.lm2:230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-230)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_9d170f44d549ae52).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_getp`](../../docs/core_catalog/bindings/db.lm2#L567)

  Получает значение с сервера, распределяя значение из p

  **Форма вызова [`apr_memcache_getp`](../../docs/core_catalog/bindings/db.lm2#L567):**

  ```lm2
  db\apr_util\memcache_getp(input_mc input_p input_key input_baton input_len input_flags)
  ```

  **Реализация C:** [apr_memcache.c:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-757)

  Источник: [apr_memcache.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-237) · [Адаптер LMX: db.lm2:551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-551) · [apr_memcache.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-247) · [Адаптер LMX: db.lm2:551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-551)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_7faa0608d08e93a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_multgetp`](../../docs/core_catalog/bindings/db.lm2#L584)

  Получает несколько значений с сервера, распределяя значения из p

  **Форма вызова [`apr_memcache_multgetp`](../../docs/core_catalog/bindings/db.lm2#L584):**

  ```lm2
  db\apr_util\memcache_multgetp(input_mc input_temp_pool input_data_pool input_values)
  ```

  **Реализация C:** [apr_memcache.c:1206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-1206)

  Источник: [apr_memcache.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-267) · [Адаптер LMX: db.lm2:572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-572) · [apr_memcache.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-277) · [Адаптер LMX: db.lm2:572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-572)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_b2fee75698c739e2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sdbm_fetch`](../../docs/core_catalog/bindings/db.lm2#L759)

  Получить значение record sdbm по ключу

  **Форма вызова [`apr_sdbm_fetch`](../../docs/core_catalog/bindings/db.lm2#L759):**

  ```lm2
  db\apr_util\sdbm_fetch(input_db input_value input_key)
  ```

  **Реализация C:** [sdbm.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=ru#line-186)

  Источник: [apr_sdbm.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-119) · [Адаптер LMX: db.lm2:749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-749) · [apr_sdbm.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-125) · [Адаптер LMX: db.lm2:749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-749)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_03c75b7017e169b0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sdbm_firstkey`](../../docs/core_catalog/bindings/db.lm2#L737)

  Получить первый ключ record из базы данных. Возвращенные ключи не упорядочены. Чтобы просмотреть список ключей для sdbm, открытого с помощью APR_SHARELOCK, вызывающая сторона должна использовать apr_sdbm_lock до получения первой record и удерживать lock до последнего вызова apr_sdbm_nextkey.

  **Форма вызова [`apr_sdbm_firstkey`](../../docs/core_catalog/bindings/db.lm2#L737):**

  ```lm2
  db\apr_util\sdbm_firstkey(input_db input_key)
  ```

  **Реализация C:** [sdbm.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=ru#line-405)

  Источник: [apr_sdbm.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-152) · [Адаптер LMX: db.lm2:727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-727) · [apr_sdbm.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-161) · [Адаптер LMX: db.lm2:727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-727)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_95d188689366ea65).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sdbm_nextkey`](../../docs/core_catalog/bindings/db.lm2#L744)

  Получить следующий ключ record из sdbm

  **Форма вызова [`apr_sdbm_nextkey`](../../docs/core_catalog/bindings/db.lm2#L744):**

  ```lm2
  db\apr_util\sdbm_nextkey(input_db input_key)
  ```

  **Реализация C:** [sdbm.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=ru#line-427)

  Источник: [apr_sdbm.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-163) · [Адаптер LMX: db.lm2:727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-727) · [apr_sdbm.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-168) · [Адаптер LMX: db.lm2:727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-727)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_9d0f48b2143b074c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

<a id="purpose-write"></a>
## Запись и удаление

Запись связывает ключ со значением, удаление снимает эту связь. Локальные DBM-хранилища и сетевой memcache используют собственные дескрипторы и коды результата.

| Аргументы | Назначение и использование |
| --- | --- |
| `mc`, `dbm`, `db` | Дескриптор DBM/SDBM либо клиент и сервер memcache. Его получают при открытии хранилища или создании клиента. |
| `key`, `data_size` | Ключ выбирает запись; значение передаётся или возвращается отдельно. DBM datum хранит адрес и длину, memcache использует отдельный размер данных. |
| `baton` | Пул задаёт время жизни выделенных объектов, baton/cntxt передаёт пользовательское состояние обработчикам. |
| `timeout`, `flags` | Имя и тип хранилища, режим открытия и права доступа. Для memcache timeout/ttl задают срок хранения или время жизни соединений по конкретному вызову. |

- [`db\dbm_delete`](../../docs/core_catalog/bindings/db.lm2#L265)

  Удаление значения record dbm по ключу Удаление несуществующей record не является ошибкой.

  **Форма вызова [`apr_dbm_delete`](../../docs/core_catalog/bindings/db.lm2#L265):**

  ```lm2
  db\apr_util\dbm_delete(input_dbm input_key)
  ```

  <a id="worked-capi_24b7bb54c796a78b"></a>
  **Пример на LMX · `apr_dbm_delete`**

  Вызовем `dbm_delete` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  db\apr_util\apr_status_t: observed := db\apr_util\dbm_delete(dbm key)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [apr_dbm.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-232)

  Источник: [apr_dbm.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-138) · [Адаптер LMX: db.lm2:257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-257) · [apr_dbm.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-144) · [Адаптер LMX: db.lm2:257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-257)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_24b7bb54c796a78b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_delete`](../../docs/core_catalog/bindings/db.lm2#L452)

  Удаляет ключ с сервера

  **Форма вызова [`apr_memcache_delete`](../../docs/core_catalog/bindings/db.lm2#L452):**

  ```lm2
  db\apr_util\memcache_delete(input_mc input_key input_timeout)
  ```

  **Реализация C:** [apr_memcache.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-889)

  Источник: [apr_memcache.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-333) · [Адаптер LMX: db.lm2:442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-442) · [apr_memcache.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-339) · [Адаптер LMX: db.lm2:442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-442)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_7da03f3e2e1c21e3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_set`](../../docs/core_catalog/bindings/db.lm2#L514)

  Устанавливает значение по ключу на сервере

  **Форма вызова [`apr_memcache_set`](../../docs/core_catalog/bindings/db.lm2#L514):**

  ```lm2
  db\apr_util\memcache_set(input_mc input_key input_baton input_data_size input_timeout input_flags)
  ```

  **Реализация C:** [apr_memcache.c:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-691)

  Источник: [apr_memcache.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-282) · [Адаптер LMX: db.lm2:474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-474) · [apr_memcache.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-291) · [Адаптер LMX: db.lm2:474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-474)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_7c4ba6470f4f3f72).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sdbm_delete`](../../docs/core_catalog/bindings/db.lm2#L706)

  Удаление значения record sdbm по ключу Удаление несуществующей record не является ошибкой.

  **Форма вызова [`apr_sdbm_delete`](../../docs/core_catalog/bindings/db.lm2#L706):**

  ```lm2
  db\apr_util\sdbm_delete(input_db input_key)
  ```

  **Реализация C:** [sdbm.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=ru#line-218)

  Источник: [apr_sdbm.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-143) · [Адаптер LMX: db.lm2:698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-698) · [apr_sdbm.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-149) · [Адаптер LMX: db.lm2:698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-698)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_51e17f8493138e3d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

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

- [`db\dbm_close`](../../docs/core_catalog/bindings/db.lm2#L840)

  Закройте файл dbm, ранее открытый apr_dbm_open.

  **Форма вызова [`apr_dbm_close`](../../docs/core_catalog/bindings/db.lm2#L840):**

  ```lm2
  db\apr_util\dbm_close(input_dbm)
  ```

  **Реализация C:** [apr_dbm.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-215)

  Источник: [apr_dbm.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-115) · [Адаптер LMX: db.lm2:835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-835) · [apr_dbm.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-119) · [Адаптер LMX: db.lm2:835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-835)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_7026fee57f8e0ae9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\dbm_exists`](../../docs/core_catalog/bindings/db.lm2#L277)

  Поиск ключа в базе данных

  **Форма вызова [`apr_dbm_exists`](../../docs/core_catalog/bindings/db.lm2#L277):**

  ```lm2
  db\apr_util\dbm_exists(input_dbm input_key)
  ```

  **Реализация C:** [apr_dbm.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-237)

  Источник: [apr_dbm.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-146) · [Адаптер LMX: db.lm2:269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-269) · [apr_dbm.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-151) · [Адаптер LMX: db.lm2:269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-269)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_edb335f19c671368).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\dbm_freedatum`](../../docs/core_catalog/bindings/db.lm2#L253)

  Заранее выбросьте всю memory, связанную с apr_datum_t.

  **Форма вызова [`apr_dbm_freedatum`](../../docs/core_catalog/bindings/db.lm2#L253):**

  ```lm2
  db\apr_util\dbm_freedatum(input_dbm input_data)
  ```

  **Реализация C:** [apr_dbm.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-252)

  Источник: [apr_dbm.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-167) · [Адаптер LMX: db.lm2:246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-246) · [apr_dbm.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-172) · [Адаптер LMX: db.lm2:246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-246)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_606fbf4113556aaa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\dbm_open`](../../docs/core_catalog/bindings/db.lm2#L781)

  Откройте файл dbm по имени файла. Имя dbm может не быть настоящим именем файла, так как многие пакеты dbm добавляют суффиксы для отдельных файлов данных и индексных файлов.

  **Форма вызова [`apr_dbm_open`](../../docs/core_catalog/bindings/db.lm2#L781):**

  ```lm2
  db\apr_util\dbm_open(input_dbm input_name input_mode input_perm input_cntxt)
  ```

  **Реализация C:** [apr_dbm.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-208)

  Источник: [apr_dbm.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-95) · [Адаптер LMX: db.lm2:764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-764) · [apr_dbm.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-111) · [Адаптер LMX: db.lm2:764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-764)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_fdf570a0e1102c99).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\dbm_open_ex`](../../docs/core_catalog/bindings/db.lm2#L807)

  Откройте файл dbm по имени файла и type DBM. Имя dbm может не быть настоящим именем файла, так как многие пакеты dbm добавляют суффиксы для отдельных файлов данных и индексных файлов. В apr-util 0.9 и 1.x type arg был нечувствителен к регистру. Это было крайне неэффективно, и начиная с 2.x имя базы данных должно быть указано в правильном регистре (нижний регистр для всех связанных поставщиков).

  **Форма вызова [`apr_dbm_open_ex`](../../docs/core_catalog/bindings/db.lm2#L807):**

  ```lm2
  db\apr_util\dbm_open_ex(input_dbm input_type input_name input_mode input_perm input_cntxt)
  ```

  **Реализация C:** [apr_dbm.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-193)

  Источник: [apr_dbm.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-61) · [Адаптер LMX: db.lm2:786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-786) · [apr_dbm.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-89) · [Адаптер LMX: db.lm2:786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-786)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_44e6098ad66969fb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\dbm_store`](../../docs/core_catalog/bindings/db.lm2#L291)

  Сохранение значения record dbm по ключу

  **Форма вызова [`apr_dbm_store`](../../docs/core_catalog/bindings/db.lm2#L291):**

  ```lm2
  db\apr_util\dbm_store(input_dbm input_key input_value)
  ```

  **Реализация C:** [apr_dbm.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=ru#line-226)

  Источник: [apr_dbm.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-129) · [Адаптер LMX: db.lm2:282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-282) · [apr_dbm.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=ru#line-135) · [Адаптер LMX: db.lm2:282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-282)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_759a2985990f25c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_add`](../../docs/core_catalog/bindings/db.lm2#L491)

  Добавляет значение по ключу на сервере

  **Результат:** APR_SUCCESS, если ключ был добавлен, APR_EEXIST, если ключ уже существует на сервере.

  **Форма вызова [`apr_memcache_add`](../../docs/core_catalog/bindings/db.lm2#L491):**

  ```lm2
  db\apr_util\memcache_add(input_mc input_key input_baton input_data_size input_timeout input_flags)
  ```

  **Реализация C:** [apr_memcache.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-706)

  Источник: [apr_memcache.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-298) · [Адаптер LMX: db.lm2:474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-474) · [apr_memcache.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-309) · [Адаптер LMX: db.lm2:474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-474)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_95b2ceac299340d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_add_server`](../../docs/core_catalog/bindings/db.lm2#L546)

  Добавляет сервер к клиентскому object. Добавление серверов не является thread-safe и должно выполняться один раз при запуске.

  **Форма вызова [`apr_memcache_add_server`](../../docs/core_catalog/bindings/db.lm2#L546):**

  ```lm2
  db\apr_util\memcache_add_server(input_mc input_server)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: изменение серверов после запуска может привести к тому, что ключи перейдут на другие серверы.

  </details>

  **Реализация C:** [apr_memcache.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-132)

  Источник: [apr_memcache.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-164) · [Адаптер LMX: db.lm2:538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-538) · [apr_memcache.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-172) · [Адаптер LMX: db.lm2:538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-538)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_92aa75cf9e6612c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_create`](../../docs/core_catalog/bindings/db.lm2#L601)

  Создает новый клиентский object memcached.

  **Форма вызова [`apr_memcache_create`](../../docs/core_catalog/bindings/db.lm2#L601):**

  ```lm2
  db\apr_util\memcache_create(input_p input_max_servers input_flags input_mc)
  ```

  **Реализация C:** [apr_memcache.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-448)

  Источник: [apr_memcache.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-225) · [Адаптер LMX: db.lm2:589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-589) · [apr_memcache.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-232) · [Адаптер LMX: db.lm2:589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-589)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_64982c7826ce7213).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_decr`](../../docs/core_catalog/bindings/db.lm2#L405)

  Уменьшает значение

  **Форма вызова [`apr_memcache_decr`](../../docs/core_catalog/bindings/db.lm2#L405):**

  ```lm2
  db\apr_util\memcache_decr(input_mc input_key input_n input_new_value)
  ```

  **Реализация C:** [apr_memcache.c:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-1043)

  Источник: [apr_memcache.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-355) · [Адаптер LMX: db.lm2:393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-393) · [apr_memcache.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-362) · [Адаптер LMX: db.lm2:393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-393)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_603189dd797aa704).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_disable_server`](../../docs/core_catalog/bindings/db.lm2#L527)

  Отключить сервер

  **Форма вызова [`apr_memcache_disable_server`](../../docs/core_catalog/bindings/db.lm2#L527):**

  ```lm2
  db\apr_util\memcache_disable_server(input_mc input_ms)
  ```

  **Реализация C:** [apr_memcache.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-283)

  Источник: [apr_memcache.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-196) · [Адаптер LMX: db.lm2:519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-519) · [apr_memcache.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-201) · [Адаптер LMX: db.lm2:519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-519)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_77abd9a50fb77688).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_enable_server`](../../docs/core_catalog/bindings/db.lm2#L534)

  Позволяет снова использовать сервер

  **Форма вызова [`apr_memcache_enable_server`](../../docs/core_catalog/bindings/db.lm2#L534):**

  ```lm2
  db\apr_util\memcache_enable_server(input_mc input_ms)
  ```

  **Реализация C:** [apr_memcache.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-271)

  Источник: [apr_memcache.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-187) · [Адаптер LMX: db.lm2:519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-519) · [apr_memcache.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-192) · [Адаптер LMX: db.lm2:519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-519)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_29c17075638c577f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_hash`](../../docs/core_catalog/bindings/db.lm2#L469)

  Создает хэш crc32, используемый для разделения ключей между серверами. Хэш crc32 несовместим со старыми клиентами memcached.

  **Результат:** crc32 хеш данных

  **Форма вызова [`apr_memcache_hash`](../../docs/core_catalog/bindings/db.lm2#L469):**

  ```lm2
  db\apr_util\memcache_hash(input_mc input_data input_data_len)
  ```

  <a id="worked-capi_8c3eacb21d55add6"></a>
  **Пример на LMX · `apr_memcache_hash`**

  Соберём входные данные для `memcache_hash` в одном описании метода.

  ```lm2
  ReadMemcacheHash:
      @db\apr_util\apr_memcache_t: mc
      const: @char: data
      const: db\apr_util\apr_size_t: data_len
      return: db\apr_util\apr_uint32_t
      run:
          return: db\apr_util\memcache_hash(mc data data_len)
  ```

  При вызове `run` получим значение типа `apr_uint32_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [apr_memcache.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-566)

  Источник: [apr_memcache.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-121) · [Адаптер LMX: db.lm2:457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-457) · [apr_memcache.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-129) · [Адаптер LMX: db.lm2:457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-457)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_8c3eacb21d55add6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_hash_crc32`](../../docs/core_catalog/bindings/db.lm2#L216)

  Чистый хеш CRC32. Используется некоторыми клиентами.

  **Форма вызова [`apr_memcache_hash_crc32`](../../docs/core_catalog/bindings/db.lm2#L216):**

  ```lm2
  db\apr_util\memcache_hash_crc32(input_baton input_data input_data_len)
  ```

  **Реализация C:** [apr_memcache.c:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-542)

  Источник: [apr_memcache.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-133) · [Адаптер LMX: db.lm2:205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-205) · [apr_memcache.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-136) · [Адаптер LMX: db.lm2:205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-205)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_794037e333283ba7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_hash_default`](../../docs/core_catalog/bindings/db.lm2#L225)

  хэш, совместимый со стандартным клиентом Perl.

  **Форма вызова [`apr_memcache_hash_default`](../../docs/core_catalog/bindings/db.lm2#L225):**

  ```lm2
  db\apr_util\memcache_hash_default(input_baton input_data input_data_len)
  ```

  **Реализация C:** [apr_memcache.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-556)

  Источник: [apr_memcache.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-140) · [Адаптер LMX: db.lm2:205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-205) · [apr_memcache.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-143) · [Адаптер LMX: db.lm2:205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-205)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_f9653edc442fba7e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_incr`](../../docs/core_catalog/bindings/db.lm2#L421)

  Увеличивает значение

  **Форма вызова [`apr_memcache_incr`](../../docs/core_catalog/bindings/db.lm2#L421):**

  ```lm2
  db\apr_util\memcache_incr(input_mc input_key input_n input_nv)
  ```

  **Реализация C:** [apr_memcache.c:1028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-1028)

  Источник: [apr_memcache.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-343) · [Адаптер LMX: db.lm2:409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-409) · [apr_memcache.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-350) · [Адаптер LMX: db.lm2:409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-409)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_85cb906e34078fa8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_replace`](../../docs/core_catalog/bindings/db.lm2#L503)

  Заменяет значение по ключу на сервере

  **Результат:** APR_SUCCESS, если ключ был добавлен, APR_EEXIST, если ключ не существовал на сервере.

  **Форма вызова [`apr_memcache_replace`](../../docs/core_catalog/bindings/db.lm2#L503):**

  ```lm2
  db\apr_util\memcache_replace(input_mc input_key input_baton input_data_size input_timeout input_flags)
  ```

  **Реализация C:** [apr_memcache.c:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-721)

  Источник: [apr_memcache.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-316) · [Адаптер LMX: db.lm2:474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-474) · [apr_memcache.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-327) · [Адаптер LMX: db.lm2:474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-474)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_72ee629275c2064b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_server_create`](../../docs/core_catalog/bindings/db.lm2#L623)

  Создает новый object сервера. min, smax и max используются только при APR_HAS_THREADS.

  **Форма вызова [`apr_memcache_server_create`](../../docs/core_catalog/bindings/db.lm2#L623):**

  ```lm2
  db\apr_util\memcache_server_create(input_p input_host input_port input_min input_smax input_max input_ttl input_ns)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: apr_reslist_create

  </details>

  **Реализация C:** [apr_memcache.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-399)

  Источник: [apr_memcache.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-204) · [Адаптер LMX: db.lm2:606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-606) · [apr_memcache.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-217) · [Адаптер LMX: db.lm2:606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-606)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_6b395613eb883ed7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_stats`](../../docs/core_catalog/bindings/db.lm2#L359)

  Запросить сервер для получения статистики

  **Форма вызова [`apr_memcache_stats`](../../docs/core_catalog/bindings/db.lm2#L359):**

  ```lm2
  db\apr_util\memcache_stats(input_ms input_p input_stats)
  ```

  **Реализация C:** [apr_memcache.c:1687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-1687)

  Источник: [apr_memcache.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-427) · [Адаптер LMX: db.lm2:349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-349) · [apr_memcache.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-433) · [Адаптер LMX: db.lm2:349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-349)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_8980fbd56ecd6fa2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\memcache_version`](../../docs/core_catalog/bindings/db.lm2#L374)

  Запросить версию сервера

  **Форма вызова [`apr_memcache_version`](../../docs/core_catalog/bindings/db.lm2#L374):**

  ```lm2
  db\apr_util\memcache_version(input_ms input_p input_baton)
  ```

  **Реализация C:** [apr_memcache.c:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=ru#line-1059)

  Источник: [apr_memcache.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-367) · [Адаптер LMX: db.lm2:364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-364) · [apr_memcache.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=ru#line-374) · [Адаптер LMX: db.lm2:364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-364)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_04c4c2555bbefdf2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sdbm_close`](../../docs/core_catalog/bindings/db.lm2#L851)

  Закройте файл sdbm, ранее открытый apr_sdbm_open.

  **Форма вызова [`apr_sdbm_close`](../../docs/core_catalog/bindings/db.lm2#L851):**

  ```lm2
  db\apr_util\sdbm_close(input_db)
  ```

  **Реализация C:** [sdbm.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=ru#line-181)

  Источник: [apr_sdbm.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-90) · [Адаптер LMX: db.lm2:845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-845) · [apr_sdbm.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-94) · [Адаптер LMX: db.lm2:845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-845)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_b3631c9a235488a1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sdbm_lock`](../../docs/core_catalog/bindings/db.lm2#L722)

  lock базы данных sdbm для одновременного выполнения нескольких операций. Вызовы apr_sdbm_lock могут быть вложенными. Все function apr_sdbm выполняют неявную lock. Поскольку lock APR_FLOCK_SHARED нельзя перенести переносимо на lock APR_FLOCK_EXCLUSIVE, вызовы apr_sdbm_store и apr_sdbm_delete завершатся неудачно, если lock APR_FLOCK_SHARED удерживается. Вызов apr_sdbm_lock требует, чтобы база данных была открыта со значением режима APR_SHARELOCK.

  **Форма вызова [`apr_sdbm_lock`](../../docs/core_catalog/bindings/db.lm2#L722):**

  ```lm2
  db\apr_util\sdbm_lock(input_db input_type)
  ```

  **Реализация C:** [sdbm_lock.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm_lock.c&lang=ru#line-25)

  Источник: [apr_sdbm.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-96) · [Адаптер LMX: db.lm2:711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-711) · [apr_sdbm.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-111) · [Адаптер LMX: db.lm2:711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-711)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_1a689573b3ef2860).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sdbm_open`](../../docs/core_catalog/bindings/db.lm2#L830)

  Откройте базу данных sdbm по имени файла. Имя sdbm не является настоящим именем файла, поскольку sdbm добавляет суффиксы для отдельных файлов данных и индексных файлов.

  **Форма вызова [`apr_sdbm_open`](../../docs/core_catalog/bindings/db.lm2#L830):**

  ```lm2
  db\apr_util\sdbm_open(input_db input_name input_mode input_perms input_p)
  ```

  **Реализация C:** [sdbm.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=ru#line-171)

  Источник: [apr_sdbm.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-68) · [Адаптер LMX: db.lm2:812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-812) · [apr_sdbm.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-86) · [Адаптер LMX: db.lm2:812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-812)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_6bb49cc1a685f934).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sdbm_rdonly`](../../docs/core_catalog/bindings/db.lm2#L867)

  Возвращает true, если база данных sdbm открыта для доступа read-only.

  **Форма вызова [`apr_sdbm_rdonly`](../../docs/core_catalog/bindings/db.lm2#L867):**

  ```lm2
  db\apr_util\sdbm_rdonly(input_db)
  ```

  **Реализация C:** [sdbm.c:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=ru#line-577)

  Источник: [apr_sdbm.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-170) · [Адаптер LMX: db.lm2:861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-861) · [apr_sdbm.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-174) · [Адаптер LMX: db.lm2:861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-861)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_abf2b51056f12322).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sdbm_store`](../../docs/core_catalog/bindings/db.lm2#L693)

  Сохраните значение record sdbm по ключу

  **Форма вызова [`apr_sdbm_store`](../../docs/core_catalog/bindings/db.lm2#L693):**

  ```lm2
  db\apr_util\sdbm_store(input_db input_key input_value input_opt)
  ```

  **Реализация C:** [sdbm.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=ru#line-244)

  Источник: [apr_sdbm.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-129) · [Адаптер LMX: db.lm2:681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-681) · [apr_sdbm.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-140) · [Адаптер LMX: db.lm2:681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-681)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_eef53e8a725c1929).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sdbm_unlock`](../../docs/core_catalog/bindings/db.lm2#L857)

  Снимите lock sdbm, ранее полученную apr_sdbm_lock.

  **Форма вызова [`apr_sdbm_unlock`](../../docs/core_catalog/bindings/db.lm2#L857):**

  ```lm2
  db\apr_util\sdbm_unlock(input_db)
  ```

  **Реализация C:** [sdbm_lock.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm_lock.c&lang=ru#line-71)

  Источник: [apr_sdbm.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-113) · [Адаптер LMX: db.lm2:845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-845) · [apr_sdbm.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=ru#line-117) · [Адаптер LMX: db.lm2:845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-845)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_a72d9ada74410c64).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

[Все группы операторов](../operators.ru.md)
