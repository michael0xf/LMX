# Клиенты, серверы и параметры соединения

Клиенты, серверы и параметры соединения — библиотека MongoDB C Driver.

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\document`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| MongoDB C Driver | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L923) | Построение BSON-документов и клиентский API MongoDB. |

<a id="purpose-connection"></a>
## Клиенты, серверы и параметры соединения

URI задаёт адреса и параметры подключения. На его основе создают клиент или пул клиентов; описание сервера позволяет узнать выбранный узел и его свойства.

### URI и параметры подключения

| Аргументы | Назначение и использование |
| --- | --- |
| `uri`, `option`, `value`, `key`, `fallback`, `uri_string`, `hostname`, `port` | Имя базы/коллекции либо адрес и параметры подключения. URI-методы читают или меняют отдельную option; fallback возвращается при отсутствии значения. |

- [`db\document\mongoc_uri_copy`](../../docs/core_catalog/bindings/db.lm2#L10414)

  **Форма вызова [`mongoc_uri_copy`](../../docs/core_catalog/bindings/db.lm2#L10414):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_copy(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2782)

  Источник: [mongoc-uri.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-96) · [Адаптер LMX: db.lm2:10408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10408) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d078dbf5fb014f3c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_destroy`](../../docs/core_catalog/bindings/db.lm2#L11532)

  **Фрагмент исходного примера:**

  ```c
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

  **Форма вызова [`mongoc_uri_destroy`](../../docs/core_catalog/bindings/db.lm2#L11532):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_destroy(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2757)

  Источник: [mongoc-uri.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-99) · [Адаптер LMX: db.lm2:11527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11527) · [example-client.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fexample-client.c&lang=ru#line-71)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3df85042f3978a77).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_appname`](../../docs/core_catalog/bindings/db.lm2#L10252)

  **Форма вызова [`mongoc_uri_get_appname`](../../docs/core_catalog/bindings/db.lm2#L10252):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_appname(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2618)

  Источник: [mongoc-uri.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-198) · [Адаптер LMX: db.lm2:10246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10246) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f9436187ef9989d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_auth_mechanism`](../../docs/core_catalog/bindings/db.lm2#L10258)

  **Форма вызова [`mongoc_uri_get_auth_mechanism`](../../docs/core_catalog/bindings/db.lm2#L10258):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_auth_mechanism(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2156)

  Источник: [mongoc-uri.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-207) · [Адаптер LMX: db.lm2:10246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10246) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b512477c2ea7b9dd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_auth_source`](../../docs/core_catalog/bindings/db.lm2#L10264)

  **Форма вызова [`mongoc_uri_get_auth_source`](../../docs/core_catalog/bindings/db.lm2#L10264):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_auth_source(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2541)

  Источник: [mongoc-uri.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-192) · [Адаптер LMX: db.lm2:10246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10246) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f9995ba44a4e32cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_compressors`](../../docs/core_catalog/bindings/db.lm2#L10332)

  **Форма вызова [`mongoc_uri_get_compressors`](../../docs/core_catalog/bindings/db.lm2#L10332):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_compressors(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2673)

  Источник: [mongoc-uri.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-126) · [Адаптер LMX: db.lm2:10326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10326) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_55b03820572c7367).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_hosts`](../../docs/core_catalog/bindings/db.lm2#L10354)

  **Форма вызова [`mongoc_uri_get_hosts`](../../docs/core_catalog/bindings/db.lm2#L10354):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_hosts(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2125)

  Источник: [mongoc-uri.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-111) · [Адаптер LMX: db.lm2:10348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10348) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_52a1fb48ab2be4d1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_mechanism_properties`](../../docs/core_catalog/bindings/db.lm2#L2098)

  **Форма вызова [`mongoc_uri_get_mechanism_properties`](../../docs/core_catalog/bindings/db.lm2#L2098):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_mechanism_properties(input_uri input_properties)
  ```

  **Реализация C:** [mongoc-uri.c:2190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2190)

  Источник: [mongoc-uri.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-213) · [Адаптер LMX: db.lm2:2089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2089) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: db.lm2:2089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2089)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_450736d418ac3d47).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_option_as_bool`](../../docs/core_catalog/bindings/db.lm2#L2057)

  --------------------------------------------------------------------------

  **Результат:** Значение 'option', если оно доступно как bool или 'fallback'.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_uri_get_option_as_bool`](../../docs/core_catalog/bindings/db.lm2#L2057):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_option_as_bool(input_uri input_option input_fallback)
  ```

  <a id="worked-capi_ba3364b07a9d07c4"></a>
  **Пример на LMX · `mongoc_uri_get_option_as_bool`**

  Сохраним ответ `mongoc_uri_get_option_as_bool` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool db\document\mongo_c_driver\mongoc_uri_get_option_as_bool(uri option fallback)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_uri_get_option_as_bool --

  Проверяет, задан ли URI parameter 'option' и имеет ли он правильный type (bool).

  Если parameter не задан или имеет недопустимый type, возвращается 'fallback'.

  Примечание: 'option' регистронезависим (case*in*sensitive).

  </details>

  **Реализация C:** [mongoc-uri.c:3336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-3336)

  Источник: [mongoc-uri.c:3318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-3318) · [mongoc-uri.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-159) · [Адаптер LMX: db.lm2:2044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2044)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ba3364b07a9d07c4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_option_as_int32`](../../docs/core_catalog/bindings/db.lm2#L2021)

  --------------------------------------------------------------------------

  **Результат:** Значение 'option', если оно доступно как int32 (а не 0), или 'fallback'.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_uri_get_option_as_int32`](../../docs/core_catalog/bindings/db.lm2#L2021):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_option_as_int32(input_uri input_option input_fallback)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_uri_get_option_as_int32 --

  Проверяет, задан ли URI parameter 'option' и имеет ли он правильный type (int32).
  Специальное значение '0' считается "unset".
  Это позволяет передавать connection strings вида
  sprintf("mongodb://localhost/?option=%d", myvalue)
  и при этом сохранять применение default values.

  Если parameter не задан или имеет недопустимый type, возвращается 'fallback'.

  Примечание: 'option' регистронезависим (case*in*sensitive).

  </details>

  **Реализация C:** [mongoc-uri.c:2974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2974)

  Источник: [mongoc-uri.c:2951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2951) · [mongoc-uri.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-153) · [Адаптер LMX: db.lm2:2008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2008)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1c97562fcbd7e38b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_option_as_int64`](../../docs/core_catalog/bindings/db.lm2#L2039)

  --------------------------------------------------------------------------

  **Результат:** Значение 'option', если оно доступно как int64 или int32 (а не 0), или 'fallback'.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_uri_get_option_as_int64`](../../docs/core_catalog/bindings/db.lm2#L2039):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_option_as_int64(input_uri input_option input_fallback)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_uri_get_option_as_int64 --

  Проверяет, задан ли URI parameter 'option' и имеет ли он правильный type (int32 или
  int64).
  Специальное значение '0' считается "unset".
  Это позволяет передавать connection strings вида
  sprintf("mongodb://localhost/?option=%" PRId64, myvalue)
  и при этом сохранять применение default values.

  Если parameter не задан или имеет недопустимый type, возвращается 'fallback'.

  Примечание: 'option' регистронезависим (case*in*sensitive).

  </details>

  **Реализация C:** [mongoc-uri.c:3189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-3189)

  Источник: [mongoc-uri.c:3165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-3165) · [mongoc-uri.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-156) · [Адаптер LMX: db.lm2:2026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2026)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d0f3917436d16b99).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_option_as_utf8`](../../docs/core_catalog/bindings/db.lm2#L2003)

  --------------------------------------------------------------------------

  **Результат:** Значение 'option', если оно доступно как utf8, или 'fallback'.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_uri_get_option_as_utf8`](../../docs/core_catalog/bindings/db.lm2#L2003):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_option_as_utf8(input_uri input_option input_fallback)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_uri_get_option_as_utf8 --

  Проверяет, задана ли URI 'option' и имеет ли она правильный type (utf8).

  Если она не задана или имеет недопустимый type, возвращается 'fallback'.

  Примечание: 'option' — case*in*sensitive (без учёта регистра).

  </details>

  **Реализация C:** [mongoc-uri.c:3423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-3423)

  Источник: [mongoc-uri.c:3405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-3405) · [mongoc-uri.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-162) · [Адаптер LMX: db.lm2:1991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1991)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a907e5f1f5170d5c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_options`](../../docs/core_catalog/bindings/db.lm2#L10344)

  **Форма вызова [`mongoc_uri_get_options`](../../docs/core_catalog/bindings/db.lm2#L10344):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_options(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2749)

  Источник: [mongoc-uri.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-129) · [Адаптер LMX: db.lm2:10326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10326) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7bb1333b7b9cf71a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_password`](../../docs/core_catalog/bindings/db.lm2#L10276)

  **Форма вызова [`mongoc_uri_get_password`](../../docs/core_catalog/bindings/db.lm2#L10276):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_password(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2476)

  Источник: [mongoc-uri.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-132) · [Адаптер LMX: db.lm2:10246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10246) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_65d3e51948e99c80).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_replica_set`](../../docs/core_catalog/bindings/db.lm2#L10282)

  **Форма вызова [`mongoc_uri_get_replica_set`](../../docs/core_catalog/bindings/db.lm2#L10282):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_replica_set(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2133)

  Источник: [mongoc-uri.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-177) · [Адаптер LMX: db.lm2:10246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10246) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_16e228ff3e773f8f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_srv_hostname`](../../docs/core_catalog/bindings/db.lm2#L10294)

  **Форма вызова [`mongoc_uri_get_srv_hostname`](../../docs/core_catalog/bindings/db.lm2#L10294):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_srv_hostname(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2717)

  Источник: [mongoc-uri.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-114) · [Адаптер LMX: db.lm2:10246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10246) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ad0ae2133b0b8a06).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_srv_service_name`](../../docs/core_catalog/bindings/db.lm2#L10300)

  **Форма вызова [`mongoc_uri_get_srv_service_name`](../../docs/core_catalog/bindings/db.lm2#L10300):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_srv_service_name(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2733)

  Источник: [mongoc-uri.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-117) · [Адаптер LMX: db.lm2:10246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10246) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_39134cc9562c7843).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_string`](../../docs/core_catalog/bindings/db.lm2#L10306)

  **Форма вызова [`mongoc_uri_get_string`](../../docs/core_catalog/bindings/db.lm2#L10306):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_string(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2822)

  Источник: [mongoc-uri.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-180) · [Адаптер LMX: db.lm2:10246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10246) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0d14208666be44af).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_tls`](../../docs/core_catalog/bindings/db.lm2#L10322)

  **Форма вызова [`mongoc_uri_get_tls`](../../docs/core_catalog/bindings/db.lm2#L10322):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_tls(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2902)

  Источник: [mongoc-uri.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-219) · [Адаптер LMX: db.lm2:10316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10316) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1c4a40beba2ea27c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_username`](../../docs/core_catalog/bindings/db.lm2#L10312)

  **Форма вызова [`mongoc_uri_get_username`](../../docs/core_catalog/bindings/db.lm2#L10312):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_username(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2446)

  Источник: [mongoc-uri.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-183) · [Адаптер LMX: db.lm2:10246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10246) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bc79a88dcc098b35).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_has_option`](../../docs/core_catalog/bindings/db.lm2#L1986)

  **Форма вызова [`mongoc_uri_has_option`](../../docs/core_catalog/bindings/db.lm2#L1986):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_has_option(input_uri input_key)
  ```

  **Реализация C:** [mongoc-uri.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-683)

  Источник: [mongoc-uri.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-138) · [Адаптер LMX: db.lm2:1978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1978) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0d325b4939ffc460).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_new`](../../docs/core_catalog/bindings/db.lm2#L1216)

  **Форма вызова [`mongoc_uri_new`](../../docs/core_catalog/bindings/db.lm2#L1216):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_new(input_uri_string)
  ```

  **Реализация C:** [mongoc-uri.c:2414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2414)

  Источник: [mongoc-uri.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-102) · [Адаптер LMX: db.lm2:1211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1211)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8f7de9759ebdccb0).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_new_for_host_port`](../../docs/core_catalog/bindings/db.lm2#L1401)

  **Форма вызова [`mongoc_uri_new_for_host_port`](../../docs/core_catalog/bindings/db.lm2#L1401):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_new_for_host_port(input_hostname input_port)
  ```

  **Реализация C:** [mongoc-uri.c:2429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2429)

  Источник: [mongoc-uri.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-108) · [Адаптер LMX: db.lm2:1394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1394)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8c0c35c7a88ecee8).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_option_is_bool`](../../docs/core_catalog/bindings/db.lm2#L1172)

  **Форма вызова [`mongoc_uri_option_is_bool`](../../docs/core_catalog/bindings/db.lm2#L1172):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_option_is_bool(input_key)
  ```

  **Реализация C:** [mongoc-uri.c:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-708)

  Источник: [mongoc-uri.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-147) · [Адаптер LMX: db.lm2:1167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1167)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e7b026ce21143a32).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_option_is_int32`](../../docs/core_catalog/bindings/db.lm2#L1177)

  **Форма вызова [`mongoc_uri_option_is_int32`](../../docs/core_catalog/bindings/db.lm2#L1177):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_option_is_int32(input_key)
  ```

  **Реализация C:** [mongoc-uri.c:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-690)

  Источник: [mongoc-uri.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-141) · [Адаптер LMX: db.lm2:1167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1167)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ca275019f6330c1c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_option_is_int64`](../../docs/core_catalog/bindings/db.lm2#L1182)

  **Форма вызова [`mongoc_uri_option_is_int64`](../../docs/core_catalog/bindings/db.lm2#L1182):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_option_is_int64(input_key)
  ```

  **Реализация C:** [mongoc-uri.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-702)

  Источник: [mongoc-uri.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-144) · [Адаптер LMX: db.lm2:1167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1167)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_85f7f4a6530d73cc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_option_is_utf8`](../../docs/core_catalog/bindings/db.lm2#L1187)

  **Форма вызова [`mongoc_uri_option_is_utf8`](../../docs/core_catalog/bindings/db.lm2#L1187):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_option_is_utf8(input_key)
  ```

  **Реализация C:** [mongoc-uri.c:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-731)

  Источник: [mongoc-uri.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-150) · [Адаптер LMX: db.lm2:1167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1167)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e1b4665a4b53def7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_appname`](../../docs/core_catalog/bindings/db.lm2#L7599)

  **Форма вызова [`mongoc_uri_set_appname`](../../docs/core_catalog/bindings/db.lm2#L7599):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_appname(input_uri input_value)
  ```

  **Реализация C:** [mongoc-uri.c:2627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2627)

  Источник: [mongoc-uri.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-201) · [Адаптер LMX: db.lm2:7591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7591) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_945a8dea5769f6ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_auth_mechanism`](../../docs/core_catalog/bindings/db.lm2#L7606)

  **Форма вызова [`mongoc_uri_set_auth_mechanism`](../../docs/core_catalog/bindings/db.lm2#L7606):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_auth_mechanism(input_uri input_value)
  ```

  **Реализация C:** [mongoc-uri.c:2171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2171)

  Источник: [mongoc-uri.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-210) · [Адаптер LMX: db.lm2:7591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7591) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c2f9ad2edc3663be).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_auth_source`](../../docs/core_catalog/bindings/db.lm2#L7613)

  **Форма вызова [`mongoc_uri_set_auth_source`](../../docs/core_catalog/bindings/db.lm2#L7613):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_auth_source(input_uri input_value)
  ```

  **Реализация C:** [mongoc-uri.c:2594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2594)

  Источник: [mongoc-uri.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-195) · [Адаптер LMX: db.lm2:7591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7591) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a969a4ef23257c4a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_compressors`](../../docs/core_catalog/bindings/db.lm2#L7620)

  **Форма вызова [`mongoc_uri_set_compressors`](../../docs/core_catalog/bindings/db.lm2#L7620):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_compressors(input_uri input_value)
  ```

  **Реализация C:** [mongoc-uri.c:2645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2645)

  Источник: [mongoc-uri.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-204) · [Адаптер LMX: db.lm2:7591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7591) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4e6f4d556e23c1fd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_mechanism_properties`](../../docs/core_catalog/bindings/db.lm2#L7712)

  **Форма вызова [`mongoc_uri_set_mechanism_properties`](../../docs/core_catalog/bindings/db.lm2#L7712):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_mechanism_properties(input_uri input_properties)
  ```

  **Реализация C:** [mongoc-uri.c:2213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2213)

  Источник: [mongoc-uri.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-216) · [Адаптер LMX: db.lm2:7703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7703) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: db.lm2:7703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7703)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_23921da34b73d879).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_option_as_bool`](../../docs/core_catalog/bindings/db.lm2#L7698)

  --------------------------------------------------------------------------

  **Результат:** true в случае успешной установки параметра и false в случае неудачи.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_uri_set_option_as_bool`](../../docs/core_catalog/bindings/db.lm2#L7698):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_option_as_bool(input_uri input_option input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_uri_set_option_as_bool --

  Устанавливает URI option 'after the fact'. Позволяет пользователю задавать отдельные
  URI options без передачи их в составе connection string.

  Разрешена установка только известных options.

  см.: mongoc_uri_option_is_bool ().

  Выполняет обновление опции BSON на месте, если 'option' уже установлен.
  В противном случае добавляет опцию в конец.

  Примечание. Если 'option' уже установлен и имеет недопустимый type, эта function вернет false.

  примечание: 'option' чувствителен к регистру*в*.

  </details>

  **Реализация C:** [mongoc-uri.c:3377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-3377)

  Источник: [mongoc-uri.c:3351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-3351) · [mongoc-uri.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-171) · [Адаптер LMX: db.lm2:7685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7685)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_efa18e29127900a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_option_as_int32`](../../docs/core_catalog/bindings/db.lm2#L7662)

  --------------------------------------------------------------------------

  **Результат:** true в случае успешной установки параметра и false в случае неудачи.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_uri_set_option_as_int32`](../../docs/core_catalog/bindings/db.lm2#L7662):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_option_as_int32(input_uri input_option input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_uri_set_option_as_int32 --

  Устанавливает URI option 'after the fact'. Позволяет пользователю задавать отдельные
  URI options без передачи их в составе connection string.

  Разрешена установка только известных options.

  см.: mongoc_uri_option_is_int32 ().

  Выполняет обновление опции BSON на месте, если 'option' уже установлен.
  В противном случае добавляет опцию в конец.

  Примечание. Если 'option' уже установлен и имеет недопустимый type, эта function вернет false.

  примечание: 'option' чувствителен к регистру*в*.

  </details>

  **Реализация C:** [mongoc-uri.c:3030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-3030)

  Источник: [mongoc-uri.c:3004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-3004) · [mongoc-uri.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-165) · [Адаптер LMX: db.lm2:7649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7649)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_70eb292e2e4853ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_option_as_int64`](../../docs/core_catalog/bindings/db.lm2#L7680)

  --------------------------------------------------------------------------

  **Результат:** true в случае успешной установки параметра и false в случае неудачи.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_uri_set_option_as_int64`](../../docs/core_catalog/bindings/db.lm2#L7680):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_option_as_int64(input_uri input_option input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_uri_set_option_as_int64 --

  Задаёт URI option 'after the fact'. Позволяет устанавливать отдельные
  URI options без передачи через connection string.

  Разрешает задавать только известные options.

  см.: mongoc_uri_option_is_int64 ().

  Выполняет обновление опции BSON на месте, если 'option' уже установлен.
  В противном случае добавляет опцию в конец.

  Примечание. Если 'option' уже установлен и имеет недопустимый type, эта function вернет false.

  примечание: 'option' чувствителен к регистру*в*.

  </details>

  **Реализация C:** [mongoc-uri.c:3234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-3234)

  Источник: [mongoc-uri.c:3208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-3208) · [mongoc-uri.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-168) · [Адаптер LMX: db.lm2:7667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7667)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e74fa116d9925d90).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_option_as_utf8`](../../docs/core_catalog/bindings/db.lm2#L7644)

  --------------------------------------------------------------------------

  **Результат:** true в случае успешной установки параметра и false в случае неудачи.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_uri_set_option_as_utf8`](../../docs/core_catalog/bindings/db.lm2#L7644):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_option_as_utf8(input_uri input_option input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_uri_set_option_as_utf8 --

  Задаёт URI option 'after the fact'. Позволяет пользователю задавать отдельные
  URI options, не передавая их как connection string.

  Разрешено задавать только известный набор options.

  см.: mongoc_uri_option_is_utf8 ().

  Если опция еще не установлена, эта function добавит ее в конец опции bson. Примечание. Если опция уже установлена, все параметры bson будут перезаписаны и будут содержать новое значение option=value (в той же позиции).

  Примечание. Если 'option' уже установлен и имеет недопустимый type, эта function вернет false.

  примечание: 'option' должен иметь действительный код utf8.

  примечание: 'option' чувствителен к регистру*в*.

  </details>

  **Реализация C:** [mongoc-uri.c:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-3468)

  Источник: [mongoc-uri.c:3438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-3438) · [mongoc-uri.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-174) · [Адаптер LMX: db.lm2:7632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7632)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f95090464bd1f5c1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_password`](../../docs/core_catalog/bindings/db.lm2#L7575)

  **Форма вызова [`mongoc_uri_set_password`](../../docs/core_catalog/bindings/db.lm2#L7575):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_password(input_uri input_password)
  ```

  **Реализация C:** [mongoc-uri.c:2484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2484)

  Источник: [mongoc-uri.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-135) · [Адаптер LMX: db.lm2:7567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7567) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f697f0bc29057865).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_username`](../../docs/core_catalog/bindings/db.lm2#L7587)

  **Форма вызова [`mongoc_uri_set_username`](../../docs/core_catalog/bindings/db.lm2#L7587):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_username(input_uri input_username)
  ```

  **Реализация C:** [mongoc-uri.c:2454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2454)

  Источник: [mongoc-uri.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-186) · [Адаптер LMX: db.lm2:7579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7579) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_304315fbb9860df3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_unescape`](../../docs/core_catalog/bindings/db.lm2#L1163)

  **Форма вызова [`mongoc_uri_unescape`](../../docs/core_catalog/bindings/db.lm2#L1163):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_unescape(input_escaped_string)
  ```

  **Реализация C:** [mongoc-uri.c:2830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2830)

  Источник: [mongoc-uri.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-222) · [Адаптер LMX: db.lm2:1158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1158)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b4d8d87ad0a39178).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Пул клиентов

| Аргументы | Назначение и использование |
| --- | --- |
| `pool`, `client` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `uri`, `name` | Имя базы/коллекции либо адрес и параметры подключения. URI-методы читают или меняют отдельную option; fallback возвращается при отсутствии значения. |
| `opts` | Опции выполнения и правила чтения/подтверждения записи. Передают готовый документ опций или подготовленный объект read/write concern нужной операции. |
| `max_pool_size`, `appname`, `api`, `name`, `version`, `platform` | Предел пула, имя приложения, версия Server API и сведения о клиентском драйвере. Пользовательский обработчик ожидания получает своё user_data. |

- [`db\document\mongoc_client_pool_append_metadata`](../../docs/core_catalog/bindings/db.lm2#L4609)

  **Форма вызова [`mongoc_client_pool_append_metadata`](../../docs/core_catalog/bindings/db.lm2#L4609):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_append_metadata(input_pool input_name input_version input_platform)
  ```

  **Реализация C:** [mongoc-client-pool.c:716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=ru#line-716)

  Источник: [mongoc-client-pool.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=ru#line-91) · [Адаптер LMX: db.lm2:4600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4600)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_89aee5d3efe9f70a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_pool_destroy`](../../docs/core_catalog/bindings/db.lm2#L10925)

  **Форма вызова [`mongoc_client_pool_destroy`](../../docs/core_catalog/bindings/db.lm2#L10925):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_destroy(input_pool)
  ```

  **Реализация C:** [mongoc-client-pool.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=ru#line-236)

  Источник: [mongoc-client-pool.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=ru#line-48) · [Адаптер LMX: db.lm2:10921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10921)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bf07ef6233e83b77).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_pool_max_size`](../../docs/core_catalog/bindings/db.lm2#L4726)

  **Форма вызова [`mongoc_client_pool_max_size`](../../docs/core_catalog/bindings/db.lm2#L4726):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_max_size(input_pool input_max_pool_size)
  ```

  <a id="worked-capi_973c7be0a802fbd5"></a>
  **Пример на LMX · `mongoc_client_pool_max_size`**

  Посчитаем вызовы `mongoc_client_pool_max_size` при обработке очередного элемента.

  ```lm2
  if: hasItem
      db\document\mongo_c_driver\mongoc_client_pool_max_size(pool max_pool_size)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [mongoc-client-pool.c:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=ru#line-559)

  Источник: [mongoc-client-pool.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=ru#line-60) · [Адаптер LMX: db.lm2:4720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4720)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_973c7be0a802fbd5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_pool_new`](../../docs/core_catalog/bindings/db.lm2#L10394)

  **Форма вызова [`mongoc_client_pool_new`](../../docs/core_catalog/bindings/db.lm2#L10394):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_new(input_uri)
  ```

  **Реализация C:** [mongoc-client-pool.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=ru#line-130)

  Источник: [mongoc-client-pool.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=ru#line-42) · [Адаптер LMX: db.lm2:10388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10388) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_08577ad01fafe484).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_pool_pop`](../../docs/core_catalog/bindings/db.lm2#L10912)

  **Форма вызова [`mongoc_client_pool_pop`](../../docs/core_catalog/bindings/db.lm2#L10912):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_pop(input_pool)
  ```

  **Реализация C:** [mongoc-client-pool.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=ru#line-317)

  Источник: [mongoc-client-pool.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=ru#line-51) · [Адаптер LMX: db.lm2:10907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10907)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f63dbe66ad09ad6d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_pool_push`](../../docs/core_catalog/bindings/db.lm2#L4715)

  **Форма вызова [`mongoc_client_pool_push`](../../docs/core_catalog/bindings/db.lm2#L4715):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_push(input_pool input_client)
  ```

  **Реализация C:** [mongoc-client-pool.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=ru#line-443)

  Источник: [mongoc-client-pool.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=ru#line-54) · [Адаптер LMX: db.lm2:4708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4708) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [Адаптер LMX: db.lm2:4708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4708)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4cca9255285057ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_pool_set_appname`](../../docs/core_catalog/bindings/db.lm2#L4595)

  **Форма вызова [`mongoc_client_pool_set_appname`](../../docs/core_catalog/bindings/db.lm2#L4595):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_set_appname(input_pool input_appname)
  ```

  **Реализация C:** [mongoc-client-pool.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=ru#line-644)

  Источник: [mongoc-client-pool.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=ru#line-74) · [Адаптер LMX: db.lm2:4588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4588)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a09bbfa8594770a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_pool_set_server_api`](../../docs/core_catalog/bindings/db.lm2#L4649)

  **Форма вызова [`mongoc_client_pool_set_server_api`](../../docs/core_catalog/bindings/db.lm2#L4649):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_set_server_api(input_pool input_api input_error)
  ```

  **Реализация C:** [mongoc-client-pool.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=ru#line-668)

  Источник: [mongoc-client-pool.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=ru#line-82) · [Адаптер LMX: db.lm2:4639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4639) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [Адаптер LMX: db.lm2:4639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4639)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bd6b4bec49a7caee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_pool_set_ssl_opts`](../../docs/core_catalog/bindings/db.lm2#L4661)

  **Форма вызова [`mongoc_client_pool_set_ssl_opts`](../../docs/core_catalog/bindings/db.lm2#L4661):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_set_ssl_opts(input_pool input_opts)
  ```

  **Реализация C:** [mongoc-client-pool.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=ru#line-78)

  Источник: [mongoc-client-pool.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=ru#line-64) · [Адаптер LMX: db.lm2:4654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4654)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_072c61ae7790f632).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_pool_try_pop`](../../docs/core_catalog/bindings/db.lm2#L10917)

  **Форма вызова [`mongoc_client_pool_try_pop`](../../docs/core_catalog/bindings/db.lm2#L10917):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_try_pop(input_pool)
  ```

  **Реализация C:** [mongoc-client-pool.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=ru#line-368)

  Источник: [mongoc-client-pool.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=ru#line-57) · [Адаптер LMX: db.lm2:10907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10907)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5e64899b4a4b0177).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Клиенты и выполнение команд

| Аргументы | Назначение и использование |
| --- | --- |
| `client` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error`, `reply` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `db_name`, `uri`, `uri_string`, `name` | Имя базы/коллекции либо адрес и параметры подключения. URI-методы читают или меняют отдельную option; fallback возвращается при отсутствии значения. |
| `command`, `pipeline` | BSON-описание команды, pipeline, условия выбора или новых данных. Для нескольких документов n_documents задаёт число элементов массива. |
| `opts`, `read_prefs` | Опции выполнения и правила чтения/подтверждения записи. Передают готовый документ опций или подготовленный объект read/write concern нужной операции. |
| `appname`, `api`, `name`, `version`, `platform`, `n`, `usleep_func`, `user_data` | Предел пула, имя приложения, версия Server API и сведения о клиентском драйвере. Пользовательский обработчик ожидания получает своё user_data. |

- [`db\document\mongoc_client_append_metadata`](../../docs/core_catalog/bindings/db.lm2#L4883)

  **Форма вызова [`mongoc_client_append_metadata`](../../docs/core_catalog/bindings/db.lm2#L4883):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_append_metadata(input_client input_name input_version input_platform)
  ```

  **Реализация C:** [mongoc-client.c:2829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2829)

  Источник: [mongoc-client.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-284) · [Адаптер LMX: db.lm2:4873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4873) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [Адаптер LMX: db.lm2:4873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4873)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_77f71c14baabf96e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_command_simple`](../../docs/core_catalog/bindings/db.lm2#L4979)

  **Фрагмент исходного примера:**

  ```c
   * Do work. This example pings the database, prints the result as JSON and
   * performs an insert
   */
  command = BCON_NEW("ping", BCON_INT32(1));

  retval = mongoc_client_command_simple(client, "admin", command, NULL, &reply, &error);

  if (!retval) {
     fprintf(stderr, "%s\n", error.message);
     return EXIT_FAILURE;
  }

  str = bson_as_relaxed_extended_json(&reply, NULL);
  ```

  Используйте отдельную базу MongoDB без обязательных TLS и SCRAM. Адрес подключения задаётся в командной строке. Лицензия примера — Apache-2.0 plus bundled third-party notices.

  **Форма вызова [`mongoc_client_command_simple`](../../docs/core_catalog/bindings/db.lm2#L4979):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_command_simple(input_client input_db_name input_command input_read_prefs input_reply input_error)
  ```

  **Реализация C:** [mongoc-client.c:1810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1810)

  Источник: [mongoc-client.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-124) · [Адаптер LMX: db.lm2:4959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4959) · [hello_mongoc.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fhello_mongoc.c&lang=ru#line-83)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_be69ddee7d2a53ef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_command_simple_with_server_id`](../../docs/core_catalog/bindings/db.lm2#L4930)

  **Форма вызова [`mongoc_client_command_simple_with_server_id`](../../docs/core_catalog/bindings/db.lm2#L4930):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_command_simple_with_server_id(input_client input_db_name input_command input_read_prefs input_server_id input_reply input_error)
  ```

  **Реализация C:** [mongoc-client.c:2144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2144)

  Источник: [mongoc-client.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-167) · [Адаптер LMX: db.lm2:4908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4908) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [Адаптер LMX: db.lm2:4908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4908)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_22f8d41402805f24).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5007)

  **Форма вызова [`mongoc_client_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5007):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_command_with_opts(input_client input_db_name input_command input_read_prefs input_opts input_reply input_error)
  ```

  **Реализация C:** [mongoc-client.c:2120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2120)

  Источник: [mongoc-client.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-158) · [Адаптер LMX: db.lm2:4984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4984) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [Адаптер LMX: db.lm2:4984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4984)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_26fecfc3e1489905).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_destroy`](../../docs/core_catalog/bindings/db.lm2#L10970)

  --------------------------------------------------------------------------

  **Результат:** Нет.

  Побочные эффекты:

  **Фрагмент исходного примера:**

  ```c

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

  **Форма вызова [`mongoc_client_destroy`](../../docs/core_catalog/bindings/db.lm2#L10970):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_destroy(input_client)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_client_destroy --

  Уничтожает mongoc_client_t и освобождает все resources,
  связанные с client instance.

  Уничтожается.

  --------------------------------------------------------------------------

  </details>

  **Реализация C:** [mongoc-client.c:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1201)

  Источник: [mongoc-client.c:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1183) · [mongoc-client.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-176) · [Адаптер LMX: db.lm2:10963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10963)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_065302dec8ab4a95).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_get_server_description`](../../docs/core_catalog/bindings/db.lm2#L5324)

  **Форма вызова [`mongoc_client_get_server_description`](../../docs/core_catalog/bindings/db.lm2#L5324):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_server_description(input_client input_server_id)
  ```

  **Реализация C:** [mongoc-client.c:2413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2413)

  Источник: [mongoc-client.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-241) · [Адаптер LMX: db.lm2:5316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5316) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [Адаптер LMX: db.lm2:5316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5316)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b2ebb18d8c513e1b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_get_server_descriptions`](../../docs/core_catalog/bindings/db.lm2#L1828)

  **Форма вызова [`mongoc_client_get_server_descriptions`](../../docs/core_catalog/bindings/db.lm2#L1828):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_server_descriptions(input_client input_n)
  ```

  **Реализация C:** [mongoc-client.c:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2428)

  Источник: [mongoc-client.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-244) · [Адаптер LMX: db.lm2:1820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1820) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [Адаптер LMX: db.lm2:1820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1820)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8be749c13db7248c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_get_uri`](../../docs/core_catalog/bindings/db.lm2#L9594)

  --------------------------------------------------------------------------

  **Результат:** mongoc_uri_t, который не следует изменять или освобождать.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_client_get_uri`](../../docs/core_catalog/bindings/db.lm2#L9594):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_uri(input_client)
  ```

  <a id="worked-capi_a0315974fcd064d7"></a>
  **Пример на LMX · `mongoc_client_get_uri`**

  Сохраним адрес, возвращённый `mongoc_client_get_uri`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@db\document\mongo_c_driver\mongoc_uri_t db\document\mongo_c_driver\mongoc_client_get_uri(client)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_client_get_uri --

  Получает URI, используемый для @client.

  </details>

  **Реализация C:** [mongoc-client.c:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1254)

  Источник: [mongoc-client.c:1237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1237) · [mongoc-client.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-118) · [Адаптер LMX: db.lm2:9585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9585)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a0315974fcd064d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_new`](../../docs/core_catalog/bindings/db.lm2#L1207)

  **Форма вызова [`mongoc_client_new`](../../docs/core_catalog/bindings/db.lm2#L1207):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_new(input_uri_string)
  ```

  **Реализация C:** [mongoc-client.c:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-950)

  Источник: [mongoc-client.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-106) · [Адаптер LMX: db.lm2:1202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1202)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c2ce6cc9e2e68638).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_new_from_uri`](../../docs/core_catalog/bindings/db.lm2#L10404)

  **Фрагмент исходного примера:**

  ```c
             "error message: %s\n",
             error.message);
     return EXIT_FAILURE;
  }

  client = mongoc_client_new_from_uri(uri);
  if (!client) {
     return EXIT_FAILURE;
  }

  mongoc_client_set_error_api(client, 2);

  bson_init(&query);
  ```

  Используйте отдельную базу MongoDB без обязательных TLS и SCRAM. Адрес подключения задаётся в командной строке. Лицензия примера — Apache-2.0 plus bundled third-party notices.

  **Форма вызова [`mongoc_client_new_from_uri`](../../docs/core_catalog/bindings/db.lm2#L10404):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_new_from_uri(input_uri)
  ```

  **Реализация C:** [mongoc-client.c:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1052)

  Источник: [mongoc-client.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-109) · [Адаптер LMX: db.lm2:10398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10398) · [example-client.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fexample-client.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4cb794f0d0c295d8).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_read_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5024)

  **Форма вызова [`mongoc_client_read_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5024):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_read_command_with_opts(input_client input_db_name input_command input_read_prefs input_opts input_reply input_error)
  ```

  **Реализация C:** [mongoc-client.c:2049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2049)

  Источник: [mongoc-client.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-132) · [Адаптер LMX: db.lm2:4984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4984) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [Адаптер LMX: db.lm2:4984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4984)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5734ef157f547e4d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_read_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5040)

  **Форма вызова [`mongoc_client_read_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5040):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_read_write_command_with_opts(input_client input_db_name input_command input_read_prefs input_opts input_reply input_error)
  ```

  **Реализация C:** [mongoc-client.c:2096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2096)

  Источник: [mongoc-client.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-149) · [Адаптер LMX: db.lm2:4984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4984) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [Адаптер LMX: db.lm2:4984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4984)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1cb1326e4d8c1750).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_reset`](../../docs/core_catalog/bindings/db.lm2#L10976)

  **Форма вызова [`mongoc_client_reset`](../../docs/core_catalog/bindings/db.lm2#L10976):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_reset(input_client)
  ```

  **Реализация C:** [mongoc-client.c:2689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2689)

  Источник: [mongoc-client.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-265) · [Адаптер LMX: db.lm2:10963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10963) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [Адаптер LMX: db.lm2:10963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10963)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5ed42a18fa574048).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_select_server`](../../docs/core_catalog/bindings/db.lm2#L5112)

  **Форма вызова [`mongoc_client_select_server`](../../docs/core_catalog/bindings/db.lm2#L5112):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_select_server(input_client input_for_writes input_prefs input_error)
  ```

  **Реализация C:** [mongoc-client.c:2453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2453)

  Источник: [mongoc-client.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-250) · [Адаптер LMX: db.lm2:5098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5098) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [Адаптер LMX: db.lm2:5098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5098)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_35496dc14acfadf1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_set_appname`](../../docs/core_catalog/bindings/db.lm2#L4836)

  **Фрагмент исходного примера:**

  ```c

  /*
   * Register the application name so we can track it in the profile logs
   * on the server. This can also be done from the URI (see other examples).
   */
  mongoc_client_set_appname(client, "connect-example");

  /*
   * Get a handle on the database "db_name" and collection "coll_name"
   */
  database = mongoc_client_get_database(client, "db_name");
  collection = mongoc_client_get_collection(client, "db_name", "coll_name");

  ```

  Используйте отдельную базу MongoDB без обязательных TLS и SCRAM. Адрес подключения задаётся в командной строке. Лицензия примера — Apache-2.0 plus bundled third-party notices.

  **Форма вызова [`mongoc_client_set_appname`](../../docs/core_catalog/bindings/db.lm2#L4836):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_appname(input_client input_appname)
  ```

  **Реализация C:** [mongoc-client.c:2524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2524)

  Источник: [mongoc-client.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-259) · [Адаптер LMX: db.lm2:4828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4828) · [hello_mongoc.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fhello_mongoc.c&lang=ru#line-69)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_151693afdf48205e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_set_server_api`](../../docs/core_catalog/bindings/db.lm2#L5219)

  **Форма вызова [`mongoc_client_set_server_api`](../../docs/core_catalog/bindings/db.lm2#L5219):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_server_api(input_client input_api input_error)
  ```

  **Реализация C:** [mongoc-client.c:2737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2737)

  Источник: [mongoc-client.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-274) · [Адаптер LMX: db.lm2:5208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5208) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [Адаптер LMX: db.lm2:5208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5208)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ef789e0031ba8b3f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_set_ssl_opts`](../../docs/core_catalog/bindings/db.lm2#L5251)

  **Форма вызова [`mongoc_client_set_ssl_opts`](../../docs/core_catalog/bindings/db.lm2#L5251):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_ssl_opts(input_client input_opts)
  ```

  **Реализация C:** [mongoc-client.c:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1006)

  Источник: [mongoc-client.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-231) · [Адаптер LMX: db.lm2:5243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5243) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [Адаптер LMX: db.lm2:5243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5243)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_89df5aadd352de4c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_set_usleep_impl`](../../docs/core_catalog/bindings/db.lm2#L5093)

  **Форма вызова [`mongoc_client_set_usleep_impl`](../../docs/core_catalog/bindings/db.lm2#L5093):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_usleep_impl(input_client input_usleep_func input_user_data)
  ```

  **Реализация C:** [mongoc-util.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-util.c&lang=ru#line-110)

  Источник: [mongoc-sleep.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-sleep.h&lang=ru#line-32) · [Адаптер LMX: db.lm2:5084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5084) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [Адаптер LMX: db.lm2:5084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5084)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_44408610d0d4e85e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_watch`](../../docs/core_catalog/bindings/db.lm2#L5159)

  **Форма вызова [`mongoc_client_watch`](../../docs/core_catalog/bindings/db.lm2#L5159):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_watch(input_client input_pipeline input_opts)
  ```

  **Реализация C:** [mongoc-client.c:2715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2715)

  Источник: [mongoc-client.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-262) · [Адаптер LMX: db.lm2:5148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5148) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [Адаптер LMX: db.lm2:5148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5148)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d4d34cc37ad19d8c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L4954)

  **Форма вызова [`mongoc_client_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L4954):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_write_command_with_opts(input_client input_db_name input_command input_opts input_reply input_error)
  ```

  **Реализация C:** [mongoc-client.c:2073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2073)

  Источник: [mongoc-client.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-141) · [Адаптер LMX: db.lm2:4935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4935) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [Адаптер LMX: db.lm2:4935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4935)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6a1e14e4cd8469db).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Серверы, топология и идентификация

| Аргументы | Назначение и использование |
| --- | --- |
| `out`, `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `opt_timer` | Обработчик получения удостоверений, его пользовательские данные и параметры обращения к сервису токенов. |
| `description`, `api`, `version`, `sds`, `strict`, `n` | Описание сервера или настройка Server API; массив описаний сопровождается числом элементов, strict включает строгий режим API. |

- [`db\document\gcp_identity_token_from_gcp_server`](../../docs/core_catalog/bindings/db.lm2#L2288)

  Аналогичен `gcp_access_token_from_gcp_server`, но запрашивает идентификационный token.

  **Результат:** true При успехе false В противном случае. Устанавливает ошибку через `error`

  **Форма вызова [`gcp_identity_token_from_gcp_server`](../../docs/core_catalog/bindings/db.lm2#L2288):**

  ```lm2
  db\document\mongo_c_driver\gcp_identity_token_from_gcp_server(input_out input_audience input_opt_timer input_error)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  pre: `*out` должен находиться в состоянии, не являющемся владельцем (например, неинициализирован или инициализирован нулем).

  </details>

  **Реализация C:** [service-gcp.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.c&lang=ru#line-220)

  Источник: [service-gcp.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=ru#line-132) · [Адаптер LMX: db.lm2:2275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2275) · [service-gcp.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=ru#line-146) · [Адаптер LMX: db.lm2:2275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2275)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cf3e8302e9f9dd9e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_api_copy`](../../docs/core_catalog/bindings/db.lm2#L9990)

  **Форма вызова [`mongoc_server_api_copy`](../../docs/core_catalog/bindings/db.lm2#L9990):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_api_copy(input_api)
  ```

  **Реализация C:** [mongoc-server-api.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=ru#line-58)

  Источник: [mongoc-server-api.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=ru#line-43) · [Адаптер LMX: db.lm2:9985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9985)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_296cd25ddfd44732).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_api_destroy`](../../docs/core_catalog/bindings/db.lm2#L11301)

  **Форма вызова [`mongoc_server_api_destroy`](../../docs/core_catalog/bindings/db.lm2#L11301):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_api_destroy(input_api)
  ```

  **Реализация C:** [mongoc-server-api.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=ru#line-75)

  Источник: [mongoc-server-api.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=ru#line-46) · [Адаптер LMX: db.lm2:11297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11297)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0809d448aa16ecf5).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_api_get_strict`](../../docs/core_catalog/bindings/db.lm2#L9981)

  **Форма вызова [`mongoc_server_api_get_strict`](../../docs/core_catalog/bindings/db.lm2#L9981):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_api_get_strict(input_api)
  ```

  **Реализация C:** [mongoc-server-api.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=ru#line-106)

  Источник: [mongoc-server-api.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=ru#line-58) · [Адаптер LMX: db.lm2:9971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9971)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e6dac54613cf2a04).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_api_get_version`](../../docs/core_catalog/bindings/db.lm2#L9967)

  **Форма вызова [`mongoc_server_api_get_version`](../../docs/core_catalog/bindings/db.lm2#L9967):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_api_get_version(input_api)
  ```

  <a id="worked-capi_48788b4fbe8ce1e4"></a>
  **Пример на LMX · `mongoc_server_api_get_version`**

  Соберём входные данные для `mongoc_server_api_get_version` в одном описании метода.

  ```lm2
  ReadMongocServerApiGetVersion:
      const: api :@db\document\mongo_c_driver\mongoc_server_api_t
      return: db\document\mongo_c_driver\mongoc_server_api_version_t
      run:
          return: db\document\mongo_c_driver\mongoc_server_api_get_version(api)
  ```

  При вызове `run` получим значение типа `mongoc_server_api_version_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [mongoc-server-api.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=ru#line-113)

  Источник: [mongoc-server-api.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=ru#line-61) · [Адаптер LMX: db.lm2:9962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9962)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_48788b4fbe8ce1e4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_api_new`](../../docs/core_catalog/bindings/db.lm2#L8033)

  **Форма вызова [`mongoc_server_api_new`](../../docs/core_catalog/bindings/db.lm2#L8033):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_api_new(input_version)
  ```

  **Реализация C:** [mongoc-server-api.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=ru#line-45)

  Источник: [mongoc-server-api.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=ru#line-40) · [Адаптер LMX: db.lm2:8028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8028)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3e4ad288e0b9ca3b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_api_strict`](../../docs/core_catalog/bindings/db.lm2#L7073)

  **Форма вызова [`mongoc_server_api_strict`](../../docs/core_catalog/bindings/db.lm2#L7073):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_api_strict(input_api input_strict)
  ```

  **Реализация C:** [mongoc-server-api.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=ru#line-85)

  Источник: [mongoc-server-api.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=ru#line-49) · [Адаптер LMX: db.lm2:7067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7067)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_02c94b4cd864389d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_api_version_from_string`](../../docs/core_catalog/bindings/db.lm2#L1365)

  **Форма вызова [`mongoc_server_api_version_from_string`](../../docs/core_catalog/bindings/db.lm2#L1365):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_api_version_from_string(input_version input_out)
  ```

  **Реализация C:** [mongoc-server-api.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=ru#line-34)

  Источник: [mongoc-server-api.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=ru#line-37) · [Адаптер LMX: db.lm2:1358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1358)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3b09b486e3a42ac3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_api_version_to_string`](../../docs/core_catalog/bindings/db.lm2#L8024)

  **Форма вызова [`mongoc_server_api_version_to_string`](../../docs/core_catalog/bindings/db.lm2#L8024):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_api_version_to_string(input_version)
  ```

  **Реализация C:** [mongoc-server-api.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=ru#line-23)

  Источник: [mongoc-server-api.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=ru#line-34) · [Адаптер LMX: db.lm2:8019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8019)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_454606c6eae31695).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_description_compressor_id`](../../docs/core_catalog/bindings/db.lm2#L10016)

  --------------------------------------------------------------------------

  **Результат:** Компрессор ID или -1, если ничего не было согласовано.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_server_description_compressor_id`](../../docs/core_catalog/bindings/db.lm2#L10016):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_description_compressor_id(input_description)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_server_description_compressor_id --

  Получить compressor id, если использование compression было согласовано.

  </details>

  **Реализация C:** [mongoc-server-description.c:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=ru#line-1096)

  Источник: [mongoc-server-description.c:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=ru#line-1082) · [mongoc-server-description.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.h&lang=ru#line-57) · [Адаптер LMX: db.lm2:10007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10007)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_150e9a2c27339418).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_description_destroy`](../../docs/core_catalog/bindings/db.lm2#L11312)

  --------------------------------------------------------------------------

  **Результат:** Нет.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_server_description_destroy`](../../docs/core_catalog/bindings/db.lm2#L11312):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_description_destroy(input_description)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_server_description_destroy --

  Уничтожает выделенные ресурсы внутри @description и освобождает
  .

  </details>

  **Реализация C:** [mongoc-server-description.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=ru#line-170)

  Источник: [mongoc-server-description.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=ru#line-153) · [mongoc-server-description.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.h&lang=ru#line-33) · [Адаптер LMX: db.lm2:11306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11306)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6c47ccfffe14109a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_description_hello_response`](../../docs/core_catalog/bindings/db.lm2#L10048)

  --------------------------------------------------------------------------

  **Результат:** Ссылка на документ BSON, принадлежащий описанию сервера.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_server_description_hello_response`](../../docs/core_catalog/bindings/db.lm2#L10048):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_description_hello_response(input_description)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_server_description_hello_response --

  Возвращает самый последний response этого сервера на команду "hello".

  </details>

  **Реализация C:** [mongoc-server-description.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=ru#line-388)

  Источник: [mongoc-server-description.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=ru#line-374) · [mongoc-server-description.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.h&lang=ru#line-54) · [Адаптер LMX: db.lm2:10039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10039)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_34bf35f23fc9ef8f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_description_host`](../../docs/core_catalog/bindings/db.lm2#L10061)

  --------------------------------------------------------------------------

  **Результат:** Хост этого описания сервера, константа mongoc_host_list_t *.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_server_description_host`](../../docs/core_catalog/bindings/db.lm2#L10061):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_description_host(input_description)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_server_description_host --

  Вернуть reference на host, связанный с этим server description.

  </details>

  **Реализация C:** [mongoc-server-description.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=ru#line-298)

  Источник: [mongoc-server-description.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=ru#line-284) · [mongoc-server-description.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.h&lang=ru#line-42) · [Адаптер LMX: db.lm2:10052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10052)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5ad61c260c825085).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_description_id`](../../docs/core_catalog/bindings/db.lm2#L10084)

  --------------------------------------------------------------------------

  **Результат:** Идентификатор сервера.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_server_description_id`](../../docs/core_catalog/bindings/db.lm2#L10084):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_description_id(input_description)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_server_description_id --

  Получает id этого server.

  </details>

  **Реализация C:** [mongoc-server-description.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=ru#line-279)

  Источник: [mongoc-server-description.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=ru#line-265) · [mongoc-server-description.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.h&lang=ru#line-39) · [Адаптер LMX: db.lm2:10076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10076)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_294766b31bfe571c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_description_last_update_time`](../../docs/core_catalog/bindings/db.lm2#L10026)

  **Форма вызова [`mongoc_server_description_last_update_time`](../../docs/core_catalog/bindings/db.lm2#L10026):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_description_last_update_time(input_description)
  ```

  **Реализация C:** [mongoc-server-description.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=ru#line-304)

  Источник: [mongoc-server-description.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.h&lang=ru#line-45) · [Адаптер LMX: db.lm2:10020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10020)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3b766214e3ba15ef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_description_new_copy`](../../docs/core_catalog/bindings/db.lm2#L10072)

  -------------------------------------------------------------------------

  **Форма вызова [`mongoc_server_description_new_copy`](../../docs/core_catalog/bindings/db.lm2#L10072):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_description_new_copy(input_description)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_server_description_new_copy --

  Копия server description, которую необходимо уничтожить после использования, либо NULL.

  -------------------------------------------------------------------------

  </details>

  **Реализация C:** [mongoc-server-description.c:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=ru#line-773)

  Источник: [mongoc-server-description.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=ru#line-763) · [mongoc-server-description.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.h&lang=ru#line-36) · [Адаптер LMX: db.lm2:10065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10065)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8ddcb4be36e473f0).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_description_round_trip_time`](../../docs/core_catalog/bindings/db.lm2#L10035)

  --------------------------------------------------------------------------

  **Результат:** Время прохождения сервера туда и обратно в миллисекундах.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_server_description_round_trip_time`](../../docs/core_catalog/bindings/db.lm2#L10035):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_description_round_trip_time(input_description)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_server_description_round_trip_time --

  Получить round trip time этого server: измеренную client
  длительность выполнения команды "hello".

  </details>

  **Реализация C:** [mongoc-server-description.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=ru#line-324)

  Источник: [mongoc-server-description.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=ru#line-309) · [mongoc-server-description.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.h&lang=ru#line-48) · [Адаптер LMX: db.lm2:10020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10020)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_54f8429186d36130).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_description_type`](../../docs/core_catalog/bindings/db.lm2#L10003)

  --------------------------------------------------------------------------

  **Результат:** string.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_server_description_type`](../../docs/core_catalog/bindings/db.lm2#L10003):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_description_type(input_description)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_server_description_type --

  Получить type этого server — один из types, определённых в Server
  Discovery And Monitoring Spec.

  </details>

  **Реализация C:** [mongoc-server-description.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=ru#line-344)

  Источник: [mongoc-server-description.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=ru#line-329) · [mongoc-server-description.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.h&lang=ru#line-51) · [Адаптер LMX: db.lm2:9995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9995)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9eb2cb95d69508e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_server_descriptions_destroy_all`](../../docs/core_catalog/bindings/db.lm2#L7851)

  **Форма вызова [`mongoc_server_descriptions_destroy_all`](../../docs/core_catalog/bindings/db.lm2#L7851):**

  ```lm2
  db\document\mongo_c_driver\mongoc_server_descriptions_destroy_all(input_sds input_n)
  ```

  **Реализация C:** [mongoc-client.c:2440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2440)

  Источник: [mongoc-client.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-247) · [Адаптер LMX: db.lm2:7845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7845)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_eb4b30fd0dc41b91).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_ssl_opt_get_default`](../../docs/core_catalog/bindings/db.lm2#L8130)

  **Форма вызова [`mongoc_ssl_opt_get_default`](../../docs/core_catalog/bindings/db.lm2#L8130):**

  ```lm2
  db\document\mongo_c_driver\mongoc_ssl_opt_get_default()
  ```

  **Реализация C:** [mongoc-ssl.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-ssl.c&lang=ru#line-56)

  Источник: [mongoc-ssl.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-ssl.h&lang=ru#line-46) · [Адаптер LMX: db.lm2:8125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8125)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c019910c4288aa6b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)
