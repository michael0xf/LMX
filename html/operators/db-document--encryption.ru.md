# Шифрование и управление ключами

Шифрование и управление ключами — библиотека MongoDB C Driver.

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `db.document`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| MongoDB C Driver | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L922) | Построение BSON-документов и клиентский API MongoDB. |

<a id="purpose-encryption"></a>
## Шифрование и управление ключами

Для шифрования на стороне клиента задают хранилище ключей, поставщиков KMS и правила обработки полей. Автоматическое шифрование подключают к клиенту; явное выполняют через отдельный объект шифрования.

### Ключи и хранилище ключей

| Аргументы | Назначение и использование |
| --- | --- |
| `client_encryption`, `coll`, `db`, `client`, `pool` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error`, `result`, `reply` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `opts`, `expiration` | Параметры запроса удостоверений, токен и его срок действия. Audience/resource выбирает сервис, для которого запрашивается токен. |
| `keyid`, `keyaltname`, `key_doc`, `kms_providers`, `keyaltnames`, `keyaltnames_count`, `masterkey`, `master_key` | Идентификатор/альтернативные имена ключа и настройки KMS. Массив имён сопровождается числом элементов; keyvault_client обращается к хранилищу ключей. |

- [`db.document\mongoc_auto_encryption_opts_set_key_expiration`](../../docs/core_catalog/bindings/db.lm2#L3130)

  **Форма вызова [`mongoc_auto_encryption_opts_set_key_expiration`](../../docs/core_catalog/bindings/db.lm2#L3130):**

  ```lm2
  db.document\mongo_c_driver\mongoc_auto_encryption_opts_set_key_expiration(input_opts input_expiration)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-142)

  Источник: [mongoc-client-side-encryption.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-85) · [LMX adapter: db.lm2:3124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3124)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1409c88f9d6255ac).

  <a id="reading-method-capi_1409c88f9d6255ac"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_auto_encryption_opts_set_keyvault_client`](../../docs/core_catalog/bindings/db.lm2#L3119)

  **Форма вызова [`mongoc_auto_encryption_opts_set_keyvault_client`](../../docs/core_catalog/bindings/db.lm2#L3119):**

  ```lm2
  db.document\mongo_c_driver\mongoc_auto_encryption_opts_set_keyvault_client(input_opts input_client)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-92)

  Источник: [mongoc-client-side-encryption.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-70) · [LMX adapter: db.lm2:3112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3112) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [LMX adapter: db.lm2:3112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3112)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_961dbe1ea7e9725f).

  <a id="reading-method-capi_961dbe1ea7e9725f"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_auto_encryption_opts_set_keyvault_client_pool`](../../docs/core_catalog/bindings/db.lm2#L3107)

  **Форма вызова [`mongoc_auto_encryption_opts_set_keyvault_client_pool`](../../docs/core_catalog/bindings/db.lm2#L3107):**

  ```lm2
  db.document\mongo_c_driver\mongoc_auto_encryption_opts_set_keyvault_client_pool(input_opts input_pool)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-102)

  Источник: [mongoc-client-side-encryption.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-73) · [LMX adapter: db.lm2:3100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3100)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_587b0c93755fec0a).

  <a id="reading-method-capi_587b0c93755fec0a"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_auto_encryption_opts_set_keyvault_namespace`](../../docs/core_catalog/bindings/db.lm2#L3003)

  **Форма вызова [`mongoc_auto_encryption_opts_set_keyvault_namespace`](../../docs/core_catalog/bindings/db.lm2#L3003):**

  ```lm2
  db.document\mongo_c_driver\mongoc_auto_encryption_opts_set_keyvault_namespace(input_opts input_db input_coll)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-112)

  Источник: [mongoc-client-side-encryption.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-77) · [LMX adapter: db.lm2:2996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2996)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c6138b95582fe70d).

  <a id="reading-method-capi_c6138b95582fe70d"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_auto_encryption_opts_set_kms_providers`](../../docs/core_catalog/bindings/db.lm2#L3073)

  **Форма вызова [`mongoc_auto_encryption_opts_set_kms_providers`](../../docs/core_catalog/bindings/db.lm2#L3073):**

  ```lm2
  db.document\mongo_c_driver\mongoc_auto_encryption_opts_set_kms_providers(input_opts input_kms_providers)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-128)

  Источник: [mongoc-client-side-encryption.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-82) · [LMX adapter: db.lm2:3066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3066) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:3066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3066)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_195432f3f872c0de).

  <a id="reading-method-capi_195432f3f872c0de"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_add_key_alt_name`](../../docs/core_catalog/bindings/db.lm2#L4463)

  **Форма вызова [`mongoc_client_encryption_add_key_alt_name`](../../docs/core_catalog/bindings/db.lm2#L4463):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_add_key_alt_name(input_client_encryption input_keyid input_keyaltname input_key_doc input_error)
  ```

  **Реализация C — варианты исходников:** [mongoc-client-side-encryption.c:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1249) · [mongoc-client-side-encryption.c:2873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-2873)

  Источник: [mongoc-client-side-encryption.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-277) · [LMX adapter: db.lm2:4447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4447) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [LMX adapter: db.lm2:4447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4447)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_89f6a3a7bd4a8d16).

  <a id="reading-method-capi_89f6a3a7bd4a8d16"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_create_datakey`](../../docs/core_catalog/bindings/db.lm2#L4383)

  **Форма вызова [`mongoc_client_encryption_create_datakey`](../../docs/core_catalog/bindings/db.lm2#L4383):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_create_datakey(input_client_encryption input_kms_provider input_opts input_keyid input_error)
  ```

  **Реализация C — варианты исходников:** [mongoc-client-side-encryption.c:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1171) · [mongoc-client-side-encryption.c:2538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-2538)

  Источник: [mongoc-client-side-encryption.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-179) · [LMX adapter: db.lm2:4367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4367) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [LMX adapter: db.lm2:4367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4367)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_81c37c6594466009).

  <a id="reading-method-capi_81c37c6594466009"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_datakey_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10796)

  **Форма вызова [`mongoc_client_encryption_datakey_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10796):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_datakey_opts_destroy(input_opts)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-372)

  Источник: [mongoc-client-side-encryption.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-388) · [LMX adapter: db.lm2:10791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10791)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a087a2f77bbb17eb).

  <a id="reading-method-capi_a087a2f77bbb17eb"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_datakey_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8236)

  **Форма вызова [`mongoc_client_encryption_datakey_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8236):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_datakey_opts_new()
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-353)

  Источник: [mongoc-client-side-encryption.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-385) · [LMX adapter: db.lm2:8231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8231)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b047cf00d16d1f0b).

  <a id="reading-method-capi_b047cf00d16d1f0b"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_datakey_opts_set_keyaltnames`](../../docs/core_catalog/bindings/db.lm2#L3962)

  **Форма вызова [`mongoc_client_encryption_datakey_opts_set_keyaltnames`](../../docs/core_catalog/bindings/db.lm2#L3962):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_datakey_opts_set_keyaltnames(input_opts input_keyaltnames input_keyaltnames_count)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-400)

  Источник: [mongoc-client-side-encryption.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-395) · [LMX adapter: db.lm2:3953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3953)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_13612d2b27e8b929).

  <a id="reading-method-capi_13612d2b27e8b929"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_datakey_opts_set_keymaterial`](../../docs/core_catalog/bindings/db.lm2#L3935)

  **Форма вызова [`mongoc_client_encryption_datakey_opts_set_keymaterial`](../../docs/core_catalog/bindings/db.lm2#L3935):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_datakey_opts_set_keymaterial(input_opts input_data input_len)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-422)

  Источник: [mongoc-client-side-encryption.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-400) · [LMX adapter: db.lm2:3926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3926)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_244fe358a2e3b241).

  <a id="reading-method-capi_244fe358a2e3b241"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_datakey_opts_set_masterkey`](../../docs/core_catalog/bindings/db.lm2#L3948)

  **Форма вызова [`mongoc_client_encryption_datakey_opts_set_masterkey`](../../docs/core_catalog/bindings/db.lm2#L3948):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_datakey_opts_set_masterkey(input_opts input_masterkey)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-386)

  Источник: [mongoc-client-side-encryption.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-391) · [LMX adapter: db.lm2:3940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3940) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:3940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3940)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bb5e4a745e5dd9c9).

  <a id="reading-method-capi_bb5e4a745e5dd9c9"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_delete_key`](../../docs/core_catalog/bindings/db.lm2#L4531)

  **Форма вызова [`mongoc_client_encryption_delete_key`](../../docs/core_catalog/bindings/db.lm2#L4531):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_delete_key(input_client_encryption input_keyid input_reply input_error)
  ```

  **Реализация C — варианты исходников:** [mongoc-client-side-encryption.c:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1208) · [mongoc-client-side-encryption.c:2775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-2775)

  Источник: [mongoc-client-side-encryption.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-194) · [LMX adapter: db.lm2:4517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4517) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [LMX adapter: db.lm2:4517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4517)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_369660d8f823e420).

  <a id="reading-method-capi_369660d8f823e420"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_opts_set_keyaltname`](../../docs/core_catalog/bindings/db.lm2#L3985)

  **Форма вызова [`mongoc_client_encryption_encrypt_opts_set_keyaltname`](../../docs/core_catalog/bindings/db.lm2#L3985):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_opts_set_keyaltname(input_opts input_keyaltname)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-865)

  Источник: [mongoc-client-side-encryption.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-327) · [LMX adapter: db.lm2:3978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3978)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d40e60c4a2dc679e).

  <a id="reading-method-capi_d40e60c4a2dc679e"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_opts_set_keyid`](../../docs/core_catalog/bindings/db.lm2#L4021)

  **Форма вызова [`mongoc_client_encryption_encrypt_opts_set_keyid`](../../docs/core_catalog/bindings/db.lm2#L4021):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_opts_set_keyid(input_opts input_keyid)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-851)

  Источник: [mongoc-client-side-encryption.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-323) · [LMX adapter: db.lm2:4013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4013) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-263) · [LMX adapter: db.lm2:4013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4013)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_848db7bd5989af38).

  <a id="reading-method-capi_848db7bd5989af38"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_get_key`](../../docs/core_catalog/bindings/db.lm2#L4513)

  **Форма вызова [`mongoc_client_encryption_get_key`](../../docs/core_catalog/bindings/db.lm2#L4513):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_get_key(input_client_encryption input_keyid input_key_doc input_error)
  ```

  **Реализация C — варианты исходников:** [mongoc-client-side-encryption.c:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1223) · [mongoc-client-side-encryption.c:2805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-2805)

  Источник: [mongoc-client-side-encryption.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-200) · [LMX adapter: db.lm2:4499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4499) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [LMX adapter: db.lm2:4499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4499)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_db1fb21e5ba4d564).

  <a id="reading-method-capi_db1fb21e5ba4d564"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_get_key_by_alt_name`](../../docs/core_catalog/bindings/db.lm2#L4362)

  **Форма вызова [`mongoc_client_encryption_get_key_by_alt_name`](../../docs/core_catalog/bindings/db.lm2#L4362):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_get_key_by_alt_name(input_client_encryption input_keyaltname input_key_doc input_error)
  ```

  <a id="worked-capi_ac4f5d7492f5078f"></a>
  **Пример на LMX · `mongoc_client_encryption_get_key_by_alt_name`**

  Сохраним ответ `mongoc_client_encryption_get_key_by_alt_name` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool db.document\mongo_c_driver\mongoc_client_encryption_get_key_by_alt_name(client_encryption keyaltname key_doc givenError)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C — варианты исходников:** [mongoc-client-side-encryption.c:1283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1283) · [mongoc-client-side-encryption.c:3040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-3040)

  Источник: [mongoc-client-side-encryption.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-291) · [LMX adapter: db.lm2:4349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4349) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [LMX adapter: db.lm2:4349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4349)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ac4f5d7492f5078f).

  <a id="reading-method-capi_ac4f5d7492f5078f"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_get_keys`](../../docs/core_catalog/bindings/db.lm2#L4396)

  **Форма вызова [`mongoc_client_encryption_get_keys`](../../docs/core_catalog/bindings/db.lm2#L4396):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_get_keys(input_client_encryption input_error)
  ```

  **Реализация C — варианты исходников:** [mongoc-client-side-encryption.c:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1238) · [mongoc-client-side-encryption.c:2851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-2851)

  Источник: [mongoc-client-side-encryption.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-274) · [LMX adapter: db.lm2:4388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4388) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [LMX adapter: db.lm2:4388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4388)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cafcb61f2ebaa27b).

  <a id="reading-method-capi_cafcb61f2ebaa27b"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_opts_set_key_expiration`](../../docs/core_catalog/bindings/db.lm2#L4344)

  **Форма вызова [`mongoc_client_encryption_opts_set_key_expiration`](../../docs/core_catalog/bindings/db.lm2#L4344):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_opts_set_key_expiration(input_opts input_cache_expiration_ms)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-333)

  Источник: [mongoc-client-side-encryption.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-159) · [LMX adapter: db.lm2:4337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4337)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_787a5835aaa05514).

  <a id="reading-method-capi_787a5835aaa05514"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_opts_set_keyvault_client`](../../docs/core_catalog/bindings/db.lm2#L4332)

  **Форма вызова [`mongoc_client_encryption_opts_set_keyvault_client`](../../docs/core_catalog/bindings/db.lm2#L4332):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_opts_set_keyvault_client(input_opts input_keyvault_client)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-274)

  Источник: [mongoc-client-side-encryption.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-139) · [LMX adapter: db.lm2:4325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4325) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [LMX adapter: db.lm2:4325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4325)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7acce6531fff7fbf).

  <a id="reading-method-capi_7acce6531fff7fbf"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_opts_set_keyvault_namespace`](../../docs/core_catalog/bindings/db.lm2#L4270)

  **Форма вызова [`mongoc_client_encryption_opts_set_keyvault_namespace`](../../docs/core_catalog/bindings/db.lm2#L4270):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_opts_set_keyvault_namespace(input_opts input_db input_coll)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-284)

  Источник: [mongoc-client-side-encryption.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-143) · [LMX adapter: db.lm2:4263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4263)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7d04b603b5aac462).

  <a id="reading-method-capi_7d04b603b5aac462"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_opts_set_kms_providers`](../../docs/core_catalog/bindings/db.lm2#L4309)

  **Форма вызова [`mongoc_client_encryption_opts_set_kms_providers`](../../docs/core_catalog/bindings/db.lm2#L4309):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_opts_set_kms_providers(input_opts input_kms_providers)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-300)

  Источник: [mongoc-client-side-encryption.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-148) · [LMX adapter: db.lm2:4302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4302) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:4302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4302)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bd61c36e9c6f2498).

  <a id="reading-method-capi_bd61c36e9c6f2498"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_remove_key_alt_name`](../../docs/core_catalog/bindings/db.lm2#L4475)

  **Форма вызова [`mongoc_client_encryption_remove_key_alt_name`](../../docs/core_catalog/bindings/db.lm2#L4475):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_remove_key_alt_name(input_client_encryption input_keyid input_keyaltname input_key_doc input_error)
  ```

  **Реализация C — варианты исходников:** [mongoc-client-side-encryption.c:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1266) · [mongoc-client-side-encryption.c:2944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-2944)

  Источник: [mongoc-client-side-encryption.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-284) · [LMX adapter: db.lm2:4447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4447) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [LMX adapter: db.lm2:4447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4447)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ec15f53774f13d28).

  <a id="reading-method-capi_ec15f53774f13d28"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_rewrap_many_datakey`](../../docs/core_catalog/bindings/db.lm2#L4420)

  **Форма вызова [`mongoc_client_encryption_rewrap_many_datakey`](../../docs/core_catalog/bindings/db.lm2#L4420):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_rewrap_many_datakey(input_client_encryption input_filter input_provider input_master_key input_result input_error)
  ```

  **Реализация C — варианты исходников:** [mongoc-client-side-encryption.c:1190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1190) · [mongoc-client-side-encryption.c:2616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-2616)

  Источник: [mongoc-client-side-encryption.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-186) · [LMX adapter: db.lm2:4401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4401) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [LMX adapter: db.lm2:4401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4401)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_300cce4d397775ee).

  <a id="reading-method-capi_300cce4d397775ee"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_rewrap_many_datakey_result_destroy`](../../docs/core_catalog/bindings/db.lm2#L10882)

  **Форма вызова [`mongoc_client_encryption_rewrap_many_datakey_result_destroy`](../../docs/core_catalog/bindings/db.lm2#L10882):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_rewrap_many_datakey_result_destroy(input_result)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1076)

  Источник: [mongoc-client-side-encryption.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-165) · [LMX adapter: db.lm2:10877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10877)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f6a439bf52cf5041).

  <a id="reading-method-capi_f6a439bf52cf5041"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_rewrap_many_datakey_result_get_bulk_write_result`](../../docs/core_catalog/bindings/db.lm2#L10873)

  **Форма вызова [`mongoc_client_encryption_rewrap_many_datakey_result_get_bulk_write_result`](../../docs/core_catalog/bindings/db.lm2#L10873):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_rewrap_many_datakey_result_get_bulk_write_result(input_result)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1088)

  Источник: [mongoc-client-side-encryption.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-169) · [LMX adapter: db.lm2:10867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10867)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e0945f1caa7d4eab).

  <a id="reading-method-capi_e0945f1caa7d4eab"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_rewrap_many_datakey_result_new`](../../docs/core_catalog/bindings/db.lm2#L8304)

  **Форма вызова [`mongoc_client_encryption_rewrap_many_datakey_result_new`](../../docs/core_catalog/bindings/db.lm2#L8304):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_rewrap_many_datakey_result_new()
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1065)

  Источник: [mongoc-client-side-encryption.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-162) · [LMX adapter: db.lm2:8299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8299)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_628eed20f3dd381a).

  <a id="reading-method-capi_628eed20f3dd381a"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

### Автоматическое шифрование полей

| Аргументы | Назначение и использование |
| --- | --- |
| `client`, `pool`, `database`, `enc` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `opts` | Параметры запроса удостоверений, токен и его срок действия. Audience/resource выбирает сервис, для которого запрашивается токен. |
| `kms_provider` | Идентификатор/альтернативные имена ключа и настройки KMS. Массив имён сопровождается числом элементов; keyvault_client обращается к хранилищу ключей. |
| `schema_map`, `encrypted_fields_map`, `tls_opts`, `extra`, `in_options`, `opt_out_options`, `bypass_auto_encryption`, `bypass_query_analysis` | Схемы защищаемых полей, параметры TLS и дополнительные настройки. bypass-флаги выбирают участие автоматического шифрования и анализа запросов. |

- [`db.document\mongoc_auto_encryption_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10665)

  **Форма вызова [`mongoc_auto_encryption_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10665):**

  ```lm2
  db.document\mongo_c_driver\mongoc_auto_encryption_opts_destroy(input_opts)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-76)

  Источник: [mongoc-client-side-encryption.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-67) · [LMX adapter: db.lm2:10661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10661)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_57902e4af9a09ae3).

  <a id="reading-method-capi_57902e4af9a09ae3"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_auto_encryption_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8164)

  **Форма вызова [`mongoc_auto_encryption_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8164):**

  ```lm2
  db.document\mongo_c_driver\mongoc_auto_encryption_opts_new()
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-70)

  Источник: [mongoc-client-side-encryption.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-64) · [LMX adapter: db.lm2:8159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8159)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_38ce1b9eb161e600).

  <a id="reading-method-capi_38ce1b9eb161e600"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_auto_encryption_opts_set_bypass_auto_encryption`](../../docs/core_catalog/bindings/db.lm2#L3029)

  **Форма вызова [`mongoc_auto_encryption_opts_set_bypass_auto_encryption`](../../docs/core_catalog/bindings/db.lm2#L3029):**

  ```lm2
  db.document\mongo_c_driver\mongoc_auto_encryption_opts_set_bypass_auto_encryption(input_opts input_bypass_auto_encryption)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-201)

  Источник: [mongoc-client-side-encryption.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-98) · [LMX adapter: db.lm2:3022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3022)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_526830772e70aa55).

  <a id="reading-method-capi_526830772e70aa55"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_auto_encryption_opts_set_bypass_query_analysis`](../../docs/core_catalog/bindings/db.lm2#L3039)

  **Форма вызова [`mongoc_auto_encryption_opts_set_bypass_query_analysis`](../../docs/core_catalog/bindings/db.lm2#L3039):**

  ```lm2
  db.document\mongo_c_driver\mongoc_auto_encryption_opts_set_bypass_query_analysis(input_opts input_bypass_query_analysis)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-210)

  Источник: [mongoc-client-side-encryption.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-102) · [LMX adapter: db.lm2:3033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3033)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b17dcb16b04725d7).

  <a id="reading-method-capi_b17dcb16b04725d7"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_auto_encryption_opts_set_encrypted_fields_map`](../../docs/core_catalog/bindings/db.lm2#L3051)

  **Форма вызова [`mongoc_auto_encryption_opts_set_encrypted_fields_map`](../../docs/core_catalog/bindings/db.lm2#L3051):**

  ```lm2
  db.document\mongo_c_driver\mongoc_auto_encryption_opts_set_encrypted_fields_map(input_opts input_encrypted_fields_map)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-187)

  Источник: [mongoc-client-side-encryption.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-94) · [LMX adapter: db.lm2:3044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3044) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:3044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3044)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d6a1da96a01eee6d).

  <a id="reading-method-capi_d6a1da96a01eee6d"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_auto_encryption_opts_set_extra`](../../docs/core_catalog/bindings/db.lm2#L3062)

  **Форма вызова [`mongoc_auto_encryption_opts_set_extra`](../../docs/core_catalog/bindings/db.lm2#L3062):**

  ```lm2
  db.document\mongo_c_driver\mongoc_auto_encryption_opts_set_extra(input_opts input_extra)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-219)

  Источник: [mongoc-client-side-encryption.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-105) · [LMX adapter: db.lm2:3055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3055) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:3055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3055)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_122b96452fa82c11).

  <a id="reading-method-capi_122b96452fa82c11"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_auto_encryption_opts_set_schema_map`](../../docs/core_catalog/bindings/db.lm2#L3084)

  **Форма вызова [`mongoc_auto_encryption_opts_set_schema_map`](../../docs/core_catalog/bindings/db.lm2#L3084):**

  ```lm2
  db.document\mongo_c_driver\mongoc_auto_encryption_opts_set_schema_map(input_opts input_schema_map)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-173)

  Источник: [mongoc-client-side-encryption.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-91) · [LMX adapter: db.lm2:3077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3077) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:3077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3077)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_28016dffcafafe9f).

  <a id="reading-method-capi_28016dffcafafe9f"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_auto_encryption_opts_set_tls_opts`](../../docs/core_catalog/bindings/db.lm2#L3095)

  **Форма вызова [`mongoc_auto_encryption_opts_set_tls_opts`](../../docs/core_catalog/bindings/db.lm2#L3095):**

  ```lm2
  db.document\mongo_c_driver\mongoc_auto_encryption_opts_set_tls_opts(input_opts input_tls_opts)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-163)

  Источник: [mongoc-client-side-encryption.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-88) · [LMX adapter: db.lm2:3088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3088) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:3088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3088)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_81af3e43f0e77ef4).

  <a id="reading-method-capi_81af3e43f0e77ef4"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_enable_auto_encryption`](../../docs/core_catalog/bindings/db.lm2#L5310)

  **Форма вызова [`mongoc_client_enable_auto_encryption`](../../docs/core_catalog/bindings/db.lm2#L5310):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_enable_auto_encryption(input_client input_opts input_error)
  ```

  <a id="worked-capi_6b595e79514f96e3"></a>
  **Пример на LMX · `mongoc_client_enable_auto_encryption`**

  Сохраним ответ `mongoc_client_enable_auto_encryption` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool db.document\mongo_c_driver\mongoc_client_enable_auto_encryption(client opts givenError)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [mongoc-client.c:2721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2721)

  Источник: [mongoc-client.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-268) · [LMX adapter: db.lm2:5299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5299) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [LMX adapter: db.lm2:5299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5299)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6b595e79514f96e3).

  <a id="reading-method-capi_6b595e79514f96e3"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_create_encrypted_collection`](../../docs/core_catalog/bindings/db.lm2#L4582)

  **Форма вызова [`mongoc_client_encryption_create_encrypted_collection`](../../docs/core_catalog/bindings/db.lm2#L4582):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_create_encrypted_collection(input_enc input_database input_name input_in_options input_opt_out_options input_kms_provider input_opt_masterkey input_error)
  ```

  **Реализация C — варианты исходников:** [mongoc-client-side-encryption.c:1374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1374) · [mongoc-client-side-encryption.c:3263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-3263)

  Источник: [mongoc-client-side-encryption.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-408) · [LMX adapter: db.lm2:4558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4558) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=ru#line-36) · [LMX adapter: db.lm2:4558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4558)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0ef973e4ae26f1a6).

  <a id="reading-method-capi_0ef973e4ae26f1a6"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_pool_enable_auto_encryption`](../../docs/core_catalog/bindings/db.lm2#L4702)

  **Форма вызова [`mongoc_client_pool_enable_auto_encryption`](../../docs/core_catalog/bindings/db.lm2#L4702):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_pool_enable_auto_encryption(input_pool input_opts input_error)
  ```

  **Реализация C:** [mongoc-client-pool.c:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=ru#line-658)

  Источник: [mongoc-client-pool.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=ru#line-77) · [LMX adapter: db.lm2:4692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4692) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [LMX adapter: db.lm2:4692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4692)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d667c6e60fad2773).

  <a id="reading-method-capi_d667c6e60fad2773"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

### Явное шифрование и расшифровка

| Аргументы | Назначение и использование |
| --- | --- |
| `client_encryption` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `opts` | Параметры запроса удостоверений, токен и его срок действия. Audience/resource выбирает сервис, для которого запрашивается токен. |
| `value`, `ciphertext`, `expr`, `expr_out`, `algorithm`, `query_type`, `contention_factor` | Открытое значение, шифротекст или выражение запроса. Выбранные algorithm/query_type задают способ шифрования; expr_out принимает преобразованное выражение. |
| `range_opts`, `str_min_query_length`, `str_max_query_length`, `case_sensitive`, `diacritic_sensitive`, `str_max_length`, `text_opts`, `string_opts` | Параметры диапазона или поиска по строке: границы, точность, разреженность и допустимые длины. Флаги регистра и диакритики задают сравнение строк. |

- [`db.document\mongoc_client_encryption_decrypt`](../../docs/core_catalog/bindings/db.lm2#L4494)

  **Форма вызова [`mongoc_client_encryption_decrypt`](../../docs/core_catalog/bindings/db.lm2#L4494):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_decrypt(input_client_encryption input_ciphertext input_value input_error)
  ```

  **Реализация C — варианты исходников:** [mongoc-client-side-encryption.c:1350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1350) · [mongoc-client-side-encryption.c:3191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-3191)

  Источник: [mongoc-client-side-encryption.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-311) · [LMX adapter: db.lm2:4480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4480) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-263) · [LMX adapter: db.lm2:4480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4480)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8e4f5729326cd704).

  <a id="reading-method-capi_8e4f5729326cd704"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt`](../../docs/core_catalog/bindings/db.lm2#L4553)

  **Форма вызова [`mongoc_client_encryption_encrypt`](../../docs/core_catalog/bindings/db.lm2#L4553):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt(input_client_encryption input_value input_opts input_ciphertext input_error)
  ```

  **Реализация C — варианты исходников:** [mongoc-client-side-encryption.c:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1314) · [mongoc-client-side-encryption.c:3081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-3081)

  Источник: [mongoc-client-side-encryption.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-297) · [LMX adapter: db.lm2:4536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4536) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-263) · [LMX adapter: db.lm2:4536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4536)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_14a55b1d8a1b7552).

  <a id="reading-method-capi_14a55b1d8a1b7552"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_expression`](../../docs/core_catalog/bindings/db.lm2#L4442)

  **Форма вызова [`mongoc_client_encryption_encrypt_expression`](../../docs/core_catalog/bindings/db.lm2#L4442):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_expression(input_client_encryption input_expr input_opts input_expr_out input_error)
  ```

  **Реализация C — варианты исходников:** [mongoc-client-side-encryption.c:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1332) · [mongoc-client-side-encryption.c:3143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-3143)

  Источник: [mongoc-client-side-encryption.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-304) · [LMX adapter: db.lm2:4425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4425) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [LMX adapter: db.lm2:4425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4425)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_23ff1868c13bf948).

  <a id="reading-method-capi_23ff1868c13bf948"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10806)

  **Форма вызова [`mongoc_client_encryption_encrypt_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10806):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_opts_destroy(input_opts)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-836)

  Источник: [mongoc-client-side-encryption.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-320) · [LMX adapter: db.lm2:10801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10801)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e09c60fa00e05013).

  <a id="reading-method-capi_e09c60fa00e05013"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8244)

  **Форма вызова [`mongoc_client_encryption_encrypt_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8244):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_opts_new()
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-513)

  Источник: [mongoc-client-side-encryption.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-317) · [LMX adapter: db.lm2:8239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8239)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2114bb912794b0ef).

  <a id="reading-method-capi_2114bb912794b0ef"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_opts_set_algorithm`](../../docs/core_catalog/bindings/db.lm2#L3974)

  **Форма вызова [`mongoc_client_encryption_encrypt_opts_set_algorithm`](../../docs/core_catalog/bindings/db.lm2#L3974):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_opts_set_algorithm(input_opts input_algorithm)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-877)

  Источник: [mongoc-client-side-encryption.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-331) · [LMX adapter: db.lm2:3967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3967)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fe4aa57bacc46a40).

  <a id="reading-method-capi_fe4aa57bacc46a40"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_opts_set_contention_factor`](../../docs/core_catalog/bindings/db.lm2#L4008)

  **Форма вызова [`mongoc_client_encryption_encrypt_opts_set_contention_factor`](../../docs/core_catalog/bindings/db.lm2#L4008):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_opts_set_contention_factor(input_opts input_contention_factor)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-889)

  Источник: [mongoc-client-side-encryption.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-335) · [LMX adapter: db.lm2:4001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4001)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_424c08e09d1ba476).

  <a id="reading-method-capi_424c08e09d1ba476"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_opts_set_query_type`](../../docs/core_catalog/bindings/db.lm2#L3996)

  **Форма вызова [`mongoc_client_encryption_encrypt_opts_set_query_type`](../../docs/core_catalog/bindings/db.lm2#L3996):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_opts_set_query_type(input_opts input_query_type)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-900)

  Источник: [mongoc-client-side-encryption.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-351) · [LMX adapter: db.lm2:3989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3989)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bd92fbe6d1d6d107).

  <a id="reading-method-capi_bd92fbe6d1d6d107"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_opts_set_range_opts`](../../docs/core_catalog/bindings/db.lm2#L4049)

  **Форма вызова [`mongoc_client_encryption_encrypt_opts_set_range_opts`](../../docs/core_catalog/bindings/db.lm2#L4049):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_opts_set_range_opts(input_opts input_range_opts)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-998)

  Источник: [mongoc-client-side-encryption.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-381) · [LMX adapter: db.lm2:4041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4041)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_270e15b32785a199).

  <a id="reading-method-capi_270e15b32785a199"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_opts_set_string_opts`](../../docs/core_catalog/bindings/db.lm2#L4036)

  -------------------------------------------------------------------------- Параметры string явного шифрования --------------------------------------------------------------------------

  **Форма вызова [`mongoc_client_encryption_encrypt_opts_set_string_opts`](../../docs/core_catalog/bindings/db.lm2#L4036):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_opts_set_string_opts(input_opts input_string_opts)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1016)

  Источник: [mongoc-client-side-encryption.c:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1011) · [mongoc-client-side-encryption.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-339) · [LMX adapter: db.lm2:4026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4026)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9f87e0573f075002).

  <a id="reading-method-capi_9f87e0573f075002"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_opts_set_text_opts`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_45f9ca57cc1b7e00)

  **Форма вызова `mongoc_client_encryption_encrypt_opts_set_text_opts`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-799)

  Источник: [mongoc-client-side-encryption.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-497) · [Описание LMX: databases_mongo_c_driver.lmx:1800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1800)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_45f9ca57cc1b7e00).

  <a id="reading-method-capi_45f9ca57cc1b7e00"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_range_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10816)

  **Форма вызова [`mongoc_client_encryption_encrypt_range_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10816):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_range_opts_destroy(input_range_opts)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-820)

  Источник: [mongoc-client-side-encryption.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-358) · [LMX adapter: db.lm2:10811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10811)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_12f83b732303edb6).

  <a id="reading-method-capi_12f83b732303edb6"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_range_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8254)

  -------------------------------------------------------------------------- Параметры диапазона явного шифрования --------------------------------------------------------------------------

  **Форма вызова [`mongoc_client_encryption_encrypt_range_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8254):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_range_opts_new()
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-915)

  Источник: [mongoc-client-side-encryption.c:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-910) · [mongoc-client-side-encryption.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-355) · [LMX adapter: db.lm2:8247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8247)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_35113da66c0f1d7f).

  <a id="reading-method-capi_35113da66c0f1d7f"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_range_opts_set_max`](../../docs/core_catalog/bindings/db.lm2#L4097)

  **Форма вызова [`mongoc_client_encryption_encrypt_range_opts_set_max`](../../docs/core_catalog/bindings/db.lm2#L4097):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_range_opts_set_max(input_range_opts input_max)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-953)

  Источник: [mongoc-client-side-encryption.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-373) · [LMX adapter: db.lm2:4089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4089) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-263) · [LMX adapter: db.lm2:4089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4089)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1a3868e0ae432f85).

  <a id="reading-method-capi_1a3868e0ae432f85"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_range_opts_set_min`](../../docs/core_catalog/bindings/db.lm2#L4109)

  **Форма вызова [`mongoc_client_encryption_encrypt_range_opts_set_min`](../../docs/core_catalog/bindings/db.lm2#L4109):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_range_opts_set_min(input_range_opts input_min)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-939)

  Источник: [mongoc-client-side-encryption.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-369) · [LMX adapter: db.lm2:4101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4101) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-263) · [LMX adapter: db.lm2:4101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4101)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_178e0bf8fd87c108).

  <a id="reading-method-capi_178e0bf8fd87c108"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_range_opts_set_precision`](../../docs/core_catalog/bindings/db.lm2#L4061)

  **Форма вызова [`mongoc_client_encryption_encrypt_range_opts_set_precision`](../../docs/core_catalog/bindings/db.lm2#L4061):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_range_opts_set_precision(input_range_opts input_precision)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-967)

  Источник: [mongoc-client-side-encryption.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-377) · [LMX adapter: db.lm2:4054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4054)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e598db16bb396b53).

  <a id="reading-method-capi_e598db16bb396b53"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_range_opts_set_sparsity`](../../docs/core_catalog/bindings/db.lm2#L4084)

  **Форма вызова [`mongoc_client_encryption_encrypt_range_opts_set_sparsity`](../../docs/core_catalog/bindings/db.lm2#L4084):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_range_opts_set_sparsity(input_range_opts input_sparsity)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-930)

  Источник: [mongoc-client-side-encryption.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-365) · [LMX adapter: db.lm2:4077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4077)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6223ea201b5f86cd).

  <a id="reading-method-capi_6223ea201b5f86cd"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_range_opts_set_trim_factor`](../../docs/core_catalog/bindings/db.lm2#L4072)

  **Форма вызова [`mongoc_client_encryption_encrypt_range_opts_set_trim_factor`](../../docs/core_catalog/bindings/db.lm2#L4072):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_range_opts_set_trim_factor(input_range_opts input_trim_factor)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-921)

  Источник: [mongoc-client-side-encryption.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-361) · [LMX adapter: db.lm2:4065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4065)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0e867ae8490cfc3c).

  <a id="reading-method-capi_0e867ae8490cfc3c"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_string_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10826)

  **Форма вызова [`mongoc_client_encryption_encrypt_string_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10826):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_opts_destroy(input_topts)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-661)

  Источник: [mongoc-client-side-encryption.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-271) · [LMX adapter: db.lm2:10821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10821)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_536ddb4cf2d69f57).

  <a id="reading-method-capi_536ddb4cf2d69f57"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_string_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8262)

  **Форма вызова [`mongoc_client_encryption_encrypt_string_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8262):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_opts_new()
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-655)

  Источник: [mongoc-client-side-encryption.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-268) · [LMX adapter: db.lm2:8257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8257)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_694d086335d3724d).

  <a id="reading-method-capi_694d086335d3724d"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_string_opts_set_case_sensitive`](../../docs/core_catalog/bindings/db.lm2#L4121)

  **Форма вызова [`mongoc_client_encryption_encrypt_string_opts_set_case_sensitive`](../../docs/core_catalog/bindings/db.lm2#L4121):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_opts_set_case_sensitive(input_opts input_case_sensitive)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1039)

  Источник: [mongoc-client-side-encryption.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-343) · [LMX adapter: db.lm2:4114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4114)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3dbd93fd477d45bd).

  <a id="reading-method-capi_3dbd93fd477d45bd"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_string_opts_set_diacritic_sensitive`](../../docs/core_catalog/bindings/db.lm2#L4132)

  **Форма вызова [`mongoc_client_encryption_encrypt_string_opts_set_diacritic_sensitive`](../../docs/core_catalog/bindings/db.lm2#L4132):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_opts_set_diacritic_sensitive(input_opts input_diacritic_sensitive)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:1048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1048)

  Источник: [mongoc-client-side-encryption.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-347) · [LMX adapter: db.lm2:4125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4125)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_96f6e35751b28078).

  <a id="reading-method-capi_96f6e35751b28078"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_string_opts_set_prefix`](../../docs/core_catalog/bindings/db.lm2#L4159)

  Сеттеры для текстовых опций

  **Форма вызова [`mongoc_client_encryption_encrypt_string_opts_set_prefix`](../../docs/core_catalog/bindings/db.lm2#L4159):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_opts_set_prefix(input_opts input_popts)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-622)

  Источник: [mongoc-client-side-encryption.c:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-620) · [mongoc-client-side-encryption.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-253) · [LMX adapter: db.lm2:4150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4150)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e7536fed3737ae30).

  <a id="reading-method-capi_e7536fed3737ae30"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_string_opts_set_substring`](../../docs/core_catalog/bindings/db.lm2#L4172)

  **Форма вызова [`mongoc_client_encryption_encrypt_string_opts_set_substring`](../../docs/core_catalog/bindings/db.lm2#L4172):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_opts_set_substring(input_opts input_ssopts)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-644)

  Источник: [mongoc-client-side-encryption.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-263) · [LMX adapter: db.lm2:4164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4164)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_073f79e90119a034).

  <a id="reading-method-capi_073f79e90119a034"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_string_opts_set_suffix`](../../docs/core_catalog/bindings/db.lm2#L4145)

  **Форма вызова [`mongoc_client_encryption_encrypt_string_opts_set_suffix`](../../docs/core_catalog/bindings/db.lm2#L4145):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_opts_set_suffix(input_opts input_sopts)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-633)

  Источник: [mongoc-client-side-encryption.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-258) · [LMX adapter: db.lm2:4137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4137)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f277ce74cc300558).

  <a id="reading-method-capi_f277ce74cc300558"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_string_prefix_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10835)

  **Форма вызова [`mongoc_client_encryption_encrypt_string_prefix_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10835):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_prefix_opts_destroy(input_arg1)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-525)

  Источник: [mongoc-client-side-encryption.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-215) · [LMX adapter: db.lm2:10831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10831) · [mongoc-client-side-encryption.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-525)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f4a9ec5a3e229d70).

  <a id="reading-method-capi_f4a9ec5a3e229d70"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_string_prefix_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8270)

  **Форма вызова [`mongoc_client_encryption_encrypt_string_prefix_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8270):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_prefix_opts_new()
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-519)

  Источник: [mongoc-client-side-encryption.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-206) · [LMX adapter: db.lm2:8265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8265)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e6f5ab3bee2103c0).

  <a id="reading-method-capi_e6f5ab3bee2103c0"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_string_prefix_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/db.lm2#L4185)

  **Форма вызова [`mongoc_client_encryption_encrypt_string_prefix_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/db.lm2#L4185):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_prefix_opts_set_str_max_query_length(input_opts input_str_max_query_length)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-531)

  Источник: [mongoc-client-side-encryption.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-225) · [LMX adapter: db.lm2:4177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4177)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2877e6433ba87e24).

  <a id="reading-method-capi_2877e6433ba87e24"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_string_prefix_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/db.lm2#L4197)

  **Форма вызова [`mongoc_client_encryption_encrypt_string_prefix_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/db.lm2#L4197):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_prefix_opts_set_str_min_query_length(input_opts input_str_min_query_length)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-540)

  Источник: [mongoc-client-side-encryption.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-229) · [LMX adapter: db.lm2:4189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4189)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a578306c9d87546e).

  <a id="reading-method-capi_a578306c9d87546e"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_string_substring_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10844)

  **Форма вызова [`mongoc_client_encryption_encrypt_string_substring_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10844):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_substring_opts_destroy(input_arg1)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-587)

  Источник: [mongoc-client-side-encryption.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-221) · [LMX adapter: db.lm2:10840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10840) · [mongoc-client-side-encryption.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-587)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a5e26f763fe93182).

  <a id="reading-method-capi_a5e26f763fe93182"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_string_substring_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8279)

  Параметры подстроки

  **Форма вызова [`mongoc_client_encryption_encrypt_string_substring_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8279):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_substring_opts_new()
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-581)

  Источник: [mongoc-client-side-encryption.c:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-579) · [mongoc-client-side-encryption.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-212) · [LMX adapter: db.lm2:8273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8273)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_78baec25eaf81e06).

  <a id="reading-method-capi_78baec25eaf81e06"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_length`](../../docs/core_catalog/bindings/db.lm2#L4209)

  **Форма вызова [`mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_length`](../../docs/core_catalog/bindings/db.lm2#L4209):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_length(input_opts input_str_max_length)
  ```

  <a id="worked-capi_7bdbb52acfa6f9ea"></a>
  **Пример на LMX · `mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_length`**

  Вызовем `mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_length` только при изменении настроек.

  ```lm2
  if: settingsChanged
      db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_length(opts str_max_length)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  **Реализация C:** [mongoc-client-side-encryption.c:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-594)

  Источник: [mongoc-client-side-encryption.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-241) · [LMX adapter: db.lm2:4202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4202)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7bdbb52acfa6f9ea).

  <a id="reading-method-capi_7bdbb52acfa6f9ea"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/db.lm2#L4221)

  **Форма вызова [`mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/db.lm2#L4221):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_query_length(input_opts input_str_max_query_length)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-603)

  Источник: [mongoc-client-side-encryption.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-245) · [LMX adapter: db.lm2:4213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4213)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_31ac4dc325d06158).

  <a id="reading-method-capi_31ac4dc325d06158"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_string_substring_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/db.lm2#L4233)

  **Форма вызова [`mongoc_client_encryption_encrypt_string_substring_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/db.lm2#L4233):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_substring_opts_set_str_min_query_length(input_opts input_str_min_query_length)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-612)

  Источник: [mongoc-client-side-encryption.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-249) · [LMX adapter: db.lm2:4225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4225)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_42578e086de3c277).

  <a id="reading-method-capi_42578e086de3c277"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_string_suffix_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10853)

  **Форма вызова [`mongoc_client_encryption_encrypt_string_suffix_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10853):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_suffix_opts_destroy(input_arg1)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-556)

  Источник: [mongoc-client-side-encryption.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-218) · [LMX adapter: db.lm2:10849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10849) · [mongoc-client-side-encryption.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-556)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_aea404f04c36a769).

  <a id="reading-method-capi_aea404f04c36a769"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_string_suffix_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8288)

  Суффикс выбирает

  **Форма вызова [`mongoc_client_encryption_encrypt_string_suffix_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8288):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_suffix_opts_new()
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-550)

  Источник: [mongoc-client-side-encryption.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-548) · [mongoc-client-side-encryption.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-209) · [LMX adapter: db.lm2:8282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8282)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e1c58a9ea9913773).

  <a id="reading-method-capi_e1c58a9ea9913773"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_string_suffix_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/db.lm2#L4246)

  **Форма вызова [`mongoc_client_encryption_encrypt_string_suffix_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/db.lm2#L4246):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_suffix_opts_set_str_max_query_length(input_opts input_str_max_query_length)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-562)

  Источник: [mongoc-client-side-encryption.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-233) · [LMX adapter: db.lm2:4238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4238)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_14b492fc86bc67b1).

  <a id="reading-method-capi_14b492fc86bc67b1"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_string_suffix_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/db.lm2#L4258)

  **Форма вызова [`mongoc_client_encryption_encrypt_string_suffix_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/db.lm2#L4258):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_encrypt_string_suffix_opts_set_str_min_query_length(input_opts input_str_min_query_length)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-571)

  Источник: [mongoc-client-side-encryption.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-237) · [LMX adapter: db.lm2:4250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4250)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ebe543cce5242b13).

  <a id="reading-method-capi_ebe543cce5242b13"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_text_opts_destroy`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_251e5bf103bd9b61)

  **Форма вызова `mongoc_client_encryption_encrypt_text_opts_destroy`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-793)

  Источник: [mongoc-client-side-encryption.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-493) · [Описание LMX: databases_mongo_c_driver.lmx:1828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1828)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_251e5bf103bd9b61).

  <a id="reading-method-capi_251e5bf103bd9b61"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_text_opts_new`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5e4ea0c384a925ef)

  **Форма вызова `mongoc_client_encryption_encrypt_text_opts_new`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-787)

  Источник: [mongoc-client-side-encryption.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-489) · [Описание LMX: databases_mongo_c_driver.lmx:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1829)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5e4ea0c384a925ef).

  <a id="reading-method-capi_5e4ea0c384a925ef"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_text_opts_set_case_sensitive`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_79760b47de1ba220)

  **Форма вызова `mongoc_client_encryption_encrypt_text_opts_set_case_sensitive`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-806)

  Источник: [mongoc-client-side-encryption.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-502) · [Описание LMX: databases_mongo_c_driver.lmx:1830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1830)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_79760b47de1ba220).

  <a id="reading-method-capi_79760b47de1ba220"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_text_opts_set_diacritic_sensitive`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_eae5c74e339f711e)

  **Форма вызова `mongoc_client_encryption_encrypt_text_opts_set_diacritic_sensitive`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-813)

  Источник: [mongoc-client-side-encryption.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-506) · [Описание LMX: databases_mongo_c_driver.lmx:1831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1831)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_eae5c74e339f711e).

  <a id="reading-method-capi_eae5c74e339f711e"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_text_opts_set_prefix`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_150595cfb49429f9)

  **Форма вызова `mongoc_client_encryption_encrypt_text_opts_set_prefix`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-763)

  Источник: [mongoc-client-side-encryption.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-474) · [Описание LMX: databases_mongo_c_driver.lmx:1832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1832)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_150595cfb49429f9).

  <a id="reading-method-capi_150595cfb49429f9"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_text_opts_set_substring`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cbd8f0858b600a66)

  **Форма вызова `mongoc_client_encryption_encrypt_text_opts_set_substring`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-779)

  Источник: [mongoc-client-side-encryption.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-484) · [Описание LMX: databases_mongo_c_driver.lmx:1833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1833)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cbd8f0858b600a66).

  <a id="reading-method-capi_cbd8f0858b600a66"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_text_opts_set_suffix`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d127e8697c2502f6)

  **Форма вызова `mongoc_client_encryption_encrypt_text_opts_set_suffix`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-771)

  Источник: [mongoc-client-side-encryption.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-479) · [Описание LMX: databases_mongo_c_driver.lmx:1834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1834)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d127e8697c2502f6).

  <a id="reading-method-capi_d127e8697c2502f6"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_text_prefix_opts_destroy`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3bf729e5c15e0c97)

  **Форма вызова `mongoc_client_encryption_encrypt_text_prefix_opts_destroy`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-695)

  Источник: [mongoc-client-side-encryption.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-435) · [Описание LMX: databases_mongo_c_driver.lmx:1835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1835) · [mongoc-client-side-encryption.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-695)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3bf729e5c15e0c97).

  <a id="reading-method-capi_3bf729e5c15e0c97"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_text_prefix_opts_new`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_508eb32a2855d172)

  -------------------------------------------------------------------------- Устаревшие оболочки "text" API . Они пересылаются на эквиваленты "string". --------------------------------------------------------------------------

  **Форма вызова `mongoc_client_encryption_encrypt_text_prefix_opts_new`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-677)

  Источник: [mongoc-client-side-encryption.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-672) · [mongoc-client-side-encryption.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-423) · [Описание LMX: databases_mongo_c_driver.lmx:1836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1836)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_508eb32a2855d172).

  <a id="reading-method-capi_508eb32a2855d172"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_text_prefix_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0f4b67954e586ddc)

  **Форма вызова `mongoc_client_encryption_encrypt_text_prefix_opts_set_str_max_query_length`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-714)

  Источник: [mongoc-client-side-encryption.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-446) · [Описание LMX: databases_mongo_c_driver.lmx:1837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1837)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0f4b67954e586ddc).

  <a id="reading-method-capi_0f4b67954e586ddc"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_text_prefix_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1d9d0a9e8e69f56e)

  **Форма вызова `mongoc_client_encryption_encrypt_text_prefix_opts_set_str_min_query_length`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-721)

  Источник: [mongoc-client-side-encryption.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-450) · [Описание LMX: databases_mongo_c_driver.lmx:1838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1838)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1d9d0a9e8e69f56e).

  <a id="reading-method-capi_1d9d0a9e8e69f56e"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_text_substring_opts_destroy`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cde65274a181458c)

  **Форма вызова `mongoc_client_encryption_encrypt_text_substring_opts_destroy`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-707)

  Источник: [mongoc-client-side-encryption.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-442) · [Описание LMX: databases_mongo_c_driver.lmx:1839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1839) · [mongoc-client-side-encryption.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-707)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cde65274a181458c).

  <a id="reading-method-capi_cde65274a181458c"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_text_substring_opts_new`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0ed7cae4f41e5a59)

  **Форма вызова `mongoc_client_encryption_encrypt_text_substring_opts_new`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-689)

  Источник: [mongoc-client-side-encryption.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-431) · [Описание LMX: databases_mongo_c_driver.lmx:1840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1840)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0ed7cae4f41e5a59).

  <a id="reading-method-capi_0ed7cae4f41e5a59"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_text_substring_opts_set_str_max_length`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bcc5bc4ded5a6580)

  **Форма вызова `mongoc_client_encryption_encrypt_text_substring_opts_set_str_max_length`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-742)

  Источник: [mongoc-client-side-encryption.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-462) · [Описание LMX: databases_mongo_c_driver.lmx:1841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1841)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bcc5bc4ded5a6580).

  <a id="reading-method-capi_bcc5bc4ded5a6580"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_text_substring_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e6a84daecb1c7856)

  **Форма вызова `mongoc_client_encryption_encrypt_text_substring_opts_set_str_max_query_length`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-749)

  Источник: [mongoc-client-side-encryption.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-466) · [Описание LMX: databases_mongo_c_driver.lmx:1842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1842)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e6a84daecb1c7856).

  <a id="reading-method-capi_e6a84daecb1c7856"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_text_substring_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c92c65cf382c9a15)

  **Форма вызова `mongoc_client_encryption_encrypt_text_substring_opts_set_str_min_query_length`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-756)

  Источник: [mongoc-client-side-encryption.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-470) · [Описание LMX: databases_mongo_c_driver.lmx:1843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1843)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c92c65cf382c9a15).

  <a id="reading-method-capi_c92c65cf382c9a15"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_text_suffix_opts_destroy`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7a7fcb2b0fa79edb)

  **Форма вызова `mongoc_client_encryption_encrypt_text_suffix_opts_destroy`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-701)

  Источник: [mongoc-client-side-encryption.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-439) · [Описание LMX: databases_mongo_c_driver.lmx:1844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1844) · [mongoc-client-side-encryption.c:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-701)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7a7fcb2b0fa79edb).

  <a id="reading-method-capi_7a7fcb2b0fa79edb"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_text_suffix_opts_new`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_36e2bbbaee0a5e90)

  **Форма вызова `mongoc_client_encryption_encrypt_text_suffix_opts_new`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-683)

  Источник: [mongoc-client-side-encryption.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-427) · [Описание LMX: databases_mongo_c_driver.lmx:1845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1845)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_36e2bbbaee0a5e90).

  <a id="reading-method-capi_36e2bbbaee0a5e90"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_text_suffix_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_45838d6580c18da0)

  **Форма вызова `mongoc_client_encryption_encrypt_text_suffix_opts_set_str_max_query_length`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-728)

  Источник: [mongoc-client-side-encryption.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-454) · [Описание LMX: databases_mongo_c_driver.lmx:1846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1846)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_45838d6580c18da0).

  <a id="reading-method-capi_45838d6580c18da0"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_encrypt_text_suffix_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_669d38d6b9978504)

  **Форма вызова `mongoc_client_encryption_encrypt_text_suffix_opts_set_str_min_query_length`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-735)

  Источник: [mongoc-client-side-encryption.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-458) · [Описание LMX: databases_mongo_c_driver.lmx:1847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1847)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_669d38d6b9978504).

  <a id="reading-method-capi_669d38d6b9978504"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

### Контекст и параметры шифрования

| Аргументы | Назначение и использование |
| --- | --- |
| `client`, `client_encryption`, `enc` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `opts` | Параметры запроса удостоверений, токен и его срок действия. Audience/resource выбирает сервис, для которого запрашивается токен. |
| `tls_opts` | Схемы защищаемых полей, параметры TLS и дополнительные настройки. bypass-флаги выбирают участие автоматического шифрования и анализа запросов. |

- [`db.document\mongoc_client_encryption_destroy`](../../docs/core_catalog/bindings/db.lm2#L10891)

  **Форма вызова [`mongoc_client_encryption_destroy`](../../docs/core_catalog/bindings/db.lm2#L10891):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_destroy(input_client_encryption)
  ```

  **Реализация C — варианты исходников:** [mongoc-client-side-encryption.c:1308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1308) · [mongoc-client-side-encryption.c:2511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-2511)

  Источник: [mongoc-client-side-encryption.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-176) · [LMX adapter: db.lm2:10887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10887)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b083bd735cac30f7).

  <a id="reading-method-capi_b083bd735cac30f7"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_get_crypt_shared_version`](../../docs/core_catalog/bindings/db.lm2#L10901)

  **Форма вызова [`mongoc_client_encryption_get_crypt_shared_version`](../../docs/core_catalog/bindings/db.lm2#L10901):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_get_crypt_shared_version(input_enc)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:3472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-3472)

  Источник: [mongoc-client-side-encryption.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-405) · [LMX adapter: db.lm2:10896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10896)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_42695f2b3c0c8887).

  <a id="reading-method-capi_42695f2b3c0c8887"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_new`](../../docs/core_catalog/bindings/db.lm2#L4297)

  **Форма вызова [`mongoc_client_encryption_new`](../../docs/core_catalog/bindings/db.lm2#L4297):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_new(input_opts input_error)
  ```

  **Реализация C — варианты исходников:** [mongoc-client-side-encryption.c:1298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1298) · [mongoc-client-side-encryption.c:2445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-2445)

  Источник: [mongoc-client-side-encryption.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-173) · [LMX adapter: db.lm2:4289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4289) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [LMX adapter: db.lm2:4289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4289)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a50ed8b5430bd28d).

  <a id="reading-method-capi_a50ed8b5430bd28d"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10862)

  **Форма вызова [`mongoc_client_encryption_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10862):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_opts_destroy(input_opts)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-260)

  Источник: [mongoc-client-side-encryption.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-136) · [LMX adapter: db.lm2:10858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10858)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_317e33ac9fd02346).

  <a id="reading-method-capi_317e33ac9fd02346"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8296)

  **Форма вызова [`mongoc_client_encryption_opts_new`](../../docs/core_catalog/bindings/db.lm2#L8296):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_opts_new()
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-254)

  Источник: [mongoc-client-side-encryption.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-133) · [LMX adapter: db.lm2:8291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8291)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c96899defe2a279b).

  <a id="reading-method-capi_c96899defe2a279b"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_opts_set_tls_opts`](../../docs/core_catalog/bindings/db.lm2#L4320)

  **Форма вызова [`mongoc_client_encryption_opts_set_tls_opts`](../../docs/core_catalog/bindings/db.lm2#L4320):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_opts_set_tls_opts(input_opts input_tls_opts)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-313)

  Источник: [mongoc-client-side-encryption.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-151) · [LMX adapter: db.lm2:4313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4313) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:4313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4313)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1bea4571014f9c9d).

  <a id="reading-method-capi_1bea4571014f9c9d"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_get_crypt_shared_version`](../../docs/core_catalog/bindings/db.lm2#L9555)

  **Форма вызова [`mongoc_client_get_crypt_shared_version`](../../docs/core_catalog/bindings/db.lm2#L9555):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_get_crypt_shared_version(input_client)
  ```

  <a id="worked-capi_8d6a1c5e53fa01c8"></a>
  **Пример на LMX · `mongoc_client_get_crypt_shared_version`**

  Сохраним адрес, возвращённый `mongoc_client_get_crypt_shared_version`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@char db.document\mongo_c_driver\mongoc_client_get_crypt_shared_version(client)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [mongoc-client-side-encryption.c:3483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-3483)

  Источник: [mongoc-client.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-271) · [LMX adapter: db.lm2:9549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9549) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [LMX adapter: db.lm2:9549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9549)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8d6a1c5e53fa01c8).

  <a id="reading-method-capi_8d6a1c5e53fa01c8"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)
