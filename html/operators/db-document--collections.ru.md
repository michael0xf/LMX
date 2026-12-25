# Коллекции, запросы и индексы

Коллекции, запросы и индексы — библиотека MongoDB C Driver.

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `db.document`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| MongoDB C Driver | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L922) | Построение BSON-документов и клиентский API MongoDB. |

<a id="purpose-collections"></a>
## Коллекции, запросы и индексы

Коллекцию получают из клиента или базы. Запросы выбирают документы, операции изменения обновляют содержимое, а индексы задают пути поиска. Описания имён в протоколе обслуживают отправку этих команд.

### Создание и поиск коллекции

| Аргументы | Назначение и использование |
| --- | --- |
| `collection`, `database`, `db` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error`, `reply` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `name` | Имя базы/коллекции либо адрес и параметры подключения. URI-методы читают или меняют отдельную option; fallback возвращается при отсутствии значения. |
| `pipeline` | BSON-описание команды, pipeline, условия выбора или новых данных. Для нескольких документов n_documents задаёт число элементов массива. |
| `opts`, `options`, `read_prefs` | Опции выполнения и правила чтения/подтверждения записи. Передают готовый документ опций или подготовленный объект read/write concern нужной операции. |
| `index_name`, `new_db`, `new_name`, `drop_target_before_rename`, `models`, `n_models` | Имя индекса, новые база/имя коллекции или массив моделей индексов с их числом. Флаг rename задаёт обработку существующей целевой коллекции. |

- [`db.document\mongoc_collection_copy`](../../docs/core_catalog/bindings/db.lm2#L10997)

  **Форма вызова [`mongoc_collection_copy`](../../docs/core_catalog/bindings/db.lm2#L10997):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_copy(input_collection)
  ```

  **Реализация C:** [mongoc-collection.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-266)

  Источник: [mongoc-collection.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-51) · [LMX adapter: db.lm2:10991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10991) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [LMX adapter: db.lm2:10991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10991)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fd7f67a20ae99302).

  <a id="reading-method-capi_fd7f67a20ae99302"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_create_indexes_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5982)

  **Форма вызова [`mongoc_collection_create_indexes_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5982):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_create_indexes_with_opts(input_collection input_models input_n_models input_opts input_reply input_error)
  ```

  **Реализация C:** [mongoc-collection.c:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-2563)

  Источник: [mongoc-collection.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-115) · [LMX adapter: db.lm2:5963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5963) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [LMX adapter: db.lm2:5963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5963)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a2e7e22eab893f95).

  <a id="reading-method-capi_a2e7e22eab893f95"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_destroy`](../../docs/core_catalog/bindings/db.lm2#L11019)

  **Фрагмент исходного примера:**

  ```c
        return EXIT_FAILURE;
     }

     bson_destroy(&query);
     mongoc_cursor_destroy(cursor);
     mongoc_collection_destroy(collection);
     mongoc_uri_destroy(uri);
     mongoc_client_destroy(client);
     mongoc_cleanup();

     return EXIT_SUCCESS;
  }
  ```

  Используйте отдельную базу MongoDB без обязательных TLS и SCRAM. Адрес подключения задаётся в командной строке. Лицензия примера — Apache-2.0 plus bundled third-party notices.

  **Форма вызова [`mongoc_collection_destroy`](../../docs/core_catalog/bindings/db.lm2#L11019):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_destroy(input_collection)
  ```

  **Реализация C:** [mongoc-collection.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-214)

  Источник: [mongoc-collection.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-48) · [LMX adapter: db.lm2:11014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11014) · [example-client.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fexample-client.c&lang=ru#line-70)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c0cd4e4a96e2dd26).

  <a id="reading-method-capi_c0cd4e4a96e2dd26"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_drop`](../../docs/core_catalog/bindings/db.lm2#L5524)

  **Форма вызова [`mongoc_collection_drop`](../../docs/core_catalog/bindings/db.lm2#L5524):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_drop(input_collection input_error)
  ```

  **Реализация C:** [mongoc-collection.c:688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-688)

  Источник: [mongoc-collection.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-89) · [LMX adapter: db.lm2:5515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5515) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [LMX adapter: db.lm2:5515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5515)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d8588330d9e8f8fa).

  <a id="reading-method-capi_d8588330d9e8f8fa"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_drop_index`](../../docs/core_catalog/bindings/db.lm2#L5401)

  **Форма вызова [`mongoc_collection_drop_index`](../../docs/core_catalog/bindings/db.lm2#L5401):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_drop_index(input_collection input_index_name input_error)
  ```

  **Реализация C:** [mongoc-collection.c:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-858)

  Источник: [mongoc-collection.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-95) · [LMX adapter: db.lm2:5390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5390) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [LMX adapter: db.lm2:5390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_750f8a87e87ad38a).

  <a id="reading-method-capi_750f8a87e87ad38a"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_drop_index_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5420)

  **Форма вызова [`mongoc_collection_drop_index_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5420):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_drop_index_with_opts(input_collection input_index_name input_opts input_error)
  ```

  **Реализация C:** [mongoc-collection.c:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-867)

  Источник: [mongoc-collection.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-98) · [LMX adapter: db.lm2:5406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5406) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [LMX adapter: db.lm2:5406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5406)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3ace2abaf5f4cb55).

  <a id="reading-method-capi_3ace2abaf5f4cb55"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_drop_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5568)

  **Форма вызова [`mongoc_collection_drop_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5568):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_drop_with_opts(input_collection input_opts input_error)
  ```

  **Реализация C:** [mongoc-collection.c:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-786)

  Источник: [mongoc-collection.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-92) · [LMX adapter: db.lm2:5556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5556) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [LMX adapter: db.lm2:5556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5556)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f52463ee5c7e1ad7).

  <a id="reading-method-capi_f52463ee5c7e1ad7"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_find_indexes_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5551)

  **Форма вызова [`mongoc_collection_find_indexes_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5551):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_find_indexes_with_opts(input_collection input_opts)
  ```

  **Реализация C:** [mongoc-collection.c:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1093)

  Источник: [mongoc-collection.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-104) · [LMX adapter: db.lm2:5542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5542) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [LMX adapter: db.lm2:5542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5542)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b82d4ce4786cab77).

  <a id="reading-method-capi_b82d4ce4786cab77"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_get_name`](../../docs/core_catalog/bindings/db.lm2#L11010)

  --------------------------------------------------------------------------

  **Результат:** string, которую не следует изменять или освобождать.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_collection_get_name`](../../docs/core_catalog/bindings/db.lm2#L11010):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_get_name(input_collection)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_collection_get_name --

  Возвращает имя collection без имени database.

  </details>

  **Реализация C:** [mongoc-collection.c:2070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-2070)

  Источник: [mongoc-collection.c:2053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-2053) · [mongoc-collection.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-251) · [LMX adapter: db.lm2:11001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11001)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_14466b09d72fa534).

  <a id="reading-method-capi_14466b09d72fa534"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L9620)

  --------------------------------------------------------------------------

  **Результат:** mongoc_read_concern_t, который не следует изменять или освобождать.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_collection_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L9620):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_get_read_concern(input_collection)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_collection_get_read_concern --

  Получает default read concern для данного collection instance.

  </details>

  **Реализация C:** [mongoc-collection.c:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1956)

  Источник: [mongoc-collection.c:1939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1939) · [mongoc-collection.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-239) · [LMX adapter: db.lm2:9611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9611)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5885c6e619e25411).

  <a id="reading-method-capi_5885c6e619e25411"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L9633)

  --------------------------------------------------------------------------

  **Результат:** mongoc_read_prefs_t, который не следует изменять или освобождать.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_collection_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L9633):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_get_read_prefs(input_collection)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_collection_get_read_prefs --

  Получает default read preferences для collection.

  </details>

  **Реализация C:** [mongoc-collection.c:1900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1900)

  Источник: [mongoc-collection.c:1883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1883) · [mongoc-collection.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-233) · [LMX adapter: db.lm2:9624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9624)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_136eda23b76304a8).

  <a id="reading-method-capi_136eda23b76304a8"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L9646)

  --------------------------------------------------------------------------

  **Результат:** mongoc_write_concern_t, который не следует изменять или освобождать.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_collection_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L9646):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_get_write_concern(input_collection)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_collection_get_write_concern --

  Получает default write concern для instance collection.

  </details>

  **Реализация C:** [mongoc-collection.c:2013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-2013)

  Источник: [mongoc-collection.c:1996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1996) · [mongoc-collection.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-245) · [LMX adapter: db.lm2:9637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9637)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7ba6dab70c4b3741).

  <a id="reading-method-capi_7ba6dab70c4b3741"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_rename`](../../docs/core_catalog/bindings/db.lm2#L5385)

  --------------------------------------------------------------------------

  **Результат:** правда при успехе; false в случае сбоя и устанавливается @error.

  Побочные эффекты:

  **Форма вызова [`mongoc_collection_rename`](../../docs/core_catalog/bindings/db.lm2#L5385):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_rename(input_collection input_new_db input_new_name input_drop_target_before_rename input_error)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_collection_rename --

  Переименовать collection в @new_name.

  Если @new_db равен NULL, используется та же db.

  Если @drop_target_before_rename равен true, collection с именем
  @new_name будет удалена перед переименованием @collection в
  @new_name.

  Устанавливается при ошибке.

  --------------------------------------------------------------------------

  </details>

  **Реализация C:** [mongoc-collection.c:2101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-2101)

  Источник: [mongoc-collection.c:2078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-2078) · [mongoc-collection.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-195) · [LMX adapter: db.lm2:5369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5369)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c127ac709206c0e0).

  <a id="reading-method-capi_c127ac709206c0e0"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_rename_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5364)

  **Форма вызова [`mongoc_collection_rename_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5364):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_rename_with_opts(input_collection input_new_db input_new_name input_drop_target_before_rename input_opts input_error)
  ```

  **Реализация C:** [mongoc-collection.c:2112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-2112)

  Источник: [mongoc-collection.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-202) · [LMX adapter: db.lm2:5347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5347) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [LMX adapter: db.lm2:5347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5347)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cfdabd16fd76989f).

  <a id="reading-method-capi_cfdabd16fd76989f"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_database_aggregate`](../../docs/core_catalog/bindings/db.lm2#L6311)

  **Форма вызова [`mongoc_database_aggregate`](../../docs/core_catalog/bindings/db.lm2#L6311):**

  ```lm2
  db.document\mongo_c_driver\mongoc_database_aggregate(input_db input_pipeline input_opts input_read_prefs)
  ```

  **Реализация C:** [mongoc-database.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-134)

  Источник: [mongoc-database.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-60) · [LMX adapter: db.lm2:6297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6297) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=ru#line-36) · [LMX adapter: db.lm2:6297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6297)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c8dfb6b7dc1fd17e).

  <a id="reading-method-capi_c8dfb6b7dc1fd17e"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_database_create_collection`](../../docs/core_catalog/bindings/db.lm2#L6199)

  **Форма вызова [`mongoc_database_create_collection`](../../docs/core_catalog/bindings/db.lm2#L6199):**

  ```lm2
  db.document\mongo_c_driver\mongoc_database_create_collection(input_database input_name input_options input_error)
  ```

  **Реализация C:** [mongoc-database.c:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-1173)

  Источник: [mongoc-database.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-113) · [LMX adapter: db.lm2:6185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6185) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=ru#line-36) · [LMX adapter: db.lm2:6185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6185)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_571f663c3f157749).

  <a id="reading-method-capi_571f663c3f157749"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_database_find_collections_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6237)

  **Форма вызова [`mongoc_database_find_collections_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6237):**

  ```lm2
  db.document\mongo_c_driver\mongoc_database_find_collections_with_opts(input_database input_opts)
  ```

  **Реализация C:** [mongoc-database.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-680)

  Источник: [mongoc-database.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-137) · [LMX adapter: db.lm2:6228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6228) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=ru#line-36) · [LMX adapter: db.lm2:6228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6228)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8ccf32bd97d59620).

  <a id="reading-method-capi_8ccf32bd97d59620"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_database_get_collection`](../../docs/core_catalog/bindings/db.lm2#L6125)

  **Форма вызова [`mongoc_database_get_collection`](../../docs/core_catalog/bindings/db.lm2#L6125):**

  ```lm2
  db.document\mongo_c_driver\mongoc_database_get_collection(input_database input_name)
  ```

  **Реализация C:** [mongoc-database.c:1214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-1214)

  Источник: [mongoc-database.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-145) · [LMX adapter: db.lm2:6117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6117) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=ru#line-36) · [LMX adapter: db.lm2:6117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6117)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6a78f48cd47bb473).

  <a id="reading-method-capi_6a78f48cd47bb473"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_database_get_collection_names_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6270)

  **Форма вызова [`mongoc_database_get_collection_names_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6270):**

  ```lm2
  db.document\mongo_c_driver\mongoc_database_get_collection_names_with_opts(input_database input_opts input_error)
  ```

  **Реализация C:** [mongoc-database.c:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-703)

  Источник: [mongoc-database.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-141) · [LMX adapter: db.lm2:6258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6258) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=ru#line-36) · [LMX adapter: db.lm2:6258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6258)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_625d53ef0f618e9f).

  <a id="reading-method-capi_625d53ef0f618e9f"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_database_has_collection`](../../docs/core_catalog/bindings/db.lm2#L6165)

  mongoc_database_has_collection:

  **Результат:** %true, если @name существует, в противном случае %false. @error может быть установлен.

  **Форма вызова [`mongoc_database_has_collection`](../../docs/core_catalog/bindings/db.lm2#L6165):**

  ```lm2
  db.document\mongo_c_driver\mongoc_database_has_collection(input_database input_name input_error)
  ```

  <a id="worked-capi_1e8a8612928f6ae1"></a>
  **Пример на LMX · `mongoc_database_has_collection`**

  Сохраним ответ `mongoc_database_has_collection` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool db.document\mongo_c_driver\mongoc_database_has_collection(database name givenError)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [mongoc-database.c:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-635)

  Источник: [mongoc-database.c:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-617) · [mongoc-database.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-110) · [LMX adapter: db.lm2:6151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6151)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1e8a8612928f6ae1).

  <a id="reading-method-capi_1e8a8612928f6ae1"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

### Поиск, подсчёт и агрегация

| Аргументы | Назначение и использование |
| --- | --- |
| `collection`, `coll` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error`, `reply` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `pipeline`, `filter`, `command` | BSON-описание команды, pipeline, условия выбора или новых данных. Для нескольких документов n_documents задаёт число элементов массива. |
| `opts`, `read_prefs`, `flags` | Опции выполнения и правила чтения/подтверждения записи. Передают готовый документ опций или подготовленный объект read/write concern нужной операции. |

