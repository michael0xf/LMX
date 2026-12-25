# Клиенты, серверы и параметры соединения

Клиенты, серверы и параметры соединения — библиотека MongoDB C Driver.

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `db.document`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| MongoDB C Driver | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L922) | Построение BSON-документов и клиентский API MongoDB. |

<a id="purpose-connection"></a>
## Клиенты, серверы и параметры соединения

URI задаёт адреса и параметры подключения. На его основе создают клиент или пул клиентов; описание сервера позволяет узнать выбранный узел и его свойства.

### URI и параметры подключения

| Аргументы | Назначение и использование |
| --- | --- |
| `uri`, `option`, `value`, `key`, `fallback`, `uri_string`, `hostname`, `port` | Имя базы/коллекции либо адрес и параметры подключения. URI-методы читают или меняют отдельную option; fallback возвращается при отсутствии значения. |

- [`db.document\mongoc_uri_copy`](../../docs/core_catalog/bindings/db.lm2#L10413)

  **Форма вызова [`mongoc_uri_copy`](../../docs/core_catalog/bindings/db.lm2#L10413):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_copy(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2782)

  Источник: [mongoc-uri.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-96) · [LMX adapter: db.lm2:10407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10407) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d078dbf5fb014f3c).

  <a id="reading-method-capi_d078dbf5fb014f3c"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_destroy`](../../docs/core_catalog/bindings/db.lm2#L11531)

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

  **Форма вызова [`mongoc_uri_destroy`](../../docs/core_catalog/bindings/db.lm2#L11531):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_destroy(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2757)

  Источник: [mongoc-uri.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-99) · [LMX adapter: db.lm2:11526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11526) · [example-client.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fexample-client.c&lang=ru#line-71)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3df85042f3978a77).

  <a id="reading-method-capi_3df85042f3978a77"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_get_appname`](../../docs/core_catalog/bindings/db.lm2#L10251)

  **Форма вызова [`mongoc_uri_get_appname`](../../docs/core_catalog/bindings/db.lm2#L10251):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_get_appname(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2618)

  Источник: [mongoc-uri.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-198) · [LMX adapter: db.lm2:10245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10245) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f9436187ef9989d3).

  <a id="reading-method-capi_f9436187ef9989d3"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_get_auth_mechanism`](../../docs/core_catalog/bindings/db.lm2#L10257)

  **Форма вызова [`mongoc_uri_get_auth_mechanism`](../../docs/core_catalog/bindings/db.lm2#L10257):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_get_auth_mechanism(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2156)

  Источник: [mongoc-uri.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-207) · [LMX adapter: db.lm2:10245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10245) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b512477c2ea7b9dd).

  <a id="reading-method-capi_b512477c2ea7b9dd"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_get_auth_source`](../../docs/core_catalog/bindings/db.lm2#L10263)

  **Форма вызова [`mongoc_uri_get_auth_source`](../../docs/core_catalog/bindings/db.lm2#L10263):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_get_auth_source(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2541)

  Источник: [mongoc-uri.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-192) · [LMX adapter: db.lm2:10245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10245) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f9995ba44a4e32cf).

  <a id="reading-method-capi_f9995ba44a4e32cf"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_get_compressors`](../../docs/core_catalog/bindings/db.lm2#L10331)

  **Форма вызова [`mongoc_uri_get_compressors`](../../docs/core_catalog/bindings/db.lm2#L10331):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_get_compressors(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2673)

  Источник: [mongoc-uri.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-126) · [LMX adapter: db.lm2:10325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10325) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_55b03820572c7367).

  <a id="reading-method-capi_55b03820572c7367"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_get_hosts`](../../docs/core_catalog/bindings/db.lm2#L10353)

  **Форма вызова [`mongoc_uri_get_hosts`](../../docs/core_catalog/bindings/db.lm2#L10353):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_get_hosts(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2125)

  Источник: [mongoc-uri.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-111) · [LMX adapter: db.lm2:10347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10347) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_52a1fb48ab2be4d1).

  <a id="reading-method-capi_52a1fb48ab2be4d1"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_get_mechanism_properties`](../../docs/core_catalog/bindings/db.lm2#L2097)

  **Форма вызова [`mongoc_uri_get_mechanism_properties`](../../docs/core_catalog/bindings/db.lm2#L2097):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_get_mechanism_properties(input_uri input_properties)
  ```

  **Реализация C:** [mongoc-uri.c:2190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2190)

  Источник: [mongoc-uri.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-213) · [LMX adapter: db.lm2:2088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2088) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:2088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2088)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_450736d418ac3d47).

  <a id="reading-method-capi_450736d418ac3d47"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_get_option_as_bool`](../../docs/core_catalog/bindings/db.lm2#L2056)

  --------------------------------------------------------------------------

  **Результат:** Значение 'option', если оно доступно как bool или 'fallback'.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_uri_get_option_as_bool`](../../docs/core_catalog/bindings/db.lm2#L2056):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_get_option_as_bool(input_uri input_option input_fallback)
  ```

  <a id="worked-capi_ba3364b07a9d07c4"></a>
  **Пример на LMX · `mongoc_uri_get_option_as_bool`**

  Сохраним ответ `mongoc_uri_get_option_as_bool` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool db.document\mongo_c_driver\mongoc_uri_get_option_as_bool(uri option fallback)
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

  Источник: [mongoc-uri.c:3318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-3318) · [mongoc-uri.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-159) · [LMX adapter: db.lm2:2043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2043)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ba3364b07a9d07c4).

  <a id="reading-method-capi_ba3364b07a9d07c4"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_get_option_as_int32`](../../docs/core_catalog/bindings/db.lm2#L2020)

  --------------------------------------------------------------------------

  **Результат:** Значение 'option', если оно доступно как int32 (а не 0), или 'fallback'.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_uri_get_option_as_int32`](../../docs/core_catalog/bindings/db.lm2#L2020):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_get_option_as_int32(input_uri input_option input_fallback)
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

  Источник: [mongoc-uri.c:2951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2951) · [mongoc-uri.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-153) · [LMX adapter: db.lm2:2007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2007)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1c97562fcbd7e38b).

  <a id="reading-method-capi_1c97562fcbd7e38b"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_get_option_as_int64`](../../docs/core_catalog/bindings/db.lm2#L2038)

  --------------------------------------------------------------------------

  **Результат:** Значение 'option', если оно доступно как int64 или int32 (а не 0), или 'fallback'.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_uri_get_option_as_int64`](../../docs/core_catalog/bindings/db.lm2#L2038):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_get_option_as_int64(input_uri input_option input_fallback)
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

  Источник: [mongoc-uri.c:3165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-3165) · [mongoc-uri.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-156) · [LMX adapter: db.lm2:2025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2025)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d0f3917436d16b99).

  <a id="reading-method-capi_d0f3917436d16b99"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_get_option_as_utf8`](../../docs/core_catalog/bindings/db.lm2#L2002)

  --------------------------------------------------------------------------

  **Результат:** Значение 'option', если оно доступно как utf8, или 'fallback'.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_uri_get_option_as_utf8`](../../docs/core_catalog/bindings/db.lm2#L2002):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_get_option_as_utf8(input_uri input_option input_fallback)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_uri_get_option_as_utf8 --

  Проверяет, задана ли URI 'option' и имеет ли она правильный type (utf8).

  Если она не задана или имеет недопустимый type, возвращается 'fallback'.

  Примечание: 'option' — case*in*sensitive (без учёта регистра).

  </details>

  **Реализация C:** [mongoc-uri.c:3423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-3423)

  Источник: [mongoc-uri.c:3405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-3405) · [mongoc-uri.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-162) · [LMX adapter: db.lm2:1990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1990)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a907e5f1f5170d5c).

  <a id="reading-method-capi_a907e5f1f5170d5c"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_get_options`](../../docs/core_catalog/bindings/db.lm2#L10343)

  **Форма вызова [`mongoc_uri_get_options`](../../docs/core_catalog/bindings/db.lm2#L10343):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_get_options(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2749)

  Источник: [mongoc-uri.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-129) · [LMX adapter: db.lm2:10325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10325) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7bb1333b7b9cf71a).

  <a id="reading-method-capi_7bb1333b7b9cf71a"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_get_password`](../../docs/core_catalog/bindings/db.lm2#L10275)

  **Форма вызова [`mongoc_uri_get_password`](../../docs/core_catalog/bindings/db.lm2#L10275):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_get_password(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2476)

  Источник: [mongoc-uri.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-132) · [LMX adapter: db.lm2:10245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10245) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_65d3e51948e99c80).

  <a id="reading-method-capi_65d3e51948e99c80"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_get_replica_set`](../../docs/core_catalog/bindings/db.lm2#L10281)

  **Форма вызова [`mongoc_uri_get_replica_set`](../../docs/core_catalog/bindings/db.lm2#L10281):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_get_replica_set(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2133)

  Источник: [mongoc-uri.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-177) · [LMX adapter: db.lm2:10245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10245) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_16e228ff3e773f8f).

  <a id="reading-method-capi_16e228ff3e773f8f"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_get_srv_hostname`](../../docs/core_catalog/bindings/db.lm2#L10293)

  **Форма вызова [`mongoc_uri_get_srv_hostname`](../../docs/core_catalog/bindings/db.lm2#L10293):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_get_srv_hostname(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2717)

  Источник: [mongoc-uri.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-114) · [LMX adapter: db.lm2:10245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10245) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ad0ae2133b0b8a06).

  <a id="reading-method-capi_ad0ae2133b0b8a06"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_get_srv_service_name`](../../docs/core_catalog/bindings/db.lm2#L10299)

  **Форма вызова [`mongoc_uri_get_srv_service_name`](../../docs/core_catalog/bindings/db.lm2#L10299):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_get_srv_service_name(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2733)

  Источник: [mongoc-uri.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-117) · [LMX adapter: db.lm2:10245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10245) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_39134cc9562c7843).

  <a id="reading-method-capi_39134cc9562c7843"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_get_string`](../../docs/core_catalog/bindings/db.lm2#L10305)

  **Форма вызова [`mongoc_uri_get_string`](../../docs/core_catalog/bindings/db.lm2#L10305):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_get_string(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2822)

  Источник: [mongoc-uri.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-180) · [LMX adapter: db.lm2:10245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10245) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0d14208666be44af).

  <a id="reading-method-capi_0d14208666be44af"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_get_tls`](../../docs/core_catalog/bindings/db.lm2#L10321)

  **Форма вызова [`mongoc_uri_get_tls`](../../docs/core_catalog/bindings/db.lm2#L10321):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_get_tls(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2902)

  Источник: [mongoc-uri.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-219) · [LMX adapter: db.lm2:10315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10315) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1c4a40beba2ea27c).

  <a id="reading-method-capi_1c4a40beba2ea27c"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_get_username`](../../docs/core_catalog/bindings/db.lm2#L10311)

  **Форма вызова [`mongoc_uri_get_username`](../../docs/core_catalog/bindings/db.lm2#L10311):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_get_username(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2446)

  Источник: [mongoc-uri.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-183) · [LMX adapter: db.lm2:10245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10245) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bc79a88dcc098b35).

  <a id="reading-method-capi_bc79a88dcc098b35"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_has_option`](../../docs/core_catalog/bindings/db.lm2#L1985)

  **Форма вызова [`mongoc_uri_has_option`](../../docs/core_catalog/bindings/db.lm2#L1985):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_has_option(input_uri input_key)
  ```

  **Реализация C:** [mongoc-uri.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-683)

  Источник: [mongoc-uri.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-138) · [LMX adapter: db.lm2:1977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1977) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0d325b4939ffc460).

  <a id="reading-method-capi_0d325b4939ffc460"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_new`](../../docs/core_catalog/bindings/db.lm2#L1215)

  **Форма вызова [`mongoc_uri_new`](../../docs/core_catalog/bindings/db.lm2#L1215):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_new(input_uri_string)
  ```

  **Реализация C:** [mongoc-uri.c:2414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2414)

  Источник: [mongoc-uri.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-102) · [LMX adapter: db.lm2:1210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1210)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8f7de9759ebdccb0).

  <a id="reading-method-capi_8f7de9759ebdccb0"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_new_for_host_port`](../../docs/core_catalog/bindings/db.lm2#L1400)

  **Форма вызова [`mongoc_uri_new_for_host_port`](../../docs/core_catalog/bindings/db.lm2#L1400):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_new_for_host_port(input_hostname input_port)
  ```

  **Реализация C:** [mongoc-uri.c:2429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2429)

  Источник: [mongoc-uri.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-108) · [LMX adapter: db.lm2:1393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1393)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8c0c35c7a88ecee8).

  <a id="reading-method-capi_8c0c35c7a88ecee8"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_option_is_bool`](../../docs/core_catalog/bindings/db.lm2#L1171)

  **Форма вызова [`mongoc_uri_option_is_bool`](../../docs/core_catalog/bindings/db.lm2#L1171):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_option_is_bool(input_key)
  ```

  **Реализация C:** [mongoc-uri.c:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-708)

  Источник: [mongoc-uri.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-147) · [LMX adapter: db.lm2:1166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1166)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e7b026ce21143a32).

  <a id="reading-method-capi_e7b026ce21143a32"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_option_is_int32`](../../docs/core_catalog/bindings/db.lm2#L1176)

  **Форма вызова [`mongoc_uri_option_is_int32`](../../docs/core_catalog/bindings/db.lm2#L1176):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_option_is_int32(input_key)
  ```

  **Реализация C:** [mongoc-uri.c:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-690)

  Источник: [mongoc-uri.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-141) · [LMX adapter: db.lm2:1166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1166)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ca275019f6330c1c).

  <a id="reading-method-capi_ca275019f6330c1c"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_option_is_int64`](../../docs/core_catalog/bindings/db.lm2#L1181)

  **Форма вызова [`mongoc_uri_option_is_int64`](../../docs/core_catalog/bindings/db.lm2#L1181):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_option_is_int64(input_key)
  ```

  **Реализация C:** [mongoc-uri.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-702)

  Источник: [mongoc-uri.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-144) · [LMX adapter: db.lm2:1166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1166)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_85f7f4a6530d73cc).

  <a id="reading-method-capi_85f7f4a6530d73cc"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_option_is_utf8`](../../docs/core_catalog/bindings/db.lm2#L1186)

  **Форма вызова [`mongoc_uri_option_is_utf8`](../../docs/core_catalog/bindings/db.lm2#L1186):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_option_is_utf8(input_key)
  ```

  **Реализация C:** [mongoc-uri.c:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-731)

  Источник: [mongoc-uri.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-150) · [LMX adapter: db.lm2:1166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1166)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e1b4665a4b53def7).

  <a id="reading-method-capi_e1b4665a4b53def7"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_set_appname`](../../docs/core_catalog/bindings/db.lm2#L7598)

  **Форма вызова [`mongoc_uri_set_appname`](../../docs/core_catalog/bindings/db.lm2#L7598):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_set_appname(input_uri input_value)
  ```

  **Реализация C:** [mongoc-uri.c:2627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2627)

  Источник: [mongoc-uri.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-201) · [LMX adapter: db.lm2:7590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7590) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_945a8dea5769f6ae).

  <a id="reading-method-capi_945a8dea5769f6ae"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_set_auth_mechanism`](../../docs/core_catalog/bindings/db.lm2#L7605)

  **Форма вызова [`mongoc_uri_set_auth_mechanism`](../../docs/core_catalog/bindings/db.lm2#L7605):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_set_auth_mechanism(input_uri input_value)
  ```

  **Реализация C:** [mongoc-uri.c:2171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2171)

  Источник: [mongoc-uri.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-210) · [LMX adapter: db.lm2:7590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7590) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c2f9ad2edc3663be).

  <a id="reading-method-capi_c2f9ad2edc3663be"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_set_auth_source`](../../docs/core_catalog/bindings/db.lm2#L7612)

  **Форма вызова [`mongoc_uri_set_auth_source`](../../docs/core_catalog/bindings/db.lm2#L7612):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_set_auth_source(input_uri input_value)
  ```

  **Реализация C:** [mongoc-uri.c:2594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2594)

  Источник: [mongoc-uri.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-195) · [LMX adapter: db.lm2:7590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7590) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a969a4ef23257c4a).

  <a id="reading-method-capi_a969a4ef23257c4a"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_set_compressors`](../../docs/core_catalog/bindings/db.lm2#L7619)

  **Форма вызова [`mongoc_uri_set_compressors`](../../docs/core_catalog/bindings/db.lm2#L7619):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_set_compressors(input_uri input_value)
  ```

  **Реализация C:** [mongoc-uri.c:2645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2645)

  Источник: [mongoc-uri.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-204) · [LMX adapter: db.lm2:7590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7590) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4e6f4d556e23c1fd).

  <a id="reading-method-capi_4e6f4d556e23c1fd"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_set_mechanism_properties`](../../docs/core_catalog/bindings/db.lm2#L7711)

  **Форма вызова [`mongoc_uri_set_mechanism_properties`](../../docs/core_catalog/bindings/db.lm2#L7711):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_set_mechanism_properties(input_uri input_properties)
  ```

  **Реализация C:** [mongoc-uri.c:2213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2213)

  Источник: [mongoc-uri.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-216) · [LMX adapter: db.lm2:7702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7702) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:7702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7702)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_23921da34b73d879).

  <a id="reading-method-capi_23921da34b73d879"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_set_option_as_bool`](../../docs/core_catalog/bindings/db.lm2#L7697)

  --------------------------------------------------------------------------

  **Результат:** true в случае успешной установки параметра и false в случае неудачи.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_uri_set_option_as_bool`](../../docs/core_catalog/bindings/db.lm2#L7697):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_set_option_as_bool(input_uri input_option input_value)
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

  Источник: [mongoc-uri.c:3351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-3351) · [mongoc-uri.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-171) · [LMX adapter: db.lm2:7684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7684)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_efa18e29127900a3).

  <a id="reading-method-capi_efa18e29127900a3"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_set_option_as_int32`](../../docs/core_catalog/bindings/db.lm2#L7661)

  --------------------------------------------------------------------------

  **Результат:** true в случае успешной установки параметра и false в случае неудачи.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_uri_set_option_as_int32`](../../docs/core_catalog/bindings/db.lm2#L7661):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_set_option_as_int32(input_uri input_option input_value)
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

  Источник: [mongoc-uri.c:3004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-3004) · [mongoc-uri.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-165) · [LMX adapter: db.lm2:7648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7648)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_70eb292e2e4853ae).

  <a id="reading-method-capi_70eb292e2e4853ae"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_set_option_as_int64`](../../docs/core_catalog/bindings/db.lm2#L7679)

  --------------------------------------------------------------------------

  **Результат:** true в случае успешной установки параметра и false в случае неудачи.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_uri_set_option_as_int64`](../../docs/core_catalog/bindings/db.lm2#L7679):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_set_option_as_int64(input_uri input_option input_value)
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

  Источник: [mongoc-uri.c:3208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-3208) · [mongoc-uri.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-168) · [LMX adapter: db.lm2:7666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7666)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e74fa116d9925d90).

  <a id="reading-method-capi_e74fa116d9925d90"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_set_option_as_utf8`](../../docs/core_catalog/bindings/db.lm2#L7643)

  --------------------------------------------------------------------------

  **Результат:** true в случае успешной установки параметра и false в случае неудачи.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_uri_set_option_as_utf8`](../../docs/core_catalog/bindings/db.lm2#L7643):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_set_option_as_utf8(input_uri input_option input_value)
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

  Источник: [mongoc-uri.c:3438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-3438) · [mongoc-uri.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-174) · [LMX adapter: db.lm2:7631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7631)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f95090464bd1f5c1).

  <a id="reading-method-capi_f95090464bd1f5c1"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_set_password`](../../docs/core_catalog/bindings/db.lm2#L7574)

  **Форма вызова [`mongoc_uri_set_password`](../../docs/core_catalog/bindings/db.lm2#L7574):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_set_password(input_uri input_password)
  ```

  **Реализация C:** [mongoc-uri.c:2484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2484)

  Источник: [mongoc-uri.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-135) · [LMX adapter: db.lm2:7566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7566) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f697f0bc29057865).

  <a id="reading-method-capi_f697f0bc29057865"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_set_username`](../../docs/core_catalog/bindings/db.lm2#L7586)

  **Форма вызова [`mongoc_uri_set_username`](../../docs/core_catalog/bindings/db.lm2#L7586):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_set_username(input_uri input_username)
  ```

  **Реализация C:** [mongoc-uri.c:2454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2454)

  Источник: [mongoc-uri.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-186) · [LMX adapter: db.lm2:7578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7578) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_304315fbb9860df3).

  <a id="reading-method-capi_304315fbb9860df3"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_unescape`](../../docs/core_catalog/bindings/db.lm2#L1162)

  **Форма вызова [`mongoc_uri_unescape`](../../docs/core_catalog/bindings/db.lm2#L1162):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_unescape(input_escaped_string)
  ```

  **Реализация C:** [mongoc-uri.c:2830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2830)

  Источник: [mongoc-uri.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-222) · [LMX adapter: db.lm2:1157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1157)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b4d8d87ad0a39178).

  <a id="reading-method-capi_b4d8d87ad0a39178"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

### Пул клиентов

| Аргументы | Назначение и использование |
| --- | --- |
| `pool`, `client` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `uri`, `name` | Имя базы/коллекции либо адрес и параметры подключения. URI-методы читают или меняют отдельную option; fallback возвращается при отсутствии значения. |
| `opts` | Опции выполнения и правила чтения/подтверждения записи. Передают готовый документ опций или подготовленный объект read/write concern нужной операции. |
| `max_pool_size`, `appname`, `api`, `name`, `version`, `platform` | Предел пула, имя приложения, версия Server API и сведения о клиентском драйвере. Пользовательский обработчик ожидания получает своё user_data. |

- [`db.document\mongoc_client_pool_append_metadata`](../../docs/core_catalog/bindings/db.lm2#L4608)

  **Форма вызова [`mongoc_client_pool_append_metadata`](../../docs/core_catalog/bindings/db.lm2#L4608):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_pool_append_metadata(input_pool input_name input_version input_platform)
  ```

  **Реализация C:** [mongoc-client-pool.c:716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=ru#line-716)

  Источник: [mongoc-client-pool.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=ru#line-91) · [LMX adapter: db.lm2:4599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4599)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_89aee5d3efe9f70a).

  <a id="reading-method-capi_89aee5d3efe9f70a"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_pool_destroy`](../../docs/core_catalog/bindings/db.lm2#L10924)

  **Форма вызова [`mongoc_client_pool_destroy`](../../docs/core_catalog/bindings/db.lm2#L10924):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_pool_destroy(input_pool)
  ```

  **Реализация C:** [mongoc-client-pool.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=ru#line-236)

  Источник: [mongoc-client-pool.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=ru#line-48) · [LMX adapter: db.lm2:10920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10920)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bf07ef6233e83b77).

  <a id="reading-method-capi_bf07ef6233e83b77"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_pool_max_size`](../../docs/core_catalog/bindings/db.lm2#L4725)

  **Форма вызова [`mongoc_client_pool_max_size`](../../docs/core_catalog/bindings/db.lm2#L4725):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_pool_max_size(input_pool input_max_pool_size)
  ```

  <a id="worked-capi_973c7be0a802fbd5"></a>
  **Пример на LMX · `mongoc_client_pool_max_size`**

  Посчитаем вызовы `mongoc_client_pool_max_size` при обработке очередного элемента.

  ```lm2
  if: hasItem
      db.document\mongo_c_driver\mongoc_client_pool_max_size(pool max_pool_size)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [mongoc-client-pool.c:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=ru#line-559)

  Источник: [mongoc-client-pool.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=ru#line-60) · [LMX adapter: db.lm2:4719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4719)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_973c7be0a802fbd5).

  <a id="reading-method-capi_973c7be0a802fbd5"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_pool_new`](../../docs/core_catalog/bindings/db.lm2#L10393)

  **Форма вызова [`mongoc_client_pool_new`](../../docs/core_catalog/bindings/db.lm2#L10393):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_pool_new(input_uri)
  ```

  **Реализация C:** [mongoc-client-pool.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=ru#line-130)

  Источник: [mongoc-client-pool.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=ru#line-42) · [LMX adapter: db.lm2:10387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10387) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_08577ad01fafe484).

  <a id="reading-method-capi_08577ad01fafe484"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_pool_pop`](../../docs/core_catalog/bindings/db.lm2#L10911)

  **Форма вызова [`mongoc_client_pool_pop`](../../docs/core_catalog/bindings/db.lm2#L10911):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_pool_pop(input_pool)
  ```

  **Реализация C:** [mongoc-client-pool.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=ru#line-317)

  Источник: [mongoc-client-pool.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=ru#line-51) · [LMX adapter: db.lm2:10906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10906)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f63dbe66ad09ad6d).

  <a id="reading-method-capi_f63dbe66ad09ad6d"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_pool_push`](../../docs/core_catalog/bindings/db.lm2#L4714)

  **Форма вызова [`mongoc_client_pool_push`](../../docs/core_catalog/bindings/db.lm2#L4714):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_pool_push(input_pool input_client)
  ```

  **Реализация C:** [mongoc-client-pool.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=ru#line-443)

  Источник: [mongoc-client-pool.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=ru#line-54) · [LMX adapter: db.lm2:4707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4707) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [LMX adapter: db.lm2:4707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4707)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4cca9255285057ac).

  <a id="reading-method-capi_4cca9255285057ac"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_pool_set_appname`](../../docs/core_catalog/bindings/db.lm2#L4594)

  **Форма вызова [`mongoc_client_pool_set_appname`](../../docs/core_catalog/bindings/db.lm2#L4594):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_pool_set_appname(input_pool input_appname)
  ```

  **Реализация C:** [mongoc-client-pool.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=ru#line-644)

  Источник: [mongoc-client-pool.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=ru#line-74) · [LMX adapter: db.lm2:4587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4587)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a09bbfa8594770a9).

  <a id="reading-method-capi_a09bbfa8594770a9"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_pool_set_server_api`](../../docs/core_catalog/bindings/db.lm2#L4648)

  **Форма вызова [`mongoc_client_pool_set_server_api`](../../docs/core_catalog/bindings/db.lm2#L4648):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_pool_set_server_api(input_pool input_api input_error)
  ```

  **Реализация C:** [mongoc-client-pool.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=ru#line-668)

  Источник: [mongoc-client-pool.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=ru#line-82) · [LMX adapter: db.lm2:4638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4638) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [LMX adapter: db.lm2:4638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4638)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bd6b4bec49a7caee).

  <a id="reading-method-capi_bd6b4bec49a7caee"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_pool_set_ssl_opts`](../../docs/core_catalog/bindings/db.lm2#L4660)

  **Форма вызова [`mongoc_client_pool_set_ssl_opts`](../../docs/core_catalog/bindings/db.lm2#L4660):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_pool_set_ssl_opts(input_pool input_opts)
  ```

  **Реализация C:** [mongoc-client-pool.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=ru#line-78)

  Источник: [mongoc-client-pool.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=ru#line-64) · [LMX adapter: db.lm2:4653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4653)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_072c61ae7790f632).

  <a id="reading-method-capi_072c61ae7790f632"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_pool_try_pop`](../../docs/core_catalog/bindings/db.lm2#L10916)

  **Форма вызова [`mongoc_client_pool_try_pop`](../../docs/core_catalog/bindings/db.lm2#L10916):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_pool_try_pop(input_pool)
  ```

  **Реализация C:** [mongoc-client-pool.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=ru#line-368)

  Источник: [mongoc-client-pool.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=ru#line-57) · [LMX adapter: db.lm2:10906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10906)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5e64899b4a4b0177).

  <a id="reading-method-capi_5e64899b4a4b0177"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

### Клиенты и выполнение команд

| Аргументы | Назначение и использование |
| --- | --- |
| `client` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error`, `reply` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `db_name`, `uri`, `uri_string`, `name` | Имя базы/коллекции либо адрес и параметры подключения. URI-методы читают или меняют отдельную option; fallback возвращается при отсутствии значения. |
| `command`, `pipeline` | BSON-описание команды, pipeline, условия выбора или новых данных. Для нескольких документов n_documents задаёт число элементов массива. |
| `opts`, `read_prefs` | Опции выполнения и правила чтения/подтверждения записи. Передают готовый документ опций или подготовленный объект read/write concern нужной операции. |
| `appname`, `api`, `name`, `version`, `platform`, `n`, `usleep_func`, `user_data` | Предел пула, имя приложения, версия Server API и сведения о клиентском драйвере. Пользовательский обработчик ожидания получает своё user_data. |

- [`db.document\mongoc_client_append_metadata`](../../docs/core_catalog/bindings/db.lm2#L4882)

  **Форма вызова [`mongoc_client_append_metadata`](../../docs/core_catalog/bindings/db.lm2#L4882):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_append_metadata(input_client input_name input_version input_platform)
  ```

  **Реализация C:** [mongoc-client.c:2829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2829)

  Источник: [mongoc-client.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-284) · [LMX adapter: db.lm2:4872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4872) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [LMX adapter: db.lm2:4872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4872)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_77f71c14baabf96e).

  <a id="reading-method-capi_77f71c14baabf96e"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_command_simple`](../../docs/core_catalog/bindings/db.lm2#L4978)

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

  **Форма вызова [`mongoc_client_command_simple`](../../docs/core_catalog/bindings/db.lm2#L4978):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_command_simple(input_client input_db_name input_command input_read_prefs input_reply input_error)
  ```

  **Реализация C:** [mongoc-client.c:1810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1810)

  Источник: [mongoc-client.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-124) · [LMX adapter: db.lm2:4958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4958) · [hello_mongoc.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fhello_mongoc.c&lang=ru#line-83)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_be69ddee7d2a53ef).

  <a id="reading-method-capi_be69ddee7d2a53ef"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_command_simple_with_server_id`](../../docs/core_catalog/bindings/db.lm2#L4929)

  **Форма вызова [`mongoc_client_command_simple_with_server_id`](../../docs/core_catalog/bindings/db.lm2#L4929):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_command_simple_with_server_id(input_client input_db_name input_command input_read_prefs input_server_id input_reply input_error)
  ```

  **Реализация C:** [mongoc-client.c:2144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2144)

  Источник: [mongoc-client.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-167) · [LMX adapter: db.lm2:4907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4907) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [LMX adapter: db.lm2:4907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4907)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_22f8d41402805f24).

  <a id="reading-method-capi_22f8d41402805f24"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5006)

  **Форма вызова [`mongoc_client_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5006):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_command_with_opts(input_client input_db_name input_command input_read_prefs input_opts input_reply input_error)
  ```

  **Реализация C:** [mongoc-client.c:2120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2120)

  Источник: [mongoc-client.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-158) · [LMX adapter: db.lm2:4983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4983) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [LMX adapter: db.lm2:4983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4983)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_26fecfc3e1489905).

  <a id="reading-method-capi_26fecfc3e1489905"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_destroy`](../../docs/core_catalog/bindings/db.lm2#L10969)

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

  **Форма вызова [`mongoc_client_destroy`](../../docs/core_catalog/bindings/db.lm2#L10969):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_destroy(input_client)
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

  Источник: [mongoc-client.c:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1183) · [mongoc-client.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-176) · [LMX adapter: db.lm2:10962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10962)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_065302dec8ab4a95).

  <a id="reading-method-capi_065302dec8ab4a95"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_get_server_description`](../../docs/core_catalog/bindings/db.lm2#L5323)

  **Форма вызова [`mongoc_client_get_server_description`](../../docs/core_catalog/bindings/db.lm2#L5323):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_get_server_description(input_client input_server_id)
  ```

  **Реализация C:** [mongoc-client.c:2413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2413)

  Источник: [mongoc-client.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-241) · [LMX adapter: db.lm2:5315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5315) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [LMX adapter: db.lm2:5315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5315)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b2ebb18d8c513e1b).

  <a id="reading-method-capi_b2ebb18d8c513e1b"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_get_server_descriptions`](../../docs/core_catalog/bindings/db.lm2#L1827)

  **Форма вызова [`mongoc_client_get_server_descriptions`](../../docs/core_catalog/bindings/db.lm2#L1827):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_get_server_descriptions(input_client input_n)
  ```

  **Реализация C:** [mongoc-client.c:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2428)

  Источник: [mongoc-client.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-244) · [LMX adapter: db.lm2:1819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1819) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [LMX adapter: db.lm2:1819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1819)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8be749c13db7248c).

  <a id="reading-method-capi_8be749c13db7248c"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_get_uri`](../../docs/core_catalog/bindings/db.lm2#L9593)

  --------------------------------------------------------------------------

  **Результат:** mongoc_uri_t, который не следует изменять или освобождать.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_client_get_uri`](../../docs/core_catalog/bindings/db.lm2#L9593):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_get_uri(input_client)
  ```

  <a id="worked-capi_a0315974fcd064d7"></a>
  **Пример на LMX · `mongoc_client_get_uri`**

  Сохраним адрес, возвращённый `mongoc_client_get_uri`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@db.document\mongo_c_driver\mongoc_uri_t db.document\mongo_c_driver\mongoc_client_get_uri(client)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_client_get_uri --

  Получает URI, используемый для @client.

  </details>

  **Реализация C:** [mongoc-client.c:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1254)

  Источник: [mongoc-client.c:1237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1237) · [mongoc-client.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-118) · [LMX adapter: db.lm2:9584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9584)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a0315974fcd064d7).

  <a id="reading-method-capi_a0315974fcd064d7"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_new`](../../docs/core_catalog/bindings/db.lm2#L1206)

  **Форма вызова [`mongoc_client_new`](../../docs/core_catalog/bindings/db.lm2#L1206):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_new(input_uri_string)
  ```

  **Реализация C:** [mongoc-client.c:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-950)

  Источник: [mongoc-client.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-106) · [LMX adapter: db.lm2:1201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1201)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c2ce6cc9e2e68638).

  <a id="reading-method-capi_c2ce6cc9e2e68638"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_new_from_uri`](../../docs/core_catalog/bindings/db.lm2#L10403)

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

  **Форма вызова [`mongoc_client_new_from_uri`](../../docs/core_catalog/bindings/db.lm2#L10403):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_new_from_uri(input_uri)
  ```

  **Реализация C:** [mongoc-client.c:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1052)

  Источник: [mongoc-client.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-109) · [LMX adapter: db.lm2:10397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10397) · [example-client.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fexample-client.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4cb794f0d0c295d8).

  <a id="reading-method-capi_4cb794f0d0c295d8"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_read_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5023)

  **Форма вызова [`mongoc_client_read_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5023):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_read_command_with_opts(input_client input_db_name input_command input_read_prefs input_opts input_reply input_error)
  ```

  **Реализация C:** [mongoc-client.c:2049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2049)

  Источник: [mongoc-client.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-132) · [LMX adapter: db.lm2:4983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4983) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [LMX adapter: db.lm2:4983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4983)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5734ef157f547e4d).

  <a id="reading-method-capi_5734ef157f547e4d"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_read_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5039)

  **Форма вызова [`mongoc_client_read_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5039):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_read_write_command_with_opts(input_client input_db_name input_command input_read_prefs input_opts input_reply input_error)
  ```

  **Реализация C:** [mongoc-client.c:2096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2096)

  Источник: [mongoc-client.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-149) · [LMX adapter: db.lm2:4983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4983) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [LMX adapter: db.lm2:4983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4983)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1cb1326e4d8c1750).

  <a id="reading-method-capi_1cb1326e4d8c1750"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_reset`](../../docs/core_catalog/bindings/db.lm2#L10975)

  **Форма вызова [`mongoc_client_reset`](../../docs/core_catalog/bindings/db.lm2#L10975):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_reset(input_client)
  ```

  **Реализация C:** [mongoc-client.c:2689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2689)

  Источник: [mongoc-client.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-265) · [LMX adapter: db.lm2:10962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10962) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [LMX adapter: db.lm2:10962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10962)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5ed42a18fa574048).

  <a id="reading-method-capi_5ed42a18fa574048"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_select_server`](../../docs/core_catalog/bindings/db.lm2#L5111)

  **Форма вызова [`mongoc_client_select_server`](../../docs/core_catalog/bindings/db.lm2#L5111):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_select_server(input_client input_for_writes input_prefs input_error)
  ```

  **Реализация C:** [mongoc-client.c:2453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2453)

  Источник: [mongoc-client.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-250) · [LMX adapter: db.lm2:5097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5097) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [LMX adapter: db.lm2:5097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5097)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_35496dc14acfadf1).

  <a id="reading-method-capi_35496dc14acfadf1"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_set_appname`](../../docs/core_catalog/bindings/db.lm2#L4835)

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

  **Форма вызова [`mongoc_client_set_appname`](../../docs/core_catalog/bindings/db.lm2#L4835):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_set_appname(input_client input_appname)
  ```

  **Реализация C:** [mongoc-client.c:2524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2524)

  Источник: [mongoc-client.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-259) · [LMX adapter: db.lm2:4827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4827) · [hello_mongoc.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fhello_mongoc.c&lang=ru#line-69)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_151693afdf48205e).

  <a id="reading-method-capi_151693afdf48205e"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_set_server_api`](../../docs/core_catalog/bindings/db.lm2#L5218)

  **Форма вызова [`mongoc_client_set_server_api`](../../docs/core_catalog/bindings/db.lm2#L5218):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_set_server_api(input_client input_api input_error)
  ```

  **Реализация C:** [mongoc-client.c:2737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2737)

  Источник: [mongoc-client.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-274) · [LMX adapter: db.lm2:5207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5207) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [LMX adapter: db.lm2:5207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5207)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ef789e0031ba8b3f).

  <a id="reading-method-capi_ef789e0031ba8b3f"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_set_ssl_opts`](../../docs/core_catalog/bindings/db.lm2#L5250)

  **Форма вызова [`mongoc_client_set_ssl_opts`](../../docs/core_catalog/bindings/db.lm2#L5250):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_set_ssl_opts(input_client input_opts)
  ```

  **Реализация C:** [mongoc-client.c:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1006)

  Источник: [mongoc-client.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-231) · [LMX adapter: db.lm2:5242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5242) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [LMX adapter: db.lm2:5242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5242)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_89df5aadd352de4c).

  <a id="reading-method-capi_89df5aadd352de4c"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_set_usleep_impl`](../../docs/core_catalog/bindings/db.lm2#L5092)

  **Форма вызова [`mongoc_client_set_usleep_impl`](../../docs/core_catalog/bindings/db.lm2#L5092):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_set_usleep_impl(input_client input_usleep_func input_user_data)
  ```

  **Реализация C:** [mongoc-util.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-util.c&lang=ru#line-110)

  Источник: [mongoc-sleep.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-sleep.h&lang=ru#line-32) · [LMX adapter: db.lm2:5083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5083) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [LMX adapter: db.lm2:5083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5083)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_44408610d0d4e85e).

  <a id="reading-method-capi_44408610d0d4e85e"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_watch`](../../docs/core_catalog/bindings/db.lm2#L5158)

  **Форма вызова [`mongoc_client_watch`](../../docs/core_catalog/bindings/db.lm2#L5158):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_watch(input_client input_pipeline input_opts)
  ```

  **Реализация C:** [mongoc-client.c:2715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2715)

  Источник: [mongoc-client.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-262) · [LMX adapter: db.lm2:5147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5147) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [LMX adapter: db.lm2:5147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5147)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d4d34cc37ad19d8c).

  <a id="reading-method-capi_d4d34cc37ad19d8c"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L4953)

  **Форма вызова [`mongoc_client_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L4953):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_write_command_with_opts(input_client input_db_name input_command input_opts input_reply input_error)
  ```

  **Реализация C:** [mongoc-client.c:2073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2073)

  Источник: [mongoc-client.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-141) · [LMX adapter: db.lm2:4934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4934) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [LMX adapter: db.lm2:4934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4934)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6a1e14e4cd8469db).

  <a id="reading-method-capi_6a1e14e4cd8469db"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

### Серверы, топология и идентификация

| Аргументы | Назначение и использование |
| --- | --- |
| `out`, `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `opt_timer` | Обработчик получения удостоверений, его пользовательские данные и параметры обращения к сервису токенов. |
| `description`, `api`, `version`, `sds`, `strict`, `n` | Описание сервера или настройка Server API; массив описаний сопровождается числом элементов, strict включает строгий режим API. |

- [`db.document\gcp_identity_token_from_gcp_server`](../../docs/core_catalog/bindings/db.lm2#L2287)

  Аналогичен `gcp_access_token_from_gcp_server`, но запрашивает идентификационный token.

  **Результат:** true При успехе false В противном случае. Устанавливает ошибку через `error`

  **Форма вызова [`gcp_identity_token_from_gcp_server`](../../docs/core_catalog/bindings/db.lm2#L2287):**

  ```lm2
  db.document\mongo_c_driver\gcp_identity_token_from_gcp_server(input_out input_audience input_opt_timer input_error)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  pre: `*out` должен находиться в состоянии, не являющемся владельцем (например, неинициализирован или инициализирован нулем).

  </details>

  **Реализация C:** [service-gcp.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.c&lang=ru#line-220)

  Источник: [service-gcp.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=ru#line-132) · [LMX adapter: db.lm2:2274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2274) · [service-gcp.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=ru#line-146) · [LMX adapter: db.lm2:2274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2274)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cf3e8302e9f9dd9e).

  <a id="reading-method-capi_cf3e8302e9f9dd9e"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_server_api_copy`](../../docs/core_catalog/bindings/db.lm2#L9989)

  **Форма вызова [`mongoc_server_api_copy`](../../docs/core_catalog/bindings/db.lm2#L9989):**

  ```lm2
  db.document\mongo_c_driver\mongoc_server_api_copy(input_api)
  ```

  **Реализация C:** [mongoc-server-api.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=ru#line-58)

  Источник: [mongoc-server-api.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=ru#line-43) · [LMX adapter: db.lm2:9984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9984)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_296cd25ddfd44732).

  <a id="reading-method-capi_296cd25ddfd44732"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_server_api_destroy`](../../docs/core_catalog/bindings/db.lm2#L11300)

  **Форма вызова [`mongoc_server_api_destroy`](../../docs/core_catalog/bindings/db.lm2#L11300):**

  ```lm2
  db.document\mongo_c_driver\mongoc_server_api_destroy(input_api)
  ```

  **Реализация C:** [mongoc-server-api.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=ru#line-75)

  Источник: [mongoc-server-api.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=ru#line-46) · [LMX adapter: db.lm2:11296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11296)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0809d448aa16ecf5).

  <a id="reading-method-capi_0809d448aa16ecf5"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_server_api_get_strict`](../../docs/core_catalog/bindings/db.lm2#L9980)

  **Форма вызова [`mongoc_server_api_get_strict`](../../docs/core_catalog/bindings/db.lm2#L9980):**

  ```lm2
  db.document\mongo_c_driver\mongoc_server_api_get_strict(input_api)
  ```

  **Реализация C:** [mongoc-server-api.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=ru#line-106)

  Источник: [mongoc-server-api.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=ru#line-58) · [LMX adapter: db.lm2:9970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9970)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e6dac54613cf2a04).

  <a id="reading-method-capi_e6dac54613cf2a04"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_server_api_get_version`](../../docs/core_catalog/bindings/db.lm2#L9966)

  **Форма вызова [`mongoc_server_api_get_version`](../../docs/core_catalog/bindings/db.lm2#L9966):**

  ```lm2
  db.document\mongo_c_driver\mongoc_server_api_get_version(input_api)
  ```

  <a id="worked-capi_48788b4fbe8ce1e4"></a>
  **Пример на LMX · `mongoc_server_api_get_version`**

  Соберём входные данные для `mongoc_server_api_get_version` в одном описании метода.

  ```lm2
  ReadMongocServerApiGetVersion:
      const: api :@db.document\mongo_c_driver\mongoc_server_api_t
      return: db.document\mongo_c_driver\mongoc_server_api_version_t
      run:
          return: db.document\mongo_c_driver\mongoc_server_api_get_version(api)
  ```

  При вызове `run` получим значение типа `mongoc_server_api_version_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [mongoc-server-api.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=ru#line-113)

  Источник: [mongoc-server-api.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=ru#line-61) · [LMX adapter: db.lm2:9961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9961)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_48788b4fbe8ce1e4).

  <a id="reading-method-capi_48788b4fbe8ce1e4"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_server_api_new`](../../docs/core_catalog/bindings/db.lm2#L8032)

  **Форма вызова [`mongoc_server_api_new`](../../docs/core_catalog/bindings/db.lm2#L8032):**

  ```lm2
  db.document\mongo_c_driver\mongoc_server_api_new(input_version)
  ```

  **Реализация C:** [mongoc-server-api.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=ru#line-45)

  Источник: [mongoc-server-api.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=ru#line-40) · [LMX adapter: db.lm2:8027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8027)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3e4ad288e0b9ca3b).

  <a id="reading-method-capi_3e4ad288e0b9ca3b"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_server_api_strict`](../../docs/core_catalog/bindings/db.lm2#L7072)

  **Форма вызова [`mongoc_server_api_strict`](../../docs/core_catalog/bindings/db.lm2#L7072):**

  ```lm2
  db.document\mongo_c_driver\mongoc_server_api_strict(input_api input_strict)
  ```

  **Реализация C:** [mongoc-server-api.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=ru#line-85)

  Источник: [mongoc-server-api.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=ru#line-49) · [LMX adapter: db.lm2:7066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7066)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_02c94b4cd864389d).

  <a id="reading-method-capi_02c94b4cd864389d"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_server_api_version_from_string`](../../docs/core_catalog/bindings/db.lm2#L1364)

  **Форма вызова [`mongoc_server_api_version_from_string`](../../docs/core_catalog/bindings/db.lm2#L1364):**

  ```lm2
  db.document\mongo_c_driver\mongoc_server_api_version_from_string(input_version input_out)
  ```

  **Реализация C:** [mongoc-server-api.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=ru#line-34)

  Источник: [mongoc-server-api.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=ru#line-37) · [LMX adapter: db.lm2:1357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1357)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3b09b486e3a42ac3).

  <a id="reading-method-capi_3b09b486e3a42ac3"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_server_api_version_to_string`](../../docs/core_catalog/bindings/db.lm2#L8023)

  **Форма вызова [`mongoc_server_api_version_to_string`](../../docs/core_catalog/bindings/db.lm2#L8023):**

  ```lm2
  db.document\mongo_c_driver\mongoc_server_api_version_to_string(input_version)
  ```

  **Реализация C:** [mongoc-server-api.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.c&lang=ru#line-23)

  Источник: [mongoc-server-api.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-api.h&lang=ru#line-34) · [LMX adapter: db.lm2:8018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8018)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_454606c6eae31695).

  <a id="reading-method-capi_454606c6eae31695"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_server_description_compressor_id`](../../docs/core_catalog/bindings/db.lm2#L10015)

  --------------------------------------------------------------------------

  **Результат:** Компрессор ID или -1, если ничего не было согласовано.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_server_description_compressor_id`](../../docs/core_catalog/bindings/db.lm2#L10015):**

  ```lm2
  db.document\mongo_c_driver\mongoc_server_description_compressor_id(input_description)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_server_description_compressor_id --

  Получить compressor id, если использование compression было согласовано.

  </details>

  **Реализация C:** [mongoc-server-description.c:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=ru#line-1096)

  Источник: [mongoc-server-description.c:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=ru#line-1082) · [mongoc-server-description.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.h&lang=ru#line-57) · [LMX adapter: db.lm2:10006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10006)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_150e9a2c27339418).

  <a id="reading-method-capi_150e9a2c27339418"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_server_description_destroy`](../../docs/core_catalog/bindings/db.lm2#L11311)

  --------------------------------------------------------------------------

  **Результат:** Нет.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_server_description_destroy`](../../docs/core_catalog/bindings/db.lm2#L11311):**

  ```lm2
  db.document\mongo_c_driver\mongoc_server_description_destroy(input_description)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_server_description_destroy --

  Уничтожает выделенные ресурсы внутри @description и освобождает
  .

  </details>

  **Реализация C:** [mongoc-server-description.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=ru#line-170)

  Источник: [mongoc-server-description.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=ru#line-153) · [mongoc-server-description.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.h&lang=ru#line-33) · [LMX adapter: db.lm2:11305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11305)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6c47ccfffe14109a).

  <a id="reading-method-capi_6c47ccfffe14109a"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_server_description_hello_response`](../../docs/core_catalog/bindings/db.lm2#L10047)

  --------------------------------------------------------------------------

  **Результат:** Ссылка на документ BSON, принадлежащий описанию сервера.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_server_description_hello_response`](../../docs/core_catalog/bindings/db.lm2#L10047):**

  ```lm2
  db.document\mongo_c_driver\mongoc_server_description_hello_response(input_description)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_server_description_hello_response --

  Возвращает самый последний response этого сервера на команду "hello".

  </details>

  **Реализация C:** [mongoc-server-description.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=ru#line-388)

  Источник: [mongoc-server-description.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=ru#line-374) · [mongoc-server-description.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.h&lang=ru#line-54) · [LMX adapter: db.lm2:10038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10038)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_34bf35f23fc9ef8f).

  <a id="reading-method-capi_34bf35f23fc9ef8f"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_server_description_host`](../../docs/core_catalog/bindings/db.lm2#L10060)

  --------------------------------------------------------------------------

  **Результат:** Хост этого описания сервера, константа mongoc_host_list_t *.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_server_description_host`](../../docs/core_catalog/bindings/db.lm2#L10060):**

  ```lm2
  db.document\mongo_c_driver\mongoc_server_description_host(input_description)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_server_description_host --

  Вернуть reference на host, связанный с этим server description.

  </details>

  **Реализация C:** [mongoc-server-description.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=ru#line-298)

  Источник: [mongoc-server-description.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=ru#line-284) · [mongoc-server-description.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.h&lang=ru#line-42) · [LMX adapter: db.lm2:10051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10051)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5ad61c260c825085).

  <a id="reading-method-capi_5ad61c260c825085"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_server_description_id`](../../docs/core_catalog/bindings/db.lm2#L10083)

  --------------------------------------------------------------------------

  **Результат:** Идентификатор сервера.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_server_description_id`](../../docs/core_catalog/bindings/db.lm2#L10083):**

  ```lm2
  db.document\mongo_c_driver\mongoc_server_description_id(input_description)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_server_description_id --

  Получает id этого server.

  </details>

  **Реализация C:** [mongoc-server-description.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=ru#line-279)

  Источник: [mongoc-server-description.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=ru#line-265) · [mongoc-server-description.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.h&lang=ru#line-39) · [LMX adapter: db.lm2:10075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10075)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_294766b31bfe571c).

  <a id="reading-method-capi_294766b31bfe571c"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_server_description_last_update_time`](../../docs/core_catalog/bindings/db.lm2#L10025)

  **Форма вызова [`mongoc_server_description_last_update_time`](../../docs/core_catalog/bindings/db.lm2#L10025):**

  ```lm2
  db.document\mongo_c_driver\mongoc_server_description_last_update_time(input_description)
  ```

  **Реализация C:** [mongoc-server-description.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=ru#line-304)

  Источник: [mongoc-server-description.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.h&lang=ru#line-45) · [LMX adapter: db.lm2:10019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10019)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3b766214e3ba15ef).

  <a id="reading-method-capi_3b766214e3ba15ef"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_server_description_new_copy`](../../docs/core_catalog/bindings/db.lm2#L10071)

  -------------------------------------------------------------------------

  **Форма вызова [`mongoc_server_description_new_copy`](../../docs/core_catalog/bindings/db.lm2#L10071):**

  ```lm2
  db.document\mongo_c_driver\mongoc_server_description_new_copy(input_description)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_server_description_new_copy --

  Копия server description, которую необходимо уничтожить после использования, либо NULL.

  -------------------------------------------------------------------------

  </details>

  **Реализация C:** [mongoc-server-description.c:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=ru#line-773)

  Источник: [mongoc-server-description.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=ru#line-763) · [mongoc-server-description.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.h&lang=ru#line-36) · [LMX adapter: db.lm2:10064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10064)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8ddcb4be36e473f0).

  <a id="reading-method-capi_8ddcb4be36e473f0"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_server_description_round_trip_time`](../../docs/core_catalog/bindings/db.lm2#L10034)

  --------------------------------------------------------------------------

  **Результат:** Время прохождения сервера туда и обратно в миллисекундах.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_server_description_round_trip_time`](../../docs/core_catalog/bindings/db.lm2#L10034):**

  ```lm2
  db.document\mongo_c_driver\mongoc_server_description_round_trip_time(input_description)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_server_description_round_trip_time --

  Получить round trip time этого server: измеренную client
  длительность выполнения команды "hello".

  </details>

  **Реализация C:** [mongoc-server-description.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=ru#line-324)

  Источник: [mongoc-server-description.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=ru#line-309) · [mongoc-server-description.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.h&lang=ru#line-48) · [LMX adapter: db.lm2:10019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10019)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_54f8429186d36130).

  <a id="reading-method-capi_54f8429186d36130"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_server_description_type`](../../docs/core_catalog/bindings/db.lm2#L10002)

  --------------------------------------------------------------------------

  **Результат:** string.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_server_description_type`](../../docs/core_catalog/bindings/db.lm2#L10002):**

  ```lm2
  db.document\mongo_c_driver\mongoc_server_description_type(input_description)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_server_description_type --

  Получить type этого server — один из types, определённых в Server
  Discovery And Monitoring Spec.

  </details>

  **Реализация C:** [mongoc-server-description.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=ru#line-344)

  Источник: [mongoc-server-description.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.c&lang=ru#line-329) · [mongoc-server-description.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-server-description.h&lang=ru#line-51) · [LMX adapter: db.lm2:9994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9994)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9eb2cb95d69508e0).

  <a id="reading-method-capi_9eb2cb95d69508e0"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_server_descriptions_destroy_all`](../../docs/core_catalog/bindings/db.lm2#L7850)

  **Форма вызова [`mongoc_server_descriptions_destroy_all`](../../docs/core_catalog/bindings/db.lm2#L7850):**

  ```lm2
  db.document\mongo_c_driver\mongoc_server_descriptions_destroy_all(input_sds input_n)
  ```

  **Реализация C:** [mongoc-client.c:2440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2440)

  Источник: [mongoc-client.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-247) · [LMX adapter: db.lm2:7844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7844)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_eb4b30fd0dc41b91).

  <a id="reading-method-capi_eb4b30fd0dc41b91"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_ssl_opt_get_default`](../../docs/core_catalog/bindings/db.lm2#L8129)

  **Форма вызова [`mongoc_ssl_opt_get_default`](../../docs/core_catalog/bindings/db.lm2#L8129):**

  ```lm2
  db.document\mongo_c_driver\mongoc_ssl_opt_get_default()
  ```

  **Реализация C:** [mongoc-ssl.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-ssl.c&lang=ru#line-56)

  Источник: [mongoc-ssl.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-ssl.h&lang=ru#line-46) · [LMX adapter: db.lm2:8124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8124)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c019910c4288aa6b).

  <a id="reading-method-capi_c019910c4288aa6b"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)
