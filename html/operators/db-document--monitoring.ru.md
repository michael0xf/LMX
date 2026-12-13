# Наблюдение и диагностика

Наблюдение и диагностика — библиотеки libbson и MongoDB C Driver.

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\document`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libbson и MongoDB C Driver | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L956) | Построение BSON-документов и клиентский API MongoDB. |

<a id="purpose-monitoring"></a>
## Наблюдение и диагностика

Обработчики APM получают события команд, соединений и состояния серверов. Методы доступа читают параметры уже полученного события; настройки журналирования определяют уровень и способ вывода сообщений.

### События команд

| Аргументы | Назначение и использование |
| --- | --- |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `event`, `callbacks`, `cb` | Событие или запись журнала для чтения; callbacks/cb/log_func задают обработчики, context/user_data передают их пользовательское состояние. |

- [`db\document\mongoc_apm_command_failed_get_command_name`](../../docs/core_catalog/bindings/db.lm2#L10256)

  **Форма вызова [`mongoc_apm_command_failed_get_command_name`](../../docs/core_catalog/bindings/db.lm2#L10256):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_failed_get_command_name(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-487)

  Источник: [mongoc-apm.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-153) · [Адаптер LMX: db.lm2:10250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10250)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3c25e7fd3de509e4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_failed_get_context`](../../docs/core_catalog/bindings/db.lm2#L10301)

  **Форма вызова [`mongoc_apm_command_failed_get_context`](../../docs/core_catalog/bindings/db.lm2#L10301):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_failed_get_context(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-553)

  Источник: [mongoc-apm.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-184) · [Адаптер LMX: db.lm2:10295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10295)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_104b0cfdb8e92829).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_failed_get_database_name`](../../docs/core_catalog/bindings/db.lm2#L10262)

  **Форма вызова [`mongoc_apm_command_failed_get_database_name`](../../docs/core_catalog/bindings/db.lm2#L10262):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_failed_get_database_name(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-560)

  Источник: [mongoc-apm.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-156) · [Адаптер LMX: db.lm2:10250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10250)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8731eb450d668384).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_failed_get_duration`](../../docs/core_catalog/bindings/db.lm2#L10273)

  field событий, выполненных с ошибкой команды

  **Форма вызова [`mongoc_apm_command_failed_get_duration`](../../docs/core_catalog/bindings/db.lm2#L10273):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_failed_get_duration(input_event)
  ```

  <a id="worked-capi_70b9d642ad945b16"></a>
  **Пример на LMX · `mongoc_apm_command_failed_get_duration`**

  Сверим ответ `mongoc_apm_command_failed_get_duration` с контрольным значением `expected` того же типа.

  ```lm2
  int64_t: observed := db\document\mongo_c_driver\mongoc_apm_command_failed_get_duration(event)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [mongoc-apm.c:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-480)

  Источник: [mongoc-apm.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-477) · [mongoc-apm.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-150) · [Адаптер LMX: db.lm2:10266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10266)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_70b9d642ad945b16).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_failed_get_error`](../../docs/core_catalog/bindings/db.lm2#L1790)

  **Форма вызова [`mongoc_apm_command_failed_get_error`](../../docs/core_catalog/bindings/db.lm2#L1790):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_failed_get_error(input_event input_error)
  ```

  **Реализация C:** [mongoc-apm.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-494)

  Источник: [mongoc-apm.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-160) · [Адаптер LMX: db.lm2:1782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1782) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [Адаптер LMX: db.lm2:1782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1782)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2e34e880e249bfc2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_failed_get_host`](../../docs/core_catalog/bindings/db.lm2#L10331)

  **Форма вызова [`mongoc_apm_command_failed_get_host`](../../docs/core_catalog/bindings/db.lm2#L10331):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_failed_get_host(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-520)

  Источник: [mongoc-apm.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-172) · [Адаптер LMX: db.lm2:10325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10325)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0e453a690290f84c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_failed_get_operation_id`](../../docs/core_catalog/bindings/db.lm2#L10279)

  **Форма вызова [`mongoc_apm_command_failed_get_operation_id`](../../docs/core_catalog/bindings/db.lm2#L10279):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_failed_get_operation_id(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-513)

  Источник: [mongoc-apm.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-169) · [Адаптер LMX: db.lm2:10266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10266)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4f95b950faa673bf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_failed_get_reply`](../../docs/core_catalog/bindings/db.lm2#L10321)

  **Форма вызова [`mongoc_apm_command_failed_get_reply`](../../docs/core_catalog/bindings/db.lm2#L10321):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_failed_get_reply(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-500)

  Источник: [mongoc-apm.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-163) · [Адаптер LMX: db.lm2:10315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10315)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ce6e98aa5947e152).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_failed_get_request_id`](../../docs/core_catalog/bindings/db.lm2#L10285)

  **Форма вызова [`mongoc_apm_command_failed_get_request_id`](../../docs/core_catalog/bindings/db.lm2#L10285):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_failed_get_request_id(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-506)

  Источник: [mongoc-apm.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-166) · [Адаптер LMX: db.lm2:10266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10266)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4fb5c231417fb527).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_failed_get_server_connection_id_int64`](../../docs/core_catalog/bindings/db.lm2#L10291)

  **Форма вызова [`mongoc_apm_command_failed_get_server_connection_id_int64`](../../docs/core_catalog/bindings/db.lm2#L10291):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_failed_get_server_connection_id_int64(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-546)

  Источник: [mongoc-apm.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-181) · [Адаптер LMX: db.lm2:10266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10266)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_99d23ae307761f7c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_failed_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L10341)

  **Форма вызова [`mongoc_apm_command_failed_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L10341):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_failed_get_server_id(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-527)

  Источник: [mongoc-apm.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-175) · [Адаптер LMX: db.lm2:10335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10335)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7e69f9c54876d559).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_failed_get_service_id`](../../docs/core_catalog/bindings/db.lm2#L10311)

  **Форма вызова [`mongoc_apm_command_failed_get_service_id`](../../docs/core_catalog/bindings/db.lm2#L10311):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_failed_get_service_id(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-534)

  Источник: [mongoc-apm.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-178) · [Адаптер LMX: db.lm2:10305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10305)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bcb14e4301dbef5c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_started_get_command`](../../docs/core_catalog/bindings/db.lm2#L10411)

  field событий, запускаемых командой

  **Форма вызова [`mongoc_apm_command_started_get_command`](../../docs/core_catalog/bindings/db.lm2#L10411):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_started_get_command(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-321)

  Источник: [mongoc-apm.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-318) · [mongoc-apm.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-81) · [Адаптер LMX: db.lm2:10404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10404)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ab08c750a47076ab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_started_get_command_name`](../../docs/core_catalog/bindings/db.lm2#L10352)

  **Форма вызова [`mongoc_apm_command_started_get_command_name`](../../docs/core_catalog/bindings/db.lm2#L10352):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_started_get_command_name(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-335)

  Источник: [mongoc-apm.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-87) · [Адаптер LMX: db.lm2:10346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10346)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a23a3b945e3b1ac8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_started_get_context`](../../docs/core_catalog/bindings/db.lm2#L10390)

  **Форма вызова [`mongoc_apm_command_started_get_context`](../../docs/core_catalog/bindings/db.lm2#L10390):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_started_get_context(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-389)

  Источник: [mongoc-apm.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-108) · [Адаптер LMX: db.lm2:10384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10384)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_479bc2b5f79af752).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_started_get_database_name`](../../docs/core_catalog/bindings/db.lm2#L10358)

  **Форма вызова [`mongoc_apm_command_started_get_database_name`](../../docs/core_catalog/bindings/db.lm2#L10358):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_started_get_database_name(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-328)

  Источник: [mongoc-apm.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-84) · [Адаптер LMX: db.lm2:10346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10346)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d8ff11d8c0cda93d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_started_get_host`](../../docs/core_catalog/bindings/db.lm2#L10421)

  **Форма вызова [`mongoc_apm_command_started_get_host`](../../docs/core_catalog/bindings/db.lm2#L10421):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_started_get_host(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-356)

  Источник: [mongoc-apm.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-96) · [Адаптер LMX: db.lm2:10415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10415)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a1394a5e29b4df64).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_started_get_operation_id`](../../docs/core_catalog/bindings/db.lm2#L10368)

  **Форма вызова [`mongoc_apm_command_started_get_operation_id`](../../docs/core_catalog/bindings/db.lm2#L10368):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_started_get_operation_id(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-349)

  Источник: [mongoc-apm.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-93) · [Адаптер LMX: db.lm2:10362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10362)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_54944aad14b09c2d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_started_get_request_id`](../../docs/core_catalog/bindings/db.lm2#L10374)

  **Форма вызова [`mongoc_apm_command_started_get_request_id`](../../docs/core_catalog/bindings/db.lm2#L10374):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_started_get_request_id(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-342)

  Источник: [mongoc-apm.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-90) · [Адаптер LMX: db.lm2:10362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10362)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f5eef23bfe08495e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_started_get_server_connection_id_int64`](../../docs/core_catalog/bindings/db.lm2#L10380)

  **Форма вызова [`mongoc_apm_command_started_get_server_connection_id_int64`](../../docs/core_catalog/bindings/db.lm2#L10380):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_started_get_server_connection_id_int64(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-382)

  Источник: [mongoc-apm.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-105) · [Адаптер LMX: db.lm2:10362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10362)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_418196d6c8b8f834).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_started_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L10431)

  **Форма вызова [`mongoc_apm_command_started_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L10431):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_started_get_server_id(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-363)

  Источник: [mongoc-apm.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-99) · [Адаптер LMX: db.lm2:10425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10425)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d08a07eaaaf7f2fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_started_get_service_id`](../../docs/core_catalog/bindings/db.lm2#L10400)

  **Форма вызова [`mongoc_apm_command_started_get_service_id`](../../docs/core_catalog/bindings/db.lm2#L10400):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_started_get_service_id(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-370)

  Источник: [mongoc-apm.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-102) · [Адаптер LMX: db.lm2:10394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10394)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ec20511642a825d0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_succeeded_get_command_name`](../../docs/core_catalog/bindings/db.lm2#L10442)

  **Форма вызова [`mongoc_apm_command_succeeded_get_command_name`](../../docs/core_catalog/bindings/db.lm2#L10442):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_succeeded_get_command_name(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-412)

  Источник: [mongoc-apm.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-120) · [Адаптер LMX: db.lm2:10436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10436)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cbd106329929357e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_succeeded_get_context`](../../docs/core_catalog/bindings/db.lm2#L10487)

  **Форма вызова [`mongoc_apm_command_succeeded_get_context`](../../docs/core_catalog/bindings/db.lm2#L10487):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_succeeded_get_context(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-471)

  Источник: [mongoc-apm.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-144) · [Адаптер LMX: db.lm2:10481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10481)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_628354e021753bdd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_succeeded_get_database_name`](../../docs/core_catalog/bindings/db.lm2#L10448)

  **Форма вызова [`mongoc_apm_command_succeeded_get_database_name`](../../docs/core_catalog/bindings/db.lm2#L10448):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_succeeded_get_database_name(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-418)

  Источник: [mongoc-apm.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-123) · [Адаптер LMX: db.lm2:10436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10436)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_077043f0e37eede6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_succeeded_get_duration`](../../docs/core_catalog/bindings/db.lm2#L10459)

  field событий, выполненных командой

  **Форма вызова [`mongoc_apm_command_succeeded_get_duration`](../../docs/core_catalog/bindings/db.lm2#L10459):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_succeeded_get_duration(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-398)

  Источник: [mongoc-apm.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-395) · [mongoc-apm.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-114) · [Адаптер LMX: db.lm2:10452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10452)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_53181e5f2f962e98).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_succeeded_get_host`](../../docs/core_catalog/bindings/db.lm2#L10517)

  **Форма вызова [`mongoc_apm_command_succeeded_get_host`](../../docs/core_catalog/bindings/db.lm2#L10517):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_succeeded_get_host(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-438)

  Источник: [mongoc-apm.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-132) · [Адаптер LMX: db.lm2:10511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10511)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b4f6509c7d99d288).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_succeeded_get_operation_id`](../../docs/core_catalog/bindings/db.lm2#L10465)

  **Форма вызова [`mongoc_apm_command_succeeded_get_operation_id`](../../docs/core_catalog/bindings/db.lm2#L10465):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_succeeded_get_operation_id(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-431)

  Источник: [mongoc-apm.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-129) · [Адаптер LMX: db.lm2:10452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10452)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c844704fcbdec5cb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_succeeded_get_reply`](../../docs/core_catalog/bindings/db.lm2#L10507)

  **Форма вызова [`mongoc_apm_command_succeeded_get_reply`](../../docs/core_catalog/bindings/db.lm2#L10507):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_succeeded_get_reply(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-405)

  Источник: [mongoc-apm.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-117) · [Адаптер LMX: db.lm2:10501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10501)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f2ec201afc3df51d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_succeeded_get_request_id`](../../docs/core_catalog/bindings/db.lm2#L10471)

  **Форма вызова [`mongoc_apm_command_succeeded_get_request_id`](../../docs/core_catalog/bindings/db.lm2#L10471):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_succeeded_get_request_id(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-424)

  Источник: [mongoc-apm.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-126) · [Адаптер LMX: db.lm2:10452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10452)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f35c718de006b421).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_succeeded_get_server_connection_id_int64`](../../docs/core_catalog/bindings/db.lm2#L10477)

  **Форма вызова [`mongoc_apm_command_succeeded_get_server_connection_id_int64`](../../docs/core_catalog/bindings/db.lm2#L10477):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_succeeded_get_server_connection_id_int64(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-464)

  Источник: [mongoc-apm.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-141) · [Адаптер LMX: db.lm2:10452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10452)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_18ad5230b87c0b10).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_succeeded_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L10527)

  **Форма вызова [`mongoc_apm_command_succeeded_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L10527):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_succeeded_get_server_id(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-445)

  Источник: [mongoc-apm.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-135) · [Адаптер LMX: db.lm2:10521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10521)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ec33d3a25c0d1669).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_command_succeeded_get_service_id`](../../docs/core_catalog/bindings/db.lm2#L10497)

  **Форма вызова [`mongoc_apm_command_succeeded_get_service_id`](../../docs/core_catalog/bindings/db.lm2#L10497):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_command_succeeded_get_service_id(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-452)

  Источник: [mongoc-apm.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-138) · [Адаптер LMX: db.lm2:10491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10491)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_26a45794fada58d5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_set_command_failed_cb`](../../docs/core_catalog/bindings/db.lm2#L3013)

  **Форма вызова [`mongoc_apm_set_command_failed_cb`](../../docs/core_catalog/bindings/db.lm2#L3013):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_set_command_failed_cb(input_callbacks input_cb)
  ```

  **Реализация C:** [mongoc-apm.c:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-839)

  Источник: [mongoc-apm.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-346) · [Адаптер LMX: db.lm2:3007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3007)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d506ccaea5a16c10).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_set_command_started_cb`](../../docs/core_catalog/bindings/db.lm2#L3024)

  **Форма вызова [`mongoc_apm_set_command_started_cb`](../../docs/core_catalog/bindings/db.lm2#L3024):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_set_command_started_cb(input_callbacks input_cb)
  ```

  **Реализация C:** [mongoc-apm.c:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-825)

  Источник: [mongoc-apm.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-340) · [Адаптер LMX: db.lm2:3018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3018)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_75a340d83ae92a78).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_set_command_succeeded_cb`](../../docs/core_catalog/bindings/db.lm2#L3035)

  **Форма вызова [`mongoc_apm_set_command_succeeded_cb`](../../docs/core_catalog/bindings/db.lm2#L3035):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_set_command_succeeded_cb(input_callbacks input_cb)
  ```

  **Реализация C:** [mongoc-apm.c:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-832)

  Источник: [mongoc-apm.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-343) · [Адаптер LMX: db.lm2:3029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3029)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_011eb3122d341450).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### События серверов и топологии

| Аргументы | Назначение и использование |
| --- | --- |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `event`, `callbacks`, `cb`, `topology_id`, `td`, `description` | Событие или запись журнала для чтения; callbacks/cb/log_func задают обработчики, context/user_data передают их пользовательское состояние. |

- [`db\document\mongoc_apm_server_changed_get_context`](../../docs/core_catalog/bindings/db.lm2#L10538)

  **Форма вызова [`mongoc_apm_server_changed_get_context`](../../docs/core_catalog/bindings/db.lm2#L10538):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_changed_get_context(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-597)

  Источник: [mongoc-apm.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-202) · [Адаптер LMX: db.lm2:10532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10532)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9addff9c624e0434).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_changed_get_host`](../../docs/core_catalog/bindings/db.lm2#L10549)

  field событий, измененные сервером

  **Форма вызова [`mongoc_apm_server_changed_get_host`](../../docs/core_catalog/bindings/db.lm2#L10549):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_changed_get_host(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-569)

  Источник: [mongoc-apm.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-566) · [mongoc-apm.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-190) · [Адаптер LMX: db.lm2:10542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10542)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_645f0c752e0221a2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_changed_get_new_description`](../../docs/core_catalog/bindings/db.lm2#L10559)

  **Форма вызова [`mongoc_apm_server_changed_get_new_description`](../../docs/core_catalog/bindings/db.lm2#L10559):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_changed_get_new_description(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-590)

  Источник: [mongoc-apm.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-199) · [Адаптер LMX: db.lm2:10553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10553)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6b6e61b4dcae919f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_changed_get_previous_description`](../../docs/core_catalog/bindings/db.lm2#L10565)

  **Форма вызова [`mongoc_apm_server_changed_get_previous_description`](../../docs/core_catalog/bindings/db.lm2#L10565):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_changed_get_previous_description(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-583)

  Источник: [mongoc-apm.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-196) · [Адаптер LMX: db.lm2:10553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10553)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c69f64ed4bd26089).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_changed_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L1802)

  **Форма вызова [`mongoc_apm_server_changed_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L1802):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_changed_get_topology_id(input_event input_topology_id)
  ```

  **Реализация C:** [mongoc-apm.c:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-576)

  Источник: [mongoc-apm.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-193) · [Адаптер LMX: db.lm2:1795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1795)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d3c735dbe8d11fe1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_closed_get_context`](../../docs/core_catalog/bindings/db.lm2#L10575)

  **Форма вызова [`mongoc_apm_server_closed_get_context`](../../docs/core_catalog/bindings/db.lm2#L10575):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_closed_get_context(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-643)

  Источник: [mongoc-apm.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-226) · [Адаптер LMX: db.lm2:10570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10570)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7c01c707a06727ad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_closed_get_host`](../../docs/core_catalog/bindings/db.lm2#L10585)

  field событий закрытия сервера

  **Форма вызова [`mongoc_apm_server_closed_get_host`](../../docs/core_catalog/bindings/db.lm2#L10585):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_closed_get_host(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-629)

  Источник: [mongoc-apm.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-626) · [mongoc-apm.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-220) · [Адаптер LMX: db.lm2:10579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10579)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_83e363de0b0a4cb7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_closed_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L1813)

  **Форма вызова [`mongoc_apm_server_closed_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L1813):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_closed_get_topology_id(input_event input_topology_id)
  ```

  **Реализация C:** [mongoc-apm.c:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-636)

  Источник: [mongoc-apm.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-223) · [Адаптер LMX: db.lm2:1807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1807)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cb2815feed0e162e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_heartbeat_failed_get_awaited`](../../docs/core_catalog/bindings/db.lm2#L10607)

  **Форма вызова [`mongoc_apm_server_heartbeat_failed_get_awaited`](../../docs/core_catalog/bindings/db.lm2#L10607):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_heartbeat_failed_get_awaited(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-799)

  Источник: [mongoc-apm.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-307) · [Адаптер LMX: db.lm2:10601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10601)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cc46525587d23358).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_heartbeat_failed_get_context`](../../docs/core_catalog/bindings/db.lm2#L10617)

  **Форма вызова [`mongoc_apm_server_heartbeat_failed_get_context`](../../docs/core_catalog/bindings/db.lm2#L10617):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_heartbeat_failed_get_context(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-793)

  Источник: [mongoc-apm.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-304) · [Адаптер LMX: db.lm2:10611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10611)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8b35acf7d7471b08).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_heartbeat_failed_get_duration`](../../docs/core_catalog/bindings/db.lm2#L10597)

  field событий с ошибкой Heartbeat

  **Форма вызова [`mongoc_apm_server_heartbeat_failed_get_duration`](../../docs/core_catalog/bindings/db.lm2#L10597):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_heartbeat_failed_get_duration(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-772)

  Источник: [mongoc-apm.c:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-769) · [mongoc-apm.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-295) · [Адаптер LMX: db.lm2:10590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10590)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_904c5bab6e2a47f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_heartbeat_failed_get_error`](../../docs/core_catalog/bindings/db.lm2#L1826)

  **Форма вызова [`mongoc_apm_server_heartbeat_failed_get_error`](../../docs/core_catalog/bindings/db.lm2#L1826):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_heartbeat_failed_get_error(input_event input_error)
  ```

  **Реализация C:** [mongoc-apm.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-779)

  Источник: [mongoc-apm.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-298) · [Адаптер LMX: db.lm2:1818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1818) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [Адаптер LMX: db.lm2:1818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1818)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cfb957185656c8cc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_heartbeat_failed_get_host`](../../docs/core_catalog/bindings/db.lm2#L10627)

  **Форма вызова [`mongoc_apm_server_heartbeat_failed_get_host`](../../docs/core_catalog/bindings/db.lm2#L10627):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_heartbeat_failed_get_host(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-786)

  Источник: [mongoc-apm.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-301) · [Адаптер LMX: db.lm2:10621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10621)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c1f8ee6526dd23c9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_heartbeat_started_get_awaited`](../../docs/core_catalog/bindings/db.lm2#L10638)

  **Форма вызова [`mongoc_apm_server_heartbeat_started_get_awaited`](../../docs/core_catalog/bindings/db.lm2#L10638):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_heartbeat_started_get_awaited(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-727)

  Источник: [mongoc-apm.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-271) · [Адаптер LMX: db.lm2:10632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10632)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ec4c767fec238a32).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_heartbeat_started_get_context`](../../docs/core_catalog/bindings/db.lm2#L10648)

  **Форма вызова [`mongoc_apm_server_heartbeat_started_get_context`](../../docs/core_catalog/bindings/db.lm2#L10648):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_heartbeat_started_get_context(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-721)

  Источник: [mongoc-apm.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-268) · [Адаптер LMX: db.lm2:10642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10642)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7f4ba98f65c7357c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_heartbeat_started_get_host`](../../docs/core_catalog/bindings/db.lm2#L10659)

  field события, начавшегося с пульса

  **Форма вызова [`mongoc_apm_server_heartbeat_started_get_host`](../../docs/core_catalog/bindings/db.lm2#L10659):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_heartbeat_started_get_host(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-714)

  Источник: [mongoc-apm.c:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-711) · [mongoc-apm.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-265) · [Адаптер LMX: db.lm2:10652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10652)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a4b38cf0193d7633).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_heartbeat_succeeded_get_awaited`](../../docs/core_catalog/bindings/db.lm2#L10681)

  **Форма вызова [`mongoc_apm_server_heartbeat_succeeded_get_awaited`](../../docs/core_catalog/bindings/db.lm2#L10681):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_heartbeat_succeeded_get_awaited(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-763)

  Источник: [mongoc-apm.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-289) · [Адаптер LMX: db.lm2:10675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10675)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f1df8ad575f471c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_heartbeat_succeeded_get_context`](../../docs/core_catalog/bindings/db.lm2#L10691)

  **Форма вызова [`mongoc_apm_server_heartbeat_succeeded_get_context`](../../docs/core_catalog/bindings/db.lm2#L10691):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_heartbeat_succeeded_get_context(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-757)

  Источник: [mongoc-apm.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-286) · [Адаптер LMX: db.lm2:10685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10685)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4582671ae5e58571).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_heartbeat_succeeded_get_duration`](../../docs/core_catalog/bindings/db.lm2#L10671)

  field событий, прошедших контрольное сообщение

  **Форма вызова [`mongoc_apm_server_heartbeat_succeeded_get_duration`](../../docs/core_catalog/bindings/db.lm2#L10671):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_heartbeat_succeeded_get_duration(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-736)

  Источник: [mongoc-apm.c:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-733) · [mongoc-apm.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-277) · [Адаптер LMX: db.lm2:10664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10664)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f6c92aed4bb081b3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_heartbeat_succeeded_get_host`](../../docs/core_catalog/bindings/db.lm2#L10711)

  **Форма вызова [`mongoc_apm_server_heartbeat_succeeded_get_host`](../../docs/core_catalog/bindings/db.lm2#L10711):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_heartbeat_succeeded_get_host(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-750)

  Источник: [mongoc-apm.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-283) · [Адаптер LMX: db.lm2:10705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10705)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8018729f687f3023).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_heartbeat_succeeded_get_reply`](../../docs/core_catalog/bindings/db.lm2#L10701)

  **Форма вызова [`mongoc_apm_server_heartbeat_succeeded_get_reply`](../../docs/core_catalog/bindings/db.lm2#L10701):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_heartbeat_succeeded_get_reply(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-743)

  Источник: [mongoc-apm.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-280) · [Адаптер LMX: db.lm2:10695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10695)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a6371fc992ffdfba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_opening_get_context`](../../docs/core_catalog/bindings/db.lm2#L10722)

  **Форма вызова [`mongoc_apm_server_opening_get_context`](../../docs/core_catalog/bindings/db.lm2#L10722):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_opening_get_context(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-620)

  Источник: [mongoc-apm.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-214) · [Адаптер LMX: db.lm2:10716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10716)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c603487cf04d0aca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_opening_get_host`](../../docs/core_catalog/bindings/db.lm2#L10733)

  field событий открытия сервера

  **Форма вызова [`mongoc_apm_server_opening_get_host`](../../docs/core_catalog/bindings/db.lm2#L10733):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_opening_get_host(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-606)

  Источник: [mongoc-apm.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-603) · [mongoc-apm.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-208) · [Адаптер LMX: db.lm2:10726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10726)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d34b786d42d5ae64).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_server_opening_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L1838)

  **Форма вызова [`mongoc_apm_server_opening_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L1838):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_server_opening_get_topology_id(input_event input_topology_id)
  ```

  **Реализация C:** [mongoc-apm.c:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-613)

  Источник: [mongoc-apm.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-211) · [Адаптер LMX: db.lm2:1831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1831)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a6d345b45a5510e8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_set_server_changed_cb`](../../docs/core_catalog/bindings/db.lm2#L3046)

  **Форма вызова [`mongoc_apm_set_server_changed_cb`](../../docs/core_catalog/bindings/db.lm2#L3046):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_set_server_changed_cb(input_callbacks input_cb)
  ```

  **Реализация C:** [mongoc-apm.c:845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-845)

  Источник: [mongoc-apm.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-349) · [Адаптер LMX: db.lm2:3040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3040)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ec36803b72bcc82d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_set_server_closed_cb`](../../docs/core_catalog/bindings/db.lm2#L3057)

  **Форма вызова [`mongoc_apm_set_server_closed_cb`](../../docs/core_catalog/bindings/db.lm2#L3057):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_set_server_closed_cb(input_callbacks input_cb)
  ```

  **Реализация C:** [mongoc-apm.c:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-859)

  Источник: [mongoc-apm.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-355) · [Адаптер LMX: db.lm2:3051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3051)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d5ba7290b7ff72c9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_set_server_heartbeat_failed_cb`](../../docs/core_catalog/bindings/db.lm2#L3068)

  **Форма вызова [`mongoc_apm_set_server_heartbeat_failed_cb`](../../docs/core_catalog/bindings/db.lm2#L3068):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_set_server_heartbeat_failed_cb(input_callbacks input_cb)
  ```

  **Реализация C:** [mongoc-apm.c:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-903)

  Источник: [mongoc-apm.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-375) · [Адаптер LMX: db.lm2:3062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3062)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_21f0dc89209f8bea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_set_server_heartbeat_started_cb`](../../docs/core_catalog/bindings/db.lm2#L3079)

  **Форма вызова [`mongoc_apm_set_server_heartbeat_started_cb`](../../docs/core_catalog/bindings/db.lm2#L3079):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_set_server_heartbeat_started_cb(input_callbacks input_cb)
  ```

  **Реализация C:** [mongoc-apm.c:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-887)

  Источник: [mongoc-apm.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-367) · [Адаптер LMX: db.lm2:3073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3073)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c358aa735521cdfa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_set_server_heartbeat_succeeded_cb`](../../docs/core_catalog/bindings/db.lm2#L3090)

  **Форма вызова [`mongoc_apm_set_server_heartbeat_succeeded_cb`](../../docs/core_catalog/bindings/db.lm2#L3090):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_set_server_heartbeat_succeeded_cb(input_callbacks input_cb)
  ```

  **Реализация C:** [mongoc-apm.c:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-895)

  Источник: [mongoc-apm.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-371) · [Адаптер LMX: db.lm2:3084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3084)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3359ff9d6c7f14ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_set_server_opening_cb`](../../docs/core_catalog/bindings/db.lm2#L3101)

  **Форма вызова [`mongoc_apm_set_server_opening_cb`](../../docs/core_catalog/bindings/db.lm2#L3101):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_set_server_opening_cb(input_callbacks input_cb)
  ```

  **Реализация C:** [mongoc-apm.c:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-852)

  Источник: [mongoc-apm.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-352) · [Адаптер LMX: db.lm2:3095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3095)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d34f4c0bd35acd42).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_set_topology_changed_cb`](../../docs/core_catalog/bindings/db.lm2#L3112)

  **Форма вызова [`mongoc_apm_set_topology_changed_cb`](../../docs/core_catalog/bindings/db.lm2#L3112):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_set_topology_changed_cb(input_callbacks input_cb)
  ```

  **Реализация C:** [mongoc-apm.c:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-866)

  Источник: [mongoc-apm.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-358) · [Адаптер LMX: db.lm2:3106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3106)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cfcb1559df73057e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_set_topology_closed_cb`](../../docs/core_catalog/bindings/db.lm2#L3123)

  **Форма вызова [`mongoc_apm_set_topology_closed_cb`](../../docs/core_catalog/bindings/db.lm2#L3123):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_set_topology_closed_cb(input_callbacks input_cb)
  ```

  **Реализация C:** [mongoc-apm.c:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-880)

  Источник: [mongoc-apm.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-364) · [Адаптер LMX: db.lm2:3117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3117)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2f139a042f6245ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_set_topology_opening_cb`](../../docs/core_catalog/bindings/db.lm2#L3134)

  **Форма вызова [`mongoc_apm_set_topology_opening_cb`](../../docs/core_catalog/bindings/db.lm2#L3134):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_set_topology_opening_cb(input_callbacks input_cb)
  ```

  **Реализация C:** [mongoc-apm.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-873)

  Источник: [mongoc-apm.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-361) · [Адаптер LMX: db.lm2:3128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3128)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d6062ed31ab24ebb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_topology_changed_get_context`](../../docs/core_catalog/bindings/db.lm2#L10744)

  **Форма вызова [`mongoc_apm_topology_changed_get_context`](../../docs/core_catalog/bindings/db.lm2#L10744):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_topology_changed_get_context(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-673)

  Источник: [mongoc-apm.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-241) · [Адаптер LMX: db.lm2:10738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10738)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fa4fa419b580e325).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_topology_changed_get_new_description`](../../docs/core_catalog/bindings/db.lm2#L10754)

  **Форма вызова [`mongoc_apm_topology_changed_get_new_description`](../../docs/core_catalog/bindings/db.lm2#L10754):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_topology_changed_get_new_description(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-666)

  Источник: [mongoc-apm.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-238) · [Адаптер LMX: db.lm2:10748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10748)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7f719445bc858ec4).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_topology_changed_get_previous_description`](../../docs/core_catalog/bindings/db.lm2#L10760)

  **Форма вызова [`mongoc_apm_topology_changed_get_previous_description`](../../docs/core_catalog/bindings/db.lm2#L10760):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_topology_changed_get_previous_description(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-659)

  Источник: [mongoc-apm.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-235) · [Адаптер LMX: db.lm2:10748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10748)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_520834008e11be2e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_topology_changed_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L1851)

  field событий с измененной топологией

  **Форма вызова [`mongoc_apm_topology_changed_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L1851):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_topology_changed_get_topology_id(input_event input_topology_id)
  ```

  **Реализация C:** [mongoc-apm.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-652)

  Источник: [mongoc-apm.c:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-649) · [mongoc-apm.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-232) · [Адаптер LMX: db.lm2:1843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1843)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5df079f13f0bfc38).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_topology_closed_get_context`](../../docs/core_catalog/bindings/db.lm2#L10771)

  **Форма вызова [`mongoc_apm_topology_closed_get_context`](../../docs/core_catalog/bindings/db.lm2#L10771):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_topology_closed_get_context(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-705)

  Источник: [mongoc-apm.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-259) · [Адаптер LMX: db.lm2:10765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10765)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fa583c69ac6875e2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_topology_closed_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L1864)

  field событий с закрытой топологией

  **Форма вызова [`mongoc_apm_topology_closed_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L1864):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_topology_closed_get_topology_id(input_event input_topology_id)
  ```

  **Реализация C:** [mongoc-apm.c:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-698)

  Источник: [mongoc-apm.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-695) · [mongoc-apm.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-256) · [Адаптер LMX: db.lm2:1856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1856)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_683e9b8fc2be4fb9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_topology_opening_get_context`](../../docs/core_catalog/bindings/db.lm2#L10782)

  **Форма вызова [`mongoc_apm_topology_opening_get_context`](../../docs/core_catalog/bindings/db.lm2#L10782):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_topology_opening_get_context(input_event)
  ```

  **Реализация C:** [mongoc-apm.c:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-689)

  Источник: [mongoc-apm.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-250) · [Адаптер LMX: db.lm2:10776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10776)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d3bc219417e47e33).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_topology_opening_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L1877)

  field события открытия топологии

  **Форма вызова [`mongoc_apm_topology_opening_get_topology_id`](../../docs/core_catalog/bindings/db.lm2#L1877):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_topology_opening_get_topology_id(input_event input_topology_id)
  ```

  **Реализация C:** [mongoc-apm.c:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-682)

  Источник: [mongoc-apm.c:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-679) · [mongoc-apm.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-247) · [Адаптер LMX: db.lm2:1869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1869)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e4a761ec6f907b71).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_api_deprecation_errors`](../../docs/core_catalog/bindings/db.lm2#L7205)

  **Форма вызова [`mongoc_server_api_deprecation_errors`](../../docs/core_catalog/bindings/db.lm2#L7205):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_api_deprecation_errors(input_api input_deprecation_errors)
  ```

  **Реализация C:** [mongoc-server-api.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=ru#line-92)

  Источник: [mongoc-server-api.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=ru#line-52) · [Адаптер LMX: db.lm2:7199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7199)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_45aac773c2a98428).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_api_get_deprecation_errors`](../../docs/core_catalog/bindings/db.lm2#L11438)

  **Форма вызова [`mongoc_server_api_get_deprecation_errors`](../../docs/core_catalog/bindings/db.lm2#L11438):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_api_get_deprecation_errors(input_api)
  ```

  **Реализация C:** [mongoc-server-api.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=ru#line-99)

  Источник: [mongoc-server-api.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=ru#line-55) · [Адаптер LMX: db.lm2:11433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11433)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9ec535bed12be008).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_topology_description_destroy`](../../docs/core_catalog/bindings/db.lm2#L12966)

  --------------------------------------------------------------------------

  **Результат:** Нет.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_topology_description_destroy`](../../docs/core_catalog/bindings/db.lm2#L12966):**

  ```lm2
  db\document\mongo_c_driver\mongoc_topology_description_destroy(input_description)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_topology_description_destroy --

  Уничтожить выделенные resources внутри @description и освободить
  .

  </details>

  **Реализация C:** [mongoc-topology-description.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.c&lang=ru#line-256)

  Источник: [mongoc-topology-description.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.c&lang=ru#line-239) · [mongoc-topology-description.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.h&lang=ru#line-34) · [Адаптер LMX: db.lm2:12960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12960)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_44f0f1f1991e0ceb).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_topology_description_get_servers`](../../docs/core_catalog/bindings/db.lm2#L2115)

  **Форма вызова [`mongoc_topology_description_get_servers`](../../docs/core_catalog/bindings/db.lm2#L2115):**

  ```lm2
  db\document\mongo_c_driver\mongoc_topology_description_get_servers(input_td input_n)
  ```

  **Реализация C:** [mongoc-topology-description.c:2660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.c&lang=ru#line-2660)

  Источник: [mongoc-topology-description.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.h&lang=ru#line-50) · [Адаптер LMX: db.lm2:2108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2108)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_13c1201846a3ef0f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_topology_description_has_readable_server`](../../docs/core_catalog/bindings/db.lm2#L2103)

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_topology_description_has_readable_server`](../../docs/core_catalog/bindings/db.lm2#L2103):**

  ```lm2
  db\document\mongo_c_driver\mongoc_topology_description_has_readable_server(input_td input_prefs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_topology_description_has_readable_server --

  SDAM Спецификация мониторинга:
  "Determines if the topology has a readable server available."

  Примечание: этот method должен вызываться только пользовательским кодом в callback мониторинга SDAM.

  --------------------------------------------------------------------------

  </details>

  **Реализация C:** [mongoc-topology-description.c:2567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.c&lang=ru#line-2567)

  Источник: [mongoc-topology-description.c:2553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.c&lang=ru#line-2553) · [mongoc-topology-description.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.h&lang=ru#line-40) · [Адаптер LMX: db.lm2:2094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2094)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e4409cbe3aaf80f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_topology_description_has_writable_server`](../../docs/core_catalog/bindings/db.lm2#L11666)

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_topology_description_has_writable_server`](../../docs/core_catalog/bindings/db.lm2#L11666):**

  ```lm2
  db\document\mongo_c_driver\mongoc_topology_description_has_writable_server(input_td)
  ```

  <a id="worked-capi_f64970a89ff9f956"></a>
  **Пример на LMX · `mongoc_topology_description_has_writable_server`**

  Сохраним ответ `mongoc_topology_description_has_writable_server` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := db\document\mongo_c_driver\mongoc_topology_description_has_writable_server(td)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_topology_description_has_writable_server --

  SDAM Спецификация мониторинга:
  "Determines if the topology has a writable server available."

  Примечание: этот method должен вызываться только пользовательским кодом в callback мониторинга SDAM.

  --------------------------------------------------------------------------

  </details>

  **Реализация C:** [mongoc-topology-description.c:2594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.c&lang=ru#line-2594)

  Источник: [mongoc-topology-description.c:2580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.c&lang=ru#line-2580) · [mongoc-topology-description.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.h&lang=ru#line-44) · [Адаптер LMX: db.lm2:11660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11660)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f64970a89ff9f956).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_topology_description_new_copy`](../../docs/core_catalog/bindings/db.lm2#L11645)

  -------------------------------------------------------------------------

  **Результат:** Копия описания топологии, которую необходимо уничтожить с помощью mongoc_topology_description_destroy или NULL, если @description — NULL.

  Побочные эффекты:
  Нет.

  -------------------------------------------------------------------------

  **Форма вызова [`mongoc_topology_description_new_copy`](../../docs/core_catalog/bindings/db.lm2#L11645):**

  ```lm2
  db\document\mongo_c_driver\mongoc_topology_description_new_copy(input_description)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_topology_description_new_copy --

  Выделяет memory для нового topology description и выполняет deep copy @description
  в него с помощью _mongoc_topology_description_copy_to.

  </details>

  **Реализация C:** [mongoc-topology-description.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.c&lang=ru#line-189)

  Источник: [mongoc-topology-description.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.c&lang=ru#line-171) · [mongoc-topology-description.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.h&lang=ru#line-37) · [Адаптер LMX: db.lm2:11636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11636)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d9f5da588ceb4202).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_topology_description_type`](../../docs/core_catalog/bindings/db.lm2#L11656)

  --------------------------------------------------------------------------

  **Результат:** string.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_topology_description_type`](../../docs/core_catalog/bindings/db.lm2#L11656):**

  ```lm2
  db\document\mongo_c_driver\mongoc_topology_description_type(input_td)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_topology_description_type --

  Получает type этой topology — один из type, определённых в Server
  Discovery And Monitoring Spec.

  Примечание: пользовательский код должен вызывать этот method только внутри SDAM
  Monitoring callback.

  </details>

  **Реализация C:** [mongoc-topology-description.c:2622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.c&lang=ru#line-2622)

  Источник: [mongoc-topology-description.c:2605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.c&lang=ru#line-2605) · [mongoc-topology-description.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-topology-description.h&lang=ru#line-47) · [Адаптер LMX: db.lm2:11649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11649)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_11de3238f4b33ac9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_server_monitoring_mode`](../../docs/core_catalog/bindings/db.lm2#L11750)

  **Форма вызова [`mongoc_uri_get_server_monitoring_mode`](../../docs/core_catalog/bindings/db.lm2#L11750):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_server_monitoring_mode(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2928)

  Источник: [mongoc-uri.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-243) · [Адаптер LMX: db.lm2:11708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11708) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9c544cb3bfb8288f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_server_monitoring_mode`](../../docs/core_catalog/bindings/db.lm2#L7769)

  **Форма вызова [`mongoc_uri_set_server_monitoring_mode`](../../docs/core_catalog/bindings/db.lm2#L7769):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_server_monitoring_mode(input_uri input_value)
  ```

  **Реализация C:** [mongoc-uri.c:2937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2937)

  Источник: [mongoc-uri.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-246) · [Адаптер LMX: db.lm2:7733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7733) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7a8e12f17471534a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Журналирование

| Аргументы | Назначение и использование |
| --- | --- |
| `client`, `pool` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `out` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `entry`, `user_data`, `log_func` | Событие или запись журнала для чтения; callbacks/cb/log_func задают обработчики, context/user_data передают их пользовательское состояние. |
| `opts`, `log_level`, `level`, `component`, `log_domain`, `name`, `out`, `message` | Компонент и уровень журналирования, сообщение и предел длины документа. Format задаёт шаблон форматируемого сообщения. |

- [`db\document\mongoc_client_pool_set_structured_log_opts`](../../docs/core_catalog/bindings/db.lm2#L4816)

  **Форма вызова [`mongoc_client_pool_set_structured_log_opts`](../../docs/core_catalog/bindings/db.lm2#L4816):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_set_structured_log_opts(input_pool input_opts)
  ```

  **Реализация C:** [mongoc-client-pool.c:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=ru#line-600)

  Источник: [mongoc-client-pool.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=ru#line-85) · [Адаптер LMX: db.lm2:4808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4808)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f9266e7bd02211d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_set_structured_log_opts`](../../docs/core_catalog/bindings/db.lm2#L5407)

  **Форма вызова [`mongoc_client_set_structured_log_opts`](../../docs/core_catalog/bindings/db.lm2#L5407):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_structured_log_opts(input_client input_opts)
  ```

  **Реализация C:** [mongoc-client.c:2396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2396)

  Источник: [mongoc-client.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-238) · [Адаптер LMX: db.lm2:5398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5398) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [Адаптер LMX: db.lm2:5398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5398)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_183d734058115063).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_log`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8978f1b99abc518f)

  **Форма вызова `mongoc_log`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [mongoc-log.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.c&lang=ru#line-99)

  Источник: [mongoc-log.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.h&lang=ru#line-95) · [Описание LMX: databases_mongo_c_driver.lmx:2179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-2179)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8978f1b99abc518f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_log_default_handler`](../../docs/core_catalog/bindings/db.lm2#L1633)

  **Форма вызова [`mongoc_log_default_handler`](../../docs/core_catalog/bindings/db.lm2#L1633):**

  ```lm2
  db\document\mongo_c_driver\mongoc_log_default_handler(input_log_level input_log_domain input_message input_user_data)
  ```

  **Реализация C:** [mongoc-log.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.c&lang=ru#line-152)

  Источник: [mongoc-log.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.h&lang=ru#line-99) · [Адаптер LMX: db.lm2:1624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1624)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1edafb8330d16ba1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_log_level_str`](../../docs/core_catalog/bindings/db.lm2#L9036)

  **Форма вызова [`mongoc_log_level_str`](../../docs/core_catalog/bindings/db.lm2#L9036):**

  ```lm2
  db\document\mongo_c_driver\mongoc_log_level_str(input_log_level)
  ```

  **Реализация C:** [mongoc-log.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.c&lang=ru#line-128)

  Источник: [mongoc-log.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.h&lang=ru#line-109) · [Адаптер LMX: db.lm2:9031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9031) · [mongoc-log.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.h&lang=ru#line-104) · [Адаптер LMX: db.lm2:9031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9031)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8c55f9af925ed001).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_log_set_handler`](../../docs/core_catalog/bindings/db.lm2#L1619)

  **Форма вызова [`mongoc_log_set_handler`](../../docs/core_catalog/bindings/db.lm2#L1619):**

  ```lm2
  db\document\mongo_c_driver\mongoc_log_set_handler(input_log_func input_user_data)
  ```

  **Реализация C:** [mongoc-log.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.c&lang=ru#line-58)

  Источник: [mongoc-log.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.h&lang=ru#line-78) · [Адаптер LMX: db.lm2:1613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1613) · [mongoc-log.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.h&lang=ru#line-72) · [Адаптер LMX: db.lm2:1613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1613)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0d17eb64b3e65bed).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_log_trace_disable`](../../docs/core_catalog/bindings/db.lm2#L9833)

  **Форма вызова [`mongoc_log_trace_disable`](../../docs/core_catalog/bindings/db.lm2#L9833):**

  ```lm2
  db\document\mongo_c_driver\mongoc_log_trace_disable()
  ```

  **Реализация C:** [mongoc-log.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.c&lang=ru#line-84)

  Источник: [mongoc-log.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.h&lang=ru#line-127) · [Адаптер LMX: db.lm2:9824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9824)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_22773c1dde78849c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_log_trace_enable`](../../docs/core_catalog/bindings/db.lm2#L9838)

  **Форма вызова [`mongoc_log_trace_enable`](../../docs/core_catalog/bindings/db.lm2#L9838):**

  ```lm2
  db\document\mongo_c_driver\mongoc_log_trace_enable()
  ```

  **Реализация C:** [mongoc-log.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.c&lang=ru#line-75)

  Источник: [mongoc-log.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-log.h&lang=ru#line-118) · [Адаптер LMX: db.lm2:9824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9824)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f4e6b89e79cd534f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_structured_log_entry_get_component`](../../docs/core_catalog/bindings/db.lm2#L11600)

  **Форма вызова [`mongoc_structured_log_entry_get_component`](../../docs/core_catalog/bindings/db.lm2#L11600):**

  ```lm2
  db\document\mongo_c_driver\mongoc_structured_log_entry_get_component(input_entry)
  ```

  **Реализация C:** [mongoc-structured-log.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=ru#line-96)

  Источник: [mongoc-structured-log.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=ru#line-96) · [Адаптер LMX: db.lm2:11594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11594)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fcebe026dd85328e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_structured_log_entry_get_level`](../../docs/core_catalog/bindings/db.lm2#L11610)

  **Форма вызова [`mongoc_structured_log_entry_get_level`](../../docs/core_catalog/bindings/db.lm2#L11610):**

  ```lm2
  db\document\mongo_c_driver\mongoc_structured_log_entry_get_level(input_entry)
  ```

  **Реализация C:** [mongoc-structured-log.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=ru#line-89)

  Источник: [mongoc-structured-log.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=ru#line-93) · [Адаптер LMX: db.lm2:11604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11604)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a9352d567c99cddf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_structured_log_entry_get_message_string`](../../docs/core_catalog/bindings/db.lm2#L11590)

  **Форма вызова [`mongoc_structured_log_entry_get_message_string`](../../docs/core_catalog/bindings/db.lm2#L11590):**

  ```lm2
  db\document\mongo_c_driver\mongoc_structured_log_entry_get_message_string(input_entry)
  ```

  **Реализация C:** [mongoc-structured-log.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=ru#line-103)

  Источник: [mongoc-structured-log.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=ru#line-99) · [Адаптер LMX: db.lm2:11584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11584)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_071e624de1590e8a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_structured_log_entry_message_as_bson`](../../docs/core_catalog/bindings/db.lm2#L11620)

  **Форма вызова [`mongoc_structured_log_entry_message_as_bson`](../../docs/core_catalog/bindings/db.lm2#L11620):**

  ```lm2
  db\document\mongo_c_driver\mongoc_structured_log_entry_message_as_bson(input_entry)
  ```

  **Реализация C:** [mongoc-structured-log.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=ru#line-75)

  Источник: [mongoc-structured-log.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=ru#line-90) · [Адаптер LMX: db.lm2:11614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11614)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_80d0b5252282a2a2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_structured_log_get_component_name`](../../docs/core_catalog/bindings/db.lm2#L9374)

  **Форма вызова [`mongoc_structured_log_get_component_name`](../../docs/core_catalog/bindings/db.lm2#L9374):**

  ```lm2
  db\document\mongo_c_driver\mongoc_structured_log_get_component_name(input_component)
  ```

  **Реализация C:** [mongoc-structured-log.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=ru#line-256)

  Источник: [mongoc-structured-log.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=ru#line-108) · [Адаптер LMX: db.lm2:9368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9368)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_169bdc8c27bf40f1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_structured_log_get_level_name`](../../docs/core_catalog/bindings/db.lm2#L9420)

  **Форма вызова [`mongoc_structured_log_get_level_name`](../../docs/core_catalog/bindings/db.lm2#L9420):**

  ```lm2
  db\document\mongo_c_driver\mongoc_structured_log_get_level_name(input_level)
  ```

  **Реализация C:** [mongoc-structured-log.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=ru#line-217)

  Источник: [mongoc-structured-log.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=ru#line-102) · [Адаптер LMX: db.lm2:9415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9415)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_793f9677499b851d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_structured_log_get_named_component`](../../docs/core_catalog/bindings/db.lm2#L1519)

  **Форма вызова [`mongoc_structured_log_get_named_component`](../../docs/core_catalog/bindings/db.lm2#L1519):**

  ```lm2
  db\document\mongo_c_driver\mongoc_structured_log_get_named_component(input_name input_out)
  ```

  **Реализация C:** [mongoc-structured-log.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=ru#line-264)

  Источник: [mongoc-structured-log.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=ru#line-111) · [Адаптер LMX: db.lm2:1512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1512)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_112cb30210d42471).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_structured_log_get_named_level`](../../docs/core_catalog/bindings/db.lm2#L1531)

  **Форма вызова [`mongoc_structured_log_get_named_level`](../../docs/core_catalog/bindings/db.lm2#L1531):**

  ```lm2
  db\document\mongo_c_driver\mongoc_structured_log_get_named_level(input_name input_out)
  ```

  **Реализация C:** [mongoc-structured-log.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=ru#line-225)

  Источник: [mongoc-structured-log.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=ru#line-105) · [Адаптер LMX: db.lm2:1524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1524)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b0c09d5fd8b972a7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_structured_log_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12955)

  **Форма вызова [`mongoc_structured_log_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12955):**

  ```lm2
  db\document\mongo_c_driver\mongoc_structured_log_opts_destroy(input_opts)
  ```

  **Реализация C:** [mongoc-structured-log.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=ru#line-471)

  Источник: [mongoc-structured-log.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=ru#line-57) · [Адаптер LMX: db.lm2:12951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12951)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6ba2ba9d3821b267).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_structured_log_opts_get_max_document_length`](../../docs/core_catalog/bindings/db.lm2#L11631)

  **Форма вызова [`mongoc_structured_log_opts_get_max_document_length`](../../docs/core_catalog/bindings/db.lm2#L11631):**

  ```lm2
  db\document\mongo_c_driver\mongoc_structured_log_opts_get_max_document_length(input_opts)
  ```

  <a id="worked-capi_73d620024c460422"></a>
  **Пример на LMX · `mongoc_structured_log_opts_get_max_document_length`**

  Сравним результат `mongoc_structured_log_opts_get_max_document_length` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := db\document\mongo_c_driver\mongoc_structured_log_opts_get_max_document_length(opts)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [mongoc-structured-log.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=ru#line-280)

  Источник: [mongoc-structured-log.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=ru#line-81) · [Адаптер LMX: db.lm2:11625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11625)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_73d620024c460422).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_structured_log_opts_get_max_level_for_component`](../../docs/core_catalog/bindings/db.lm2#L2089)

  **Форма вызова [`mongoc_structured_log_opts_get_max_level_for_component`](../../docs/core_catalog/bindings/db.lm2#L2089):**

  ```lm2
  db\document\mongo_c_driver\mongoc_structured_log_opts_get_max_level_for_component(input_opts input_component)
  ```

  **Реализация C:** [mongoc-structured-log.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=ru#line-112)

  Источник: [mongoc-structured-log.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=ru#line-77) · [Адаптер LMX: db.lm2:2080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2080)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a22fd2430894424b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_structured_log_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9803)

  **Форма вызова [`mongoc_structured_log_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9803):**

  ```lm2
  db\document\mongo_c_driver\mongoc_structured_log_opts_new()
  ```

  **Реализация C:** [mongoc-structured-log.c:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=ru#line-450)

  Источник: [mongoc-structured-log.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=ru#line-54) · [Адаптер LMX: db.lm2:9798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9798)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f8c3dbab88e47bbe).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_structured_log_opts_set_handler`](../../docs/core_catalog/bindings/db.lm2#L7620)

  **Форма вызова [`mongoc_structured_log_opts_set_handler`](../../docs/core_catalog/bindings/db.lm2#L7620):**

  ```lm2
  db\document\mongo_c_driver\mongoc_structured_log_opts_set_handler(input_opts input_log_func input_user_data)
  ```

  **Реализация C:** [mongoc-structured-log.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=ru#line-126)

  Источник: [mongoc-structured-log.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=ru#line-60) · [Адаптер LMX: db.lm2:7612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7612)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_dd0a4cd2971a4310).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_structured_log_opts_set_max_document_length`](../../docs/core_catalog/bindings/db.lm2#L7644)

  **Форма вызова [`mongoc_structured_log_opts_set_max_document_length`](../../docs/core_catalog/bindings/db.lm2#L7644):**

  ```lm2
  db\document\mongo_c_driver\mongoc_structured_log_opts_set_max_document_length(input_opts input_max_document_length)
  ```

  **Реализация C:** [mongoc-structured-log.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=ru#line-286)

  Источник: [mongoc-structured-log.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=ru#line-87) · [Адаптер LMX: db.lm2:7637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7637)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_eb17656c9044963b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_structured_log_opts_set_max_document_length_from_env`](../../docs/core_catalog/bindings/db.lm2#L12942)

  **Форма вызова [`mongoc_structured_log_opts_set_max_document_length_from_env`](../../docs/core_catalog/bindings/db.lm2#L12942):**

  ```lm2
  db\document\mongo_c_driver\mongoc_structured_log_opts_set_max_document_length_from_env(input_opts)
  ```

  **Реализация C:** [mongoc-structured-log.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=ru#line-297)

  Источник: [mongoc-structured-log.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=ru#line-84) · [Адаптер LMX: db.lm2:12937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12937)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6eb0d7e3d1b8a91e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_structured_log_opts_set_max_level_for_all_components`](../../docs/core_catalog/bindings/db.lm2#L7632)

  **Форма вызова [`mongoc_structured_log_opts_set_max_level_for_all_components`](../../docs/core_catalog/bindings/db.lm2#L7632):**

  ```lm2
  db\document\mongo_c_driver\mongoc_structured_log_opts_set_max_level_for_all_components(input_opts input_level)
  ```

  **Реализация C:** [mongoc-structured-log.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=ru#line-162)

  Источник: [mongoc-structured-log.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=ru#line-70) · [Адаптер LMX: db.lm2:7625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7625)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8ffd28d9d9219c33).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_structured_log_opts_set_max_level_for_component`](../../docs/core_catalog/bindings/db.lm2#L7607)

  **Форма вызова [`mongoc_structured_log_opts_set_max_level_for_component`](../../docs/core_catalog/bindings/db.lm2#L7607):**

  ```lm2
  db\document\mongo_c_driver\mongoc_structured_log_opts_set_max_level_for_component(input_opts input_component input_level)
  ```

  **Реализация C:** [mongoc-structured-log.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=ru#line-146)

  Источник: [mongoc-structured-log.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=ru#line-65) · [Адаптер LMX: db.lm2:7597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7597)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ce65948630b9636b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_structured_log_opts_set_max_levels_from_env`](../../docs/core_catalog/bindings/db.lm2#L12947)

  **Форма вызова [`mongoc_structured_log_opts_set_max_levels_from_env`](../../docs/core_catalog/bindings/db.lm2#L12947):**

  ```lm2
  db\document\mongo_c_driver\mongoc_structured_log_opts_set_max_levels_from_env(input_opts)
  ```

  **Реализация C:** [mongoc-structured-log.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.c&lang=ru#line-337)

  Источник: [mongoc-structured-log.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-structured-log.h&lang=ru#line-74) · [Адаптер LMX: db.lm2:12937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12937)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6bbdb8409c8c428b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Регистрация обработчиков и описание событий

| Аргументы | Назначение и использование |
| --- | --- |
| `self`, `client`, `pool`, `cursor`, `file`, `stream`, `session` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error`, `reply` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `self`, `callbacks`, `context` | Событие или запись журнала для чтения; callbacks/cb/log_func задают обработчики, context/user_data передают их пользовательское состояние. |

- [`db\document\mongoc_apm_callbacks_destroy`](../../docs/core_catalog/bindings/db.lm2#L12119)

  **Форма вызова [`mongoc_apm_callbacks_destroy`](../../docs/core_catalog/bindings/db.lm2#L12119):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_callbacks_destroy(input_callbacks)
  ```

  **Реализация C:** [mongoc-apm.c:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-818)

  Источник: [mongoc-apm.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-337) · [Адаптер LMX: db.lm2:12115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12115) · [mongoc-apm.c:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-818)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d3063d78c813325e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_apm_callbacks_new`](../../docs/core_catalog/bindings/db.lm2#L9619)

  регистрация callback

  **Форма вызова [`mongoc_apm_callbacks_new`](../../docs/core_catalog/bindings/db.lm2#L9619):**

  ```lm2
  db\document\mongo_c_driver\mongoc_apm_callbacks_new()
  ```

  **Реализация C:** [mongoc-apm.c:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-809)

  Источник: [mongoc-apm.c:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.c&lang=ru#line-804) · [mongoc-apm.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-apm.h&lang=ru#line-334) · [Адаптер LMX: db.lm2:9613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9613)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e6906fcce22f8ed7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwriteexception_error`](../../docs/core_catalog/bindings/db.lm2#L1892)

  Возвращает true, если произошла ошибка верхнего уровня.

  **Форма вызова [`mongoc_bulkwriteexception_error`](../../docs/core_catalog/bindings/db.lm2#L1892):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwriteexception_error(input_self input_error)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-1055)

  Источник: [mongoc-bulkwrite.c:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-1053) · [mongoc-bulkwrite.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-102) · [Адаптер LMX: db.lm2:1882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1882)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3d123cac60f123bd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwriteexception_errorreply`](../../docs/core_catalog/bindings/db.lm2#L10860)

  **Форма вызова [`mongoc_bulkwriteexception_errorreply`](../../docs/core_catalog/bindings/db.lm2#L10860):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwriteexception_errorreply(input_self)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-1082)

  Источник: [mongoc-bulkwrite.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-123) · [Адаптер LMX: db.lm2:10854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10854)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_45dd3cc26dd97dde).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwriteexception_writeconcernerrors`](../../docs/core_catalog/bindings/db.lm2#L10866)

  **Форма вызова [`mongoc_bulkwriteexception_writeconcernerrors`](../../docs/core_catalog/bindings/db.lm2#L10866):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwriteexception_writeconcernerrors(input_self)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:1075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-1075)

  Источник: [mongoc-bulkwrite.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-120) · [Адаптер LMX: db.lm2:10854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10854)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cd2b398345fe6443).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_bulkwriteexception_writeerrors`](../../docs/core_catalog/bindings/db.lm2#L10872)

  **Форма вызова [`mongoc_bulkwriteexception_writeerrors`](../../docs/core_catalog/bindings/db.lm2#L10872):**

  ```lm2
  db\document\mongo_c_driver\mongoc_bulkwriteexception_writeerrors(input_self)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-1068)

  Источник: [mongoc-bulkwrite.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-111) · [Адаптер LMX: db.lm2:10854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10854)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_40b93cc63b24a2f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_change_stream_error_document`](../../docs/core_catalog/bindings/db.lm2#L1909)

  **Форма вызова [`mongoc_change_stream_error_document`](../../docs/core_catalog/bindings/db.lm2#L1909):**

  ```lm2
  db\document\mongo_c_driver\mongoc_change_stream_error_document(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [mongoc-change-stream.c:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.c&lang=ru#line-593)

  Источник: [mongoc-change-stream.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.h&lang=ru#line-40) · [Адаптер LMX: db.lm2:1897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1897) · [mongoc-change-stream.c:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.c&lang=ru#line-593)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5cadda12788d775d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_new_from_uri_with_error`](../../docs/core_catalog/bindings/db.lm2#L2226)

  **Форма вызова [`mongoc_client_new_from_uri_with_error`](../../docs/core_catalog/bindings/db.lm2#L2226):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_new_from_uri_with_error(input_uri input_error)
  ```

  **Реализация C:** [mongoc-client.c:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1069)

  Источник: [mongoc-client.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-112) · [Адаптер LMX: db.lm2:2217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2217) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [Адаптер LMX: db.lm2:2217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2217)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_81855399b14df7b7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_pool_new_with_error`](../../docs/core_catalog/bindings/db.lm2#L2213)

  **Форма вызова [`mongoc_client_pool_new_with_error`](../../docs/core_catalog/bindings/db.lm2#L2213):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_new_with_error(input_uri input_error)
  ```

  **Реализация C:** [mongoc-client-pool.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=ru#line-149)

  Источник: [mongoc-client-pool.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=ru#line-45) · [Адаптер LMX: db.lm2:2204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2204) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [Адаптер LMX: db.lm2:2204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2204)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0cddf4d5eb02404f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_pool_set_apm_callbacks`](../../docs/core_catalog/bindings/db.lm2#L4830)

  **Форма вызова [`mongoc_client_pool_set_apm_callbacks`](../../docs/core_catalog/bindings/db.lm2#L4830):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_set_apm_callbacks(input_pool input_callbacks input_context)
  ```

  **Реализация C:** [mongoc-client-pool.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=ru#line-572)

  Источник: [mongoc-client-pool.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=ru#line-68) · [Адаптер LMX: db.lm2:4821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4821)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_15b36b869c7be405).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_pool_set_error_api`](../../docs/core_catalog/bindings/db.lm2#L4763)

  **Форма вызова [`mongoc_client_pool_set_error_api`](../../docs/core_catalog/bindings/db.lm2#L4763):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_set_error_api(input_pool input_version)
  ```

  **Реализация C:** [mongoc-client-pool.c:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=ru#line-623)

  Источник: [mongoc-client-pool.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=ru#line-71) · [Адаптер LMX: db.lm2:4756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4756)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5481b206882dc06e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_session_get_transaction_state`](../../docs/core_catalog/bindings/db.lm2#L10941)

  **Форма вызова [`mongoc_client_session_get_transaction_state`](../../docs/core_catalog/bindings/db.lm2#L10941):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_get_transaction_state(input_session)
  ```

  **Реализация C:** [mongoc-client-session.c:1227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.c&lang=ru#line-1227)

  Источник: [mongoc-client-session.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session.h&lang=ru#line-164) · [Адаптер LMX: db.lm2:10935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10935) · [mongoc-client-session-private.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session-private.h&lang=ru#line-75) · [Адаптер LMX: db.lm2:10935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10935)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_56ed968b3d0d68e1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_set_apm_callbacks`](../../docs/core_catalog/bindings/db.lm2#L5437)

  **Форма вызова [`mongoc_client_set_apm_callbacks`](../../docs/core_catalog/bindings/db.lm2#L5437):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_apm_callbacks(input_client input_callbacks input_context)
  ```

  **Реализация C:** [mongoc-client.c:2379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2379)

  Источник: [mongoc-client.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-235) · [Адаптер LMX: db.lm2:5427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5427) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [Адаптер LMX: db.lm2:5427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5427)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c5ef1c28e1aa192d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_set_error_api`](../../docs/core_catalog/bindings/db.lm2#L5206)

  **Фрагмент исходного примера:**

  ```c
  client = mongoc_client_new_from_uri(uri);
  if (!client) {
     return EXIT_FAILURE;
  }

  mongoc_client_set_error_api(client, 2);

  bson_init(&query);
  collection = mongoc_client_get_collection(client, "test", collection_name);
  cursor = mongoc_collection_find_with_opts(collection,
                                            &query,
                                            NULL,  /* additional options */
                                            NULL); /* read prefs, NULL for default */
  ```

  Используйте отдельную базу MongoDB без обязательных TLS и SCRAM. Адрес подключения задаётся в командной строке. Лицензия примера — Apache-2.0 plus bundled third-party notices.

  **Форма вызова [`mongoc_client_set_error_api`](../../docs/core_catalog/bindings/db.lm2#L5206):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_error_api(input_client input_version)
  ```

  **Реализация C:** [mongoc-client.c:2497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2497)

  Источник: [mongoc-client.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-256) · [Адаптер LMX: db.lm2:5198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5198) · [example-client.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fexample-client.c&lang=ru#line-48)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_75c7394486279335).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_error`](../../docs/core_catalog/bindings/db.lm2#L6176)

  **Фрагмент исходного примера:**

  ```c
     str = bson_as_canonical_extended_json(doc, NULL);
     fprintf(stdout, "%s\n", str);
     bson_free(str);
  }

  if (mongoc_cursor_error(cursor, &error)) {
     fprintf(stderr, "Cursor Failure: %s\n", error.message);
     return EXIT_FAILURE;
  }

  bson_destroy(&query);
  mongoc_cursor_destroy(cursor);
  mongoc_collection_destroy(collection);
  ```

  Используйте отдельную базу MongoDB без обязательных TLS и SCRAM. Адрес подключения задаётся в командной строке. Лицензия примера — Apache-2.0 plus bundled third-party notices.

  **Форма вызова [`mongoc_cursor_error`](../../docs/core_catalog/bindings/db.lm2#L6176):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_error(input_cursor input_error)
  ```

  **Реализация C:** [mongoc-cursor.c:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1013)

  Источник: [mongoc-cursor.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-50) · [Адаптер LMX: db.lm2:6167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6167) · [example-client.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fexample-client.c&lang=ru#line-63)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_509a5949dbd3451c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_error_document`](../../docs/core_catalog/bindings/db.lm2#L6193)

  **Форма вызова [`mongoc_cursor_error_document`](../../docs/core_catalog/bindings/db.lm2#L6193):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_error_document(input_cursor input_error input_doc)
  ```

  **Реализация C:** [mongoc-cursor.c:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1022)

  Источник: [mongoc-cursor.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-53) · [Адаптер LMX: db.lm2:6181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6181) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=ru#line-116) · [Адаптер LMX: db.lm2:6181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6181)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d34c089574bef056).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_error_has_label`](../../docs/core_catalog/bindings/db.lm2#L1694)

  **Форма вызова [`mongoc_error_has_label`](../../docs/core_catalog/bindings/db.lm2#L1694):**

  ```lm2
  db\document\mongo_c_driver\mongoc_error_has_label(input_reply input_label)
  ```

  <a id="worked-capi_48591b72c79465ab"></a>
  **Пример на LMX · `mongoc_error_has_label`**

  Сохраним ответ `mongoc_error_has_label` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := db\document\mongo_c_driver\mongoc_error_has_label(reply label)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [mongoc-error.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-error.c&lang=ru#line-28)

  Источник: [mongoc-error.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-error.h&lang=ru#line-147) · [Адаптер LMX: db.lm2:1686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1686) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: db.lm2:1686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1686)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_48591b72c79465ab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_bucket_stream_error`](../../docs/core_catalog/bindings/db.lm2#L7553)

  **Форма вызова [`mongoc_gridfs_bucket_stream_error`](../../docs/core_catalog/bindings/db.lm2#L7553):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_bucket_stream_error(input_stream input_error)
  ```

  **Реализация C:** [mongoc-gridfs-bucket.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=ru#line-502)

  Источник: [mongoc-gridfs-bucket.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.h&lang=ru#line-87) · [Адаптер LMX: db.lm2:7545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7545) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [Адаптер LMX: db.lm2:7545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7545)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4ade3cf8977618f4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_error`](../../docs/core_catalog/bindings/db.lm2#L6906)

  **Форма вызова [`mongoc_gridfs_file_error`](../../docs/core_catalog/bindings/db.lm2#L6906):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_error(input_file input_error)
  ```

  **Реализация C:** [mongoc-gridfs-file.c:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-1072)

  Источник: [mongoc-gridfs-file.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-92) · [Адаптер LMX: db.lm2:6898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6898) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [Адаптер LMX: db.lm2:6898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6898)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_19f62e21b1e4b562).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_list_error`](../../docs/core_catalog/bindings/db.lm2#L6851)

  **Форма вызова [`mongoc_gridfs_file_list_error`](../../docs/core_catalog/bindings/db.lm2#L6851):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_list_error(input_list input_error)
  ```

  **Реализация C:** [mongoc-gridfs-file-list.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file-list.c&lang=ru#line-113)

  Источник: [mongoc-gridfs-file-list.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file-list.h&lang=ru#line-39) · [Адаптер LMX: db.lm2:6843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6843) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [Адаптер LMX: db.lm2:6843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6843)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_798be01c7b047a53).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_rand_status`](../../docs/core_catalog/bindings/db.lm2#L9568)

  **Форма вызова [`mongoc_rand_status`](../../docs/core_catalog/bindings/db.lm2#L9568):**

  ```lm2
  db\document\mongo_c_driver\mongoc_rand_status()
  ```

  **Реализация C — варианты исходников:** [mongoc-rand-cng.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand-cng.c&lang=ru#line-76) · [mongoc-rand-common-crypto.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand-common-crypto.c&lang=ru#line-49) · [mongoc-rand-openssl.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand-openssl.c&lang=ru#line-60)

  Источник: [mongoc-rand.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand.h&lang=ru#line-35) · [Адаптер LMX: db.lm2:9551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9551)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_aa97a6e93ce7672e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_new_with_error`](../../docs/core_catalog/bindings/db.lm2#L1495)

  **Фрагмент исходного примера:**

  ```c

  if (argc > 2) {
     collection_name = argv[2];
  }

  uri = mongoc_uri_new_with_error(uri_string, &error);
  if (!uri) {
     fprintf(stderr,
             "failed to parse URI\n"
             "error message: %s\n",
             error.message);
     return EXIT_FAILURE;
  }
  ```

  Используйте отдельную базу MongoDB без обязательных TLS и SCRAM. Адрес подключения задаётся в командной строке. Лицензия примера — Apache-2.0 plus bundled third-party notices.

  **Форма вызова [`mongoc_uri_new_with_error`](../../docs/core_catalog/bindings/db.lm2#L1495):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_new_with_error(input_uri_string input_error)
  ```

  **Реализация C:** [mongoc-uri.c:2358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2358)

  Источник: [mongoc-uri.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-105) · [Адаптер LMX: db.lm2:1487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1487) · [example-client.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fexample-client.c&lang=ru#line-34)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e33c45ffe6c1d02d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\void`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_128612db227d4819)

  Учитывая l-значение pointer `bson_error_t`, убедитесь, что оно не равно нулю, и очистите все значения ошибок, которые оно может содержать.

  **Форма вызова `void`:** Результат: для type C необходимо определить соответствующее объявление

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Этот макрос недействителен в C++, поскольку он основан на семантике составного литерала C99.

  </details>

  Источник: [error.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-71) · [Описание LMX: databases_mongo_c_driver.lmx:2704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-2704) · [error.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-83) · [Описание LMX: databases_mongo_c_driver.lmx:2704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-2704)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_128612db227d4819).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)