- [`db.document\mongoc_collection_aggregate`](../../docs/core_catalog/bindings/db.lm2#L5463)

  **Форма вызова [`mongoc_collection_aggregate`](../../docs/core_catalog/bindings/db.lm2#L5463):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_aggregate(input_collection input_flags input_pipeline input_opts input_read_prefs)
  ```

  **Реализация C:** [mongoc-collection.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-282)

  Источник: [mongoc-collection.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-41) · [LMX adapter: db.lm2:5447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5447) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [LMX adapter: db.lm2:5447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5447)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7d8e01bb101c8e66).

  <a id="reading-method-capi_7d8e01bb101c8e66"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_count_documents`](../../docs/core_catalog/bindings/db.lm2#L5766)

  **Форма вызова [`mongoc_collection_count_documents`](../../docs/core_catalog/bindings/db.lm2#L5766):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_count_documents(input_coll input_filter input_opts input_read_prefs input_reply input_error)
  ```

  **Реализация C:** [mongoc-collection.c:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-600)

  Источник: [mongoc-collection.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-261) · [LMX adapter: db.lm2:5746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5746) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [LMX adapter: db.lm2:5746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5746)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f8a90be440a19139).

  <a id="reading-method-capi_f8a90be440a19139"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_find_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5785)

  --------------------------------------------------------------------------

  **Результат:** Недавно выделенный mongoc_cursor_t, который следует освободить с помощью mongoc_cursor_destroy().

  Клиент, используемый mongoc_collection_t, должен быть действителен в течение всего времени существования результирующего mongoc_cursor_t.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Фрагмент исходного примера:**

  ```c

  mongoc_client_set_error_api(client, 2);

  bson_init(&query);
  collection = mongoc_client_get_collection(client, "test", collection_name);
  cursor = mongoc_collection_find_with_opts(collection,
                                            &query,
                                            NULL,  /* additional options */
                                            NULL); /* read prefs, NULL for default */

  while (mongoc_cursor_next(cursor, &doc)) {
     str = bson_as_canonical_extended_json(doc, NULL);
     fprintf(stdout, "%s\n", str);
  ```

  Используйте отдельную базу MongoDB без обязательных TLS и SCRAM. Адрес подключения задаётся в командной строке. Лицензия примера — Apache-2.0 plus bundled third-party notices.

  **Форма вызова [`mongoc_collection_find_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5785):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_find_with_opts(input_collection input_filter input_opts input_read_prefs)
  ```

  <a id="worked-capi_bdd1c714b8d57024"></a>
  **Пример на LMX · `mongoc_collection_find_with_opts`**

  Фрагмент открывает client, берёт collection moons и ищет с пустым filter. options и read_preferences здесь 0: дополнительных настроек нет.

  ```lm2
  db.document\mongo_c_driver\mongoc_init()
  client := db.document\mongo_c_driver\mongoc_client_new("mongodb://127.0.0.1")
  dbName :[]char "sky\0"
  collName :[]char "moons\0"
  collection := db.document\mongo_c_driver\mongoc_client_get_collection(client @dbName[0] @collName[0])
  filter := document.bson\mongo_c_driver\bson_new()
  db.document\mongo_c_driver\mongoc_collection_find_with_opts(collection filter 0 0)
  ```

  Возвращается cursor, объект последовательного чтения результатов. Получение cursor ещё не означает, что все данные уже загружены или query завершён успешно.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_collection_find_with_opts --

  Создаёт cursor с query filter. Все остальные options
  задаются в BSON document произвольной формы.

  parameter:

  </details>

  **Реализация C:** [mongoc-collection.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-328)

  Источник: [mongoc-collection.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-300) · [mongoc-collection.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-123) · [LMX adapter: db.lm2:5771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5771)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bdd1c714b8d57024).

  <a id="reading-method-capi_bdd1c714b8d57024"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_read_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5853)

  **Форма вызова [`mongoc_collection_read_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5853):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_read_command_with_opts(input_collection input_command input_read_prefs input_opts input_reply input_error)
  ```

  **Реализация C:** [mongoc-collection.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-348)

  Источник: [mongoc-collection.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-54) · [LMX adapter: db.lm2:5816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5816) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [LMX adapter: db.lm2:5816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5816)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d5be267366dcaa4e).

  <a id="reading-method-capi_d5be267366dcaa4e"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_watch`](../../docs/core_catalog/bindings/db.lm2#L1843)

  **Форма вызова [`mongoc_collection_watch`](../../docs/core_catalog/bindings/db.lm2#L1843):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_watch(input_coll input_pipeline input_opts)
  ```

  **Реализация C:** [mongoc-collection.c:2529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-2529)

  Источник: [mongoc-collection.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-257) · [LMX adapter: db.lm2:1832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1832) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [LMX adapter: db.lm2:1832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1832)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fc0f99ebb7520254).

  <a id="reading-method-capi_fc0f99ebb7520254"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

### Изменение документов и команды

| Аргументы | Назначение и использование |
| --- | --- |
| `collection`, `coll` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error`, `reply` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `selector`, `command`, `update`, `document`, `documents`, `n_documents`, `replacement`, `keys` | BSON-описание команды, pipeline, условия выбора или новых данных. Для нескольких документов n_documents задаёт число элементов массива. |
| `opts`, `read_prefs`, `write_concern`, `flags`, `read_concern` | Опции выполнения и правила чтения/подтверждения записи. Передают готовый документ опций или подготовленный объект read/write concern нужной операции. |

- [`db.document\mongoc_collection_command_simple`](../../docs/core_catalog/bindings/db.lm2#L5913)

  **Форма вызова [`mongoc_collection_command_simple`](../../docs/core_catalog/bindings/db.lm2#L5913):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_command_simple(input_collection input_command input_read_prefs input_reply input_error)
  ```

  **Реализация C:** [mongoc-collection.c:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-450)

  Источник: [mongoc-collection.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-82) · [LMX adapter: db.lm2:5895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5895) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [LMX adapter: db.lm2:5895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5895)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_379a7666e9677e70).

  <a id="reading-method-capi_379a7666e9677e70"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5837)

  **Форма вызова [`mongoc_collection_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5837):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_command_with_opts(input_collection input_command input_read_prefs input_opts input_reply input_error)
  ```

  **Реализация C:** [mongoc-collection.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-419)

  Источник: [mongoc-collection.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-74) · [LMX adapter: db.lm2:5816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5816) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [LMX adapter: db.lm2:5816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5816)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f179eb750c3f18ac).

  <a id="reading-method-capi_f179eb750c3f18ac"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_delete_many`](../../docs/core_catalog/bindings/db.lm2#L5631)

  **Форма вызова [`mongoc_collection_delete_many`](../../docs/core_catalog/bindings/db.lm2#L5631):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_delete_many(input_collection input_selector input_opts input_reply input_error)
  ```

  **Реализация C:** [mongoc-collection.c:1857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1857)

  Источник: [mongoc-collection.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-191) · [LMX adapter: db.lm2:5614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5614) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [LMX adapter: db.lm2:5614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5614)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4a7d53ae31706d30).

  <a id="reading-method-capi_4a7d53ae31706d30"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_delete_one`](../../docs/core_catalog/bindings/db.lm2#L5645)

  **Форма вызова [`mongoc_collection_delete_one`](../../docs/core_catalog/bindings/db.lm2#L5645):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_delete_one(input_collection input_selector input_opts input_reply input_error)
  ```

  **Реализация C:** [mongoc-collection.c:1831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1831)

  Источник: [mongoc-collection.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-187) · [LMX adapter: db.lm2:5614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5614) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [LMX adapter: db.lm2:5614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5614)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_147e588cf5cb33f6).

  <a id="reading-method-capi_147e588cf5cb33f6"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_estimated_document_count`](../../docs/core_catalog/bindings/db.lm2#L5891)

  **Форма вызова [`mongoc_collection_estimated_document_count`](../../docs/core_catalog/bindings/db.lm2#L5891):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_estimated_document_count(input_coll input_opts input_read_prefs input_reply input_error)
  ```

  **Реализация C:** [mongoc-collection.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-484)

  Источник: [mongoc-collection.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-269) · [LMX adapter: db.lm2:5873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5873) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [LMX adapter: db.lm2:5873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5873)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0a424a2b5b91b7fd).

  <a id="reading-method-capi_0a424a2b5b91b7fd"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_insert`](../../docs/core_catalog/bindings/db.lm2#L5442)

  **Форма вызова [`mongoc_collection_insert`](../../docs/core_catalog/bindings/db.lm2#L5442):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_insert(input_collection input_flags input_document input_write_concern input_error)
  ```

  **Реализация C:** [mongoc-collection.c:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1129)

  Источник: [mongoc-collection.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-129) · [LMX adapter: db.lm2:5425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5425) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [LMX adapter: db.lm2:5425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5425)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c31a6b5f41419a5b).

  <a id="reading-method-capi_c31a6b5f41419a5b"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_insert_many`](../../docs/core_catalog/bindings/db.lm2#L6006)

  --------------------------------------------------------------------------

  **Результат:** true в случае успеха; в противном случае установлено значение false и @error.

  Если проблема записи не требует проверки результата вставки, тогда может быть возвращено значение true, даже если документ фактически не был вставлен на сервер или кластер MongoDB.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_collection_insert_many`](../../docs/core_catalog/bindings/db.lm2#L6006):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_insert_many(input_collection input_documents input_n_documents input_opts input_reply input_error)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_collection_insert_many --

  Вставляет documents в коллекцию MongoDB.

  parameter:

  </details>

  **Реализация C:** [mongoc-collection.c:1276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1276)

  Источник: [mongoc-collection.c:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1250) · [mongoc-collection.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-140) · [LMX adapter: db.lm2:5987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5987)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9f05639f94bd7562).

  <a id="reading-method-capi_9f05639f94bd7562"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_insert_one`](../../docs/core_catalog/bindings/db.lm2#L5610)

  --------------------------------------------------------------------------

  **Результат:** true в случае успеха; в противном случае установлено значение false и @error.

  Если проблема записи не требует проверки результата вставки, тогда может быть возвращено значение true, даже если документ фактически не был вставлен на сервер или кластер MongoDB.

  --------------------------------------------------------------------------

  **Фрагмент исходного примера:**

  ```c
  str = bson_as_relaxed_extended_json(&reply, NULL);
  printf("%s\n", str);

  insert = BCON_NEW("hello", BCON_UTF8("world"));

  if (!mongoc_collection_insert_one(collection, insert, NULL, NULL, &error)) {
     fprintf(stderr, "%s\n", error.message);
  }

  bson_destroy(insert);
  bson_destroy(&reply);
  bson_destroy(command);
  bson_free(str);
  ```

  Используйте отдельную базу MongoDB без обязательных TLS и SCRAM. Адрес подключения задаётся в командной строке. Лицензия примера — Apache-2.0 plus bundled third-party notices.

  **Форма вызова [`mongoc_collection_insert_one`](../../docs/core_catalog/bindings/db.lm2#L5610):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_insert_one(input_collection input_document input_opts input_reply input_error)
  ```

  <a id="worked-capi_53b6480514cd2f3c"></a>
  **Пример на LMX · `mongoc_collection_insert_one`**

  Сохраним ответ `mongoc_collection_insert_one` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool db.document\mongo_c_driver\mongoc_collection_insert_one(collection document opts reply givenError)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_collection_insert_one --

  Вставить document в MongoDB collection.

  Parameters:

  </details>

  **Реализация C:** [mongoc-collection.c:1184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1184)

  Источник: [mongoc-collection.c:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1159) · [mongoc-collection.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-136) · [LMX adapter: db.lm2:5594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5594)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_53b6480514cd2f3c).

  <a id="reading-method-capi_53b6480514cd2f3c"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_keys_to_index_string`](../../docs/core_catalog/bindings/db.lm2#L8492)

  **Форма вызова [`mongoc_collection_keys_to_index_string`](../../docs/core_catalog/bindings/db.lm2#L8492):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_keys_to_index_string(input_keys)
  ```

  **Реализация C:** [mongoc-collection.c:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-901)

  Источник: [mongoc-collection.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-254) · [LMX adapter: db.lm2:8486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8486) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:8486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8486)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_106cb4dd1eae1d1b).

  <a id="reading-method-capi_106cb4dd1eae1d1b"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_read_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5868)

  **Форма вызова [`mongoc_collection_read_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5868):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_read_write_command_with_opts(input_collection input_command input_read_prefs input_opts input_reply input_error)
  ```

  **Реализация C:** [mongoc-collection.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-394)

  Источник: [mongoc-collection.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-66) · [LMX adapter: db.lm2:5816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5816) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [LMX adapter: db.lm2:5816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5816)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b6b12792ce7f2cf6).

  <a id="reading-method-capi_b6b12792ce7f2cf6"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_remove`](../../docs/core_catalog/bindings/db.lm2#L5486)

  **Форма вызова [`mongoc_collection_remove`](../../docs/core_catalog/bindings/db.lm2#L5486):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_remove(input_collection input_flags input_selector input_write_concern input_error)
  ```

  **Реализация C:** [mongoc-collection.c:1700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1700)

  Источник: [mongoc-collection.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-180) · [LMX adapter: db.lm2:5468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5468) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [LMX adapter: db.lm2:5468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5468)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_019ba0aa544c5f7b).

  <a id="reading-method-capi_019ba0aa544c5f7b"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_replace_one`](../../docs/core_catalog/bindings/db.lm2#L5669)

  **Форма вызова [`mongoc_collection_replace_one`](../../docs/core_catalog/bindings/db.lm2#L5669):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_replace_one(input_collection input_selector input_replacement input_opts input_reply input_error)
  ```

  **Реализация C:** [mongoc-collection.c:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1654)

  Источник: [mongoc-collection.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-172) · [LMX adapter: db.lm2:5650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5650) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [LMX adapter: db.lm2:5650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5650)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0502345d9ecf6db6).

  <a id="reading-method-capi_0502345d9ecf6db6"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L5928)

  --------------------------------------------------------------------------

  **Результат:** Нет.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_collection_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L5928):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_set_read_concern(input_collection input_read_concern)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_collection_set_read_concern --

  Задаёт default read concern для instance collection.

  </details>

  **Реализация C:** [mongoc-collection.c:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1981)

  Источник: [mongoc-collection.c:1964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1964) · [mongoc-collection.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-242) · [LMX adapter: db.lm2:5918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5918)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4be05e724b7e5959).

  <a id="reading-method-capi_4be05e724b7e5959"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L5943)

  --------------------------------------------------------------------------

  **Результат:** Нет.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_collection_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L5943):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_set_read_prefs(input_collection input_read_prefs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_collection_set_read_prefs --

  Задаёт default read preferences для collection instance.

  </details>

  **Реализация C:** [mongoc-collection.c:1924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1924)

  Источник: [mongoc-collection.c:1907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1907) · [mongoc-collection.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-236) · [LMX adapter: db.lm2:5933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a8920181325acf9b).

  <a id="reading-method-capi_a8920181325acf9b"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L5958)

  --------------------------------------------------------------------------

  **Результат:** Нет.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_collection_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L5958):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_set_write_concern(input_collection input_write_concern)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_collection_set_write_concern --

  Задаёт default write concern для instance collection.

  </details>

  **Реализация C:** [mongoc-collection.c:2038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-2038)

  Источник: [mongoc-collection.c:2021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-2021) · [mongoc-collection.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-248) · [LMX adapter: db.lm2:5948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5948)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e2f71d6fc130c937).

  <a id="reading-method-capi_e2f71d6fc130c937"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_update`](../../docs/core_catalog/bindings/db.lm2#L5510)

  **Форма вызова [`mongoc_collection_update`](../../docs/core_catalog/bindings/db.lm2#L5510):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_update(input_collection input_flags input_selector input_update input_write_concern input_error)
  ```

  **Реализация C:** [mongoc-collection.c:1346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1346)

  Источник: [mongoc-collection.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-148) · [LMX adapter: db.lm2:5491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5491) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [LMX adapter: db.lm2:5491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5491)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5ea07ffe7656b5ab).

  <a id="reading-method-capi_5ea07ffe7656b5ab"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_update_many`](../../docs/core_catalog/bindings/db.lm2#L5692)

  **Форма вызова [`mongoc_collection_update_many`](../../docs/core_catalog/bindings/db.lm2#L5692):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_update_many(input_collection input_selector input_update input_opts input_reply input_error)
  ```

  **Реализация C:** [mongoc-collection.c:1609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1609)

  Источник: [mongoc-collection.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-164) · [LMX adapter: db.lm2:5673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5673) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [LMX adapter: db.lm2:5673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5673)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c1ae6cf2719c4f49).

  <a id="reading-method-capi_c1ae6cf2719c4f49"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_update_one`](../../docs/core_catalog/bindings/db.lm2#L5708)

  **Форма вызова [`mongoc_collection_update_one`](../../docs/core_catalog/bindings/db.lm2#L5708):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_update_one(input_collection input_selector input_update input_opts input_reply input_error)
  ```

  **Реализация C:** [mongoc-collection.c:1564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1564)

  Источник: [mongoc-collection.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-156) · [LMX adapter: db.lm2:5673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5673) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [LMX adapter: db.lm2:5673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5673)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_54d2ca4a5d5bc1db).

  <a id="reading-method-capi_54d2ca4a5d5bc1db"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5590)

  **Форма вызова [`mongoc_collection_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5590):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_write_command_with_opts(input_collection input_command input_opts input_reply input_error)
  ```

  **Реализация C:** [mongoc-collection.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-373)

  Источник: [mongoc-collection.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-62) · [LMX adapter: db.lm2:5573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5573) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [LMX adapter: db.lm2:5573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5573)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_33acb8e83776ed9b).

  <a id="reading-method-capi_33acb8e83776ed9b"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

### Имена коллекций в протоколе

| Аргументы | Назначение и использование |
| --- | --- |
| `rpc`, `self`, `client`, `collection`, `db` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `query`, `return_fields_selector`, `keys` | BSON-описание команды, pipeline, условия выбора или новых данных. Для нескольких документов n_documents задаёт число элементов массива. |
| `opts`, `flags` | Опции выполнения и правила чтения/подтверждения записи. Передают готовый документ опций или подготовленный объект read/write concern нужной операции. |
| `full_collection_name`, `ns`, `model`, `number_to_return`, `number_to_skip` | Полное имя коллекции в протоколе и модель команды; number_to_skip/return задают смещение и размер запрошенной порции. |

- [`db.document\mcd_nsinfo_append`](../../docs/core_catalog/bindings/db.lm2#L2345)

  `mcd_nsinfo_append` добавляет `ns`. Ответственность за предотвращение вставки дубликатов лежит на вызывающем абоненте. namespace присваиваются index в порядке вставки, начиная с 0. Возвращает результирующий неотрицательный index в случае успеха. Возвращает -1 в случае ошибки.

  **Форма вызова [`mcd_nsinfo_append`](../../docs/core_catalog/bindings/db.lm2#L2345):**

  ```lm2
  db.document\mongo_c_driver\mcd_nsinfo_append(input_self input_ns input_error)
  ```

  **Реализация C:** [mcd-nsinfo.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.c&lang=ru#line-67)

  Источник: [mcd-nsinfo.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.h&lang=ru#line-33) · [LMX adapter: db.lm2:2331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2331) · [mcd-nsinfo.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.h&lang=ru#line-37) · [LMX adapter: db.lm2:2331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2331)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_11dd6b980bb010e3).

  <a id="reading-method-capi_11dd6b980bb010e3"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mcd_nsinfo_as_document_sequence`](../../docs/core_catalog/bindings/db.lm2#L8505)

  `mcd_nsinfo_as_document_sequence` возвращает последовательность документов. Полезно для создания секции OP_MSG с помощью payloadType=1..

  **Форма вызова [`mcd_nsinfo_as_document_sequence`](../../docs/core_catalog/bindings/db.lm2#L8505):**

  ```lm2
  db.document\mongo_c_driver\mcd_nsinfo_as_document_sequence(input_self)
  ```

  **Реализация C:** [mcd-nsinfo.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.c&lang=ru#line-136)

  Источник: [mcd-nsinfo.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.h&lang=ru#line-48) · [LMX adapter: db.lm2:8497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8497) · [mcd-nsinfo.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.h&lang=ru#line-51) · [LMX adapter: db.lm2:8497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8497)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3308f9c0108fe50d).

  <a id="reading-method-capi_3308f9c0108fe50d"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mcd_nsinfo_destroy`](../../docs/core_catalog/bindings/db.lm2#L10631)

  **Форма вызова [`mcd_nsinfo_destroy`](../../docs/core_catalog/bindings/db.lm2#L10631):**

  ```lm2
  db.document\mongo_c_driver\mcd_nsinfo_destroy(input_self)
  ```

  **Реализация C:** [mcd-nsinfo.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.c&lang=ru#line-47)

  Источник: [mcd-nsinfo.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.h&lang=ru#line-31) · [LMX adapter: db.lm2:10626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10626)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f24b74c5159371bb).

  <a id="reading-method-capi_f24b74c5159371bb"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mcd_nsinfo_find`](../../docs/core_catalog/bindings/db.lm2#L1565)

  `mcd_nsinfo_find` возвращает неотрицательный index, если он найден. Возвращает -1, если не найден.

  **Форма вызова [`mcd_nsinfo_find`](../../docs/core_catalog/bindings/db.lm2#L1565):**

  ```lm2
  db.document\mongo_c_driver\mcd_nsinfo_find(input_self input_ns)
  ```

  **Реализация C:** [mcd-nsinfo.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.c&lang=ru#line-103)

  Источник: [mcd-nsinfo.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.h&lang=ru#line-39) · [LMX adapter: db.lm2:1556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1556) · [mcd-nsinfo.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.h&lang=ru#line-41) · [LMX adapter: db.lm2:1556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1556)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_293aca10b712cad6).

  <a id="reading-method-capi_293aca10b712cad6"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mcd_nsinfo_get_bson_size`](../../docs/core_catalog/bindings/db.lm2#L1197)

  `mcd_nsinfo_get_bson_size` возвращает размер документа BSON { "ns": "<ns>" } Полезно для проверки возможности добавления namespace без превышения ограничения размера.

  **Форма вызова [`mcd_nsinfo_get_bson_size`](../../docs/core_catalog/bindings/db.lm2#L1197):**

  ```lm2
  db.document\mongo_c_driver\mcd_nsinfo_get_bson_size(input_ns)
  ```

  **Реализация C:** [mcd-nsinfo.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.c&lang=ru#line-123)

  Источник: [mcd-nsinfo.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.h&lang=ru#line-43) · [LMX adapter: db.lm2:1190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1190) · [mcd-nsinfo.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.h&lang=ru#line-46) · [LMX adapter: db.lm2:1190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1190)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_95514dafe1643416).

  <a id="reading-method-capi_95514dafe1643416"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`db.document\mcd_nsinfo_new`](../../docs/core_catalog/bindings/db.lm2#L8137)

  **Форма вызова [`mcd_nsinfo_new`](../../docs/core_catalog/bindings/db.lm2#L8137):**

  ```lm2
  db.document\mongo_c_driver\mcd_nsinfo_new()
  ```

  **Реализация C:** [mcd-nsinfo.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.c&lang=ru#line-39)

  Источник: [mcd-nsinfo.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.h&lang=ru#line-28) · [LMX adapter: db.lm2:8132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8132)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0039d14144e7123b).

  <a id="reading-method-capi_0039d14144e7123b"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mcd_rpc_op_delete_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L8516)

  Получите field OP_DELETE fullCollectionName .

  **Форма вызова [`mcd_rpc_op_delete_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L8516):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_delete_get_full_collection_name(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_DELETE.

  </details>

  **Реализация C:** [mcd-rpc.c:2412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2412)

  Источник: [mcd-rpc.h:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-679) · [LMX adapter: db.lm2:8510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8510) · [mcd-rpc.h:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-683) · [LMX adapter: db.lm2:8510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8510)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_dfd563d066c3b7c6).

  <a id="reading-method-capi_dfd563d066c3b7c6"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mcd_rpc_op_delete_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L2358)

  Установите field OP_DELETE fullCollectionName .

  **Форма вызова [`mcd_rpc_op_delete_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L2358):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_delete_set_full_collection_name(input_rpc input_full_collection_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_DELETE.

  </details>

  **Реализация C:** [mcd-rpc.c:2436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2436)

  Источник: [mcd-rpc.h:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-697) · [LMX adapter: db.lm2:2350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2350) · [mcd-rpc.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-701) · [LMX adapter: db.lm2:2350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2350)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c462d916907393e3).

  <a id="reading-method-capi_c462d916907393e3"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mcd_rpc_op_get_more_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L8522)

  Получите field OP_GET_MORE fullCollectionName .

  **Форма вызова [`mcd_rpc_op_get_more_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L8522):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_get_more_get_full_collection_name(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_GET_MORE.

  </details>

  **Реализация C:** [mcd-rpc.c:2354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2354)

  Источник: [mcd-rpc.h:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-642) · [LMX adapter: db.lm2:8510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8510) · [mcd-rpc.h:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-646) · [LMX adapter: db.lm2:8510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8510)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e8c4ad0149297feb).

  <a id="reading-method-capi_e8c4ad0149297feb"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mcd_rpc_op_get_more_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L2365)

  Установите field OP_GET_MORE fullCollectionName .

  **Форма вызова [`mcd_rpc_op_get_more_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L2365):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_get_more_set_full_collection_name(input_rpc input_full_collection_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_GET_MORE.

  </details>

  **Реализация C:** [mcd-rpc.c:2378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2378)

  Источник: [mcd-rpc.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-660) · [LMX adapter: db.lm2:2350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2350) · [mcd-rpc.h:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-664) · [LMX adapter: db.lm2:2350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2350)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3879d3a0054a6f06).

  <a id="reading-method-capi_3879d3a0054a6f06"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mcd_rpc_op_insert_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L8528)

  Получите field OP_INSERT fullCollectionName .

  **Форма вызова [`mcd_rpc_op_insert_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L8528):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_insert_get_full_collection_name(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_INSERT.

  </details>

  **Реализация C:** [mcd-rpc.c:2183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2183)

  Источник: [mcd-rpc.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-524) · [LMX adapter: db.lm2:8510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8510) · [mcd-rpc.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-528) · [LMX adapter: db.lm2:8510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8510)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5c77408985b61824).

  <a id="reading-method-capi_5c77408985b61824"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mcd_rpc_op_insert_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L2372)

  Установите field OP_INSERT fullCollectionName .

  **Форма вызова [`mcd_rpc_op_insert_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L2372):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_insert_set_full_collection_name(input_rpc input_full_collection_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_INSERT.

  </details>

  **Реализация C:** [mcd-rpc.c:2216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2216)

  Источник: [mcd-rpc.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-550) · [LMX adapter: db.lm2:2350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2350) · [mcd-rpc.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-554) · [LMX adapter: db.lm2:2350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2350)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ef7d20b524abdcf4).

  <a id="reading-method-capi_ef7d20b524abdcf4"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mcd_rpc_op_query_get_flags`](../../docs/core_catalog/bindings/db.lm2#L8682)

  Получите field flag OP_QUERY.

  **Форма вызова [`mcd_rpc_op_query_get_flags`](../../docs/core_catalog/bindings/db.lm2#L8682):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_query_get_flags(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_QUERY.

  </details>

  **Реализация C:** [mcd-rpc.c:2245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2245)

  Источник: [mcd-rpc.h:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-565) · [LMX adapter: db.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8616) · [mcd-rpc.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-569) · [LMX adapter: db.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8616)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7766e991e4ec1ead).

  <a id="reading-method-capi_7766e991e4ec1ead"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mcd_rpc_op_query_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L8534)

  Получите field OP_QUERY fullCollectionName .

  **Форма вызова [`mcd_rpc_op_query_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L8534):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_query_get_full_collection_name(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_QUERY.

  </details>

  **Реализация C:** [mcd-rpc.c:2253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2253)

  Источник: [mcd-rpc.h:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-571) · [LMX adapter: db.lm2:8510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8510) · [mcd-rpc.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-575) · [LMX adapter: db.lm2:8510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8510)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_df657d0de1f5d564).

  <a id="reading-method-capi_df657d0de1f5d564"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mcd_rpc_op_query_get_number_to_return`](../../docs/core_catalog/bindings/db.lm2#L8688)

  Получите field OP_QUERY numberToReturn .

  **Форма вызова [`mcd_rpc_op_query_get_number_to_return`](../../docs/core_catalog/bindings/db.lm2#L8688):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_query_get_number_to_return(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_QUERY.

  </details>

  **Реализация C:** [mcd-rpc.c:2269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2269)

  Источник: [mcd-rpc.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-583) · [LMX adapter: db.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8616) · [mcd-rpc.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-587) · [LMX adapter: db.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8616)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7792a88b1c7a549a).

  <a id="reading-method-capi_7792a88b1c7a549a"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mcd_rpc_op_query_get_number_to_skip`](../../docs/core_catalog/bindings/db.lm2#L8694)

  Получите field OP_QUERY numberToSkip .

  **Форма вызова [`mcd_rpc_op_query_get_number_to_skip`](../../docs/core_catalog/bindings/db.lm2#L8694):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_query_get_number_to_skip(input_rpc)
  ```

  <a id="worked-capi_39d3eb84ff82a0b4"></a>
  **Пример на LMX · `mcd_rpc_op_query_get_number_to_skip`**

  Сравним результат `mcd_rpc_op_query_get_number_to_skip` с порогом 16, включая саму границу.

  ```lm2
  measured :int32_t db.document\mongo_c_driver\mcd_rpc_op_query_get_number_to_skip(rpc)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_QUERY.

  </details>

  **Реализация C:** [mcd-rpc.c:2261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2261)

  Источник: [mcd-rpc.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-577) · [LMX adapter: db.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8616) · [mcd-rpc.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-581) · [LMX adapter: db.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8616)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_39d3eb84ff82a0b4).

  <a id="reading-method-capi_39d3eb84ff82a0b4"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mcd_rpc_op_query_get_query`](../../docs/core_catalog/bindings/db.lm2#L8588)

  Получите field запроса OP_QUERY.

  **Форма вызова [`mcd_rpc_op_query_get_query`](../../docs/core_catalog/bindings/db.lm2#L8588):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_query_get_query(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_QUERY.

  </details>

  **Реализация C:** [mcd-rpc.c:2277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2277)

  Источник: [mcd-rpc.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-589) · [LMX adapter: db.lm2:8564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8564) · [mcd-rpc.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-593) · [LMX adapter: db.lm2:8564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8564)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_55f15d9c1d4a0828).

  <a id="reading-method-capi_55f15d9c1d4a0828"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mcd_rpc_op_query_get_return_fields_selector`](../../docs/core_catalog/bindings/db.lm2#L8594)

  Получите field OP_QUERY returnFieldsSelector .

  **Форма вызова [`mcd_rpc_op_query_get_return_fields_selector`](../../docs/core_catalog/bindings/db.lm2#L8594):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_query_get_return_fields_selector(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает `NULL`, если field не установлено.

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_QUERY.

  </details>

  **Реализация C:** [mcd-rpc.c:2285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2285)

  Источник: [mcd-rpc.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-595) · [LMX adapter: db.lm2:8564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8564) · [mcd-rpc.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-601) · [LMX adapter: db.lm2:8564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8564)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6dca7e1f96cc5c2b).

  <a id="reading-method-capi_6dca7e1f96cc5c2b"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mcd_rpc_op_query_set_flags`](../../docs/core_catalog/bindings/db.lm2#L2539)

  Установите field flag OP_QUERY.

  **Форма вызова [`mcd_rpc_op_query_set_flags`](../../docs/core_catalog/bindings/db.lm2#L2539):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_query_set_flags(input_rpc input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_QUERY.

  </details>

  **Реализация C:** [mcd-rpc.c:2293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2293)

  Источник: [mcd-rpc.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-603) · [LMX adapter: db.lm2:2517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2517) · [mcd-rpc.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-607) · [LMX adapter: db.lm2:2517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2517)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8cb5c4493e20b9b5).

  <a id="reading-method-capi_8cb5c4493e20b9b5"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mcd_rpc_op_query_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L2379)

  Установите field OP_QUERY fullCollectionName .

  **Форма вызова [`mcd_rpc_op_query_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L2379):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_query_set_full_collection_name(input_rpc input_full_collection_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_QUERY.

  </details>

  **Реализация C:** [mcd-rpc.c:2302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2302)

  Источник: [mcd-rpc.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-609) · [LMX adapter: db.lm2:2350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2350) · [mcd-rpc.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-613) · [LMX adapter: db.lm2:2350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2350)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d35c63e3e85decd2).

  <a id="reading-method-capi_d35c63e3e85decd2"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mcd_rpc_op_query_set_number_to_return`](../../docs/core_catalog/bindings/db.lm2#L2589)

  Установите field OP_QUERY numberToReturn .

  **Форма вызова [`mcd_rpc_op_query_set_number_to_return`](../../docs/core_catalog/bindings/db.lm2#L2589):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_query_set_number_to_return(input_rpc input_number_to_return)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_QUERY.

  </details>

  **Реализация C:** [mcd-rpc.c:2326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2326)

  Источник: [mcd-rpc.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-621) · [LMX adapter: db.lm2:2574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2574) · [mcd-rpc.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-625) · [LMX adapter: db.lm2:2574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2574)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_84b081522fe08a7c).

  <a id="reading-method-capi_84b081522fe08a7c"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mcd_rpc_op_query_set_number_to_skip`](../../docs/core_catalog/bindings/db.lm2#L2601)

  Установите field OP_QUERY numberToSkip .

  **Форма вызова [`mcd_rpc_op_query_set_number_to_skip`](../../docs/core_catalog/bindings/db.lm2#L2601):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_query_set_number_to_skip(input_rpc input_number_to_skip)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_QUERY.

  </details>

  **Реализация C:** [mcd-rpc.c:2317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2317)

  Источник: [mcd-rpc.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-615) · [LMX adapter: db.lm2:2593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2593) · [mcd-rpc.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-619) · [LMX adapter: db.lm2:2593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2593)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9f9e6fd085bb0249).

  <a id="reading-method-capi_9f9e6fd085bb0249"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mcd_rpc_op_query_set_query`](../../docs/core_catalog/bindings/db.lm2#L2415)

  Установите field запроса OP_QUERY.

  **Форма вызова [`mcd_rpc_op_query_set_query`](../../docs/core_catalog/bindings/db.lm2#L2415):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_query_set_query(input_rpc input_query)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_QUERY.

  </details>

  **Реализация C:** [mcd-rpc.c:2335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2335)

  Источник: [mcd-rpc.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-627) · [LMX adapter: db.lm2:2407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2407) · [mcd-rpc.h:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-631) · [LMX adapter: db.lm2:2407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2407)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3e59abedf8179333).

  <a id="reading-method-capi_3e59abedf8179333"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mcd_rpc_op_query_set_return_fields_selector`](../../docs/core_catalog/bindings/db.lm2#L2427)

  Установите field OP_QUERY returnFieldsSelector .

  **Форма вызова [`mcd_rpc_op_query_set_return_fields_selector`](../../docs/core_catalog/bindings/db.lm2#L2427):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_query_set_return_fields_selector(input_rpc input_return_fields_selector)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. `return_fields_selector` может быть `NULL`, чтобы отключить field.

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_QUERY.

  </details>

  **Реализация C:** [mcd-rpc.c:2344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2344)

  Источник: [mcd-rpc.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-633) · [LMX adapter: db.lm2:2419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2419) · [mcd-rpc.h:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-639) · [LMX adapter: db.lm2:2419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2419)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_93b150f35d970918).

  <a id="reading-method-capi_93b150f35d970918"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mcd_rpc_op_update_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L8540)

  Получите field OP_UPDATE fullCollectionName .

  **Форма вызова [`mcd_rpc_op_update_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L8540):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_update_get_full_collection_name(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_UPDATE.

  </details>

  **Реализация C:** [mcd-rpc.c:2103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2103)

  Источник: [mcd-rpc.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-469) · [LMX adapter: db.lm2:8510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8510) · [mcd-rpc.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-473) · [LMX adapter: db.lm2:8510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8510)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f9f71a58c7b69ddb).

  <a id="reading-method-capi_f9f71a58c7b69ddb"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mcd_rpc_op_update_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L2386)

  Установите field OP_UPDATE fullCollectionName .

  **Форма вызова [`mcd_rpc_op_update_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L2386):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_update_set_full_collection_name(input_rpc input_full_collection_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_UPDATE.

  </details>

  **Реализация C:** [mcd-rpc.c:2135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2135)

  Источник: [mcd-rpc.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-493) · [LMX adapter: db.lm2:2350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2350) · [mcd-rpc.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-497) · [LMX adapter: db.lm2:2350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2350)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fb933726aad8ee19).

  <a id="reading-method-capi_fb933726aad8ee19"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_get_collection`](../../docs/core_catalog/bindings/db.lm2#L4867)

  --------------------------------------------------------------------------

  **Результат:** Недавно выделенный mongoc_collection_t, который следует освободить с помощью mongoc_collection_destroy().

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Фрагмент исходного примера:**

  ```c
  }

  mongoc_client_set_error_api(client, 2);

  bson_init(&query);
  collection = mongoc_client_get_collection(client, "test", collection_name);
  cursor = mongoc_collection_find_with_opts(collection,
                                            &query,
                                            NULL,  /* additional options */
                                            NULL); /* read prefs, NULL for default */

  while (mongoc_cursor_next(cursor, &doc)) {
     str = bson_as_canonical_extended_json(doc, NULL);
  ```

  Используйте отдельную базу MongoDB без обязательных TLS и SCRAM. Адрес подключения задаётся в командной строке. Лицензия примера — Apache-2.0 plus bundled third-party notices.

  **Форма вызова [`mongoc_client_get_collection`](../../docs/core_catalog/bindings/db.lm2#L4867):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_get_collection(input_client input_db input_collection)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_client_get_collection --

  Эта function возвращает новую collection structure с выделенной memory.

  Должно быть именем database, например "test".
  Должно быть именем collection, например "test".

  В приведённом выше случае получится namespace "test.test".

  После завершения работы освободите эту structure с помощью
  mongoc_collection_destroy().

  </details>

  **Реализация C:** [mongoc-client.c:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1430)

  Источник: [mongoc-client.c:1404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1404) · [mongoc-client.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-193) · [LMX adapter: db.lm2:4855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4855)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b475af40113d07e6).

  <a id="reading-method-capi_b475af40113d07e6"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_index_model_destroy`](../../docs/core_catalog/bindings/db.lm2#L11230)

  **Форма вызова [`mongoc_index_model_destroy`](../../docs/core_catalog/bindings/db.lm2#L11230):**

  ```lm2
  db.document\mongo_c_driver\mongoc_index_model_destroy(input_model)
  ```

  **Реализация C:** [mongoc-collection.c:2552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-2552)

  Источник: [mongoc-collection.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-112) · [LMX adapter: db.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11226)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1eab66b5cb25b881).

  <a id="reading-method-capi_1eab66b5cb25b881"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_index_model_new`](../../docs/core_catalog/bindings/db.lm2#L8482)

  **Форма вызова [`mongoc_index_model_new`](../../docs/core_catalog/bindings/db.lm2#L8482):**

  ```lm2
  db.document\mongo_c_driver\mongoc_index_model_new(input_keys input_opts)
  ```

  **Реализация C:** [mongoc-collection.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-2540)

  Источник: [mongoc-collection.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-110) · [LMX adapter: db.lm2:8474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8474) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:8474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8474)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_921a5cdff5cc8b6e).

  <a id="reading-method-capi_921a5cdff5cc8b6e"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)
