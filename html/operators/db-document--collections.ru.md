# Коллекции, запросы и индексы

Коллекции, запросы и индексы — библиотека MongoDB C Driver.

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\document`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| MongoDB C Driver | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L932) | Построение BSON-документов и клиентский API MongoDB. |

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

- [`db\document\mongoc_collection_copy`](../../docs/core_catalog/bindings/db.lm2#L12236)

  **Форма вызова [`mongoc_collection_copy`](../../docs/core_catalog/bindings/db.lm2#L12236):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_copy(input_collection)
  ```

  **Реализация C:** [mongoc-collection.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-266)

  Источник: [mongoc-collection.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-51) · [Адаптер LMX: db.lm2:12230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12230) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [Адаптер LMX: db.lm2:12230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12230)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fd7f67a20ae99302).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_create_indexes_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6105)

  **Форма вызова [`mongoc_collection_create_indexes_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6105):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_create_indexes_with_opts(input_collection input_models input_n_models input_opts input_reply input_error)
  ```

  **Реализация C:** [mongoc-collection.c:2563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-2563)

  Источник: [mongoc-collection.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-115) · [Адаптер LMX: db.lm2:6086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6086) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [Адаптер LMX: db.lm2:6086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6086)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a2e7e22eab893f95).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_destroy`](../../docs/core_catalog/bindings/db.lm2#L12258)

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

  **Форма вызова [`mongoc_collection_destroy`](../../docs/core_catalog/bindings/db.lm2#L12258):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_destroy(input_collection)
  ```

  **Реализация C:** [mongoc-collection.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-214)

  Источник: [mongoc-collection.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-48) · [Адаптер LMX: db.lm2:12253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12253) · [example-client.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fexample-client.c&lang=ru#line-70)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c0cd4e4a96e2dd26).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_drop`](../../docs/core_catalog/bindings/db.lm2#L5633)

  **Форма вызова [`mongoc_collection_drop`](../../docs/core_catalog/bindings/db.lm2#L5633):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_drop(input_collection input_error)
  ```

  **Реализация C:** [mongoc-collection.c:688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-688)

  Источник: [mongoc-collection.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-89) · [Адаптер LMX: db.lm2:5624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5624) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [Адаптер LMX: db.lm2:5624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5624)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d8588330d9e8f8fa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_drop_index`](../../docs/core_catalog/bindings/db.lm2#L5508)

  **Форма вызова [`mongoc_collection_drop_index`](../../docs/core_catalog/bindings/db.lm2#L5508):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_drop_index(input_collection input_index_name input_error)
  ```

  **Реализация C:** [mongoc-collection.c:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-858)

  Источник: [mongoc-collection.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-95) · [Адаптер LMX: db.lm2:5497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5497) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [Адаптер LMX: db.lm2:5497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5497)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_750f8a87e87ad38a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_drop_index_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5527)

  **Форма вызова [`mongoc_collection_drop_index_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5527):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_drop_index_with_opts(input_collection input_index_name input_opts input_error)
  ```

  **Реализация C:** [mongoc-collection.c:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-867)

  Источник: [mongoc-collection.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-98) · [Адаптер LMX: db.lm2:5513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5513) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [Адаптер LMX: db.lm2:5513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5513)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3ace2abaf5f4cb55).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_drop_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5677)

  **Форма вызова [`mongoc_collection_drop_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5677):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_drop_with_opts(input_collection input_opts input_error)
  ```

  **Реализация C:** [mongoc-collection.c:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-786)

  Источник: [mongoc-collection.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-92) · [Адаптер LMX: db.lm2:5665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5665) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [Адаптер LMX: db.lm2:5665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5665)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f52463ee5c7e1ad7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_find_indexes_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5660)

  **Форма вызова [`mongoc_collection_find_indexes_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5660):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_find_indexes_with_opts(input_collection input_opts)
  ```

  **Реализация C:** [mongoc-collection.c:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1093)

  Источник: [mongoc-collection.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-104) · [Адаптер LMX: db.lm2:5651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5651) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [Адаптер LMX: db.lm2:5651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5651)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b82d4ce4786cab77).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_get_name`](../../docs/core_catalog/bindings/db.lm2#L12249)

  --------------------------------------------------------------------------

  **Результат:** string, которую не следует изменять или освобождать.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_collection_get_name`](../../docs/core_catalog/bindings/db.lm2#L12249):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_get_name(input_collection)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_collection_get_name --

  Возвращает имя collection без имени database.

  </details>

  **Реализация C:** [mongoc-collection.c:2070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-2070)

  Источник: [mongoc-collection.c:2053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-2053) · [mongoc-collection.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-251) · [Адаптер LMX: db.lm2:12240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12240)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_14466b09d72fa534).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L10859)

  --------------------------------------------------------------------------

  **Результат:** mongoc_read_concern_t, который не следует изменять или освобождать.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_collection_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L10859):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_get_read_concern(input_collection)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_collection_get_read_concern --

  Получает default read concern для данного collection instance.

  </details>

  **Реализация C:** [mongoc-collection.c:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1956)

  Источник: [mongoc-collection.c:1939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1939) · [mongoc-collection.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-239) · [Адаптер LMX: db.lm2:10850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10850)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5885c6e619e25411).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L10872)

  --------------------------------------------------------------------------

  **Результат:** mongoc_read_prefs_t, который не следует изменять или освобождать.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_collection_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L10872):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_get_read_prefs(input_collection)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_collection_get_read_prefs --

  Получает default read preferences для collection.

  </details>

  **Реализация C:** [mongoc-collection.c:1900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1900)

  Источник: [mongoc-collection.c:1883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1883) · [mongoc-collection.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-233) · [Адаптер LMX: db.lm2:10863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10863)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_136eda23b76304a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L10885)

  --------------------------------------------------------------------------

  **Результат:** mongoc_write_concern_t, который не следует изменять или освобождать.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_collection_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L10885):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_get_write_concern(input_collection)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_collection_get_write_concern --

  Получает default write concern для instance collection.

  </details>

  **Реализация C:** [mongoc-collection.c:2013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-2013)

  Источник: [mongoc-collection.c:1996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1996) · [mongoc-collection.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-245) · [Адаптер LMX: db.lm2:10876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10876)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7ba6dab70c4b3741).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_rename`](../../docs/core_catalog/bindings/db.lm2#L5492)

  --------------------------------------------------------------------------

  **Результат:** правда при успехе; false в случае сбоя и устанавливается @error.

  Побочные эффекты:

  **Форма вызова [`mongoc_collection_rename`](../../docs/core_catalog/bindings/db.lm2#L5492):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_rename(input_collection input_new_db input_new_name input_drop_target_before_rename input_error)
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

  Источник: [mongoc-collection.c:2078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-2078) · [mongoc-collection.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-195) · [Адаптер LMX: db.lm2:5475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5475)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c127ac709206c0e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_rename_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5470)

  **Форма вызова [`mongoc_collection_rename_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5470):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_rename_with_opts(input_collection input_new_db input_new_name input_drop_target_before_rename input_opts input_error)
  ```

  **Реализация C:** [mongoc-collection.c:2112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-2112)

  Источник: [mongoc-collection.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-202) · [Адаптер LMX: db.lm2:5452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5452) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [Адаптер LMX: db.lm2:5452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5452)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cfdabd16fd76989f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_aggregate`](../../docs/core_catalog/bindings/db.lm2#L6438)

  **Форма вызова [`mongoc_database_aggregate`](../../docs/core_catalog/bindings/db.lm2#L6438):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_aggregate(input_db input_pipeline input_opts input_read_prefs)
  ```

  **Реализация C:** [mongoc-database.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-134)

  Источник: [mongoc-database.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-60) · [Адаптер LMX: db.lm2:6423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6423) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=ru#line-36) · [Адаптер LMX: db.lm2:6423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6423)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c8dfb6b7dc1fd17e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Агрегирование данных](https://ru.wikipedia.org/wiki/%D0%90%D0%B3%D1%80%D0%B5%D0%B3%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_create_collection`](../../docs/core_catalog/bindings/db.lm2#L6324)

  **Форма вызова [`mongoc_database_create_collection`](../../docs/core_catalog/bindings/db.lm2#L6324):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_create_collection(input_database input_name input_options input_error)
  ```

  **Реализация C:** [mongoc-database.c:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-1173)

  Источник: [mongoc-database.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-113) · [Адаптер LMX: db.lm2:6310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6310) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=ru#line-36) · [Адаптер LMX: db.lm2:6310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6310)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_571f663c3f157749).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_find_collections_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6362)

  **Форма вызова [`mongoc_database_find_collections_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6362):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_find_collections_with_opts(input_database input_opts)
  ```

  **Реализация C:** [mongoc-database.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-680)

  Источник: [mongoc-database.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-137) · [Адаптер LMX: db.lm2:6353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6353) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=ru#line-36) · [Адаптер LMX: db.lm2:6353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6353)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8ccf32bd97d59620).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_get_collection`](../../docs/core_catalog/bindings/db.lm2#L6248)

  **Форма вызова [`mongoc_database_get_collection`](../../docs/core_catalog/bindings/db.lm2#L6248):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_get_collection(input_database input_name)
  ```

  **Реализация C:** [mongoc-database.c:1214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-1214)

  Источник: [mongoc-database.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-145) · [Адаптер LMX: db.lm2:6240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6240) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=ru#line-36) · [Адаптер LMX: db.lm2:6240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6240)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6a78f48cd47bb473).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_get_collection_names_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6395)

  **Форма вызова [`mongoc_database_get_collection_names_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6395):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_get_collection_names_with_opts(input_database input_opts input_error)
  ```

  **Реализация C:** [mongoc-database.c:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-703)

  Источник: [mongoc-database.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-141) · [Адаптер LMX: db.lm2:6383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6383) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=ru#line-36) · [Адаптер LMX: db.lm2:6383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6383)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_625d53ef0f618e9f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_has_collection`](../../docs/core_catalog/bindings/db.lm2#L6290)

  mongoc_database_has_collection:

  **Результат:** %true, если @name существует, в противном случае %false. @error может быть установлен.

  **Форма вызова [`mongoc_database_has_collection`](../../docs/core_catalog/bindings/db.lm2#L6290):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_has_collection(input_database input_name input_error)
  ```

  <a id="worked-capi_1e8a8612928f6ae1"></a>
  **Пример на LMX · `mongoc_database_has_collection`**

  Сохраним ответ `mongoc_database_has_collection` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := db\document\mongo_c_driver\mongoc_database_has_collection(database name givenError)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [mongoc-database.c:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-635)

  Источник: [mongoc-database.c:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-617) · [mongoc-database.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-110) · [Адаптер LMX: db.lm2:6276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6276)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1e8a8612928f6ae1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Поиск, подсчёт и агрегация

| Аргументы | Назначение и использование |
| --- | --- |
| `collection`, `coll` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error`, `reply` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `pipeline`, `filter`, `command` | BSON-описание команды, pipeline, условия выбора или новых данных. Для нескольких документов n_documents задаёт число элементов массива. |
| `opts`, `read_prefs`, `flags` | Опции выполнения и правила чтения/подтверждения записи. Передают готовый документ опций или подготовленный объект read/write concern нужной операции. |

- [`db\document\mongoc_collection_aggregate`](../../docs/core_catalog/bindings/db.lm2#L5571)

  **Форма вызова [`mongoc_collection_aggregate`](../../docs/core_catalog/bindings/db.lm2#L5571):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_aggregate(input_collection input_flags input_pipeline input_opts input_read_prefs)
  ```

  **Реализация C:** [mongoc-collection.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-282)

  Источник: [mongoc-collection.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-41) · [Адаптер LMX: db.lm2:5554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5554) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [Адаптер LMX: db.lm2:5554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5554)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7d8e01bb101c8e66).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Агрегирование данных](https://ru.wikipedia.org/wiki/%D0%90%D0%B3%D1%80%D0%B5%D0%B3%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_count_documents`](../../docs/core_catalog/bindings/db.lm2#L5888)

  **Форма вызова [`mongoc_collection_count_documents`](../../docs/core_catalog/bindings/db.lm2#L5888):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_count_documents(input_coll input_filter input_opts input_read_prefs input_reply input_error)
  ```

  **Реализация C:** [mongoc-collection.c:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-600)

  Источник: [mongoc-collection.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-261) · [Адаптер LMX: db.lm2:5867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5867) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [Адаптер LMX: db.lm2:5867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5867)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f8a90be440a19139).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_find_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5908)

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

  **Форма вызова [`mongoc_collection_find_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5908):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_find_with_opts(input_collection input_filter input_opts input_read_prefs)
  ```

  <a id="worked-capi_bdd1c714b8d57024"></a>
  **Пример на LMX · `mongoc_collection_find_with_opts`**

  Сохраним адрес, возвращённый `mongoc_collection_find_with_opts`, и проверим его перед обращением к данным.

  ```lm2
  @db\document\mongo_c_driver\mongoc_cursor_t: address := db\document\mongo_c_driver\mongoc_collection_find_with_opts(collection filter opts read_prefs)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_collection_find_with_opts --

  Создаёт cursor с query filter. Все остальные options
  задаются в BSON document произвольной формы.

  parameter:

  </details>

  **Реализация C:** [mongoc-collection.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-328)

  Источник: [mongoc-collection.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-300) · [mongoc-collection.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-123) · [Адаптер LMX: db.lm2:5893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5893)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bdd1c714b8d57024).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_read_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5976)

  **Форма вызова [`mongoc_collection_read_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5976):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_read_command_with_opts(input_collection input_command input_read_prefs input_opts input_reply input_error)
  ```

  **Реализация C:** [mongoc-collection.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-348)

  Источник: [mongoc-collection.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-54) · [Адаптер LMX: db.lm2:5939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5939) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [Адаптер LMX: db.lm2:5939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5939)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d5be267366dcaa4e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_watch`](../../docs/core_catalog/bindings/db.lm2#L1922)

  **Форма вызова [`mongoc_collection_watch`](../../docs/core_catalog/bindings/db.lm2#L1922):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_watch(input_coll input_pipeline input_opts)
  ```

  **Реализация C:** [mongoc-collection.c:2529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-2529)

  Источник: [mongoc-collection.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-257) · [Адаптер LMX: db.lm2:1910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1910) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [Адаптер LMX: db.lm2:1910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1910)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fc0f99ebb7520254).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Изменение документов и команды

| Аргументы | Назначение и использование |
| --- | --- |
| `collection`, `coll` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error`, `reply` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `selector`, `command`, `update`, `document`, `documents`, `n_documents`, `replacement`, `keys` | BSON-описание команды, pipeline, условия выбора или новых данных. Для нескольких документов n_documents задаёт число элементов массива. |
| `opts`, `read_prefs`, `write_concern`, `flags`, `read_concern` | Опции выполнения и правила чтения/подтверждения записи. Передают готовый документ опций или подготовленный объект read/write concern нужной операции. |

- [`db\document\mongoc_collection_command_simple`](../../docs/core_catalog/bindings/db.lm2#L6036)

  **Форма вызова [`mongoc_collection_command_simple`](../../docs/core_catalog/bindings/db.lm2#L6036):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_command_simple(input_collection input_command input_read_prefs input_reply input_error)
  ```

  **Реализация C:** [mongoc-collection.c:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-450)

  Источник: [mongoc-collection.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-82) · [Адаптер LMX: db.lm2:6018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6018) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [Адаптер LMX: db.lm2:6018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6018)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_379a7666e9677e70).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5960)

  **Форма вызова [`mongoc_collection_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5960):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_command_with_opts(input_collection input_command input_read_prefs input_opts input_reply input_error)
  ```

  **Реализация C:** [mongoc-collection.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-419)

  Источник: [mongoc-collection.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-74) · [Адаптер LMX: db.lm2:5939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5939) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [Адаптер LMX: db.lm2:5939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5939)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f179eb750c3f18ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_delete_many`](../../docs/core_catalog/bindings/db.lm2#L5743)

  **Форма вызова [`mongoc_collection_delete_many`](../../docs/core_catalog/bindings/db.lm2#L5743):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_delete_many(input_collection input_selector input_opts input_reply input_error)
  ```

  **Реализация C:** [mongoc-collection.c:1857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1857)

  Источник: [mongoc-collection.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-191) · [Адаптер LMX: db.lm2:5725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5725) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [Адаптер LMX: db.lm2:5725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5725)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4a7d53ae31706d30).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_delete_one`](../../docs/core_catalog/bindings/db.lm2#L5757)

  **Форма вызова [`mongoc_collection_delete_one`](../../docs/core_catalog/bindings/db.lm2#L5757):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_delete_one(input_collection input_selector input_opts input_reply input_error)
  ```

  **Реализация C:** [mongoc-collection.c:1831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1831)

  Источник: [mongoc-collection.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-187) · [Адаптер LMX: db.lm2:5725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5725) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [Адаптер LMX: db.lm2:5725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5725)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_147e588cf5cb33f6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_estimated_document_count`](../../docs/core_catalog/bindings/db.lm2#L6014)

  **Форма вызова [`mongoc_collection_estimated_document_count`](../../docs/core_catalog/bindings/db.lm2#L6014):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_estimated_document_count(input_coll input_opts input_read_prefs input_reply input_error)
  ```

  **Реализация C:** [mongoc-collection.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-484)

  Источник: [mongoc-collection.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-269) · [Адаптер LMX: db.lm2:5996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5996) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [Адаптер LMX: db.lm2:5996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5996)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0a424a2b5b91b7fd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_insert`](../../docs/core_catalog/bindings/db.lm2#L5549)

  **Форма вызова [`mongoc_collection_insert`](../../docs/core_catalog/bindings/db.lm2#L5549):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_insert(input_collection input_flags input_document input_write_concern input_error)
  ```

  **Реализация C:** [mongoc-collection.c:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1129)

  Источник: [mongoc-collection.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-129) · [Адаптер LMX: db.lm2:5532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5532) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [Адаптер LMX: db.lm2:5532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5532)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c31a6b5f41419a5b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_insert_many`](../../docs/core_catalog/bindings/db.lm2#L6129)

  --------------------------------------------------------------------------

  **Результат:** true в случае успеха; в противном случае установлено значение false и @error.

  Если проблема записи не требует проверки результата вставки, тогда может быть возвращено значение true, даже если документ фактически не был вставлен на сервер или кластер MongoDB.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_collection_insert_many`](../../docs/core_catalog/bindings/db.lm2#L6129):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_insert_many(input_collection input_documents input_n_documents input_opts input_reply input_error)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_collection_insert_many --

  Вставляет documents в коллекцию MongoDB.

  parameter:

  </details>

  **Реализация C:** [mongoc-collection.c:1276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1276)

  Источник: [mongoc-collection.c:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1250) · [mongoc-collection.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-140) · [Адаптер LMX: db.lm2:6110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6110)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9f05639f94bd7562).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_insert_one`](../../docs/core_catalog/bindings/db.lm2#L5721)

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

  **Форма вызова [`mongoc_collection_insert_one`](../../docs/core_catalog/bindings/db.lm2#L5721):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_insert_one(input_collection input_document input_opts input_reply input_error)
  ```

  <a id="worked-capi_53b6480514cd2f3c"></a>
  **Пример на LMX · `mongoc_collection_insert_one`**

  Сохраним ответ `mongoc_collection_insert_one` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := db\document\mongo_c_driver\mongoc_collection_insert_one(collection document opts reply givenError)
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

  Источник: [mongoc-collection.c:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1159) · [mongoc-collection.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-136) · [Адаптер LMX: db.lm2:5704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5704)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_53b6480514cd2f3c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_keys_to_index_string`](../../docs/core_catalog/bindings/db.lm2#L9731)

  **Форма вызова [`mongoc_collection_keys_to_index_string`](../../docs/core_catalog/bindings/db.lm2#L9731):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_keys_to_index_string(input_keys)
  ```

  **Реализация C:** [mongoc-collection.c:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-901)

  Источник: [mongoc-collection.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-254) · [Адаптер LMX: db.lm2:9725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9725) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: db.lm2:9725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9725)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_106cb4dd1eae1d1b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_read_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5991)

  **Форма вызова [`mongoc_collection_read_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5991):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_read_write_command_with_opts(input_collection input_command input_read_prefs input_opts input_reply input_error)
  ```

  **Реализация C:** [mongoc-collection.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-394)

  Источник: [mongoc-collection.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-66) · [Адаптер LMX: db.lm2:5939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5939) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [Адаптер LMX: db.lm2:5939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5939)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b6b12792ce7f2cf6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_remove`](../../docs/core_catalog/bindings/db.lm2#L5594)

  **Форма вызова [`mongoc_collection_remove`](../../docs/core_catalog/bindings/db.lm2#L5594):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_remove(input_collection input_flags input_selector input_write_concern input_error)
  ```

  **Реализация C:** [mongoc-collection.c:1700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1700)

  Источник: [mongoc-collection.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-180) · [Адаптер LMX: db.lm2:5576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5576) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [Адаптер LMX: db.lm2:5576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5576)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_019ba0aa544c5f7b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_replace_one`](../../docs/core_catalog/bindings/db.lm2#L5783)

  **Форма вызова [`mongoc_collection_replace_one`](../../docs/core_catalog/bindings/db.lm2#L5783):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_replace_one(input_collection input_selector input_replacement input_opts input_reply input_error)
  ```

  **Реализация C:** [mongoc-collection.c:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1654)

  Источник: [mongoc-collection.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-172) · [Адаптер LMX: db.lm2:5762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5762) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [Адаптер LMX: db.lm2:5762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5762)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0502345d9ecf6db6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L6051)

  --------------------------------------------------------------------------

  **Результат:** Нет.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_collection_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L6051):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_set_read_concern(input_collection input_read_concern)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_collection_set_read_concern --

  Задаёт default read concern для instance collection.

  </details>

  **Реализация C:** [mongoc-collection.c:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1981)

  Источник: [mongoc-collection.c:1964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1964) · [mongoc-collection.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-242) · [Адаптер LMX: db.lm2:6041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6041)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4be05e724b7e5959).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L6066)

  --------------------------------------------------------------------------

  **Результат:** Нет.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_collection_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L6066):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_set_read_prefs(input_collection input_read_prefs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_collection_set_read_prefs --

  Задаёт default read preferences для collection instance.

  </details>

  **Реализация C:** [mongoc-collection.c:1924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1924)

  Источник: [mongoc-collection.c:1907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1907) · [mongoc-collection.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-236) · [Адаптер LMX: db.lm2:6056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6056)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a8920181325acf9b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L6081)

  --------------------------------------------------------------------------

  **Результат:** Нет.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_collection_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L6081):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_set_write_concern(input_collection input_write_concern)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_collection_set_write_concern --

  Задаёт default write concern для instance collection.

  </details>

  **Реализация C:** [mongoc-collection.c:2038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-2038)

  Источник: [mongoc-collection.c:2021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-2021) · [mongoc-collection.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-248) · [Адаптер LMX: db.lm2:6071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6071)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e2f71d6fc130c937).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_update`](../../docs/core_catalog/bindings/db.lm2#L5619)

  **Форма вызова [`mongoc_collection_update`](../../docs/core_catalog/bindings/db.lm2#L5619):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_update(input_collection input_flags input_selector input_update input_write_concern input_error)
  ```

  **Реализация C:** [mongoc-collection.c:1346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1346)

  Источник: [mongoc-collection.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-148) · [Адаптер LMX: db.lm2:5599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5599) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [Адаптер LMX: db.lm2:5599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5599)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5ea07ffe7656b5ab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_update_many`](../../docs/core_catalog/bindings/db.lm2#L5808)

  **Форма вызова [`mongoc_collection_update_many`](../../docs/core_catalog/bindings/db.lm2#L5808):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_update_many(input_collection input_selector input_update input_opts input_reply input_error)
  ```

  **Реализация C:** [mongoc-collection.c:1609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1609)

  Источник: [mongoc-collection.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-164) · [Адаптер LMX: db.lm2:5787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5787) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [Адаптер LMX: db.lm2:5787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5787)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c1ae6cf2719c4f49).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_update_one`](../../docs/core_catalog/bindings/db.lm2#L5824)

  **Форма вызова [`mongoc_collection_update_one`](../../docs/core_catalog/bindings/db.lm2#L5824):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_update_one(input_collection input_selector input_update input_opts input_reply input_error)
  ```

  **Реализация C:** [mongoc-collection.c:1564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-1564)

  Источник: [mongoc-collection.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-156) · [Адаптер LMX: db.lm2:5787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5787) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [Адаптер LMX: db.lm2:5787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5787)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_54d2ca4a5d5bc1db).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_collection_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5700)

  **Форма вызова [`mongoc_collection_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5700):**

  ```lm2
  db\document\mongo_c_driver\mongoc_collection_write_command_with_opts(input_collection input_command input_opts input_reply input_error)
  ```

  **Реализация C:** [mongoc-collection.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-373)

  Источник: [mongoc-collection.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-62) · [Адаптер LMX: db.lm2:5682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5682) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [Адаптер LMX: db.lm2:5682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5682)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_33acb8e83776ed9b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Имена коллекций в протоколе

| Аргументы | Назначение и использование |
| --- | --- |
| `rpc`, `self`, `client`, `collection`, `db` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `query`, `return_fields_selector`, `keys` | BSON-описание команды, pipeline, условия выбора или новых данных. Для нескольких документов n_documents задаёт число элементов массива. |
| `opts`, `flags` | Опции выполнения и правила чтения/подтверждения записи. Передают готовый документ опций или подготовленный объект read/write concern нужной операции. |
| `full_collection_name`, `ns`, `model`, `number_to_return`, `number_to_skip` | Полное имя коллекции в протоколе и модель команды; number_to_skip/return задают смещение и размер запрошенной порции. |

- [`db\document\mcd_nsinfo_append`](../../docs/core_catalog/bindings/db.lm2#L2431)

  `mcd_nsinfo_append` добавляет `ns`. Ответственность за предотвращение вставки дубликатов лежит на вызывающем абоненте. namespace присваиваются index в порядке вставки, начиная с 0. Возвращает результирующий неотрицательный index в случае успеха. Возвращает -1 в случае ошибки.

  **Форма вызова [`mcd_nsinfo_append`](../../docs/core_catalog/bindings/db.lm2#L2431):**

  ```lm2
  db\document\mongo_c_driver\mcd_nsinfo_append(input_self input_ns input_error)
  ```

  **Реализация C:** [mcd-nsinfo.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.c&lang=ru#line-67)

  Источник: [mcd-nsinfo.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.h&lang=ru#line-33) · [Адаптер LMX: db.lm2:2417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2417) · [mcd-nsinfo.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.h&lang=ru#line-37) · [Адаптер LMX: db.lm2:2417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2417)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_11dd6b980bb010e3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mcd_nsinfo_as_document_sequence`](../../docs/core_catalog/bindings/db.lm2#L9744)

  `mcd_nsinfo_as_document_sequence` возвращает последовательность документов. Полезно для создания секции OP_MSG с помощью payloadType=1..

  **Форма вызова [`mcd_nsinfo_as_document_sequence`](../../docs/core_catalog/bindings/db.lm2#L9744):**

  ```lm2
  db\document\mongo_c_driver\mcd_nsinfo_as_document_sequence(input_self)
  ```

  **Реализация C:** [mcd-nsinfo.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.c&lang=ru#line-136)

  Источник: [mcd-nsinfo.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.h&lang=ru#line-48) · [Адаптер LMX: db.lm2:9736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9736) · [mcd-nsinfo.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.h&lang=ru#line-51) · [Адаптер LMX: db.lm2:9736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9736)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3308f9c0108fe50d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mcd_nsinfo_destroy`](../../docs/core_catalog/bindings/db.lm2#L11870)

  **Форма вызова [`mcd_nsinfo_destroy`](../../docs/core_catalog/bindings/db.lm2#L11870):**

  ```lm2
  db\document\mongo_c_driver\mcd_nsinfo_destroy(input_self)
  ```

  **Реализация C:** [mcd-nsinfo.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.c&lang=ru#line-47)

  Источник: [mcd-nsinfo.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.h&lang=ru#line-31) · [Адаптер LMX: db.lm2:11865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11865)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f24b74c5159371bb).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mcd_nsinfo_find`](../../docs/core_catalog/bindings/db.lm2#L1641)

  `mcd_nsinfo_find` возвращает неотрицательный index, если он найден. Возвращает -1, если не найден.

  **Форма вызова [`mcd_nsinfo_find`](../../docs/core_catalog/bindings/db.lm2#L1641):**

  ```lm2
  db\document\mongo_c_driver\mcd_nsinfo_find(input_self input_ns)
  ```

  **Реализация C:** [mcd-nsinfo.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.c&lang=ru#line-103)

  Источник: [mcd-nsinfo.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.h&lang=ru#line-39) · [Адаптер LMX: db.lm2:1632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1632) · [mcd-nsinfo.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.h&lang=ru#line-41) · [Адаптер LMX: db.lm2:1632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1632)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_293aca10b712cad6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mcd_nsinfo_get_bson_size`](../../docs/core_catalog/bindings/db.lm2#L1206)

  `mcd_nsinfo_get_bson_size` возвращает размер документа BSON { "ns": "<ns>" } Полезно для проверки возможности добавления namespace без превышения ограничения размера.

  **Форма вызова [`mcd_nsinfo_get_bson_size`](../../docs/core_catalog/bindings/db.lm2#L1206):**

  ```lm2
  db\document\mongo_c_driver\mcd_nsinfo_get_bson_size(input_ns)
  ```

  **Реализация C:** [mcd-nsinfo.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.c&lang=ru#line-123)

  Источник: [mcd-nsinfo.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.h&lang=ru#line-43) · [Адаптер LMX: db.lm2:1199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1199) · [mcd-nsinfo.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.h&lang=ru#line-46) · [Адаптер LMX: db.lm2:1199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1199)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_95514dafe1643416).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mcd_nsinfo_new`](../../docs/core_catalog/bindings/db.lm2#L9375)

  **Форма вызова [`mcd_nsinfo_new`](../../docs/core_catalog/bindings/db.lm2#L9375):**

  ```lm2
  db\document\mongo_c_driver\mcd_nsinfo_new()
  ```

  **Реализация C:** [mcd-nsinfo.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.c&lang=ru#line-39)

  Источник: [mcd-nsinfo.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-nsinfo.h&lang=ru#line-28) · [Адаптер LMX: db.lm2:9370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9370)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0039d14144e7123b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mcd_rpc_op_delete_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L9755)

  Получите field OP_DELETE fullCollectionName .

  **Форма вызова [`mcd_rpc_op_delete_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L9755):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_delete_get_full_collection_name(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_DELETE.

  </details>

  **Реализация C:** [mcd-rpc.c:2412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2412)

  Источник: [mcd-rpc.h:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-679) · [Адаптер LMX: db.lm2:9749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9749) · [mcd-rpc.h:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-683) · [Адаптер LMX: db.lm2:9749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9749)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_dfd563d066c3b7c6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:683 (mongo_c_driver: mcd_rpc_op_delete_get_full_collection_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-683) · [Адаптер LMX: db.lm2:9749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9749)

- [`db\document\mcd_rpc_op_delete_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L2444)

  Установите field OP_DELETE fullCollectionName .

  **Форма вызова [`mcd_rpc_op_delete_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L2444):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_delete_set_full_collection_name(input_rpc input_full_collection_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_DELETE.

  </details>

  **Реализация C:** [mcd-rpc.c:2436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2436)

  Источник: [mcd-rpc.h:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-697) · [Адаптер LMX: db.lm2:2436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2436) · [mcd-rpc.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-701) · [Адаптер LMX: db.lm2:2436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2436)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c462d916907393e3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:701 (mongo_c_driver: mcd_rpc_op_delete_set_full_collection_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-701) · [Адаптер LMX: db.lm2:2436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2436)

- [`db\document\mcd_rpc_op_get_more_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L9761)

  Получите field OP_GET_MORE fullCollectionName .

  **Форма вызова [`mcd_rpc_op_get_more_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L9761):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_get_more_get_full_collection_name(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_GET_MORE.

  </details>

  **Реализация C:** [mcd-rpc.c:2354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2354)

  Источник: [mcd-rpc.h:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-642) · [Адаптер LMX: db.lm2:9749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9749) · [mcd-rpc.h:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-646) · [Адаптер LMX: db.lm2:9749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9749)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e8c4ad0149297feb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:646 (mongo_c_driver: mcd_rpc_op_get_more_get_full_collection_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-646) · [Адаптер LMX: db.lm2:9749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9749)

- [`db\document\mcd_rpc_op_get_more_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L2451)

  Установите field OP_GET_MORE fullCollectionName .

  **Форма вызова [`mcd_rpc_op_get_more_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L2451):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_get_more_set_full_collection_name(input_rpc input_full_collection_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_GET_MORE.

  </details>

  **Реализация C:** [mcd-rpc.c:2378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2378)

  Источник: [mcd-rpc.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-660) · [Адаптер LMX: db.lm2:2436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2436) · [mcd-rpc.h:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-664) · [Адаптер LMX: db.lm2:2436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2436)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3879d3a0054a6f06).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:664 (mongo_c_driver: mcd_rpc_op_get_more_set_full_collection_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-664) · [Адаптер LMX: db.lm2:2436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2436)

- [`db\document\mcd_rpc_op_insert_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L9767)

  Получите field OP_INSERT fullCollectionName .

  **Форма вызова [`mcd_rpc_op_insert_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L9767):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_insert_get_full_collection_name(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_INSERT.

  </details>

  **Реализация C:** [mcd-rpc.c:2183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2183)

  Источник: [mcd-rpc.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-524) · [Адаптер LMX: db.lm2:9749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9749) · [mcd-rpc.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-528) · [Адаптер LMX: db.lm2:9749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9749)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5c77408985b61824).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:528 (mongo_c_driver: mcd_rpc_op_insert_get_full_collection_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-528) · [Адаптер LMX: db.lm2:9749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9749)

- [`db\document\mcd_rpc_op_insert_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L2458)

  Установите field OP_INSERT fullCollectionName .

  **Форма вызова [`mcd_rpc_op_insert_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L2458):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_insert_set_full_collection_name(input_rpc input_full_collection_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_INSERT.

  </details>

  **Реализация C:** [mcd-rpc.c:2216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2216)

  Источник: [mcd-rpc.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-550) · [Адаптер LMX: db.lm2:2436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2436) · [mcd-rpc.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-554) · [Адаптер LMX: db.lm2:2436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2436)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ef7d20b524abdcf4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:554 (mongo_c_driver: mcd_rpc_op_insert_set_full_collection_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-554) · [Адаптер LMX: db.lm2:2436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2436)

- [`db\document\mcd_rpc_op_query_get_flags`](../../docs/core_catalog/bindings/db.lm2#L9921)

  Получите field flag OP_QUERY.

  **Форма вызова [`mcd_rpc_op_query_get_flags`](../../docs/core_catalog/bindings/db.lm2#L9921):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_query_get_flags(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_QUERY.

  </details>

  **Реализация C:** [mcd-rpc.c:2245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2245)

  Источник: [mcd-rpc.h:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-565) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855) · [mcd-rpc.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-569) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7766e991e4ec1ead).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:569 (mongo_c_driver: mcd_rpc_op_query_get_flags)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-569) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855)

- [`db\document\mcd_rpc_op_query_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L9773)

  Получите field OP_QUERY fullCollectionName .

  **Форма вызова [`mcd_rpc_op_query_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L9773):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_query_get_full_collection_name(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_QUERY.

  </details>

  **Реализация C:** [mcd-rpc.c:2253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2253)

  Источник: [mcd-rpc.h:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-571) · [Адаптер LMX: db.lm2:9749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9749) · [mcd-rpc.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-575) · [Адаптер LMX: db.lm2:9749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9749)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_df657d0de1f5d564).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:575 (mongo_c_driver: mcd_rpc_op_query_get_full_collection_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-575) · [Адаптер LMX: db.lm2:9749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9749)

- [`db\document\mcd_rpc_op_query_get_number_to_return`](../../docs/core_catalog/bindings/db.lm2#L9927)

  Получите field OP_QUERY numberToReturn .

  **Форма вызова [`mcd_rpc_op_query_get_number_to_return`](../../docs/core_catalog/bindings/db.lm2#L9927):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_query_get_number_to_return(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_QUERY.

  </details>

  **Реализация C:** [mcd-rpc.c:2269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2269)

  Источник: [mcd-rpc.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-583) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855) · [mcd-rpc.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-587) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7792a88b1c7a549a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:587 (mongo_c_driver: mcd_rpc_op_query_get_number_to_return)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-587) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855)

- [`db\document\mcd_rpc_op_query_get_number_to_skip`](../../docs/core_catalog/bindings/db.lm2#L9933)

  Получите field OP_QUERY numberToSkip .

  **Форма вызова [`mcd_rpc_op_query_get_number_to_skip`](../../docs/core_catalog/bindings/db.lm2#L9933):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_query_get_number_to_skip(input_rpc)
  ```

  <a id="worked-capi_39d3eb84ff82a0b4"></a>
  **Пример на LMX · `mcd_rpc_op_query_get_number_to_skip`**

  Сравним результат `mcd_rpc_op_query_get_number_to_skip` с порогом 16, включая саму границу.

  ```lm2
  int32_t: measured := db\document\mongo_c_driver\mcd_rpc_op_query_get_number_to_skip(rpc)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_QUERY.

  </details>

  **Реализация C:** [mcd-rpc.c:2261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2261)

  Источник: [mcd-rpc.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-577) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855) · [mcd-rpc.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-581) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_39d3eb84ff82a0b4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:581 (mongo_c_driver: mcd_rpc_op_query_get_number_to_skip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-581) · [Адаптер LMX: db.lm2:9855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9855)

- [`db\document\mcd_rpc_op_query_get_query`](../../docs/core_catalog/bindings/db.lm2#L9827)

  Получите field запроса OP_QUERY.

  **Форма вызова [`mcd_rpc_op_query_get_query`](../../docs/core_catalog/bindings/db.lm2#L9827):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_query_get_query(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_QUERY.

  </details>

  **Реализация C:** [mcd-rpc.c:2277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2277)

  Источник: [mcd-rpc.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-589) · [Адаптер LMX: db.lm2:9803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9803) · [mcd-rpc.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-593) · [Адаптер LMX: db.lm2:9803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9803)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_55f15d9c1d4a0828).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:593 (mongo_c_driver: mcd_rpc_op_query_get_query)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-593) · [Адаптер LMX: db.lm2:9803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9803)

- [`db\document\mcd_rpc_op_query_get_return_fields_selector`](../../docs/core_catalog/bindings/db.lm2#L9833)

  Получите field OP_QUERY returnFieldsSelector .

  **Форма вызова [`mcd_rpc_op_query_get_return_fields_selector`](../../docs/core_catalog/bindings/db.lm2#L9833):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_query_get_return_fields_selector(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает `NULL`, если field не установлено.

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_QUERY.

  </details>

  **Реализация C:** [mcd-rpc.c:2285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2285)

  Источник: [mcd-rpc.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-595) · [Адаптер LMX: db.lm2:9803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9803) · [mcd-rpc.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-601) · [Адаптер LMX: db.lm2:9803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9803)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6dca7e1f96cc5c2b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:601 (mongo_c_driver: mcd_rpc_op_query_get_return_fields_selector)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-601) · [Адаптер LMX: db.lm2:9803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9803)

- [`db\document\mcd_rpc_op_query_set_flags`](../../docs/core_catalog/bindings/db.lm2#L2625)

  Установите field flag OP_QUERY.

  **Форма вызова [`mcd_rpc_op_query_set_flags`](../../docs/core_catalog/bindings/db.lm2#L2625):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_query_set_flags(input_rpc input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_QUERY.

  </details>

  **Реализация C:** [mcd-rpc.c:2293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2293)

  Источник: [mcd-rpc.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-603) · [Адаптер LMX: db.lm2:2603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2603) · [mcd-rpc.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-607) · [Адаптер LMX: db.lm2:2603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2603)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8cb5c4493e20b9b5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:607 (mongo_c_driver: mcd_rpc_op_query_set_flags)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-607) · [Адаптер LMX: db.lm2:2603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2603)

- [`db\document\mcd_rpc_op_query_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L2465)

  Установите field OP_QUERY fullCollectionName .

  **Форма вызова [`mcd_rpc_op_query_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L2465):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_query_set_full_collection_name(input_rpc input_full_collection_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_QUERY.

  </details>

  **Реализация C:** [mcd-rpc.c:2302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2302)

  Источник: [mcd-rpc.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-609) · [Адаптер LMX: db.lm2:2436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2436) · [mcd-rpc.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-613) · [Адаптер LMX: db.lm2:2436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2436)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d35c63e3e85decd2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:613 (mongo_c_driver: mcd_rpc_op_query_set_full_collection_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-613) · [Адаптер LMX: db.lm2:2436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2436)

- [`db\document\mcd_rpc_op_query_set_number_to_return`](../../docs/core_catalog/bindings/db.lm2#L2675)

  Установите field OP_QUERY numberToReturn .

  **Форма вызова [`mcd_rpc_op_query_set_number_to_return`](../../docs/core_catalog/bindings/db.lm2#L2675):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_query_set_number_to_return(input_rpc input_number_to_return)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_QUERY.

  </details>

  **Реализация C:** [mcd-rpc.c:2326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2326)

  Источник: [mcd-rpc.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-621) · [Адаптер LMX: db.lm2:2660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2660) · [mcd-rpc.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-625) · [Адаптер LMX: db.lm2:2660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2660)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_84b081522fe08a7c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:625 (mongo_c_driver: mcd_rpc_op_query_set_number_to_return)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-625) · [Адаптер LMX: db.lm2:2660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2660)

- [`db\document\mcd_rpc_op_query_set_number_to_skip`](../../docs/core_catalog/bindings/db.lm2#L2687)

  Установите field OP_QUERY numberToSkip .

  **Форма вызова [`mcd_rpc_op_query_set_number_to_skip`](../../docs/core_catalog/bindings/db.lm2#L2687):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_query_set_number_to_skip(input_rpc input_number_to_skip)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_QUERY.

  </details>

  **Реализация C:** [mcd-rpc.c:2317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2317)

  Источник: [mcd-rpc.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-615) · [Адаптер LMX: db.lm2:2679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2679) · [mcd-rpc.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-619) · [Адаптер LMX: db.lm2:2679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2679)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9f9e6fd085bb0249).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:619 (mongo_c_driver: mcd_rpc_op_query_set_number_to_skip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-619) · [Адаптер LMX: db.lm2:2679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2679)

- [`db\document\mcd_rpc_op_query_set_query`](../../docs/core_catalog/bindings/db.lm2#L2501)

  Установите field запроса OP_QUERY.

  **Форма вызова [`mcd_rpc_op_query_set_query`](../../docs/core_catalog/bindings/db.lm2#L2501):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_query_set_query(input_rpc input_query)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_QUERY.

  </details>

  **Реализация C:** [mcd-rpc.c:2335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2335)

  Источник: [mcd-rpc.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-627) · [Адаптер LMX: db.lm2:2493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2493) · [mcd-rpc.h:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-631) · [Адаптер LMX: db.lm2:2493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2493)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3e59abedf8179333).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:631 (mongo_c_driver: mcd_rpc_op_query_set_query)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-631) · [Адаптер LMX: db.lm2:2493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2493)

- [`db\document\mcd_rpc_op_query_set_return_fields_selector`](../../docs/core_catalog/bindings/db.lm2#L2513)

  Установите field OP_QUERY returnFieldsSelector .

  **Форма вызова [`mcd_rpc_op_query_set_return_fields_selector`](../../docs/core_catalog/bindings/db.lm2#L2513):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_query_set_return_fields_selector(input_rpc input_return_fields_selector)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. `return_fields_selector` может быть `NULL`, чтобы отключить field.

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_QUERY.

  </details>

  **Реализация C:** [mcd-rpc.c:2344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2344)

  Источник: [mcd-rpc.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-633) · [Адаптер LMX: db.lm2:2505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2505) · [mcd-rpc.h:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-639) · [Адаптер LMX: db.lm2:2505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2505)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_93b150f35d970918).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:639 (mongo_c_driver: mcd_rpc_op_query_set_return_fields_selector)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-639) · [Адаптер LMX: db.lm2:2505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2505)

- [`db\document\mcd_rpc_op_update_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L9779)

  Получите field OP_UPDATE fullCollectionName .

  **Форма вызова [`mcd_rpc_op_update_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L9779):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_update_get_full_collection_name(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_UPDATE.

  </details>

  **Реализация C:** [mcd-rpc.c:2103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2103)

  Источник: [mcd-rpc.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-469) · [Адаптер LMX: db.lm2:9749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9749) · [mcd-rpc.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-473) · [Адаптер LMX: db.lm2:9749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9749)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f9f71a58c7b69ddb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:473 (mongo_c_driver: mcd_rpc_op_update_get_full_collection_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-473) · [Адаптер LMX: db.lm2:9749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9749)

- [`db\document\mcd_rpc_op_update_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L2472)

  Установите field OP_UPDATE fullCollectionName .

  **Форма вызова [`mcd_rpc_op_update_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L2472):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_update_set_full_collection_name(input_rpc input_full_collection_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_UPDATE.

  </details>

  **Реализация C:** [mcd-rpc.c:2135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2135)

  Источник: [mcd-rpc.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-493) · [Адаптер LMX: db.lm2:2436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2436) · [mcd-rpc.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-497) · [Адаптер LMX: db.lm2:2436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2436)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fb933726aad8ee19).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:497 (mongo_c_driver: mcd_rpc_op_update_set_full_collection_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-497) · [Адаптер LMX: db.lm2:2436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2436)

- [`db\document\mongoc_client_get_collection`](../../docs/core_catalog/bindings/db.lm2#L4967)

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

  **Форма вызова [`mongoc_client_get_collection`](../../docs/core_catalog/bindings/db.lm2#L4967):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_collection(input_client input_db input_collection)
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

  Источник: [mongoc-client.c:1404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1404) · [mongoc-client.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-193) · [Адаптер LMX: db.lm2:4954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4954)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b475af40113d07e6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_index_model_destroy`](../../docs/core_catalog/bindings/db.lm2#L12469)

  **Форма вызова [`mongoc_index_model_destroy`](../../docs/core_catalog/bindings/db.lm2#L12469):**

  ```lm2
  db\document\mongo_c_driver\mongoc_index_model_destroy(input_model)
  ```

  **Реализация C:** [mongoc-collection.c:2552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-2552)

  Источник: [mongoc-collection.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-112) · [Адаптер LMX: db.lm2:12465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12465)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1eab66b5cb25b881).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_index_model_new`](../../docs/core_catalog/bindings/db.lm2#L9721)

  **Форма вызова [`mongoc_index_model_new`](../../docs/core_catalog/bindings/db.lm2#L9721):**

  ```lm2
  db\document\mongo_c_driver\mongoc_index_model_new(input_keys input_opts)
  ```

  **Реализация C:** [mongoc-collection.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-2540)

  Источник: [mongoc-collection.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-110) · [Адаптер LMX: db.lm2:9712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9712) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: db.lm2:9712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9712)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_921a5cdff5cc8b6e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)
