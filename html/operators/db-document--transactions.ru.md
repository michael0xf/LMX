# Сессии, транзакции и гарантии

Сессии, транзакции и гарантии — библиотека MongoDB C Driver.

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\document`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| MongoDB C Driver | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L956) | Построение BSON-документов и клиентский API MongoDB. |

<a id="purpose-transactions"></a>
## Сессии, транзакции и гарантии

Сессия связывает команды и транзакции. Read concern определяет требования к читаемым данным, write concern — к подтверждению записи, read preference — выбор узла для чтения.

### Сессии и ход транзакции

| Аргументы | Назначение и использование |
| --- | --- |
| `session`, `client`, `client_session` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error`, `reply` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `opts` | Объект настроек сессии/транзакции или требований к чтению и записи. Его заполняют перед запуском транзакции либо подключают к клиенту/базе. |
| `timestamp`, `increment`, `cluster_time`, `cb`, `ctx` | Логическое время, режим причинной согласованности или snapshot и предел commit в миллисекундах. cb получает callback-контекст ctx при выполнении транзакции. |

- [`db\document\mongoc_client_session_abort_transaction`](../../docs/core_catalog/bindings/db.lm2#L4906)

  **Форма вызова [`mongoc_client_session_abort_transaction`](../../docs/core_catalog/bindings/db.lm2#L4906):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_abort_transaction(input_session input_error)
  ```

  **Реализация C:** [mongoc-client-session.c:1329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-1329)

  Источник: [mongoc-client-session.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-170) · [Адаптер LMX: db.lm2:4897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4897) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [Адаптер LMX: db.lm2:4897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4897)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b1968cdfa796bc0c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_session_advance_cluster_time`](../../docs/core_catalog/bindings/db.lm2#L4936)

  **Форма вызова [`mongoc_client_session_advance_cluster_time`](../../docs/core_catalog/bindings/db.lm2#L4936):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_advance_cluster_time(input_session input_cluster_time)
  ```

  **Реализация C:** [mongoc-client-session.c:886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-886)

  Источник: [mongoc-client-session.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-128) · [Адаптер LMX: db.lm2:4928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4928) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: db.lm2:4928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4928)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2188314b631db7ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_session_advance_operation_time`](../../docs/core_catalog/bindings/db.lm2#L4965)

  **Форма вызова [`mongoc_client_session_advance_operation_time`](../../docs/core_catalog/bindings/db.lm2#L4965):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_advance_operation_time(input_session input_timestamp input_increment)
  ```

  **Реализация C:** [mongoc-client-session.c:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-920)

  Источник: [mongoc-client-session.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-145) · [Адаптер LMX: db.lm2:4957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4957) · [mongoc-client-session-private.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session-private.h&lang=ru#line-75) · [Адаптер LMX: db.lm2:4957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4957)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_eca3d66704460014).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_session_append`](../../docs/core_catalog/bindings/db.lm2#L1927)

  **Форма вызова [`mongoc_client_session_append`](../../docs/core_catalog/bindings/db.lm2#L1927):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_append(input_client_session input_opts input_error)
  ```

  **Реализация C:** [mongoc-client-session.c:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-1654)

  Источник: [mongoc-client-session.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-173) · [Адаптер LMX: db.lm2:1914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1914) · [mongoc-client-session-private.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session-private.h&lang=ru#line-75) · [Адаптер LMX: db.lm2:1914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1914)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b9eff5b503de5f0e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_session_commit_transaction`](../../docs/core_catalog/bindings/db.lm2#L4923)

  **Форма вызова [`mongoc_client_session_commit_transaction`](../../docs/core_catalog/bindings/db.lm2#L4923):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_commit_transaction(input_session input_reply input_error)
  ```

  **Реализация C:** [mongoc-client-session.c:1256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-1256)

  Источник: [mongoc-client-session.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-167) · [Адаптер LMX: db.lm2:4911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4911) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [Адаптер LMX: db.lm2:4911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4911)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_55808d8d51544a8e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_session_destroy`](../../docs/core_catalog/bindings/db.lm2#L12407)

  **Форма вызова [`mongoc_client_session_destroy`](../../docs/core_catalog/bindings/db.lm2#L12407):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_destroy(input_session)
  ```

  **Реализация C:** [mongoc-client-session.c:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-1672)

  Источник: [mongoc-client-session.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-182) · [Адаптер LMX: db.lm2:12402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12402) · [mongoc-client-session-private.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session-private.h&lang=ru#line-75) · [Адаптер LMX: db.lm2:12402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12402)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5354b988410e5a97).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_session_get_client`](../../docs/core_catalog/bindings/db.lm2#L10987)

  **Форма вызова [`mongoc_client_session_get_client`](../../docs/core_catalog/bindings/db.lm2#L10987):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_get_client(input_session)
  ```

  **Реализация C:** [mongoc-client-session.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-812)

  Источник: [mongoc-client-session.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-116) · [Адаптер LMX: db.lm2:10981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10981) · [mongoc-client-session-private.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session-private.h&lang=ru#line-75) · [Адаптер LMX: db.lm2:10981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10981)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b23552013be4b0fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_session_get_cluster_time`](../../docs/core_catalog/bindings/db.lm2#L10961)

  **Форма вызова [`mongoc_client_session_get_cluster_time`](../../docs/core_catalog/bindings/db.lm2#L10961):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_get_cluster_time(input_session)
  ```

  **Реализация C:** [mongoc-client-session.c:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-838)

  Источник: [mongoc-client-session.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-125) · [Адаптер LMX: db.lm2:10955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10955) · [mongoc-client-session-private.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session-private.h&lang=ru#line-75) · [Адаптер LMX: db.lm2:10955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10955)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_63cc8ad046424c50).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_session_get_dirty`](../../docs/core_catalog/bindings/db.lm2#L12398)

  **Форма вызова [`mongoc_client_session_get_dirty`](../../docs/core_catalog/bindings/db.lm2#L12398):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_get_dirty(input_session)
  ```

  <a id="worked-capi_27f3286ddb63bf91"></a>
  **Пример на LMX · `mongoc_client_session_get_dirty`**

  Сохраним ответ `mongoc_client_session_get_dirty` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := db\document\mongo_c_driver\mongoc_client_session_get_dirty(session)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [mongoc-client-session.c:1748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-1748)

  Источник: [mongoc-client-session.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-185) · [Адаптер LMX: db.lm2:12392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12392) · [mongoc-client-session-private.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session-private.h&lang=ru#line-75) · [Адаптер LMX: db.lm2:12392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12392)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_27f3286ddb63bf91).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_session_get_lsid`](../../docs/core_catalog/bindings/db.lm2#L10967)

  **Форма вызова [`mongoc_client_session_get_lsid`](../../docs/core_catalog/bindings/db.lm2#L10967):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_get_lsid(input_session)
  ```

  **Реализация C:** [mongoc-client-session.c:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-830)

  Источник: [mongoc-client-session.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-122) · [Адаптер LMX: db.lm2:10955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10955) · [mongoc-client-session-private.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session-private.h&lang=ru#line-75) · [Адаптер LMX: db.lm2:10955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10955)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a82adc46dfda5f3c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_session_get_operation_time`](../../docs/core_catalog/bindings/db.lm2#L1940)

  **Форма вызова [`mongoc_client_session_get_operation_time`](../../docs/core_catalog/bindings/db.lm2#L1940):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_get_operation_time(input_session input_timestamp input_increment)
  ```

  **Реализация C:** [mongoc-client-session.c:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-907)

  Источник: [mongoc-client-session.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-131) · [Адаптер LMX: db.lm2:1932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1932) · [mongoc-client-session-private.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session-private.h&lang=ru#line-75) · [Адаптер LMX: db.lm2:1932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1932)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7199bacefd2517dc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_session_get_opts`](../../docs/core_catalog/bindings/db.lm2#L10977)

  **Форма вызова [`mongoc_client_session_get_opts`](../../docs/core_catalog/bindings/db.lm2#L10977):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_get_opts(input_session)
  ```

  **Реализация C:** [mongoc-client-session.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-821)

  Источник: [mongoc-client-session.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-119) · [Адаптер LMX: db.lm2:10971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10971) · [mongoc-client-session-private.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session-private.h&lang=ru#line-75) · [Адаптер LMX: db.lm2:10971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10971)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f8023833b3af5a1f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_session_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L11007)

  **Форма вызова [`mongoc_client_session_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L11007):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_get_server_id(input_session)
  ```

  **Реализация C:** [mongoc-client-session.c:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-850)

  Источник: [mongoc-client-session.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-142) · [Адаптер LMX: db.lm2:11001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11001) · [mongoc-client-session-private.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session-private.h&lang=ru#line-75) · [Адаптер LMX: db.lm2:11001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11001)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_770ccad23d94fe0f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_session_get_snapshot_time`](../../docs/core_catalog/bindings/db.lm2#L1957)

  **Форма вызова [`mongoc_client_session_get_snapshot_time`](../../docs/core_catalog/bindings/db.lm2#L1957):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_get_snapshot_time(input_session input_timestamp input_increment input_error)
  ```

  **Реализация C:** [mongoc-client-session.c:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-858)

  Источник: [mongoc-client-session.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-136) · [Адаптер LMX: db.lm2:1945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1945) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [Адаптер LMX: db.lm2:1945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1945)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0d809d0dcbf3edc5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_session_in_transaction`](../../docs/core_catalog/bindings/db.lm2#L10951)

  **Форма вызова [`mongoc_client_session_in_transaction`](../../docs/core_catalog/bindings/db.lm2#L10951):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_in_transaction(input_session)
  ```

  **Реализация C:** [mongoc-client-session.c:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-1215)

  Источник: [mongoc-client-session.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-161) · [Адаптер LMX: db.lm2:10945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10945) · [mongoc-client-session-private.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session-private.h&lang=ru#line-75) · [Адаптер LMX: db.lm2:10945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10945)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3e50b925a7ab0e3a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_session_start_transaction`](../../docs/core_catalog/bindings/db.lm2#L4952)

  **Форма вызова [`mongoc_client_session_start_transaction`](../../docs/core_catalog/bindings/db.lm2#L4952):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_start_transaction(input_session input_opts input_error)
  ```

  **Реализация C:** [mongoc-client-session.c:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-1129)

  Источник: [mongoc-client-session.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-156) · [Адаптер LMX: db.lm2:4941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4941) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [Адаптер LMX: db.lm2:4941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4941)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fae81350b8cc960c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_session_with_transaction`](../../docs/core_catalog/bindings/db.lm2#L4892)

  **Форма вызова [`mongoc_client_session_with_transaction`](../../docs/core_catalog/bindings/db.lm2#L4892):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_with_transaction(input_session input_cb input_opts input_ctx input_reply input_error)
  ```

  **Реализация C:** [mongoc-client-session.c:968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-968)

  Источник: [mongoc-client-session.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-148) · [Адаптер LMX: db.lm2:4873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4873) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [Адаптер LMX: db.lm2:4873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4873)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f5bfbd039c9d5efe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_start_session`](../../docs/core_catalog/bindings/db.lm2#L5380)

  --------------------------------------------------------------------------

  **Результат:** Недавно выделенный mongoc_client_session_t.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_client_start_session`](../../docs/core_catalog/bindings/db.lm2#L5380):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_start_session(input_client input_opts input_error)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_client_start_session --

  Создаёт structure для обмена данными в session через @client.

  Когда caller завершит работу с этой structure, её следует освободить
  с помощью mongoc_client_session_destroy().

  </details>

  **Реализация C:** [mongoc-client.c:1281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1281)

  Источник: [mongoc-client.c:1261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1261) · [mongoc-client.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-179) · [Адаптер LMX: db.lm2:5366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5366)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_adfef45c9dc3446b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Параметры сессии и транзакции

| Аргументы | Назначение и использование |
| --- | --- |
| `session` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `opts`, `txn_opts`, `read_concern`, `read_prefs`, `write_concern` | Объект настроек сессии/транзакции или требований к чтению и записи. Его заполняют перед запуском транзакции либо подключают к клиенту/базе. |
| `timestamp`, `increment`, `causal_consistency`, `snapshot`, `max_commit_time_ms` | Логическое время, режим причинной согласованности или snapshot и предел commit в миллисекундах. cb получает callback-контекст ctx при выполнении транзакции. |

- [`db\document\mongoc_session_opts_clone`](../../docs/core_catalog/bindings/db.lm2#L11579)

  **Форма вызова [`mongoc_session_opts_clone`](../../docs/core_catalog/bindings/db.lm2#L11579):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_clone(input_opts)
  ```

  **Реализация C:** [mongoc-client-session.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-529)

  Источник: [mongoc-client-session.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-110) · [Адаптер LMX: db.lm2:11574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11574)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_30ef49d36847939f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_session_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12783)

  **Форма вызова [`mongoc_session_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12783):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_destroy(input_opts)
  ```

  **Реализация C:** [mongoc-client-session.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-545)

  Источник: [mongoc-client-session.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-113) · [Адаптер LMX: db.lm2:12779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12779)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f0025c40aa2abc4d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_session_opts_get_causal_consistency`](../../docs/core_catalog/bindings/db.lm2#L11556)

  **Форма вызова [`mongoc_session_opts_get_causal_consistency`](../../docs/core_catalog/bindings/db.lm2#L11556):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_get_causal_consistency(input_opts)
  ```

  **Реализация C:** [mongoc-client-session.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-380)

  Источник: [mongoc-client-session.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-86) · [Адаптер LMX: db.lm2:11551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11551)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e841d426c228b1a7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_session_opts_get_default_transaction_opts`](../../docs/core_catalog/bindings/db.lm2#L11570)

  **Форма вызова [`mongoc_session_opts_get_default_transaction_opts`](../../docs/core_catalog/bindings/db.lm2#L11570):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_get_default_transaction_opts(input_opts)
  ```

  **Реализация C:** [mongoc-client-session.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-492)

  Источник: [mongoc-client-session.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-104) · [Адаптер LMX: db.lm2:11565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11565)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1733bcd4872a71de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_session_opts_get_snapshot`](../../docs/core_catalog/bindings/db.lm2#L11561)

  **Форма вызова [`mongoc_session_opts_get_snapshot`](../../docs/core_catalog/bindings/db.lm2#L11561):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_get_snapshot(input_opts)
  ```

  <a id="worked-capi_9f3326b44fc5f719"></a>
  **Пример на LMX · `mongoc_session_opts_get_snapshot`**

  Сохраним ответ `mongoc_session_opts_get_snapshot` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := db\document\mongo_c_driver\mongoc_session_opts_get_snapshot(opts)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [mongoc-client-session.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-396)

  Источник: [mongoc-client-session.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-92) · [Адаптер LMX: db.lm2:11551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11551)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9f3326b44fc5f719).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_session_opts_get_snapshot_time`](../../docs/core_catalog/bindings/db.lm2#L2075)

  **Форма вызова [`mongoc_session_opts_get_snapshot_time`](../../docs/core_catalog/bindings/db.lm2#L2075):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_get_snapshot_time(input_opts input_timestamp input_increment)
  ```

  **Реализация C:** [mongoc-client-session.c:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-444)

  Источник: [mongoc-client-session.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-98) · [Адаптер LMX: db.lm2:2067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2067)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_092b8b6c6fe5af8d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_session_opts_get_transaction_opts`](../../docs/core_catalog/bindings/db.lm2#L10997)

  **Форма вызова [`mongoc_session_opts_get_transaction_opts`](../../docs/core_catalog/bindings/db.lm2#L10997):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_get_transaction_opts(input_session)
  ```

  **Реализация C:** [mongoc-client-session.c:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-503)

  Источник: [mongoc-client-session.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-107) · [Адаптер LMX: db.lm2:10991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10991) · [mongoc-client-session-private.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session-private.h&lang=ru#line-75) · [Адаптер LMX: db.lm2:10991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10991)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f5863d54332a10b8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_session_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9795)

  **Форма вызова [`mongoc_session_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9795):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_new()
  ```

  **Реализация C:** [mongoc-client-session.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-463)

  Источник: [mongoc-client-session.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-80) · [Адаптер LMX: db.lm2:9790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9790)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1356b091817fcee0).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_session_opts_set_causal_consistency`](../../docs/core_catalog/bindings/db.lm2#L7226)

  **Форма вызова [`mongoc_session_opts_set_causal_consistency`](../../docs/core_catalog/bindings/db.lm2#L7226):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_set_causal_consistency(input_opts input_causal_consistency)
  ```

  **Реализация C:** [mongoc-client-session.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-406)

  Источник: [mongoc-client-session.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-83) · [Адаптер LMX: db.lm2:7220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7220)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ab10b9f234e6a2ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_session_opts_set_default_transaction_opts`](../../docs/core_catalog/bindings/db.lm2#L7247)

  **Форма вызова [`mongoc_session_opts_set_default_transaction_opts`](../../docs/core_catalog/bindings/db.lm2#L7247):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_set_default_transaction_opts(input_opts input_txn_opts)
  ```

  **Реализация C:** [mongoc-client-session.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-474)

  Источник: [mongoc-client-session.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-101) · [Адаптер LMX: db.lm2:7241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7241)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d151fae7db23f3e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_session_opts_set_snapshot`](../../docs/core_catalog/bindings/db.lm2#L7236)

  **Форма вызова [`mongoc_session_opts_set_snapshot`](../../docs/core_catalog/bindings/db.lm2#L7236):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_set_snapshot(input_opts input_snapshot)
  ```

  **Реализация C:** [mongoc-client-session.c:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-418)

  Источник: [mongoc-client-session.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-89) · [Адаптер LMX: db.lm2:7230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7230)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0ed96e91b1dca508).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_session_opts_set_snapshot_time`](../../docs/core_catalog/bindings/db.lm2#L7259)

  **Форма вызова [`mongoc_session_opts_set_snapshot_time`](../../docs/core_catalog/bindings/db.lm2#L7259):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_set_snapshot_time(input_opts input_timestamp input_increment)
  ```

  **Реализация C:** [mongoc-client-session.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-430)

  Источник: [mongoc-client-session.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-95) · [Адаптер LMX: db.lm2:7252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7252)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_dbc64c4fc3b616a4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_transaction_opts_clone`](../../docs/core_catalog/bindings/db.lm2#L11703)

  **Форма вызова [`mongoc_transaction_opts_clone`](../../docs/core_catalog/bindings/db.lm2#L11703):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_clone(input_opts)
  ```

  **Реализация C:** [mongoc-client-session.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-282)

  Источник: [mongoc-client-session.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-50) · [Адаптер LMX: db.lm2:11698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11698)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_75579f6d65d8c300).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_transaction_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12984)

  **Форма вызова [`mongoc_transaction_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12984):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_destroy(input_opts)
  ```

  **Реализация C:** [mongoc-client-session.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-298)

  Источник: [mongoc-client-session.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-53) · [Адаптер LMX: db.lm2:12980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12980)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c35b8dc9321e2d0d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_transaction_opts_get_max_commit_time_ms`](../../docs/core_catalog/bindings/db.lm2#L12976)

  **Форма вызова [`mongoc_transaction_opts_get_max_commit_time_ms`](../../docs/core_catalog/bindings/db.lm2#L12976):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_get_max_commit_time_ms(input_opts)
  ```

  **Реализация C:** [mongoc-client-session.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-322)

  Источник: [mongoc-client-session.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-59) · [Адаптер LMX: db.lm2:12971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12971)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2e1efca8e23761bf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_transaction_opts_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L11676)

  **Форма вызова [`mongoc_transaction_opts_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L11676):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_get_read_concern(input_opts)
  ```

  **Реализация C:** [mongoc-client-session.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-339)

  Источник: [mongoc-client-session.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-65) · [Адаптер LMX: db.lm2:11671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11671)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_76aada975d9827c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_transaction_opts_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L11685)

  **Форма вызова [`mongoc_transaction_opts_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L11685):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_get_read_prefs(input_opts)
  ```

  **Реализация C:** [mongoc-client-session.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-373)

  Источник: [mongoc-client-session.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-77) · [Адаптер LMX: db.lm2:11680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11680)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b20035cf762650c9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_transaction_opts_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L11694)

  **Форма вызова [`mongoc_transaction_opts_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L11694):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_get_write_concern(input_opts)
  ```

  **Реализация C:** [mongoc-client-session.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-356)

  Источник: [mongoc-client-session.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-71) · [Адаптер LMX: db.lm2:11689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11689)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c99962f80a7fb3fa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_transaction_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9811)

  **Форма вызова [`mongoc_transaction_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9811):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_new()
  ```

  **Реализация C:** [mongoc-client-session.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-271)

  Источник: [mongoc-client-session.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-47) · [Адаптер LMX: db.lm2:9806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9806)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_07cf12cb7c6412a3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_transaction_opts_set_max_commit_time_ms`](../../docs/core_catalog/bindings/db.lm2#L7656)

  **Форма вызова [`mongoc_transaction_opts_set_max_commit_time_ms`](../../docs/core_catalog/bindings/db.lm2#L7656):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_set_max_commit_time_ms(input_opts input_max_commit_time_ms)
  ```

  **Реализация C:** [mongoc-client-session.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-314)

  Источник: [mongoc-client-session.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-56) · [Адаптер LMX: db.lm2:7649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7649)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5b7a60cd5c657f1b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_transaction_opts_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L7668)

  **Форма вызова [`mongoc_transaction_opts_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L7668):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_set_read_concern(input_opts input_read_concern)
  ```

  **Реализация C:** [mongoc-client-session.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-330)

  Источник: [mongoc-client-session.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-62) · [Адаптер LMX: db.lm2:7661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7661) · [mongoc-read-concern-private.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern-private.h&lang=ru#line-32) · [Адаптер LMX: db.lm2:7661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7661)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_38b31a926127d7d0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_transaction_opts_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L7680)

  **Форма вызова [`mongoc_transaction_opts_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L7680):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_set_read_prefs(input_opts input_read_prefs)
  ```

  **Реализация C:** [mongoc-client-session.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-364)

  Источник: [mongoc-client-session.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-74) · [Адаптер LMX: db.lm2:7673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7673) · [mongoc-read-prefs-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs-private.h&lang=ru#line-34) · [Адаптер LMX: db.lm2:7673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7673)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3d281155cc52648c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_transaction_opts_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L7692)

  **Форма вызова [`mongoc_transaction_opts_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L7692):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_set_write_concern(input_opts input_write_concern)
  ```

  **Реализация C:** [mongoc-client-session.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-347)

  Источник: [mongoc-client-session.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-68) · [Адаптер LMX: db.lm2:7685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7685) · [mongoc-write-concern-private.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern-private.h&lang=ru#line-35) · [Адаптер LMX: db.lm2:7685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7685)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fafe8280cd0933a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Требования к читаемым данным

| Аргументы | Назначение и использование |
| --- | --- |
| `client`, `database` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `read_concern`, `rc` | Объект настроек сессии/транзакции или требований к чтению и записи. Его заполняют перед запуском транзакции либо подключают к клиенту/базе. |
| `level`, `doc` | Уровень чтения, требуемое подтверждение записи или выбор реплики. Таймаут записи измеряется в миллисекундах, допустимое отставание — в секундах; doc получает BSON-представление настроек. |

- [`db\document\mongoc_client_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L11031)

  --------------------------------------------------------------------------

  **Результат:** mongoc_read_concern_t, который не следует изменять или освобождать.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_client_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L11031):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_read_concern(input_client)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_client_get_read_concern --

  Получает default read concern для @client.

  </details>

  **Реализация C:** [mongoc-client.c:1554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1554)

  Источник: [mongoc-client.c:1537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1537) · [mongoc-client.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-218) · [Адаптер LMX: db.lm2:11022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11022)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fa7d55900f7860d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L5330)

  --------------------------------------------------------------------------

  **Результат:** Нет.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_client_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L5330):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_read_concern(input_client input_read_concern)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_client_set_read_concern --

  Задаёт default read concern для @client.

  </details>

  **Реализация C:** [mongoc-client.c:1579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1579)

  Источник: [mongoc-client.c:1562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1562) · [mongoc-client.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-221) · [Адаптер LMX: db.lm2:5320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5320)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e482365e3defa3a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L11182)

  --------------------------------------------------------------------------

  **Результат:** mongoc_read_concern_t, который не следует изменять или освобождать.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_database_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L11182):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_get_read_concern(input_database)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_database_get_read_concern --

  Получить read concern для @database.

  </details>

  **Реализация C:** [mongoc-database.c:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-520)

  Источник: [mongoc-database.c:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-503) · [mongoc-database.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-131) · [Адаптер LMX: db.lm2:11173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11173)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_58cab381b953d989).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L6569)

  --------------------------------------------------------------------------

  **Результат:** Нет.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_database_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L6569):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_set_read_concern(input_database input_read_concern)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_database_set_read_concern --

  Задать default read concern для @database.

  </details>

  **Реализация C:** [mongoc-database.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-545)

  Источник: [mongoc-database.c:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-528) · [mongoc-database.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-134) · [Адаптер LMX: db.lm2:6559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6559)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c227faaa14fe912d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_concern_append`](../../docs/core_catalog/bindings/db.lm2#L7145)

  mongoc_read_concern_append:

  **Форма вызова [`mongoc_read_concern_append`](../../docs/core_catalog/bindings/db.lm2#L7145):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_concern_append(input_read_concern input_doc)
  ```

  **Реализация C:** [mongoc-read-concern.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.c&lang=ru#line-129)

  Источник: [mongoc-read-concern.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.c&lang=ru#line-117) · [mongoc-read-concern.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.h&lang=ru#line-49) · [Адаптер LMX: db.lm2:7136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7136)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_acaf6a5cb682181a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_concern_copy`](../../docs/core_catalog/bindings/db.lm2#L11368)

  **Форма вызова [`mongoc_read_concern_copy`](../../docs/core_catalog/bindings/db.lm2#L11368):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_concern_copy(input_read_concern)
  ```

  **Реализация C:** [mongoc-read-concern.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.c&lang=ru#line-52)

  Источник: [mongoc-read-concern.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.h&lang=ru#line-41) · [Адаптер LMX: db.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11362) · [mongoc-read-concern-private.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern-private.h&lang=ru#line-32) · [Адаптер LMX: db.lm2:11362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11362)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_aa9946a20aeb456b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_concern_destroy`](../../docs/core_catalog/bindings/db.lm2#L12744)

  mongoc_read_concern_destroy:

  **Форма вызова [`mongoc_read_concern_destroy`](../../docs/core_catalog/bindings/db.lm2#L12744):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_concern_destroy(input_read_concern)
  ```

  **Реализация C:** [mongoc-read-concern.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.c&lang=ru#line-72)

  Источник: [mongoc-read-concern.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.c&lang=ru#line-65) · [mongoc-read-concern.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.h&lang=ru#line-43) · [Адаптер LMX: db.lm2:12738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12738)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_632f04f51e4b4889).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_concern_get_level`](../../docs/core_catalog/bindings/db.lm2#L11347)

  **Форма вызова [`mongoc_read_concern_get_level`](../../docs/core_catalog/bindings/db.lm2#L11347):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_concern_get_level(input_read_concern)
  ```

  **Реализация C:** [mongoc-read-concern.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.c&lang=ru#line-83)

  Источник: [mongoc-read-concern.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.h&lang=ru#line-45) · [Адаптер LMX: db.lm2:11341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11341) · [mongoc-read-concern-private.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern-private.h&lang=ru#line-32) · [Адаптер LMX: db.lm2:11341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11341)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c5f74ea630cd8b2f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_concern_is_default`](../../docs/core_catalog/bindings/db.lm2#L11358)

  mongoc_read_concern_is_default:

  **Форма вызова [`mongoc_read_concern_is_default`](../../docs/core_catalog/bindings/db.lm2#L11358):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_concern_is_default(input_read_concern)
  ```

  <a id="worked-capi_f105d281b8fd6478"></a>
  **Пример на LMX · `mongoc_read_concern_is_default`**

  Сохраним ответ `mongoc_read_concern_is_default` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := db\document\mongo_c_driver\mongoc_read_concern_is_default(read_concern)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [mongoc-read-concern.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.c&lang=ru#line-153)

  Источник: [mongoc-read-concern.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.c&lang=ru#line-146) · [mongoc-read-concern.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.h&lang=ru#line-51) · [Адаптер LMX: db.lm2:11351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11351)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f105d281b8fd6478).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_concern_new`](../../docs/core_catalog/bindings/db.lm2#L9787)

  mongoc_read_concern_new:

  **Результат:** Недавно выделенный mongoc_read_concern_t. Его следует освободить с помощью mongoc_read_concern_destroy().

  **Форма вызова [`mongoc_read_concern_new`](../../docs/core_catalog/bindings/db.lm2#L9787):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_concern_new()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте новый mongoc_read_concern_t.

  </details>

  **Реализация C:** [mongoc-read-concern.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.c&lang=ru#line-39)

  Источник: [mongoc-read-concern.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.c&lang=ru#line-30) · [mongoc-read-concern.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.h&lang=ru#line-39) · [Адаптер LMX: db.lm2:9780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9780)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0545975fead978a5).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_concern_set_level`](../../docs/core_catalog/bindings/db.lm2#L7131)

  mongoc_read_concern_set_level:

  **Форма вызова [`mongoc_read_concern_set_level`](../../docs/core_catalog/bindings/db.lm2#L7131):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_concern_set_level(input_read_concern input_level)
  ```

  **Реализация C:** [mongoc-read-concern.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.c&lang=ru#line-106)

  Источник: [mongoc-read-concern.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.c&lang=ru#line-91) · [mongoc-read-concern.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern.h&lang=ru#line-47) · [Адаптер LMX: db.lm2:7120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7120)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6143f8da6f1b45e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L11826)

  **Форма вызова [`mongoc_uri_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L11826):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_read_concern(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2862)

  Источник: [mongoc-uri.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-237) · [Адаптер LMX: db.lm2:11820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11820) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9d6f2bfaea3f0498).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L7867)

  **Форма вызова [`mongoc_uri_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L7867):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_read_concern(input_uri input_rc)
  ```

  **Реализация C:** [mongoc-uri.c:2871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2871)

  Источник: [mongoc-uri.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-240) · [Адаптер LMX: db.lm2:7859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7859) · [mongoc-read-concern-private.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-concern-private.h&lang=ru#line-32) · [Адаптер LMX: db.lm2:7859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7859)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a2a0ffd2b7f707e3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Подтверждение записи

| Аргументы | Назначение и использование |
| --- | --- |
| `client`, `database` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `write_concern`, `wc` | Объект настроек сессии/транзакции или требований к чтению и записи. Его заполняют перед запуском транзакции либо подключают к клиенту/базе. |
| `wtimeout_msec`, `journal`, `w`, `tag`, `doc` | Уровень чтения, требуемое подтверждение записи или выбор реплики. Таймаут записи измеряется в миллисекундах, допустимое отставание — в секундах; doc получает BSON-представление настроек. |

- [`db\document\mongoc_client_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L11069)

  --------------------------------------------------------------------------

  **Результат:** mongoc_write_concern_t, который не следует изменять или освобождать.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_client_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L11069):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_write_concern(input_client)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_client_get_write_concern --

  Получает default write concern для @client.

  </details>

  **Реализация C:** [mongoc-client.c:1499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1499)

  Источник: [mongoc-client.c:1482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1482) · [mongoc-client.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-212) · [Адаптер LMX: db.lm2:11060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11060)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_14b10aff38184498).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L5422)

  --------------------------------------------------------------------------

  **Результат:** Нет.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_client_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L5422):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_write_concern(input_client input_write_concern)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_client_set_write_concern --

  Задаёт default write concern для @client.

  </details>

  **Реализация C:** [mongoc-client.c:1524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1524)

  Источник: [mongoc-client.c:1507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1507) · [mongoc-client.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-215) · [Адаптер LMX: db.lm2:5412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5412)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_477c593101e8f9c9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L11205)

  --------------------------------------------------------------------------

  **Результат:** mongoc_write_concern_t, который не следует изменять или освобождать.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_database_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L11205):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_get_write_concern(input_database)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_database_get_write_concern --

  Получает write concern для @database.

  </details>

  **Реализация C:** [mongoc-database.c:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-577)

  Источник: [mongoc-database.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-560) · [mongoc-database.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-125) · [Адаптер LMX: db.lm2:11196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11196)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ae9a5d81f703d5bf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L6599)

  --------------------------------------------------------------------------

  **Результат:** Нет.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_database_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L6599):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_set_write_concern(input_database input_write_concern)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_database_set_write_concern --

  Задаёт default write concern для @database.

  </details>

  **Реализация C:** [mongoc-database.c:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-602)

  Источник: [mongoc-database.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-585) · [mongoc-database.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-128) · [Адаптер LMX: db.lm2:6589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6589)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e68d6d039cafa679).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L11846)

  **Форма вызова [`mongoc_uri_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L11846):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_write_concern(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2882)

  Источник: [mongoc-uri.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-231) · [Адаптер LMX: db.lm2:11840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11840) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a1e5cccf5122c83a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L7893)

  **Форма вызова [`mongoc_uri_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L7893):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_write_concern(input_uri input_wc)
  ```

  **Реализация C:** [mongoc-uri.c:2891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2891)

  Источник: [mongoc-uri.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-234) · [Адаптер LMX: db.lm2:7885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7885) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fff201e7df797ce8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_append`](../../docs/core_catalog/bindings/db.lm2#L7982)

  mongoc_write_concern_append:

  **Форма вызова [`mongoc_write_concern_append`](../../docs/core_catalog/bindings/db.lm2#L7982):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_append(input_write_concern input_doc)
  ```

  **Реализация C:** [mongoc-write-concern.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=ru#line-417)

  Источник: [mongoc-write-concern.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=ru#line-405) · [mongoc-write-concern.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=ru#line-93) · [Адаптер LMX: db.lm2:7973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7973)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8de3ae7862fa214e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_copy`](../../docs/core_catalog/bindings/db.lm2#L11968)

  **Форма вызова [`mongoc_write_concern_copy`](../../docs/core_catalog/bindings/db.lm2#L11968):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_copy(input_write_concern)
  ```

  **Реализация C:** [mongoc-write-concern.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=ru#line-55)

  Источник: [mongoc-write-concern.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=ru#line-42) · [Адаптер LMX: db.lm2:11962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11962) · [mongoc-write-concern-private.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern-private.h&lang=ru#line-35) · [Адаптер LMX: db.lm2:11962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11962)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_023b1d8e096a3385).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_destroy`](../../docs/core_catalog/bindings/db.lm2#L13005)

  mongoc_write_concern_destroy:

  **Форма вызова [`mongoc_write_concern_destroy`](../../docs/core_catalog/bindings/db.lm2#L13005):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_destroy(input_write_concern)
  ```

  **Реализация C:** [mongoc-write-concern.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=ru#line-79)

  Источник: [mongoc-write-concern.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=ru#line-72) · [mongoc-write-concern.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=ru#line-45) · [Адаптер LMX: db.lm2:12999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12999)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2b80a53814a73201).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_get_journal`](../../docs/core_catalog/bindings/db.lm2#L11923)

  **Форма вызова [`mongoc_write_concern_get_journal`](../../docs/core_catalog/bindings/db.lm2#L11923):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_get_journal(input_write_concern)
  ```

  **Реализация C:** [mongoc-write-concern.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=ru#line-89)

  Источник: [mongoc-write-concern.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=ru#line-48) · [Адаптер LMX: db.lm2:11917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11917) · [mongoc-write-concern-private.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern-private.h&lang=ru#line-35) · [Адаптер LMX: db.lm2:11917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11917)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_71e1fb4cf0485a7f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_get_w`](../../docs/core_catalog/bindings/db.lm2#L11897)

  **Форма вызова [`mongoc_write_concern_get_w`](../../docs/core_catalog/bindings/db.lm2#L11897):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_get_w(input_write_concern)
  ```

  **Реализация C:** [mongoc-write-concern.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=ru#line-121)

  Источник: [mongoc-write-concern.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=ru#line-57) · [Адаптер LMX: db.lm2:11891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11891) · [mongoc-write-concern-private.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern-private.h&lang=ru#line-35) · [Адаптер LMX: db.lm2:11891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11891)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bfdb5bbac5890857).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_get_wmajority`](../../docs/core_catalog/bindings/db.lm2#L11929)

  **Форма вызова [`mongoc_write_concern_get_wmajority`](../../docs/core_catalog/bindings/db.lm2#L11929):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_get_wmajority(input_write_concern)
  ```

  **Реализация C:** [mongoc-write-concern.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=ru#line-185)

  Источник: [mongoc-write-concern.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=ru#line-81) · [Адаптер LMX: db.lm2:11917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11917) · [mongoc-write-concern-private.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern-private.h&lang=ru#line-35) · [Адаптер LMX: db.lm2:11917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11917)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f4cf6eb395b1536b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_get_wtag`](../../docs/core_catalog/bindings/db.lm2#L11887)

  **Форма вызова [`mongoc_write_concern_get_wtag`](../../docs/core_catalog/bindings/db.lm2#L11887):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_get_wtag(input_write_concern)
  ```

  **Реализация C:** [mongoc-write-concern.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=ru#line-218)

  Источник: [mongoc-write-concern.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=ru#line-63) · [Адаптер LMX: db.lm2:11881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11881) · [mongoc-write-concern-private.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern-private.h&lang=ru#line-35) · [Адаптер LMX: db.lm2:11881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11881)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a36859ef4e51b646).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_get_wtimeout`](../../docs/core_catalog/bindings/db.lm2#L11903)

  **Форма вызова [`mongoc_write_concern_get_wtimeout`](../../docs/core_catalog/bindings/db.lm2#L11903):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_get_wtimeout(input_write_concern)
  ```

  **Реализация C:** [mongoc-write-concern.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=ru#line-152)

  Источник: [mongoc-write-concern.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=ru#line-69) · [Адаптер LMX: db.lm2:11891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11891) · [mongoc-write-concern-private.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern-private.h&lang=ru#line-35) · [Адаптер LMX: db.lm2:11891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11891)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ec757b3567286e6a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_get_wtimeout_int64`](../../docs/core_catalog/bindings/db.lm2#L11913)

  **Форма вызова [`mongoc_write_concern_get_wtimeout_int64`](../../docs/core_catalog/bindings/db.lm2#L11913):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_get_wtimeout_int64(input_write_concern)
  ```

  **Реализация C:** [mongoc-write-concern.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=ru#line-158)

  Источник: [mongoc-write-concern.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=ru#line-72) · [Адаптер LMX: db.lm2:11907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11907) · [mongoc-write-concern-private.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern-private.h&lang=ru#line-35) · [Адаптер LMX: db.lm2:11907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11907)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_35945b59f4dc5025).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_is_acknowledged`](../../docs/core_catalog/bindings/db.lm2#L11937)

  mongoc_write_concern_is_acknowledged:

  **Результат:** true, если должна быть отправлена команда getlasterror.

  **Форма вызова [`mongoc_write_concern_is_acknowledged`](../../docs/core_catalog/bindings/db.lm2#L11937):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_is_acknowledged(input_write_concern)
  ```

  **Реализация C:** [mongoc-write-concern.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=ru#line-325)

  Источник: [mongoc-write-concern.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=ru#line-315) · [mongoc-write-concern.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=ru#line-87) · [Адаптер LMX: db.lm2:11917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11917)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5396c662d2f7cc2c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_is_default`](../../docs/core_catalog/bindings/db.lm2#L11944)

  mongoc_write_concern_is_default:

  **Форма вызова [`mongoc_write_concern_is_default`](../../docs/core_catalog/bindings/db.lm2#L11944):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_is_default(input_write_concern)
  ```

  **Реализация C:** [mongoc-write-concern.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=ru#line-268)

  Источник: [mongoc-write-concern.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=ru#line-260) · [mongoc-write-concern.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=ru#line-96) · [Адаптер LMX: db.lm2:11917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11917)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b09e4a1f54800ae3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_is_valid`](../../docs/core_catalog/bindings/db.lm2#L11952)

  mongoc_write_concern_is_valid:

  **Результат:** true, если проблема записи действительна; в противном случае ложь.

  **Форма вызова [`mongoc_write_concern_is_valid`](../../docs/core_catalog/bindings/db.lm2#L11952):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_is_valid(input_write_concern)
  ```

  <a id="worked-capi_f7ded853716b9051"></a>
  **Пример на LMX · `mongoc_write_concern_is_valid`**

  Сохраним ответ `mongoc_write_concern_is_valid` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := db\document\mongo_c_driver\mongoc_write_concern_is_valid(write_concern)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [mongoc-write-concern.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=ru#line-344)

  Источник: [mongoc-write-concern.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=ru#line-334) · [mongoc-write-concern.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=ru#line-90) · [Адаптер LMX: db.lm2:11917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11917)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f7ded853716b9051).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_journal_is_set`](../../docs/core_catalog/bindings/db.lm2#L11958)

  **Форма вызова [`mongoc_write_concern_journal_is_set`](../../docs/core_catalog/bindings/db.lm2#L11958):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_journal_is_set(input_write_concern)
  ```

  **Реализация C:** [mongoc-write-concern.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=ru#line-96)

  Источник: [mongoc-write-concern.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=ru#line-51) · [Адаптер LMX: db.lm2:11917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11917) · [mongoc-write-concern-private.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern-private.h&lang=ru#line-35) · [Адаптер LMX: db.lm2:11917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11917)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_06dbeddba5e1901a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_new`](../../docs/core_catalog/bindings/db.lm2#L9821)

  mongoc_write_concern_new:

  **Результат:** Недавно выделенный mongoc_write_concern_t. Его следует освободить с помощью mongoc_write_concern_destroy().

  **Форма вызова [`mongoc_write_concern_new`](../../docs/core_catalog/bindings/db.lm2#L9821):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_new()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте новый mongoc_write_concern_t.

  </details>

  **Реализация C:** [mongoc-write-concern.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=ru#line-40)

  Источник: [mongoc-write-concern.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=ru#line-31) · [mongoc-write-concern.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=ru#line-39) · [Адаптер LMX: db.lm2:9814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9814)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_93a77fb3c20d950d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_set_journal`](../../docs/core_catalog/bindings/db.lm2#L7968)

  mongoc_write_concern_set_journal:

  **Форма вызова [`mongoc_write_concern_set_journal`](../../docs/core_catalog/bindings/db.lm2#L7968):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_set_journal(input_write_concern input_journal)
  ```

  **Реализация C:** [mongoc-write-concern.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=ru#line-111)

  Источник: [mongoc-write-concern.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=ru#line-102) · [mongoc-write-concern.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=ru#line-54) · [Адаптер LMX: db.lm2:7960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7960)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_46e917ab3cfcf621).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_set_w`](../../docs/core_catalog/bindings/db.lm2#L7920)

  mongoc_write_concern_set_w:

  **Форма вызова [`mongoc_write_concern_set_w`](../../docs/core_catalog/bindings/db.lm2#L7920):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_set_w(input_write_concern input_w)
  ```

  **Реализация C:** [mongoc-write-concern.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=ru#line-139)

  Источник: [mongoc-write-concern.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=ru#line-127) · [mongoc-write-concern.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=ru#line-60) · [Адаптер LMX: db.lm2:7910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7910)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_83cc99c721b0b730).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_set_wmajority`](../../docs/core_catalog/bindings/db.lm2#L7934)

  mongoc_write_concern_set_wmajority:

  **Форма вызова [`mongoc_write_concern_set_wmajority`](../../docs/core_catalog/bindings/db.lm2#L7934):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_set_wmajority(input_write_concern input_wtimeout_msec)
  ```

  **Реализация C:** [mongoc-write-concern.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=ru#line-204)

  Источник: [mongoc-write-concern.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=ru#line-191) · [mongoc-write-concern.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=ru#line-84) · [Адаптер LMX: db.lm2:7924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7924)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4ae115f38a2c08e3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_set_wtag`](../../docs/core_catalog/bindings/db.lm2#L7905)

  **Форма вызова [`mongoc_write_concern_set_wtag`](../../docs/core_catalog/bindings/db.lm2#L7905):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_set_wtag(input_write_concern input_tag)
  ```

  **Реализация C:** [mongoc-write-concern.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=ru#line-230)

  Источник: [mongoc-write-concern.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=ru#line-66) · [Адаптер LMX: db.lm2:7898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7898) · [mongoc-write-concern-private.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern-private.h&lang=ru#line-35) · [Адаптер LMX: db.lm2:7898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7898)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0b05e69e796cc4d1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_set_wtimeout`](../../docs/core_catalog/bindings/db.lm2#L7942)

  **Форма вызова [`mongoc_write_concern_set_wtimeout`](../../docs/core_catalog/bindings/db.lm2#L7942):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_set_wtimeout(input_write_concern input_wtimeout_msec)
  ```

  **Реализация C:** [mongoc-write-concern.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=ru#line-165)

  Источник: [mongoc-write-concern.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=ru#line-75) · [Адаптер LMX: db.lm2:7924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7924) · [mongoc-write-concern-private.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern-private.h&lang=ru#line-35) · [Адаптер LMX: db.lm2:7924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7924)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f74de6134c2b7900).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_write_concern_set_wtimeout_int64`](../../docs/core_catalog/bindings/db.lm2#L7955)

  **Форма вызова [`mongoc_write_concern_set_wtimeout_int64`](../../docs/core_catalog/bindings/db.lm2#L7955):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_set_wtimeout_int64(input_write_concern input_wtimeout_msec)
  ```

  **Реализация C:** [mongoc-write-concern.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.c&lang=ru#line-171)

  Источник: [mongoc-write-concern.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern.h&lang=ru#line-78) · [Адаптер LMX: db.lm2:7947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7947) · [mongoc-write-concern-private.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern-private.h&lang=ru#line-35) · [Адаптер LMX: db.lm2:7947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7947)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a6412d94e08fcdc4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Выбор узла для чтения

| Аргументы | Назначение и использование |
| --- | --- |
| `client`, `database` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `read_prefs`, `prefs` | Объект настроек сессии/транзакции или требований к чтению и записи. Его заполняют перед запуском транзакции либо подключают к клиенту/базе. |
| `tag`, `tags`, `read_mode`, `mode`, `hedge`, `max_staleness_seconds` | Уровень чтения, требуемое подтверждение записи или выбор реплики. Таймаут записи измеряется в миллисекундах, допустимое отставание — в секундах; doc получает BSON-представление настроек. |

- [`db\document\mongoc_client_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L11043)

  --------------------------------------------------------------------------

  **Результат:** Нет.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_client_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L11043):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_read_prefs(input_client)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_client_get_read_prefs --

  Получает default read preferences для @client.

  </details>

  **Реализация C:** [mongoc-client.c:1609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1609)

  Источник: [mongoc-client.c:1592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1592) · [mongoc-client.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-224) · [Адаптер LMX: db.lm2:11035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11035)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9faa6924f608c15a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L5345)

  --------------------------------------------------------------------------

  **Результат:** Нет.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_client_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L5345):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_read_prefs(input_client input_read_prefs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_client_set_read_prefs --

  Задать default read preferences для @client.

  </details>

  **Реализация C:** [mongoc-client.c:1634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1634)

  Источник: [mongoc-client.c:1617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1617) · [mongoc-client.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-227) · [Адаптер LMX: db.lm2:5335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5335)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6db669001f321e49).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L11192)

  **Форма вызова [`mongoc_database_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L11192):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_get_read_prefs(input_database)
  ```

  **Реализация C:** [mongoc-database.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-464)

  Источник: [mongoc-database.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-119) · [Адаптер LMX: db.lm2:11186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11186) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=ru#line-36) · [Адаптер LMX: db.lm2:11186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11186)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d3bdc7ba1a153b15).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L6584)

  --------------------------------------------------------------------------

  **Результат:** Нет.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_database_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L6584):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_set_read_prefs(input_database input_read_prefs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_database_set_read_prefs --

  Задаёт default read preferences для @database.

  </details>

  **Реализация C:** [mongoc-database.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-488)

  Источник: [mongoc-database.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-471) · [mongoc-database.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-122) · [Адаптер LMX: db.lm2:6574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6574)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1e3e7c19417fcc2a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_prefs_add_tag`](../../docs/core_catalog/bindings/db.lm2#L7182)

  **Форма вызова [`mongoc_read_prefs_add_tag`](../../docs/core_catalog/bindings/db.lm2#L7182):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_add_tag(input_read_prefs input_tag)
  ```

  **Реализация C:** [mongoc-read-prefs.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=ru#line-82)

  Источник: [mongoc-read-prefs.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.h&lang=ru#line-72) · [Адаптер LMX: db.lm2:7174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7174) · [mongoc-read-prefs-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs-private.h&lang=ru#line-34) · [Адаптер LMX: db.lm2:7174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7174)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8c5db5362de5938d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_prefs_copy`](../../docs/core_catalog/bindings/db.lm2#L11419)

  **Форма вызова [`mongoc_read_prefs_copy`](../../docs/core_catalog/bindings/db.lm2#L11419):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_copy(input_read_prefs)
  ```

  **Реализация C:** [mongoc-read-prefs.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=ru#line-183)

  Источник: [mongoc-read-prefs.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.h&lang=ru#line-54) · [Адаптер LMX: db.lm2:11413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11413) · [mongoc-read-prefs-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs-private.h&lang=ru#line-34) · [Адаптер LMX: db.lm2:11413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11413)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8538c81542f84ac6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_prefs_destroy`](../../docs/core_catalog/bindings/db.lm2#L12754)

  **Форма вызова [`mongoc_read_prefs_destroy`](../../docs/core_catalog/bindings/db.lm2#L12754):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_destroy(input_read_prefs)
  ```

  **Реализация C:** [mongoc-read-prefs.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=ru#line-172)

  Источник: [mongoc-read-prefs.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.h&lang=ru#line-57) · [Адаптер LMX: db.lm2:12749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12749) · [mongoc-read-prefs-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs-private.h&lang=ru#line-34) · [Адаптер LMX: db.lm2:12749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12749)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_12d80036c2c92723).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_prefs_get_hedge`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3cabf8d54f87447c)

  **Форма вызова `mongoc_read_prefs_get_hedge`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [mongoc-read-prefs.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=ru#line-124)

  Источник: [mongoc-read-prefs.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.h&lang=ru#line-81) · [Описание LMX: databases_mongo_c_driver.lmx:2265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-2265) · [mongoc-read-prefs-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs-private.h&lang=ru#line-34) · [Описание LMX: databases_mongo_c_driver.lmx:2265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-2265)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3cabf8d54f87447c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_prefs_get_max_staleness_seconds`](../../docs/core_catalog/bindings/db.lm2#L11379)

  **Форма вызова [`mongoc_read_prefs_get_max_staleness_seconds`](../../docs/core_catalog/bindings/db.lm2#L11379):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_get_max_staleness_seconds(input_read_prefs)
  ```

  **Реализация C:** [mongoc-read-prefs.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=ru#line-106)

  Источник: [mongoc-read-prefs.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.h&lang=ru#line-75) · [Адаптер LMX: db.lm2:11373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11373) · [mongoc-read-prefs-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs-private.h&lang=ru#line-34) · [Адаптер LMX: db.lm2:11373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11373)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7b1dbfe57c52e1a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_prefs_get_mode`](../../docs/core_catalog/bindings/db.lm2#L11389)

  **Форма вызова [`mongoc_read_prefs_get_mode`](../../docs/core_catalog/bindings/db.lm2#L11389):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_get_mode(input_read_prefs)
  ```

  **Реализация C:** [mongoc-read-prefs.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=ru#line-42)

  Источник: [mongoc-read-prefs.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.h&lang=ru#line-60) · [Адаптер LMX: db.lm2:11383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11383) · [mongoc-read-prefs-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs-private.h&lang=ru#line-34) · [Адаптер LMX: db.lm2:11383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11383)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bd1895c9af548ca1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_prefs_get_tags`](../../docs/core_catalog/bindings/db.lm2#L11409)

  **Форма вызова [`mongoc_read_prefs_get_tags`](../../docs/core_catalog/bindings/db.lm2#L11409):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_get_tags(input_read_prefs)
  ```

  **Реализация C:** [mongoc-read-prefs.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=ru#line-59)

  Источник: [mongoc-read-prefs.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.h&lang=ru#line-66) · [Адаптер LMX: db.lm2:11403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11403) · [mongoc-read-prefs-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs-private.h&lang=ru#line-34) · [Адаптер LMX: db.lm2:11403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11403)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_701c57a7c51c3208).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_prefs_is_valid`](../../docs/core_catalog/bindings/db.lm2#L11399)

  **Форма вызова [`mongoc_read_prefs_is_valid`](../../docs/core_catalog/bindings/db.lm2#L11399):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_is_valid(input_read_prefs)
  ```

  <a id="worked-capi_3c162ebeb3f361db"></a>
  **Пример на LMX · `mongoc_read_prefs_is_valid`**

  Сохраним ответ `mongoc_read_prefs_is_valid` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := db\document\mongo_c_driver\mongoc_read_prefs_is_valid(read_prefs)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [mongoc-read-prefs.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=ru#line-148)

  Источник: [mongoc-read-prefs.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.h&lang=ru#line-87) · [Адаптер LMX: db.lm2:11393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11393) · [mongoc-read-prefs-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs-private.h&lang=ru#line-34) · [Адаптер LMX: db.lm2:11393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11393)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3c162ebeb3f361db).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_prefs_new`](../../docs/core_catalog/bindings/db.lm2#L9152)

  **Форма вызова [`mongoc_read_prefs_new`](../../docs/core_catalog/bindings/db.lm2#L9152):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_new(input_read_mode)
  ```

  **Реализация C:** [mongoc-read-prefs.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=ru#line-27)

  Источник: [mongoc-read-prefs.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.h&lang=ru#line-51) · [Адаптер LMX: db.lm2:9147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9147)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ceefae859e567c97).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_prefs_set_hedge`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8529bcffcb548468)

  **Форма вызова `mongoc_read_prefs_set_hedge`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [mongoc-read-prefs.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=ru#line-133)

  Источник: [mongoc-read-prefs.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.h&lang=ru#line-84) · [Описание LMX: databases_mongo_c_driver.lmx:2271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-2271) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Описание LMX: databases_mongo_c_driver.lmx:2271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-2271)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8529bcffcb548468).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_prefs_set_max_staleness_seconds`](../../docs/core_catalog/bindings/db.lm2#L7157)

  **Форма вызова [`mongoc_read_prefs_set_max_staleness_seconds`](../../docs/core_catalog/bindings/db.lm2#L7157):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_set_max_staleness_seconds(input_read_prefs input_max_staleness_seconds)
  ```

  **Реализация C:** [mongoc-read-prefs.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=ru#line-115)

  Источник: [mongoc-read-prefs.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.h&lang=ru#line-78) · [Адаптер LMX: db.lm2:7150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7150) · [mongoc-read-prefs-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs-private.h&lang=ru#line-34) · [Адаптер LMX: db.lm2:7150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7150)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_06b590f9cce35f35).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_prefs_set_mode`](../../docs/core_catalog/bindings/db.lm2#L7169)

  **Форма вызова [`mongoc_read_prefs_set_mode`](../../docs/core_catalog/bindings/db.lm2#L7169):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_set_mode(input_read_prefs input_mode)
  ```

  **Реализация C:** [mongoc-read-prefs.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=ru#line-49)

  Источник: [mongoc-read-prefs.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.h&lang=ru#line-63) · [Адаптер LMX: db.lm2:7162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7162) · [mongoc-read-prefs-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs-private.h&lang=ru#line-34) · [Адаптер LMX: db.lm2:7162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7162)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f08c8abe86df083d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_read_prefs_set_tags`](../../docs/core_catalog/bindings/db.lm2#L7194)

  **Форма вызова [`mongoc_read_prefs_set_tags`](../../docs/core_catalog/bindings/db.lm2#L7194):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_set_tags(input_read_prefs input_tags)
  ```

  **Реализация C:** [mongoc-read-prefs.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.c&lang=ru#line-67)

  Источник: [mongoc-read-prefs.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs.h&lang=ru#line-69) · [Адаптер LMX: db.lm2:7186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7186) · [mongoc-read-prefs-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs-private.h&lang=ru#line-34) · [Адаптер LMX: db.lm2:7186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7186)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d63ab2fd82bb48ab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_read_prefs_t`](../../docs/core_catalog/bindings/db.lm2#L11836)

  **Форма вызова [`mongoc_uri_get_read_prefs_t`](../../docs/core_catalog/bindings/db.lm2#L11836):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_read_prefs_t(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2842)

  Источник: [mongoc-uri.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-225) · [Адаптер LMX: db.lm2:11830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11830) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_11eb7244c817011b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_read_prefs_t`](../../docs/core_catalog/bindings/db.lm2#L7880)

  **Форма вызова [`mongoc_uri_set_read_prefs_t`](../../docs/core_catalog/bindings/db.lm2#L7880):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_read_prefs_t(input_uri input_prefs)
  ```

  **Реализация C:** [mongoc-uri.c:2851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2851)

  Источник: [mongoc-uri.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-228) · [Адаптер LMX: db.lm2:7872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7872) · [mongoc-read-prefs-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-read-prefs-private.h&lang=ru#line-34) · [Адаптер LMX: db.lm2:7872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7872)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9cce440b5e8a2198).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)
