# Пакетные изменения

Пакетные изменения — библиотека MongoDB C Driver.

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `db.document`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| MongoDB C Driver | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L922) | Построение BSON-документов и клиентский API MongoDB. |

<a id="purpose-bulk"></a>
## Пакетные изменения

Пакет сначала наполняют моделями вставки, обновления или удаления, затем выполняют. Параметры пакета задают порядок обработки, а результат хранит счётчики и ошибки отдельных действий.

### Модели вставки

| Аргументы | Назначение и использование |
| --- | --- |
| `self`, `bulk` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `opts` | Опции выполнения и правила чтения/подтверждения записи. Передают готовый документ опций или подготовленный объект read/write concern нужной операции. |
| `document`, `ns` | Коллекция и BSON-описание действия: вставляемый документ, условие выбора, изменение или замена. sort, hint и collation уточняют выбор и сравнение. |

- [`db.document\mongoc_bulk_operation_insert`](../../docs/core_catalog/bindings/db.lm2#L3207)

  **Форма вызова [`mongoc_bulk_operation_insert`](../../docs/core_catalog/bindings/db.lm2#L3207):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_insert(input_bulk input_document)
  ```

  **Реализация C:** [mongoc-bulk-operation.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=ru#line-316)

  Источник: [mongoc-bulk-operation.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=ru#line-48) · [LMX adapter: db.lm2:3199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3199) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=ru#line-34) · [LMX adapter: db.lm2:3199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3199)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_42d5be3fd3c6bf32).

  <a id="reading-method-capi_42d5be3fd3c6bf32"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulk_operation_insert_with_opts`](../../docs/core_catalog/bindings/db.lm2#L3350)

  OUT

  **Форма вызова [`mongoc_bulk_operation_insert_with_opts`](../../docs/core_catalog/bindings/db.lm2#L3350):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_insert_with_opts(input_bulk input_document input_opts input_error)
  ```

  **Реализация C:** [mongoc-bulk-operation.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=ru#line-331)

  Источник: [mongoc-bulk-operation.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=ru#line-51) · [LMX adapter: db.lm2:3335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3335) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=ru#line-34) · [LMX adapter: db.lm2:3335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3335)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_da2432f8a5064318).

  <a id="reading-method-capi_da2432f8a5064318"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_append_insertone`](../../docs/core_catalog/bindings/db.lm2#L3632)

  **Форма вызова [`mongoc_bulkwrite_append_insertone`](../../docs/core_catalog/bindings/db.lm2#L3632):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_append_insertone(input_self input_ns input_document input_opts input_error)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-247)

  Источник: [mongoc-bulkwrite.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-137) · [LMX adapter: db.lm2:3617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3617) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:3617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3617)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7117f841b2b20a32).

  <a id="reading-method-capi_7117f841b2b20a32"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_insertoneopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10702)

  **Форма вызова [`mongoc_bulkwrite_insertoneopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10702):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_insertoneopts_destroy(input_self)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-231)

  Источник: [mongoc-bulkwrite.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-135) · [LMX adapter: db.lm2:10698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10698)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f5ef983af2926004).

  <a id="reading-method-capi_f5ef983af2926004"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_insertoneopts_new`](../../docs/core_catalog/bindings/db.lm2#L8188)

  **Форма вызова [`mongoc_bulkwrite_insertoneopts_new`](../../docs/core_catalog/bindings/db.lm2#L8188):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_insertoneopts_new()
  ```

  **Реализация C:** [mongoc-bulkwrite.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-225)

  Источник: [mongoc-bulkwrite.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-133) · [LMX adapter: db.lm2:8183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8183)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_88b3d88b43f38841).

  <a id="reading-method-capi_88b3d88b43f38841"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwriteresult_insertedcount`](../../docs/core_catalog/bindings/db.lm2#L9424)

  **Форма вызова [`mongoc_bulkwriteresult_insertedcount`](../../docs/core_catalog/bindings/db.lm2#L9424):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteresult_insertedcount(input_self)
  ```

  <a id="worked-capi_5c72df15ab284453"></a>
  **Пример на LMX · `mongoc_bulkwriteresult_insertedcount`**

  Сверим ответ `mongoc_bulkwriteresult_insertedcount` с контрольным значением `expected` того же типа.

  ```lm2
  observed :int64_t db.document\mongo_c_driver\mongoc_bulkwriteresult_insertedcount(self)
  matches :int (observed = expected)
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [mongoc-bulkwrite.c:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-885)

  Источник: [mongoc-bulkwrite.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-55) · [LMX adapter: db.lm2:9414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9414)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5c72df15ab284453).

  <a id="reading-method-capi_5c72df15ab284453"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwriteresult_insertresults`](../../docs/core_catalog/bindings/db.lm2#L9453)

  **Форма вызова [`mongoc_bulkwriteresult_insertresults`](../../docs/core_catalog/bindings/db.lm2#L9453):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteresult_insertresults(input_self)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-920)

  Источник: [mongoc-bulkwrite.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-72) · [LMX adapter: db.lm2:9443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9443)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c8a16311bbddd278).

  <a id="reading-method-capi_c8a16311bbddd278"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

### Модели обновления и замены

| Аргументы | Назначение и использование |
| --- | --- |
| `self`, `bulk`, `collection` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error`, `reply` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `opts`, `flags` | Опции выполнения и правила чтения/подтверждения записи. Передают готовый документ опций или подготовленный объект read/write concern нужной операции. |
| `document`, `selector`, `update`, `sort`, `ns`, `filter`, `collation`, `hint` | Коллекция и BSON-описание действия: вставляемый документ, условие выбора, изменение или замена. sort, hint и collation уточняют выбор и сравнение. |
| `upsert`, `_remove`, `_new`, `bypass`, `max_time_ms` | Режим обработки пакета и отдельного действия: порядок, upsert, удаление, выбор возвращаемого документа, обход валидации и подробность результата. |

- [`db.document\mongoc_bulk_operation_replace_one`](../../docs/core_catalog/bindings/db.lm2#L3308)

  **Форма вызова [`mongoc_bulk_operation_replace_one`](../../docs/core_catalog/bindings/db.lm2#L3308):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_replace_one(input_bulk input_selector input_document input_upsert)
  ```

  **Реализация C:** [mongoc-bulk-operation.c:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=ru#line-673)

  Источник: [mongoc-bulk-operation.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=ru#line-75) · [LMX adapter: db.lm2:3296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3296) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=ru#line-34) · [LMX adapter: db.lm2:3296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3296)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7cd7f0f769f8fa7d).

  <a id="reading-method-capi_7cd7f0f769f8fa7d"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulk_operation_replace_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L3261)

  OUT

  **Форма вызова [`mongoc_bulk_operation_replace_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L3261):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_replace_one_with_opts(input_bulk input_selector input_document input_opts input_error)
  ```

  **Реализация C:** [mongoc-bulk-operation.c:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=ru#line-627)

  Источник: [mongoc-bulk-operation.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=ru#line-81) · [LMX adapter: db.lm2:3244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3244) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=ru#line-34) · [LMX adapter: db.lm2:3244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3244)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d5219155d236cc9f).

  <a id="reading-method-capi_d5219155d236cc9f"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulk_operation_update`](../../docs/core_catalog/bindings/db.lm2#L3319)

  **Форма вызова [`mongoc_bulk_operation_update`](../../docs/core_catalog/bindings/db.lm2#L3319):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_update(input_bulk input_selector input_document input_upsert)
  ```

  **Реализация C:** [mongoc-bulk-operation.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=ru#line-570)

  Источник: [mongoc-bulk-operation.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=ru#line-88) · [LMX adapter: db.lm2:3296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3296) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=ru#line-34) · [LMX adapter: db.lm2:3296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3296)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e43cb420b8f50afa).

  <a id="reading-method-capi_e43cb420b8f50afa"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulk_operation_update_many_with_opts`](../../docs/core_catalog/bindings/db.lm2#L3276)

  OUT

  **Форма вызова [`mongoc_bulk_operation_update_many_with_opts`](../../docs/core_catalog/bindings/db.lm2#L3276):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_update_many_with_opts(input_bulk input_selector input_document input_opts input_error)
  ```

  **Реализация C:** [mongoc-bulk-operation.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=ru#line-537)

  Источник: [mongoc-bulk-operation.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=ru#line-94) · [LMX adapter: db.lm2:3244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3244) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=ru#line-34) · [LMX adapter: db.lm2:3244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3244)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c444ac463c20022f).

  <a id="reading-method-capi_c444ac463c20022f"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulk_operation_update_one`](../../docs/core_catalog/bindings/db.lm2#L3330)

  **Форма вызова [`mongoc_bulk_operation_update_one`](../../docs/core_catalog/bindings/db.lm2#L3330):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_update_one(input_bulk input_selector input_document input_upsert)
  ```

  **Реализация C:** [mongoc-bulk-operation.c:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=ru#line-598)

  Источник: [mongoc-bulk-operation.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=ru#line-101) · [LMX adapter: db.lm2:3296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3296) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=ru#line-34) · [LMX adapter: db.lm2:3296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3296)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2f9dd483254a0c0f).

  <a id="reading-method-capi_2f9dd483254a0c0f"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulk_operation_update_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L3291)

  OUT

  **Форма вызова [`mongoc_bulk_operation_update_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L3291):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_update_one_with_opts(input_bulk input_selector input_document input_opts input_error)
  ```

  **Реализация C:** [mongoc-bulk-operation.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=ru#line-504)

  Источник: [mongoc-bulk-operation.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=ru#line-107) · [LMX adapter: db.lm2:3244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3244) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=ru#line-34) · [LMX adapter: db.lm2:3244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3244)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5e79b322e8750dee).

  <a id="reading-method-capi_5e79b322e8750dee"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_append_replaceone`](../../docs/core_catalog/bindings/db.lm2#L3570)

  **Форма вызова [`mongoc_bulkwrite_append_replaceone`](../../docs/core_catalog/bindings/db.lm2#L3570):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_append_replaceone(input_self input_ns input_filter input_replacement input_opts input_error)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-544)

  Источник: [mongoc-bulkwrite.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-201) · [LMX adapter: db.lm2:3553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3553) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [LMX adapter: db.lm2:3553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3553)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_397cefc82eb90be5).

  <a id="reading-method-capi_397cefc82eb90be5"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_append_updatemany`](../../docs/core_catalog/bindings/db.lm2#L3612)

  **Форма вызова [`mongoc_bulkwrite_append_updatemany`](../../docs/core_catalog/bindings/db.lm2#L3612):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_append_updatemany(input_self input_ns input_filter input_update input_opts input_error)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-651)

  Источник: [mongoc-bulkwrite.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-180) · [LMX adapter: db.lm2:3595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3595) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [LMX adapter: db.lm2:3595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3595)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_19d256f3583b2a3b).

  <a id="reading-method-capi_19d256f3583b2a3b"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_append_updateone`](../../docs/core_catalog/bindings/db.lm2#L3654)

  **Форма вызова [`mongoc_bulkwrite_append_updateone`](../../docs/core_catalog/bindings/db.lm2#L3654):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_append_updateone(input_self input_ns input_filter input_update input_opts input_error)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-404)

  Источник: [mongoc-bulkwrite.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-159) · [LMX adapter: db.lm2:3637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3637) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [LMX adapter: db.lm2:3637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3637)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2888158c9f8b17da).

  <a id="reading-method-capi_2888158c9f8b17da"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_replaceoneopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10711)

  **Форма вызова [`mongoc_bulkwrite_replaceoneopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10711):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_replaceoneopts_destroy(input_self)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-506)

  Источник: [mongoc-bulkwrite.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-199) · [LMX adapter: db.lm2:10707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10707)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_40b6e77a5a8a49ad).

  <a id="reading-method-capi_40b6e77a5a8a49ad"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_replaceoneopts_new`](../../docs/core_catalog/bindings/db.lm2#L8196)

  **Форма вызова [`mongoc_bulkwrite_replaceoneopts_new`](../../docs/core_catalog/bindings/db.lm2#L8196):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_replaceoneopts_new()
  ```

  **Реализация C:** [mongoc-bulkwrite.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-474)

  Источник: [mongoc-bulkwrite.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-189) · [LMX adapter: db.lm2:8191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8191)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_346f90ad5b8ac457).

  <a id="reading-method-capi_346f90ad5b8ac457"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_replaceoneopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L3505)

  **Форма вызова [`mongoc_bulkwrite_replaceoneopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L3505):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_replaceoneopts_set_collation(input_self input_collation)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-479)

  Источник: [mongoc-bulkwrite.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-191) · [LMX adapter: db.lm2:3498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3498) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:3498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3498)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2ba7e46e918e8ce5).

  <a id="reading-method-capi_2ba7e46e918e8ce5"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_replaceoneopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L3528)

  **Форма вызова [`mongoc_bulkwrite_replaceoneopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L3528):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_replaceoneopts_set_hint(input_self input_hint)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-486)

  Источник: [mongoc-bulkwrite.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-193) · [LMX adapter: db.lm2:3521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3521) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-263) · [LMX adapter: db.lm2:3521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3521)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4a004eec19b4c76a).

  <a id="reading-method-capi_4a004eec19b4c76a"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_replaceoneopts_set_sort`](../../docs/core_catalog/bindings/db.lm2#L3516)

  **Форма вызова [`mongoc_bulkwrite_replaceoneopts_set_sort`](../../docs/core_catalog/bindings/db.lm2#L3516):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_replaceoneopts_set_sort(input_self input_sort)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-499)

  Источник: [mongoc-bulkwrite.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-197) · [LMX adapter: db.lm2:3509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3509) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:3509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3509)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2bc40077bc854df1).

  <a id="reading-method-capi_2bc40077bc854df1"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_replaceoneopts_set_upsert`](../../docs/core_catalog/bindings/db.lm2#L3493)

  **Форма вызова [`mongoc_bulkwrite_replaceoneopts_set_upsert`](../../docs/core_catalog/bindings/db.lm2#L3493):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_replaceoneopts_set_upsert(input_self input_upsert)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-493)

  Источник: [mongoc-bulkwrite.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-195) · [LMX adapter: db.lm2:3487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3487)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_445dd06d20a9ca4b).

  <a id="reading-method-capi_445dd06d20a9ca4b"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_updatemanyopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10729)

  **Форма вызова [`mongoc_bulkwrite_updatemanyopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10729):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_updatemanyopts_destroy(input_self)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-639)

  Источник: [mongoc-bulkwrite.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-178) · [LMX adapter: db.lm2:10725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10725)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_77f09d182d5460ef).

  <a id="reading-method-capi_77f09d182d5460ef"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_updatemanyopts_new`](../../docs/core_catalog/bindings/db.lm2#L8212)

  **Форма вызова [`mongoc_bulkwrite_updatemanyopts_new`](../../docs/core_catalog/bindings/db.lm2#L8212):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_updatemanyopts_new()
  ```

  **Реализация C:** [mongoc-bulkwrite.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-607)

  Источник: [mongoc-bulkwrite.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-168) · [LMX adapter: db.lm2:8207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8207)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6fb9314c256dbd2f).

  <a id="reading-method-capi_6fb9314c256dbd2f"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_updatemanyopts_set_arrayfilters`](../../docs/core_catalog/bindings/db.lm2#L3738)

  **Форма вызова [`mongoc_bulkwrite_updatemanyopts_set_arrayfilters`](../../docs/core_catalog/bindings/db.lm2#L3738):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_updatemanyopts_set_arrayfilters(input_self input_arrayfilters)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-612)

  Источник: [mongoc-bulkwrite.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-170) · [LMX adapter: db.lm2:3731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3731) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:3731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3731)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b026df6d255f75fc).

  <a id="reading-method-capi_b026df6d255f75fc"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_updatemanyopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L3749)

  **Форма вызова [`mongoc_bulkwrite_updatemanyopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L3749):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_updatemanyopts_set_collation(input_self input_collation)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-619)

  Источник: [mongoc-bulkwrite.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-172) · [LMX adapter: db.lm2:3742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3742) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:3742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3742)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c0a07592b8b779c0).

  <a id="reading-method-capi_c0a07592b8b779c0"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_updatemanyopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L3761)

  **Форма вызова [`mongoc_bulkwrite_updatemanyopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L3761):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_updatemanyopts_set_hint(input_self input_hint)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-626)

  Источник: [mongoc-bulkwrite.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-174) · [LMX adapter: db.lm2:3754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3754) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-263) · [LMX adapter: db.lm2:3754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3754)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_506389e138accd2b).

  <a id="reading-method-capi_506389e138accd2b"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_updatemanyopts_set_upsert`](../../docs/core_catalog/bindings/db.lm2#L3726)

  **Форма вызова [`mongoc_bulkwrite_updatemanyopts_set_upsert`](../../docs/core_catalog/bindings/db.lm2#L3726):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_updatemanyopts_set_upsert(input_self input_upsert)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-633)

  Источник: [mongoc-bulkwrite.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-176) · [LMX adapter: db.lm2:3720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3720)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_323e3c40d8794ae4).

  <a id="reading-method-capi_323e3c40d8794ae4"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_updateoneopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10738)

  **Форма вызова [`mongoc_bulkwrite_updateoneopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10738):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_updateoneopts_destroy(input_self)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-391)

  Источник: [mongoc-bulkwrite.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-157) · [LMX adapter: db.lm2:10734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10734)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2fac7edf8785682a).

  <a id="reading-method-capi_2fac7edf8785682a"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_updateoneopts_new`](../../docs/core_catalog/bindings/db.lm2#L8220)

  **Форма вызова [`mongoc_bulkwrite_updateoneopts_new`](../../docs/core_catalog/bindings/db.lm2#L8220):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_updateoneopts_new()
  ```

  **Реализация C:** [mongoc-bulkwrite.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-352)

  Источник: [mongoc-bulkwrite.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-145) · [LMX adapter: db.lm2:8215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8215)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_82f7ddec09ed9d32).

  <a id="reading-method-capi_82f7ddec09ed9d32"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_updateoneopts_set_arrayfilters`](../../docs/core_catalog/bindings/db.lm2#L3784)

  **Форма вызова [`mongoc_bulkwrite_updateoneopts_set_arrayfilters`](../../docs/core_catalog/bindings/db.lm2#L3784):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_updateoneopts_set_arrayfilters(input_self input_arrayfilters)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-357)

  Источник: [mongoc-bulkwrite.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-147) · [LMX adapter: db.lm2:3777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3777) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:3777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3777)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d1f2b9a88b11a86a).

  <a id="reading-method-capi_d1f2b9a88b11a86a"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_updateoneopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L3795)

  **Форма вызова [`mongoc_bulkwrite_updateoneopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L3795):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_updateoneopts_set_collation(input_self input_collation)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-364)

  Источник: [mongoc-bulkwrite.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-149) · [LMX adapter: db.lm2:3788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3788) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:3788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3788)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_782fd16bca5eecea).

  <a id="reading-method-capi_782fd16bca5eecea"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_updateoneopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L3818)

  **Форма вызова [`mongoc_bulkwrite_updateoneopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L3818):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_updateoneopts_set_hint(input_self input_hint)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-371)

  Источник: [mongoc-bulkwrite.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-151) · [LMX adapter: db.lm2:3811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3811) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-263) · [LMX adapter: db.lm2:3811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3811)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cfc5a6cf29de938c).

  <a id="reading-method-capi_cfc5a6cf29de938c"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_updateoneopts_set_sort`](../../docs/core_catalog/bindings/db.lm2#L3806)

  **Форма вызова [`mongoc_bulkwrite_updateoneopts_set_sort`](../../docs/core_catalog/bindings/db.lm2#L3806):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_updateoneopts_set_sort(input_self input_sort)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-384)

  Источник: [mongoc-bulkwrite.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-155) · [LMX adapter: db.lm2:3799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3799) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:3799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3799)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_71cb6977ded61187).

  <a id="reading-method-capi_71cb6977ded61187"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_updateoneopts_set_upsert`](../../docs/core_catalog/bindings/db.lm2#L3772)

  **Форма вызова [`mongoc_bulkwrite_updateoneopts_set_upsert`](../../docs/core_catalog/bindings/db.lm2#L3772):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_updateoneopts_set_upsert(input_self input_upsert)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-378)

  Источник: [mongoc-bulkwrite.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-153) · [LMX adapter: db.lm2:3766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3766)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6f63d20beb712d0e).

  <a id="reading-method-capi_6f63d20beb712d0e"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwriteresult_updateresults`](../../docs/core_catalog/bindings/db.lm2#L9458)

  **Форма вызова [`mongoc_bulkwriteresult_updateresults`](../../docs/core_catalog/bindings/db.lm2#L9458):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteresult_updateresults(input_self)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-930)

  Источник: [mongoc-bulkwrite.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-81) · [LMX adapter: db.lm2:9443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9443)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f9175ffa1b817a75).

  <a id="reading-method-capi_f9175ffa1b817a75"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_find_and_modify`](../../docs/core_catalog/bindings/db.lm2#L5741)

  --------------------------------------------------------------------------

  **Результат:** правда при успехе; false в случае неудачи.

  Побочные эффекты:
  ответ инициализируется.
  ошибка устанавливается, если возвращается false.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_collection_find_and_modify`](../../docs/core_catalog/bindings/db.lm2#L5741):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_find_and_modify(input_collection input_query input_sort input_update input_fields input__remove input_upsert input__new input_reply input_error)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_collection_find_and_modify --

  Найти в @collection document, соответствующий @query, и обновить его с помощью
  update document @update.

  Если @reply не равен NULL, результирующий document будет записан
  в reply; его следует освободить вызовом bson_destroy().

  Если @remove равен true, соответствующие documents будут удалены.

  Если @fields не равен NULL, он используется для выбора нужных
  fields результата.

  Если @_new равен true, возвращается новая версия document
  вместо прежней.

  См. дополнительную информацию:
  https://www.mongodb.com/docs/manual/reference/command/findAndModify/

  </details>

  **Реализация C:** [mongoc-collection.c:2483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-2483)

  Источник: [mongoc-collection.c:2450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-2450) · [mongoc-collection.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-217) · [LMX adapter: db.lm2:5713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5713)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_38d7405684fe9bfe).

  <a id="reading-method-capi_38d7405684fe9bfe"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_find_and_modify_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5811)

  --------------------------------------------------------------------------

  **Результат:** правда при успехе; false в случае неудачи.

  Побочные эффекты:
  ответ инициализируется.
  ошибка устанавливается, если возвращается false.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_collection_find_and_modify_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5811):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_find_and_modify_with_opts(input_collection input_query input_opts input_reply input_error)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_collection_find_and_modify_with_opts --

  Находит в @collection документ, соответствующий @query, с применением @opts.

  Если @reply не NULL, результирующий документ помещается
  в reply; его следует освободить с помощью bson_destroy().

  Дополнительные сведения:
  https://www.mongodb.com/docs/manual/reference/command/findAndModify/

  </details>

  **Реализация C:** [mongoc-collection.c:2250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-2250)

  Источник: [mongoc-collection.c:2227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-2227) · [mongoc-collection.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-210) · [LMX adapter: db.lm2:5790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5790)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_075641fae5b13893).

  <a id="reading-method-capi_075641fae5b13893"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_find_and_modify_opts_append`](../../docs/core_catalog/bindings/db.lm2#L6494)

  **Форма вызова [`mongoc_find_and_modify_opts_append`](../../docs/core_catalog/bindings/db.lm2#L6494):**

  ```lm2
  db.document\mongo_c_driver\mongoc_find_and_modify_opts_append(input_opts input_extra)
  ```

  **Реализация C:** [mongoc-find-and-modify.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=ru#line-180)

  Источник: [mongoc-find-and-modify.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=ru#line-77) · [LMX adapter: db.lm2:6486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6486) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:6486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6486)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9a022751c5676502).

  <a id="reading-method-capi_9a022751c5676502"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_find_and_modify_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L11086)

  mongoc_find_and_modify_opts_destroy:

  **Форма вызова [`mongoc_find_and_modify_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L11086):**

  ```lm2
  db.document\mongo_c_driver\mongoc_find_and_modify_opts_destroy(input_opts)
  ```

  **Реализация C:** [mongoc-find-and-modify.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=ru#line-207)

  Источник: [mongoc-find-and-modify.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=ru#line-200) · [mongoc-find-and-modify.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=ru#line-83) · [LMX adapter: db.lm2:11080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11080)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3dcb365069e0b5c5).

  <a id="reading-method-capi_3dcb365069e0b5c5"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_find_and_modify_opts_get_bypass_document_validation`](../../docs/core_catalog/bindings/db.lm2#L9763)

  **Форма вызова [`mongoc_find_and_modify_opts_get_bypass_document_validation`](../../docs/core_catalog/bindings/db.lm2#L9763):**

  ```lm2
  db.document\mongo_c_driver\mongoc_find_and_modify_opts_get_bypass_document_validation(input_opts)
  ```

  <a id="worked-capi_41f4748c2c9bcd1e"></a>
  **Пример на LMX · `mongoc_find_and_modify_opts_get_bypass_document_validation`**

  Сохраним ответ `mongoc_find_and_modify_opts_get_bypass_document_validation` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool db.document\mongo_c_driver\mongoc_find_and_modify_opts_get_bypass_document_validation(opts)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [mongoc-find-and-modify.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=ru#line-155)

  Источник: [mongoc-find-and-modify.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=ru#line-68) · [LMX adapter: db.lm2:9757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9757)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_41f4748c2c9bcd1e).

  <a id="reading-method-capi_41f4748c2c9bcd1e"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_find_and_modify_opts_get_extra`](../../docs/core_catalog/bindings/db.lm2#L1872)

  **Форма вызова [`mongoc_find_and_modify_opts_get_extra`](../../docs/core_catalog/bindings/db.lm2#L1872):**

  ```lm2
  db.document\mongo_c_driver\mongoc_find_and_modify_opts_get_extra(input_opts input_extra)
  ```

  **Реализация C:** [mongoc-find-and-modify.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=ru#line-192)

  Источник: [mongoc-find-and-modify.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=ru#line-80) · [LMX adapter: db.lm2:1864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1864) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:1864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1864)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_30e035edfa77f235).

  <a id="reading-method-capi_30e035edfa77f235"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_find_and_modify_opts_get_fields`](../../docs/core_catalog/bindings/db.lm2#L1884)

  **Форма вызова [`mongoc_find_and_modify_opts_get_fields`](../../docs/core_catalog/bindings/db.lm2#L1884):**

  ```lm2
  db.document\mongo_c_driver\mongoc_find_and_modify_opts_get_fields(input_opts input_fields)
  ```

  **Реализация C:** [mongoc-find-and-modify.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=ru#line-116)

  Источник: [mongoc-find-and-modify.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=ru#line-56) · [LMX adapter: db.lm2:1876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1876) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:1876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1876)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_afedc3e552490c87).

  <a id="reading-method-capi_afedc3e552490c87"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_find_and_modify_opts_get_flags`](../../docs/core_catalog/bindings/db.lm2#L9753)

  **Форма вызова [`mongoc_find_and_modify_opts_get_flags`](../../docs/core_catalog/bindings/db.lm2#L9753):**

  ```lm2
  db.document\mongo_c_driver\mongoc_find_and_modify_opts_get_flags(input_opts)
  ```

  **Реализация C:** [mongoc-find-and-modify.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=ru#line-138)

  Источник: [mongoc-find-and-modify.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=ru#line-62) · [LMX adapter: db.lm2:9747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9747)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0649777131480965).

  <a id="reading-method-capi_0649777131480965"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_find_and_modify_opts_get_max_time_ms`](../../docs/core_catalog/bindings/db.lm2#L9773)

  **Форма вызова [`mongoc_find_and_modify_opts_get_max_time_ms`](../../docs/core_catalog/bindings/db.lm2#L9773):**

  ```lm2
  db.document\mongo_c_driver\mongoc_find_and_modify_opts_get_max_time_ms(input_opts)
  ```

  **Реализация C:** [mongoc-find-and-modify.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=ru#line-172)

  Источник: [mongoc-find-and-modify.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=ru#line-74) · [LMX adapter: db.lm2:9767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9767)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c639d1d562114516).

  <a id="reading-method-capi_c639d1d562114516"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_find_and_modify_opts_get_sort`](../../docs/core_catalog/bindings/db.lm2#L1896)

  **Форма вызова [`mongoc_find_and_modify_opts_get_sort`](../../docs/core_catalog/bindings/db.lm2#L1896):**

  ```lm2
  db.document\mongo_c_driver\mongoc_find_and_modify_opts_get_sort(input_opts input_sort)
  ```

  **Реализация C:** [mongoc-find-and-modify.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=ru#line-62)

  Источник: [mongoc-find-and-modify.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=ru#line-44) · [LMX adapter: db.lm2:1888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1888) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:1888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1888)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d6ded007c09eee16).

  <a id="reading-method-capi_d6ded007c09eee16"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_find_and_modify_opts_get_update`](../../docs/core_catalog/bindings/db.lm2#L1908)

  **Форма вызова [`mongoc_find_and_modify_opts_get_update`](../../docs/core_catalog/bindings/db.lm2#L1908):**

  ```lm2
  db.document\mongo_c_driver\mongoc_find_and_modify_opts_get_update(input_opts input_update)
  ```

  **Реализация C:** [mongoc-find-and-modify.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=ru#line-89)

  Источник: [mongoc-find-and-modify.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=ru#line-50) · [LMX adapter: db.lm2:1900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1900) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:1900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1900)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_166b5219aa59e680).

  <a id="reading-method-capi_166b5219aa59e680"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_find_and_modify_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8314)

  mongoc_find_and_modify_new:

  **Результат:** Недавно выделенный mongoc_find_and_modify_t. Его следует освободить с помощью mongoc_find_and_modify_destroy().

  **Форма вызова [`mongoc_find_and_modify_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8314):**

  ```lm2
  db.document\mongo_c_driver\mongoc_find_and_modify_opts_new()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте новый mongoc_find_and_modify_t.

  </details>

  **Реализация C:** [mongoc-find-and-modify.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=ru#line-36)

  Источник: [mongoc-find-and-modify.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=ru#line-27) · [mongoc-find-and-modify.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=ru#line-38) · [LMX adapter: db.lm2:8307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8307)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_82c3f46460bc4790).

  <a id="reading-method-capi_82c3f46460bc4790"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_find_and_modify_opts_set_bypass_document_validation`](../../docs/core_catalog/bindings/db.lm2#L6481)

  **Форма вызова [`mongoc_find_and_modify_opts_set_bypass_document_validation`](../../docs/core_catalog/bindings/db.lm2#L6481):**

  ```lm2
  db.document\mongo_c_driver\mongoc_find_and_modify_opts_set_bypass_document_validation(input_opts input_bypass)
  ```

  **Реализация C:** [mongoc-find-and-modify.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=ru#line-146)

  Источник: [mongoc-find-and-modify.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=ru#line-65) · [LMX adapter: db.lm2:6474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6474)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5e201539107b2f74).

  <a id="reading-method-capi_5e201539107b2f74"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_find_and_modify_opts_set_fields`](../../docs/core_catalog/bindings/db.lm2#L6506)

  **Форма вызова [`mongoc_find_and_modify_opts_set_fields`](../../docs/core_catalog/bindings/db.lm2#L6506):**

  ```lm2
  db.document\mongo_c_driver\mongoc_find_and_modify_opts_set_fields(input_opts input_fields)
  ```

  **Реализация C:** [mongoc-find-and-modify.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=ru#line-102)

  Источник: [mongoc-find-and-modify.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=ru#line-53) · [LMX adapter: db.lm2:6498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6498) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:6498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6498)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c8929ada27ce9272).

  <a id="reading-method-capi_c8929ada27ce9272"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_find_and_modify_opts_set_flags`](../../docs/core_catalog/bindings/db.lm2#L6469)

  **Форма вызова [`mongoc_find_and_modify_opts_set_flags`](../../docs/core_catalog/bindings/db.lm2#L6469):**

  ```lm2
  db.document\mongo_c_driver\mongoc_find_and_modify_opts_set_flags(input_opts input_flags)
  ```

  **Реализация C:** [mongoc-find-and-modify.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=ru#line-129)

  Источник: [mongoc-find-and-modify.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=ru#line-59) · [LMX adapter: db.lm2:6461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6461)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d4f5eadf6dfc8286).

  <a id="reading-method-capi_d4f5eadf6dfc8286"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_find_and_modify_opts_set_max_time_ms`](../../docs/core_catalog/bindings/db.lm2#L6543)

  **Форма вызова [`mongoc_find_and_modify_opts_set_max_time_ms`](../../docs/core_catalog/bindings/db.lm2#L6543):**

  ```lm2
  db.document\mongo_c_driver\mongoc_find_and_modify_opts_set_max_time_ms(input_opts input_max_time_ms)
  ```

  **Реализация C:** [mongoc-find-and-modify.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=ru#line-163)

  Источник: [mongoc-find-and-modify.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=ru#line-71) · [LMX adapter: db.lm2:6535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6535)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_15dffffe6b1dd79c).

  <a id="reading-method-capi_15dffffe6b1dd79c"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_find_and_modify_opts_set_sort`](../../docs/core_catalog/bindings/db.lm2#L6518)

  **Форма вызова [`mongoc_find_and_modify_opts_set_sort`](../../docs/core_catalog/bindings/db.lm2#L6518):**

  ```lm2
  db.document\mongo_c_driver\mongoc_find_and_modify_opts_set_sort(input_opts input_sort)
  ```

  **Реализация C:** [mongoc-find-and-modify.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=ru#line-48)

  Источник: [mongoc-find-and-modify.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=ru#line-41) · [LMX adapter: db.lm2:6510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6510) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:6510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6510)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c3412bf0f403ff93).

  <a id="reading-method-capi_c3412bf0f403ff93"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_find_and_modify_opts_set_update`](../../docs/core_catalog/bindings/db.lm2#L6530)

  **Форма вызова [`mongoc_find_and_modify_opts_set_update`](../../docs/core_catalog/bindings/db.lm2#L6530):**

  ```lm2
  db.document\mongo_c_driver\mongoc_find_and_modify_opts_set_update(input_opts input_update)
  ```

  **Реализация C:** [mongoc-find-and-modify.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.c&lang=ru#line-75)

  Источник: [mongoc-find-and-modify.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-find-and-modify.h&lang=ru#line-47) · [LMX adapter: db.lm2:6522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6522) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:6522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6522)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_83c761bd43cb8519).

  <a id="reading-method-capi_83c761bd43cb8519"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

### Модели удаления

| Аргументы | Назначение и использование |
| --- | --- |
| `self`, `bulk` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `opts` | Опции выполнения и правила чтения/подтверждения записи. Передают готовый документ опций или подготовленный объект read/write concern нужной операции. |
| `selector`, `ns`, `filter`, `collation`, `hint` | Коллекция и BSON-описание действия: вставляемый документ, условие выбора, изменение или замена. sort, hint и collation уточняют выбор и сравнение. |

- [`db.document\mongoc_bulk_operation_remove`](../../docs/core_catalog/bindings/db.lm2#L3231)

  **Форма вызова [`mongoc_bulk_operation_remove`](../../docs/core_catalog/bindings/db.lm2#L3231):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_remove(input_bulk input_selector)
  ```

  **Реализация C:** [mongoc-bulk-operation.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=ru#line-273)

  Источник: [mongoc-bulk-operation.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=ru#line-57) · [LMX adapter: db.lm2:3223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3223) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=ru#line-34) · [LMX adapter: db.lm2:3223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3223)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ad891d1f8e66d05b).

  <a id="reading-method-capi_ad891d1f8e66d05b"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulk_operation_remove_many_with_opts`](../../docs/core_catalog/bindings/db.lm2#L3369)

  OUT

  **Форма вызова [`mongoc_bulk_operation_remove_many_with_opts`](../../docs/core_catalog/bindings/db.lm2#L3369):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_remove_many_with_opts(input_bulk input_selector input_opts input_error)
  ```

  **Реализация C:** [mongoc-bulk-operation.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=ru#line-248)

  Источник: [mongoc-bulk-operation.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=ru#line-60) · [LMX adapter: db.lm2:3354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3354) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=ru#line-34) · [LMX adapter: db.lm2:3354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3354)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_61508e80e0ea46d6).

  <a id="reading-method-capi_61508e80e0ea46d6"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulk_operation_remove_one`](../../docs/core_catalog/bindings/db.lm2#L3239)

  **Форма вызова [`mongoc_bulk_operation_remove_one`](../../docs/core_catalog/bindings/db.lm2#L3239):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_remove_one(input_bulk input_selector)
  ```

  **Реализация C:** [mongoc-bulk-operation.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=ru#line-295)

  Источник: [mongoc-bulk-operation.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=ru#line-66) · [LMX adapter: db.lm2:3223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3223) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=ru#line-34) · [LMX adapter: db.lm2:3223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3223)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e376d300e178e633).

  <a id="reading-method-capi_e376d300e178e633"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulk_operation_remove_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L3382)

  OUT

  **Форма вызова [`mongoc_bulk_operation_remove_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L3382):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_remove_one_with_opts(input_bulk input_selector input_opts input_error)
  ```

  **Реализация C:** [mongoc-bulk-operation.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=ru#line-223)

  Источник: [mongoc-bulk-operation.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=ru#line-69) · [LMX adapter: db.lm2:3354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3354) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=ru#line-34) · [LMX adapter: db.lm2:3354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3354)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_308f3a1d8c532f0e).

  <a id="reading-method-capi_308f3a1d8c532f0e"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_append_deletemany`](../../docs/core_catalog/bindings/db.lm2#L3548)

  **Форма вызова [`mongoc_bulkwrite_append_deletemany`](../../docs/core_catalog/bindings/db.lm2#L3548):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_append_deletemany(input_self input_ns input_filter input_opts input_error)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-821)

  Источник: [mongoc-bulkwrite.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-234) · [LMX adapter: db.lm2:3533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3533) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [LMX adapter: db.lm2:3533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3533)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_72b69681952fda07).

  <a id="reading-method-capi_72b69681952fda07"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_append_deleteone`](../../docs/core_catalog/bindings/db.lm2#L3590)

  **Форма вызова [`mongoc_bulkwrite_append_deleteone`](../../docs/core_catalog/bindings/db.lm2#L3590):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_append_deleteone(input_self input_ns input_filter input_opts input_error)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-747)

  Источник: [mongoc-bulkwrite.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-218) · [LMX adapter: db.lm2:3575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3575) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [LMX adapter: db.lm2:3575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3575)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8e4476f9bf5bf273).

  <a id="reading-method-capi_8e4476f9bf5bf273"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_deletemanyopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10684)

  **Форма вызова [`mongoc_bulkwrite_deletemanyopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10684):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_deletemanyopts_destroy(input_self)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-810)

  Источник: [mongoc-bulkwrite.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-232) · [LMX adapter: db.lm2:10680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10680)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_565e835c545dde8f).

  <a id="reading-method-capi_565e835c545dde8f"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_deletemanyopts_new`](../../docs/core_catalog/bindings/db.lm2#L8172)

  **Форма вызова [`mongoc_bulkwrite_deletemanyopts_new`](../../docs/core_catalog/bindings/db.lm2#L8172):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_deletemanyopts_new()
  ```

  **Реализация C:** [mongoc-bulkwrite.c:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-793)

  Источник: [mongoc-bulkwrite.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-226) · [LMX adapter: db.lm2:8167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8167)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3fbd83a16d3fb9b7).

  <a id="reading-method-capi_3fbd83a16d3fb9b7"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_deletemanyopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L3446)

  **Форма вызова [`mongoc_bulkwrite_deletemanyopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L3446):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_deletemanyopts_set_collation(input_self input_collation)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-798)

  Источник: [mongoc-bulkwrite.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-228) · [LMX adapter: db.lm2:3439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3439) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:3439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3439)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8265f9c4797fd23c).

  <a id="reading-method-capi_8265f9c4797fd23c"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_deletemanyopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L3458)

  **Форма вызова [`mongoc_bulkwrite_deletemanyopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L3458):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_deletemanyopts_set_hint(input_self input_hint)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-804)

  Источник: [mongoc-bulkwrite.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-230) · [LMX adapter: db.lm2:3451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3451) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-263) · [LMX adapter: db.lm2:3451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3451)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_de0a59be40b05f29).

  <a id="reading-method-capi_de0a59be40b05f29"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_deleteoneopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10693)

  **Форма вызова [`mongoc_bulkwrite_deleteoneopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10693):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_deleteoneopts_destroy(input_self)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-736)

  Источник: [mongoc-bulkwrite.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-216) · [LMX adapter: db.lm2:10689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10689)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f8ea920ff62bf76c).

  <a id="reading-method-capi_f8ea920ff62bf76c"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_deleteoneopts_new`](../../docs/core_catalog/bindings/db.lm2#L8180)

  **Форма вызова [`mongoc_bulkwrite_deleteoneopts_new`](../../docs/core_catalog/bindings/db.lm2#L8180):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_deleteoneopts_new()
  ```

  **Реализация C:** [mongoc-bulkwrite.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-717)

  Источник: [mongoc-bulkwrite.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-210) · [LMX adapter: db.lm2:8175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8175)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_058327d0a3cfa326).

  <a id="reading-method-capi_058327d0a3cfa326"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_deleteoneopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L3470)

  **Форма вызова [`mongoc_bulkwrite_deleteoneopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L3470):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_deleteoneopts_set_collation(input_self input_collation)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-722)

  Источник: [mongoc-bulkwrite.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-212) · [LMX adapter: db.lm2:3463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3463) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:3463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3463)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_29ac7d574938a48f).

  <a id="reading-method-capi_29ac7d574938a48f"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_deleteoneopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L3482)

  **Форма вызова [`mongoc_bulkwrite_deleteoneopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L3482):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_deleteoneopts_set_hint(input_self input_hint)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-729)

  Источник: [mongoc-bulkwrite.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-214) · [LMX adapter: db.lm2:3475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3475) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-263) · [LMX adapter: db.lm2:3475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3475)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b8bcd4e055b75185).

  <a id="reading-method-capi_b8bcd4e055b75185"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwriteresult_deletedcount`](../../docs/core_catalog/bindings/db.lm2#L9419)

  **Форма вызова [`mongoc_bulkwriteresult_deletedcount`](../../docs/core_catalog/bindings/db.lm2#L9419):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteresult_deletedcount(input_self)
  ```

  <a id="worked-capi_5490c4ede216fd07"></a>
  **Пример на LMX · `mongoc_bulkwriteresult_deletedcount`**

  Сверим ответ `mongoc_bulkwriteresult_deletedcount` с контрольным значением `expected` того же типа.

  ```lm2
  observed :int64_t db.document\mongo_c_driver\mongoc_bulkwriteresult_deletedcount(self)
  matches :int (observed = expected)
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [mongoc-bulkwrite.c:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-913)

  Источник: [mongoc-bulkwrite.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-63) · [LMX adapter: db.lm2:9414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9414)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5490c4ede216fd07).

  <a id="reading-method-capi_5490c4ede216fd07"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwriteresult_deleteresults`](../../docs/core_catalog/bindings/db.lm2#L9448)

  **Форма вызова [`mongoc_bulkwriteresult_deleteresults`](../../docs/core_catalog/bindings/db.lm2#L9448):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteresult_deleteresults(input_self)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-940)

  Источник: [mongoc-bulkwrite.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-90) · [LMX adapter: db.lm2:9443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9443)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bddc36853155a728).

  <a id="reading-method-capi_bddc36853155a728"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

### Выполнение и результат пакета

| Аргументы | Назначение и использование |
| --- | --- |
| `self`, `bulk` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error`, `reply` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `opts` | Опции выполнения и правила чтения/подтверждения записи. Передают готовый документ опций или подготовленный объект read/write concern нужной операции. |
| `verboseresults` | Режим обработки пакета и отдельного действия: порядок, upsert, удаление, выбор возвращаемого документа, обход валидации и подробность результата. |

- [`db.document\mongoc_bulk_operation_execute`](../../docs/core_catalog/bindings/db.lm2#L3194)

  **Форма вызова [`mongoc_bulk_operation_execute`](../../docs/core_catalog/bindings/db.lm2#L3194):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_execute(input_bulk input_reply input_error)
  ```

  **Реализация C:** [mongoc-bulk-operation.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=ru#line-695)

  Источник: [mongoc-bulk-operation.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=ru#line-45) · [LMX adapter: db.lm2:3182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3182) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=ru#line-34) · [LMX adapter: db.lm2:3182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3182)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_42052e0dea09dd97).

  <a id="reading-method-capi_42052e0dea09dd97"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_execute`](../../docs/core_catalog/bindings/db.lm2#L3691)

  **Форма вызова [`mongoc_bulkwrite_execute`](../../docs/core_catalog/bindings/db.lm2#L3691):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_execute(input_self input_opts)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:1530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-1530)

  Источник: [mongoc-bulkwrite.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-260) · [LMX adapter: db.lm2:3684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3684)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_66161338f535f519).

  <a id="reading-method-capi_66161338f535f519"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwriteexception_destroy`](../../docs/core_catalog/bindings/db.lm2#L10748)

  **Форма вызова [`mongoc_bulkwriteexception_destroy`](../../docs/core_catalog/bindings/db.lm2#L10748):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteexception_destroy(input_self)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:1089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-1089)

  Источник: [mongoc-bulkwrite.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-125) · [LMX adapter: db.lm2:10743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10743)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e99d5229086df384).

  <a id="reading-method-capi_e99d5229086df384"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwriteopts_set_verboseresults`](../../docs/core_catalog/bindings/db.lm2#L3849)

  **Форма вызова [`mongoc_bulkwriteopts_set_verboseresults`](../../docs/core_catalog/bindings/db.lm2#L3849):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteopts_set_verboseresults(input_self input_verboseresults)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-105)

  Источник: [mongoc-bulkwrite.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-41) · [LMX adapter: db.lm2:3843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3843)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_10a6d4f6a29f8950).

  <a id="reading-method-capi_10a6d4f6a29f8950"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwriteresult_destroy`](../../docs/core_catalog/bindings/db.lm2#L10766)

  **Форма вызова [`mongoc_bulkwriteresult_destroy`](../../docs/core_catalog/bindings/db.lm2#L10766):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteresult_destroy(input_self)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-957)

  Источник: [mongoc-bulkwrite.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-97) · [LMX adapter: db.lm2:10762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10762)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9f55a5eafd991e4f).

  <a id="reading-method-capi_9f55a5eafd991e4f"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwriteresult_matchedcount`](../../docs/core_catalog/bindings/db.lm2#L9429)

  **Форма вызова [`mongoc_bulkwriteresult_matchedcount`](../../docs/core_catalog/bindings/db.lm2#L9429):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteresult_matchedcount(input_self)
  ```

  <a id="worked-capi_96872cdb91f2a04a"></a>
  **Пример на LMX · `mongoc_bulkwriteresult_matchedcount`**

  Сверим ответ `mongoc_bulkwriteresult_matchedcount` с контрольным значением `expected` того же типа.

  ```lm2
  observed :int64_t db.document\mongo_c_driver\mongoc_bulkwriteresult_matchedcount(self)
  matches :int (observed = expected)
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [mongoc-bulkwrite.c:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-899)

  Источник: [mongoc-bulkwrite.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-59) · [LMX adapter: db.lm2:9414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9414)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_96872cdb91f2a04a).

  <a id="reading-method-capi_96872cdb91f2a04a"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwriteresult_modifiedcount`](../../docs/core_catalog/bindings/db.lm2#L9434)

  **Форма вызова [`mongoc_bulkwriteresult_modifiedcount`](../../docs/core_catalog/bindings/db.lm2#L9434):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteresult_modifiedcount(input_self)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-906)

  Источник: [mongoc-bulkwrite.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-61) · [LMX adapter: db.lm2:9414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9414)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_573d234a68fce5ce).

  <a id="reading-method-capi_573d234a68fce5ce"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwriteresult_serverid`](../../docs/core_catalog/bindings/db.lm2#L9467)

  **Форма вызова [`mongoc_bulkwriteresult_serverid`](../../docs/core_catalog/bindings/db.lm2#L9467):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteresult_serverid(input_self)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-950)

  Источник: [mongoc-bulkwrite.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-95) · [LMX adapter: db.lm2:9462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9462)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ac639cc725761d85).

  <a id="reading-method-capi_ac639cc725761d85"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwriteresult_upsertedcount`](../../docs/core_catalog/bindings/db.lm2#L9439)

  **Форма вызова [`mongoc_bulkwriteresult_upsertedcount`](../../docs/core_catalog/bindings/db.lm2#L9439):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteresult_upsertedcount(input_self)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-892)

  Источник: [mongoc-bulkwrite.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-57) · [LMX adapter: db.lm2:9414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9414)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b59bc290b62fdb0a).

  <a id="reading-method-capi_b59bc290b62fdb0a"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

### Настройки и время жизни пакета

| Аргументы | Назначение и использование |
| --- | --- |
| `bulk`, `self`, `client`, `collection`, `database`, `session`, `client_session` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `opts`, `write_concern` | Опции выполнения и правила чтения/подтверждения записи. Передают готовый документ опций или подготовленный объект read/write concern нужной операции. |
| `ordered`, `bypass`, `bypassdocumentvalidation` | Режим обработки пакета и отдельного действия: порядок, upsert, удаление, выбор возвращаемого документа, обход валидации и подробность результата. |
| `comment`, `let`, `server_id`, `serverid`, `writeconcern`, `session`, `client_session`, `extra` | Дополнительные параметры команды: комментарий, переменные let, целевой сервер, сессия и подтверждение записи. |

- [`db.document\mongoc_bulk_operation_destroy`](../../docs/core_catalog/bindings/db.lm2#L10675)

  **Форма вызова [`mongoc_bulk_operation_destroy`](../../docs/core_catalog/bindings/db.lm2#L10675):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_destroy(input_bulk)
  ```

  **Реализация C:** [mongoc-bulk-operation.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=ru#line-94)

  Источник: [mongoc-bulk-operation.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=ru#line-42) · [LMX adapter: db.lm2:10670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10670) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=ru#line-34) · [LMX adapter: db.lm2:10670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10670)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_18a9d4e6994bb550).

  <a id="reading-method-capi_18a9d4e6994bb550"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulk_operation_get_bypass_document_validation`](../../docs/core_catalog/bindings/db.lm2#L9346)

  **Форма вызова [`mongoc_bulk_operation_get_bypass_document_validation`](../../docs/core_catalog/bindings/db.lm2#L9346):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_get_bypass_document_validation(input_bulk)
  ```

  <a id="worked-capi_208a7ed69c2a4c5f"></a>
  **Пример на LMX · `mongoc_bulk_operation_get_bypass_document_validation`**

  Сохраним ответ `mongoc_bulk_operation_get_bypass_document_validation` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool db.document\mongo_c_driver\mongoc_bulk_operation_get_bypass_document_validation(bulk)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [mongoc-bulk-operation.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=ru#line-965)

  Источник: [mongoc-bulk-operation.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=ru#line-158) · [LMX adapter: db.lm2:9340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9340) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=ru#line-34) · [LMX adapter: db.lm2:9340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9340)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_208a7ed69c2a4c5f).

  <a id="reading-method-capi_208a7ed69c2a4c5f"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulk_operation_get_collection`](../../docs/core_catalog/bindings/db.lm2#L9330)

  **Форма вызова [`mongoc_bulk_operation_get_collection`](../../docs/core_catalog/bindings/db.lm2#L9330):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_get_collection(input_bulk)
  ```

  **Реализация C:** [mongoc-bulk-operation.c:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=ru#line-973)

  Источник: [mongoc-bulk-operation.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=ru#line-161) · [LMX adapter: db.lm2:9324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9324) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=ru#line-34) · [LMX adapter: db.lm2:9324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9324)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4ef75050391bdaf5).

  <a id="reading-method-capi_4ef75050391bdaf5"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulk_operation_get_comment`](../../docs/core_catalog/bindings/db.lm2#L9366)

  **Форма вызова [`mongoc_bulk_operation_get_comment`](../../docs/core_catalog/bindings/db.lm2#L9366):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_get_comment(input_bulk)
  ```

  **Реализация C:** [mongoc-bulk-operation.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=ru#line-989)

  Источник: [mongoc-bulk-operation.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=ru#line-167) · [LMX adapter: db.lm2:9360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9360) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=ru#line-34) · [LMX adapter: db.lm2:9360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9360)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_47da8bc786378753).

  <a id="reading-method-capi_47da8bc786378753"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulk_operation_get_database`](../../docs/core_catalog/bindings/db.lm2#L9336)

  **Форма вызова [`mongoc_bulk_operation_get_database`](../../docs/core_catalog/bindings/db.lm2#L9336):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_get_database(input_bulk)
  ```

  **Реализация C:** [mongoc-bulk-operation.c:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=ru#line-981)

  Источник: [mongoc-bulk-operation.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=ru#line-164) · [LMX adapter: db.lm2:9324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9324) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=ru#line-34) · [LMX adapter: db.lm2:9324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9324)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_69955f21fa040a23).

  <a id="reading-method-capi_69955f21fa040a23"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulk_operation_get_let`](../../docs/core_catalog/bindings/db.lm2#L9356)

  **Форма вызова [`mongoc_bulk_operation_get_let`](../../docs/core_catalog/bindings/db.lm2#L9356):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_get_let(input_bulk)
  ```

  **Реализация C:** [mongoc-bulk-operation.c:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=ru#line-997)

  Источник: [mongoc-bulk-operation.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=ru#line-170) · [LMX adapter: db.lm2:9350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9350) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=ru#line-34) · [LMX adapter: db.lm2:9350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9350)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cac1bd5093415fad).

  <a id="reading-method-capi_cac1bd5093415fad"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulk_operation_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L9386)

  **Форма вызова [`mongoc_bulk_operation_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L9386):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_get_server_id(input_bulk)
  ```

  **Реализация C:** [mongoc-bulk-operation.c:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=ru#line-904)

  Источник: [mongoc-bulk-operation.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=ru#line-152) · [LMX adapter: db.lm2:9380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9380) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=ru#line-34) · [LMX adapter: db.lm2:9380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9380)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ac09023e2abab010).

  <a id="reading-method-capi_ac09023e2abab010"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulk_operation_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L9376)

  **Форма вызова [`mongoc_bulk_operation_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L9376):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_get_write_concern(input_bulk)
  ```

  **Реализация C:** [mongoc-bulk-operation.c:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=ru#line-834)

  Источник: [mongoc-bulk-operation.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=ru#line-155) · [LMX adapter: db.lm2:9370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9370) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=ru#line-34) · [LMX adapter: db.lm2:9370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9370)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_07b239611cd16251).

  <a id="reading-method-capi_07b239611cd16251"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulk_operation_new`](../../docs/core_catalog/bindings/db.lm2#L8075)

  Это реализация как команд записи, так и команд массовой записи. Все они реализованы как один непрерывный набор, поскольку мы хотели бы сократить здесь дублирование кода.

  **Форма вызова [`mongoc_bulk_operation_new`](../../docs/core_catalog/bindings/db.lm2#L8075):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_new(input_ordered)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта реализация в настоящее время является наивной.

  Некоторые интересные оптимизации могут быть:

  - В неупорядоченном режиме отправлять операции по мере их получения, а не ждать вызова метода выполнения(). Это могло бы спасти и нас, memcpy().
  - Если подтверждение не требуется, подсчитайте, сколько ответов нам нужно, и попросите уровень socket пропустить это количество byte при чтении.
  - Попробуйте использовать iovec для отправки команд записи с вложенными документами, а не для копирования их в документ команды записи.

  </details>

  **Реализация C:** [mongoc-bulk-operation.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=ru#line-50)

  Источник: [mongoc-bulk-operation.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=ru#line-30) · [mongoc-bulk-operation.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=ru#line-130) · [LMX adapter: db.lm2:8068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8068)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d646c94d141c7a8f).

  <a id="reading-method-capi_d646c94d141c7a8f"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulk_operation_set_bypass_document_validation`](../../docs/core_catalog/bindings/db.lm2#L3165)

  **Форма вызова [`mongoc_bulk_operation_set_bypass_document_validation`](../../docs/core_catalog/bindings/db.lm2#L3165):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_set_bypass_document_validation(input_bulk input_bypass)
  ```

  **Реализация C:** [mongoc-bulk-operation.c:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=ru#line-922)

  Источник: [mongoc-bulk-operation.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=ru#line-114) · [LMX adapter: db.lm2:3158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3158) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=ru#line-34) · [LMX adapter: db.lm2:3158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3158)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_261c79e37674b462).

  <a id="reading-method-capi_261c79e37674b462"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulk_operation_set_client`](../../docs/core_catalog/bindings/db.lm2#L3177)

  **Форма вызова [`mongoc_bulk_operation_set_client`](../../docs/core_catalog/bindings/db.lm2#L3177):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_set_client(input_bulk input_client)
  ```

  **Реализация C:** [mongoc-bulk-operation.c:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=ru#line-869)

  Источник: [mongoc-bulk-operation.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=ru#line-142) · [LMX adapter: db.lm2:3170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3170) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=ru#line-34) · [LMX adapter: db.lm2:3170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3170)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_727c53af491e79a0).

  <a id="reading-method-capi_727c53af491e79a0"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulk_operation_set_client_session`](../../docs/core_catalog/bindings/db.lm2#L3422)

  **Форма вызова [`mongoc_bulk_operation_set_client_session`](../../docs/core_catalog/bindings/db.lm2#L3422):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_set_client_session(input_bulk input_client_session)
  ```

  **Реализация C:** [mongoc-bulk-operation.c:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=ru#line-890)

  Источник: [mongoc-bulk-operation.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=ru#line-145) · [LMX adapter: db.lm2:3413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3413) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=ru#line-34) · [LMX adapter: db.lm2:3413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3413)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f920d89027ae3e7d).

  <a id="reading-method-capi_f920d89027ae3e7d"></a>

  [По теме: Как SQL queries, indexes и transactions организуют базу данных](../read.html?doc=html/reading/sql.ru.md&lang=ru)

- [`db.document\mongoc_bulk_operation_set_collection`](../../docs/core_catalog/bindings/db.lm2#L3142)

  **Форма вызова [`mongoc_bulk_operation_set_collection`](../../docs/core_catalog/bindings/db.lm2#L3142):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_set_collection(input_bulk input_collection)
  ```

  **Реализация C:** [mongoc-bulk-operation.c:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=ru#line-856)

  Источник: [mongoc-bulk-operation.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=ru#line-139) · [LMX adapter: db.lm2:3135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3135) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=ru#line-34) · [LMX adapter: db.lm2:3135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3135)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d8ca3110b6656312).

  <a id="reading-method-capi_d8ca3110b6656312"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulk_operation_set_comment`](../../docs/core_catalog/bindings/db.lm2#L3395)

  **Форма вызова [`mongoc_bulk_operation_set_comment`](../../docs/core_catalog/bindings/db.lm2#L3395):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_set_comment(input_bulk input_comment)
  ```

  **Реализация C:** [mongoc-bulk-operation.c:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=ru#line-931)

  Источник: [mongoc-bulk-operation.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=ru#line-117) · [LMX adapter: db.lm2:3387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3387) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=ru#line-34) · [LMX adapter: db.lm2:3387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3387)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d390d1398e1f49d9).

  <a id="reading-method-capi_d390d1398e1f49d9"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulk_operation_set_database`](../../docs/core_catalog/bindings/db.lm2#L3153)

  **Форма вызова [`mongoc_bulk_operation_set_database`](../../docs/core_catalog/bindings/db.lm2#L3153):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_set_database(input_bulk input_database)
  ```

  **Реализация C:** [mongoc-bulk-operation.c:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=ru#line-843)

  Источник: [mongoc-bulk-operation.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=ru#line-136) · [LMX adapter: db.lm2:3146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3146) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=ru#line-34) · [LMX adapter: db.lm2:3146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3146)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ef3ab6fdaf2acc17).

  <a id="reading-method-capi_ef3ab6fdaf2acc17"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulk_operation_set_let`](../../docs/core_catalog/bindings/db.lm2#L3219)

  **Форма вызова [`mongoc_bulk_operation_set_let`](../../docs/core_catalog/bindings/db.lm2#L3219):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_set_let(input_bulk input_let)
  ```

  **Реализация C:** [mongoc-bulk-operation.c:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=ru#line-949)

  Источник: [mongoc-bulk-operation.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=ru#line-120) · [LMX adapter: db.lm2:3211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3211) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=ru#line-34) · [LMX adapter: db.lm2:3211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3211)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6145f68205843ac4).

  <a id="reading-method-capi_6145f68205843ac4"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulk_operation_set_server_id`](../../docs/core_catalog/bindings/db.lm2#L3434)

  **Форма вызова [`mongoc_bulk_operation_set_server_id`](../../docs/core_catalog/bindings/db.lm2#L3434):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_set_server_id(input_bulk input_server_id)
  ```

  **Реализация C:** [mongoc-bulk-operation.c:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=ru#line-913)

  Источник: [mongoc-bulk-operation.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=ru#line-149) · [LMX adapter: db.lm2:3427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3427) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=ru#line-34) · [LMX adapter: db.lm2:3427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3427)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8c35cb7f6eddd875).

  <a id="reading-method-capi_8c35cb7f6eddd875"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulk_operation_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L3408)

  **Форма вызова [`mongoc_bulk_operation_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L3408):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulk_operation_set_write_concern(input_bulk input_write_concern)
  ```

  **Реализация C:** [mongoc-bulk-operation.c:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.c&lang=ru#line-818)

  Источник: [mongoc-bulk-operation.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation.h&lang=ru#line-133) · [LMX adapter: db.lm2:3400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3400) · [mongoc-bulk-operation-private.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulk-operation-private.h&lang=ru#line-34) · [LMX adapter: db.lm2:3400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3400)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fd5e8f0740dd04ff).

  <a id="reading-method-capi_fd5e8f0740dd04ff"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_check_acknowledged`](../../docs/core_catalog/bindings/db.lm2#L3667)

  **Форма вызова [`mongoc_bulkwrite_check_acknowledged`](../../docs/core_catalog/bindings/db.lm2#L3667):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_check_acknowledged(input_self input_error)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:2000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-2000)

  Источник: [mongoc-bulkwrite.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-270) · [LMX adapter: db.lm2:3659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3659) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [LMX adapter: db.lm2:3659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3659)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_853a96e672956dd4).

  <a id="reading-method-capi_853a96e672956dd4"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_destroy`](../../docs/core_catalog/bindings/db.lm2#L10720)

  **Форма вызова [`mongoc_bulkwrite_destroy`](../../docs/core_catalog/bindings/db.lm2#L10720):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_destroy(input_self)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-205)

  Источник: [mongoc-bulkwrite.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-285) · [LMX adapter: db.lm2:10716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10716)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d4d47790011352a6).

  <a id="reading-method-capi_d4d47790011352a6"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_new`](../../docs/core_catalog/bindings/db.lm2#L8204)

  **Форма вызова [`mongoc_bulkwrite_new`](../../docs/core_catalog/bindings/db.lm2#L8204):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_new()
  ```

  **Реализация C:** [mongoc-bulkwrite.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-195)

  Источник: [mongoc-bulkwrite.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-251) · [LMX adapter: db.lm2:8199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8199)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ccef3c435b0490d1).

  <a id="reading-method-capi_ccef3c435b0490d1"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_serverid`](../../docs/core_catalog/bindings/db.lm2#L3679)

  **Форма вызова [`mongoc_bulkwrite_serverid`](../../docs/core_catalog/bindings/db.lm2#L3679):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_serverid(input_self input_error)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:2021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-2021)

  Источник: [mongoc-bulkwrite.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-282) · [LMX adapter: db.lm2:3671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3671) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [LMX adapter: db.lm2:3671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3671)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4ff37f26084b0c3a).

  <a id="reading-method-capi_4ff37f26084b0c3a"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_set_client`](../../docs/core_catalog/bindings/db.lm2#L3715)

  **Форма вызова [`mongoc_bulkwrite_set_client`](../../docs/core_catalog/bindings/db.lm2#L3715):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_set_client(input_self input_client)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:1497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-1497)

  Источник: [mongoc-bulkwrite.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-253) · [LMX adapter: db.lm2:3708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3708) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [LMX adapter: db.lm2:3708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3708)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bdf026ea34fa04e3).

  <a id="reading-method-capi_bdf026ea34fa04e3"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwrite_set_session`](../../docs/core_catalog/bindings/db.lm2#L3703)

  **Форма вызова [`mongoc_bulkwrite_set_session`](../../docs/core_catalog/bindings/db.lm2#L3703):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwrite_set_session(input_self input_session)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:1517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-1517)

  Источник: [mongoc-bulkwrite.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-257) · [LMX adapter: db.lm2:3696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3696) · [mongoc-client-session-private.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-session-private.h&lang=ru#line-75) · [LMX adapter: db.lm2:3696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3696)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ab217a606c22e443).

  <a id="reading-method-capi_ab217a606c22e443"></a>

  [По теме: Как SQL queries, indexes и transactions организуют базу данных](../read.html?doc=html/reading/sql.ru.md&lang=ru)

- [`db.document\mongoc_bulkwriteopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10757)

  **Форма вызова [`mongoc_bulkwriteopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10757):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteopts_destroy(input_self)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-131)

  Источник: [mongoc-bulkwrite.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-51) · [LMX adapter: db.lm2:10753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10753)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_75fc4a98a1b16607).

  <a id="reading-method-capi_75fc4a98a1b16607"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwriteopts_new`](../../docs/core_catalog/bindings/db.lm2#L8228)

  **Форма вызова [`mongoc_bulkwriteopts_new`](../../docs/core_catalog/bindings/db.lm2#L8228):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteopts_new()
  ```

  **Реализация C:** [mongoc-bulkwrite.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-73)

  Источник: [mongoc-bulkwrite.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-29) · [LMX adapter: db.lm2:8223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8223)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_031462bd3a0235d9).

  <a id="reading-method-capi_031462bd3a0235d9"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwriteopts_set_bypassdocumentvalidation`](../../docs/core_catalog/bindings/db.lm2#L3829)

  **Форма вызова [`mongoc_bulkwriteopts_set_bypassdocumentvalidation`](../../docs/core_catalog/bindings/db.lm2#L3829):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteopts_set_bypassdocumentvalidation(input_self input_bypassdocumentvalidation)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-84)

  Источник: [mongoc-bulkwrite.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-33) · [LMX adapter: db.lm2:3823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3823)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_97abd6fdf8275fde).

  <a id="reading-method-capi_97abd6fdf8275fde"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwriteopts_set_comment`](../../docs/core_catalog/bindings/db.lm2#L3884)

  **Форма вызова [`mongoc_bulkwriteopts_set_comment`](../../docs/core_catalog/bindings/db.lm2#L3884):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteopts_set_comment(input_self input_comment)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-111)

  Источник: [mongoc-bulkwrite.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-39) · [LMX adapter: db.lm2:3877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3877) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-263) · [LMX adapter: db.lm2:3877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3877)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bda7295dfd2f963a).

  <a id="reading-method-capi_bda7295dfd2f963a"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwriteopts_set_extra`](../../docs/core_catalog/bindings/db.lm2#L3861)

  **Форма вызова [`mongoc_bulkwriteopts_set_extra`](../../docs/core_catalog/bindings/db.lm2#L3861):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteopts_set_extra(input_self input_extra)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-118)

  Источник: [mongoc-bulkwrite.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-45) · [LMX adapter: db.lm2:3854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3854) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:3854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3854)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ae14598f47eb38c8).

  <a id="reading-method-capi_ae14598f47eb38c8"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwriteopts_set_let`](../../docs/core_catalog/bindings/db.lm2#L3872)

  **Форма вызова [`mongoc_bulkwriteopts_set_let`](../../docs/core_catalog/bindings/db.lm2#L3872):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteopts_set_let(input_self input_let)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-90)

  Источник: [mongoc-bulkwrite.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-35) · [LMX adapter: db.lm2:3865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3865) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:3865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3865)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_76ee49841e33d12a).

  <a id="reading-method-capi_76ee49841e33d12a"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwriteopts_set_ordered`](../../docs/core_catalog/bindings/db.lm2#L3839)

  **Форма вызова [`mongoc_bulkwriteopts_set_ordered`](../../docs/core_catalog/bindings/db.lm2#L3839):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteopts_set_ordered(input_self input_ordered)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-78)

  Источник: [mongoc-bulkwrite.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-31) · [LMX adapter: db.lm2:3833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3833)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f811bee5d2cc23d9).

  <a id="reading-method-capi_f811bee5d2cc23d9"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwriteopts_set_serverid`](../../docs/core_catalog/bindings/db.lm2#L3907)

  **Форма вызова [`mongoc_bulkwriteopts_set_serverid`](../../docs/core_catalog/bindings/db.lm2#L3907):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteopts_set_serverid(input_self input_serverid)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-125)

  Источник: [mongoc-bulkwrite.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-49) · [LMX adapter: db.lm2:3901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3901)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_28b07580116c1188).

  <a id="reading-method-capi_28b07580116c1188"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_bulkwriteopts_set_writeconcern`](../../docs/core_catalog/bindings/db.lm2#L3896)

  **Форма вызова [`mongoc_bulkwriteopts_set_writeconcern`](../../docs/core_catalog/bindings/db.lm2#L3896):**

  ```lm2
  db.document\mongo_c_driver\mongoc_bulkwriteopts_set_writeconcern(input_self input_writeconcern)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-97)

  Источник: [mongoc-bulkwrite.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-37) · [LMX adapter: db.lm2:3889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3889) · [mongoc-write-concern-private.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-write-concern-private.h&lang=ru#line-35) · [LMX adapter: db.lm2:3889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3889)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_488fde69f238aafa).

  <a id="reading-method-capi_488fde69f238aafa"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_bulkwrite_new`](../../docs/core_catalog/bindings/db.lm2#L10986)

  `mongoc_client_bulkwrite_new` создает новую операцию массовой записи.

  **Форма вызова [`mongoc_client_bulkwrite_new`](../../docs/core_catalog/bindings/db.lm2#L10986):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_bulkwrite_new(input_self)
  ```

  **Реализация C:** [mongoc-bulkwrite.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-185)

  Источник: [mongoc-bulkwrite.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.c&lang=ru#line-183) · [mongoc-bulkwrite.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-bulkwrite.h&lang=ru#line-129) · [LMX adapter: db.lm2:10979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10979)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1f0b083d6a44c8a0).

  <a id="reading-method-capi_1f0b083d6a44c8a0"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_collection_create_bulk_operation_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5538)

  **Форма вызова [`mongoc_collection_create_bulk_operation_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5538):**

  ```lm2
  db.document\mongo_c_driver\mongoc_collection_create_bulk_operation_with_opts(input_collection input_opts)
  ```

  **Реализация C:** [mongoc-collection.c:2185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.c&lang=ru#line-2185)

  Источник: [mongoc-collection.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection.h&lang=ru#line-229) · [LMX adapter: db.lm2:5529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5529) · [mongoc-collection-private.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-collection-private.h&lang=ru#line-33) · [LMX adapter: db.lm2:5529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5529)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_191f5700a820d9ce).

  <a id="reading-method-capi_191f5700a820d9ce"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)
