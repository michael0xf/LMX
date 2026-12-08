# Шифрование и управление ключами

Шифрование и управление ключами — библиотека MongoDB C Driver.

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\document`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| MongoDB C Driver | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L959) | Построение BSON-документов и клиентский API MongoDB. |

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

- [`db\document\mongoc_auto_encryption_opts_set_key_expiration`](../../docs/core_catalog/bindings/db.lm2#L3840)

  **Форма вызова [`mongoc_auto_encryption_opts_set_key_expiration`](../../docs/core_catalog/bindings/db.lm2#L3840):**

  ```lm2
  db\document\mongo_c_driver\mongoc_auto_encryption_opts_set_key_expiration(input_opts input_expiration)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-142)

  Источник: [mongoc-client-side-encryption.h:85](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1409c88f9d6255ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_auto_encryption_opts_set_key_expiration](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L85)

- [`db\document\mongoc_auto_encryption_opts_set_keyvault_client`](../../docs/core_catalog/bindings/db.lm2#L3829)

  **Форма вызова [`mongoc_auto_encryption_opts_set_keyvault_client`](../../docs/core_catalog/bindings/db.lm2#L3829):**

  ```lm2
  db\document\mongo_c_driver\mongoc_auto_encryption_opts_set_keyvault_client(input_opts input_client)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-92)

  Источник: [mongoc-client-side-encryption.h:70](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L70) · [mongoc-client-private.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-client-private.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_961dbe1ea7e9725f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_auto_encryption_opts_set_keyvault_client](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L70)

- [`db\document\mongoc_auto_encryption_opts_set_keyvault_client_pool`](../../docs/core_catalog/bindings/db.lm2#L3817)

  **Форма вызова [`mongoc_auto_encryption_opts_set_keyvault_client_pool`](../../docs/core_catalog/bindings/db.lm2#L3817):**

  ```lm2
  db\document\mongo_c_driver\mongoc_auto_encryption_opts_set_keyvault_client_pool(input_opts input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-102)

  Источник: [mongoc-client-side-encryption.h:73](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_587b0c93755fec0a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_auto_encryption_opts_set_keyvault_client_pool](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L73)

- [`db\document\mongoc_auto_encryption_opts_set_keyvault_namespace`](../../docs/core_catalog/bindings/db.lm2#L3716)

  **Форма вызова [`mongoc_auto_encryption_opts_set_keyvault_namespace`](../../docs/core_catalog/bindings/db.lm2#L3716):**

  ```lm2
  db\document\mongo_c_driver\mongoc_auto_encryption_opts_set_keyvault_namespace(input_opts input_db input_coll)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-112)

  Источник: [mongoc-client-side-encryption.h:77](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c6138b95582fe70d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_auto_encryption_opts_set_keyvault_namespace](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L77)

- [`db\document\mongoc_auto_encryption_opts_set_kms_providers`](../../docs/core_catalog/bindings/db.lm2#L3784)

  **Форма вызова [`mongoc_auto_encryption_opts_set_kms_providers`](../../docs/core_catalog/bindings/db.lm2#L3784):**

  ```lm2
  db\document\mongo_c_driver\mongoc_auto_encryption_opts_set_kms_providers(input_opts input_kms_providers)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-128)

  Источник: [mongoc-client-side-encryption.h:82](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L82) · [bson_t.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson_t.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_195432f3f872c0de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_auto_encryption_opts_set_kms_providers](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L82)

- [`db\document\mongoc_client_encryption_add_key_alt_name`](../../docs/core_catalog/bindings/db.lm2#L5138)

  **Форма вызова [`mongoc_client_encryption_add_key_alt_name`](../../docs/core_catalog/bindings/db.lm2#L5138):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_add_key_alt_name(input_client_encryption input_keyid input_keyaltname input_key_doc input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [mongoc-client-side-encryption.c:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1249) · [mongoc-client-side-encryption.c:2873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-2873)

  Источник: [mongoc-client-side-encryption.h:277](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L277) · [error.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/error.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_89f6a3a7bd4a8d16).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_add_key_alt_name](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L277)

- [`db\document\mongoc_client_encryption_create_datakey`](../../docs/core_catalog/bindings/db.lm2#L5060)

  **Форма вызова [`mongoc_client_encryption_create_datakey`](../../docs/core_catalog/bindings/db.lm2#L5060):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_create_datakey(input_client_encryption input_kms_provider input_opts input_keyid input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [mongoc-client-side-encryption.c:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1171) · [mongoc-client-side-encryption.c:2538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-2538)

  Источник: [mongoc-client-side-encryption.h:179](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L179) · [error.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/error.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_81c37c6594466009).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_create_datakey](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L179)

- [`db\document\mongoc_client_encryption_datakey_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12363)

  **Форма вызова [`mongoc_client_encryption_datakey_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12363):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_datakey_opts_destroy(input_opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-372)

  Источник: [mongoc-client-side-encryption.h:388](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L388)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a087a2f77bbb17eb).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_datakey_opts_destroy](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L388)

- [`db\document\mongoc_client_encryption_datakey_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9905)

  **Форма вызова [`mongoc_client_encryption_datakey_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9905):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_datakey_opts_new()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [mongoc-client-side-encryption.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-353)

  Источник: [mongoc-client-side-encryption.h:385](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L385)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b047cf00d16d1f0b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_datakey_opts_new](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L385)

- [`db\document\mongoc_client_encryption_datakey_opts_set_keyaltnames`](../../docs/core_catalog/bindings/db.lm2#L4676)

  **Форма вызова [`mongoc_client_encryption_datakey_opts_set_keyaltnames`](../../docs/core_catalog/bindings/db.lm2#L4676):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_datakey_opts_set_keyaltnames(input_opts input_keyaltnames input_keyaltnames_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-400)

  Источник: [mongoc-client-side-encryption.h:395](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L395)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_13612d2b27e8b929).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_datakey_opts_set_keyaltnames](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L395)

- [`db\document\mongoc_client_encryption_datakey_opts_set_keymaterial`](../../docs/core_catalog/bindings/db.lm2#L4651)

  **Форма вызова [`mongoc_client_encryption_datakey_opts_set_keymaterial`](../../docs/core_catalog/bindings/db.lm2#L4651):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_datakey_opts_set_keymaterial(input_opts input_data input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-422)

  Источник: [mongoc-client-side-encryption.h:400](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L400)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_244fe358a2e3b241).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_datakey_opts_set_keymaterial](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L400)

- [`db\document\mongoc_client_encryption_datakey_opts_set_masterkey`](../../docs/core_catalog/bindings/db.lm2#L4663)

  **Форма вызова [`mongoc_client_encryption_datakey_opts_set_masterkey`](../../docs/core_catalog/bindings/db.lm2#L4663):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_datakey_opts_set_masterkey(input_opts input_masterkey)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-386)

  Источник: [mongoc-client-side-encryption.h:391](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L391) · [bson_t.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson_t.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bb5e4a745e5dd9c9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_datakey_opts_set_masterkey](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L391)

- [`db\document\mongoc_client_encryption_delete_key`](../../docs/core_catalog/bindings/db.lm2#L5206)

  **Форма вызова [`mongoc_client_encryption_delete_key`](../../docs/core_catalog/bindings/db.lm2#L5206):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_delete_key(input_client_encryption input_keyid input_reply input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [mongoc-client-side-encryption.c:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1208) · [mongoc-client-side-encryption.c:2775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-2775)

  Источник: [mongoc-client-side-encryption.h:194](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L194) · [error.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/error.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_369660d8f823e420).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_delete_key](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L194)

- [`db\document\mongoc_client_encryption_encrypt_opts_set_keyaltname`](../../docs/core_catalog/bindings/db.lm2#L4697)

  **Форма вызова [`mongoc_client_encryption_encrypt_opts_set_keyaltname`](../../docs/core_catalog/bindings/db.lm2#L4697):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_opts_set_keyaltname(input_opts input_keyaltname)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-865)

  Источник: [mongoc-client-side-encryption.h:327](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L327)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d40e60c4a2dc679e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_opts_set_keyaltname](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L327)

- [`db\document\mongoc_client_encryption_encrypt_opts_set_keyid`](../../docs/core_catalog/bindings/db.lm2#L4730)

  **Форма вызова [`mongoc_client_encryption_encrypt_opts_set_keyid`](../../docs/core_catalog/bindings/db.lm2#L4730):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_opts_set_keyid(input_opts input_keyid)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-851)

  Источник: [mongoc-client-side-encryption.h:323](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L323) · [bson-types.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-types.h#L263)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_848db7bd5989af38).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_opts_set_keyid](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L323)

- [`db\document\mongoc_client_encryption_get_key`](../../docs/core_catalog/bindings/db.lm2#L5188)

  **Форма вызова [`mongoc_client_encryption_get_key`](../../docs/core_catalog/bindings/db.lm2#L5188):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_get_key(input_client_encryption input_keyid input_key_doc input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [mongoc-client-side-encryption.c:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1223) · [mongoc-client-side-encryption.c:2805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-2805)

  Источник: [mongoc-client-side-encryption.h:200](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L200) · [error.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/error.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_db1fb21e5ba4d564).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_get_key](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L200)

- [`db\document\mongoc_client_encryption_get_key_by_alt_name`](../../docs/core_catalog/bindings/db.lm2#L5040)

  **Форма вызова [`mongoc_client_encryption_get_key_by_alt_name`](../../docs/core_catalog/bindings/db.lm2#L5040):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_get_key_by_alt_name(input_client_encryption input_keyaltname input_key_doc input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [mongoc-client-side-encryption.c:1283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1283) · [mongoc-client-side-encryption.c:3040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-3040)

  Источник: [mongoc-client-side-encryption.h:291](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L291) · [error.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/error.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ac4f5d7492f5078f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_get_key_by_alt_name](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L291)

- [`db\document\mongoc_client_encryption_get_keys`](../../docs/core_catalog/bindings/db.lm2#L5073)

  **Форма вызова [`mongoc_client_encryption_get_keys`](../../docs/core_catalog/bindings/db.lm2#L5073):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_get_keys(input_client_encryption input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [mongoc-client-side-encryption.c:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1238) · [mongoc-client-side-encryption.c:2851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-2851)

  Источник: [mongoc-client-side-encryption.h:274](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L274) · [error.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/error.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cafcb61f2ebaa27b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_get_keys](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L274)

- [`db\document\mongoc_client_encryption_opts_set_key_expiration`](../../docs/core_catalog/bindings/db.lm2#L5022)

  **Форма вызова [`mongoc_client_encryption_opts_set_key_expiration`](../../docs/core_catalog/bindings/db.lm2#L5022):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_opts_set_key_expiration(input_opts input_cache_expiration_ms)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-333)

  Источник: [mongoc-client-side-encryption.h:159](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_787a5835aaa05514).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_opts_set_key_expiration](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L159)

- [`db\document\mongoc_client_encryption_opts_set_keyvault_client`](../../docs/core_catalog/bindings/db.lm2#L5011)

  **Форма вызова [`mongoc_client_encryption_opts_set_keyvault_client`](../../docs/core_catalog/bindings/db.lm2#L5011):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_opts_set_keyvault_client(input_opts input_keyvault_client)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-274)

  Источник: [mongoc-client-side-encryption.h:139](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L139) · [mongoc-client-private.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-client-private.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7acce6531fff7fbf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_opts_set_keyvault_client](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L139)

- [`db\document\mongoc_client_encryption_opts_set_keyvault_namespace`](../../docs/core_catalog/bindings/db.lm2#L4950)

  **Форма вызова [`mongoc_client_encryption_opts_set_keyvault_namespace`](../../docs/core_catalog/bindings/db.lm2#L4950):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_opts_set_keyvault_namespace(input_opts input_db input_coll)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-284)

  Источник: [mongoc-client-side-encryption.h:143](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7d04b603b5aac462).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_opts_set_keyvault_namespace](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L143)

- [`db\document\mongoc_client_encryption_opts_set_kms_providers`](../../docs/core_catalog/bindings/db.lm2#L4988)

  **Форма вызова [`mongoc_client_encryption_opts_set_kms_providers`](../../docs/core_catalog/bindings/db.lm2#L4988):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_opts_set_kms_providers(input_opts input_kms_providers)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-300)

  Источник: [mongoc-client-side-encryption.h:148](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L148) · [bson_t.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson_t.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bd61c36e9c6f2498).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_opts_set_kms_providers](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L148)

- [`db\document\mongoc_client_encryption_remove_key_alt_name`](../../docs/core_catalog/bindings/db.lm2#L5150)

  **Форма вызова [`mongoc_client_encryption_remove_key_alt_name`](../../docs/core_catalog/bindings/db.lm2#L5150):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_remove_key_alt_name(input_client_encryption input_keyid input_keyaltname input_key_doc input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [mongoc-client-side-encryption.c:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1266) · [mongoc-client-side-encryption.c:2944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-2944)

  Источник: [mongoc-client-side-encryption.h:284](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L284) · [error.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/error.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ec15f53774f13d28).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_remove_key_alt_name](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L284)

- [`db\document\mongoc_client_encryption_rewrap_many_datakey`](../../docs/core_catalog/bindings/db.lm2#L5096)

  **Форма вызова [`mongoc_client_encryption_rewrap_many_datakey`](../../docs/core_catalog/bindings/db.lm2#L5096):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_rewrap_many_datakey(input_client_encryption input_filter input_provider input_master_key input_result input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [mongoc-client-side-encryption.c:1190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1190) · [mongoc-client-side-encryption.c:2616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-2616)

  Источник: [mongoc-client-side-encryption.h:186](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L186) · [error.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/error.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_300cce4d397775ee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_rewrap_many_datakey](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L186)

- [`db\document\mongoc_client_encryption_rewrap_many_datakey_result_destroy`](../../docs/core_catalog/bindings/db.lm2#L12444)

  **Форма вызова [`mongoc_client_encryption_rewrap_many_datakey_result_destroy`](../../docs/core_catalog/bindings/db.lm2#L12444):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_rewrap_many_datakey_result_destroy(input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1076)

  Источник: [mongoc-client-side-encryption.h:165](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f6a439bf52cf5041).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_rewrap_many_datakey_result_destroy](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L165)

- [`db\document\mongoc_client_encryption_rewrap_many_datakey_result_get_bulk_write_result`](../../docs/core_catalog/bindings/db.lm2#L12436)

  **Форма вызова [`mongoc_client_encryption_rewrap_many_datakey_result_get_bulk_write_result`](../../docs/core_catalog/bindings/db.lm2#L12436):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_rewrap_many_datakey_result_get_bulk_write_result(input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1088)

  Источник: [mongoc-client-side-encryption.h:169](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e0945f1caa7d4eab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_rewrap_many_datakey_result_get_bulk_write_result](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L169)

- [`db\document\mongoc_client_encryption_rewrap_many_datakey_result_new`](../../docs/core_catalog/bindings/db.lm2#L9973)

  **Форма вызова [`mongoc_client_encryption_rewrap_many_datakey_result_new`](../../docs/core_catalog/bindings/db.lm2#L9973):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_rewrap_many_datakey_result_new()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [mongoc-client-side-encryption.c:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1065)

  Источник: [mongoc-client-side-encryption.h:162](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L162)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_628eed20f3dd381a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_rewrap_many_datakey_result_new](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L162)

### Автоматическое шифрование полей

| Аргументы | Назначение и использование |
| --- | --- |
| `client`, `pool`, `database`, `enc` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `opts` | Параметры запроса удостоверений, токен и его срок действия. Audience/resource выбирает сервис, для которого запрашивается токен. |
| `kms_provider` | Идентификатор/альтернативные имена ключа и настройки KMS. Массив имён сопровождается числом элементов; keyvault_client обращается к хранилищу ключей. |
| `schema_map`, `encrypted_fields_map`, `tls_opts`, `extra`, `in_options`, `opt_out_options`, `bypass_auto_encryption`, `bypass_query_analysis` | Схемы защищаемых полей, параметры TLS и дополнительные настройки. bypass-флаги выбирают участие автоматического шифрования и анализа запросов. |

- [`db\document\mongoc_auto_encryption_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12236)

  **Форма вызова [`mongoc_auto_encryption_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12236):**

  ```lm2
  db\document\mongo_c_driver\mongoc_auto_encryption_opts_destroy(input_opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-76)

  Источник: [mongoc-client-side-encryption.h:67](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_57902e4af9a09ae3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_auto_encryption_opts_destroy](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L67)

- [`db\document\mongoc_auto_encryption_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9833)

  **Форма вызова [`mongoc_auto_encryption_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9833):**

  ```lm2
  db\document\mongo_c_driver\mongoc_auto_encryption_opts_new()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [mongoc-client-side-encryption.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-70)

  Источник: [mongoc-client-side-encryption.h:64](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_38ce1b9eb161e600).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_auto_encryption_opts_new](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L64)

- [`db\document\mongoc_auto_encryption_opts_set_bypass_auto_encryption`](../../docs/core_catalog/bindings/db.lm2#L3740)

  **Форма вызова [`mongoc_auto_encryption_opts_set_bypass_auto_encryption`](../../docs/core_catalog/bindings/db.lm2#L3740):**

  ```lm2
  db\document\mongo_c_driver\mongoc_auto_encryption_opts_set_bypass_auto_encryption(input_opts input_bypass_auto_encryption)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-201)

  Источник: [mongoc-client-side-encryption.h:98](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_526830772e70aa55).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_auto_encryption_opts_set_bypass_auto_encryption](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L98)

- [`db\document\mongoc_auto_encryption_opts_set_bypass_query_analysis`](../../docs/core_catalog/bindings/db.lm2#L3750)

  **Форма вызова [`mongoc_auto_encryption_opts_set_bypass_query_analysis`](../../docs/core_catalog/bindings/db.lm2#L3750):**

  ```lm2
  db\document\mongo_c_driver\mongoc_auto_encryption_opts_set_bypass_query_analysis(input_opts input_bypass_query_analysis)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-210)

  Источник: [mongoc-client-side-encryption.h:102](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b17dcb16b04725d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_auto_encryption_opts_set_bypass_query_analysis](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L102)

- [`db\document\mongoc_auto_encryption_opts_set_encrypted_fields_map`](../../docs/core_catalog/bindings/db.lm2#L3762)

  **Форма вызова [`mongoc_auto_encryption_opts_set_encrypted_fields_map`](../../docs/core_catalog/bindings/db.lm2#L3762):**

  ```lm2
  db\document\mongo_c_driver\mongoc_auto_encryption_opts_set_encrypted_fields_map(input_opts input_encrypted_fields_map)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-187)

  Источник: [mongoc-client-side-encryption.h:94](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L94) · [bson_t.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson_t.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d6a1da96a01eee6d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_auto_encryption_opts_set_encrypted_fields_map](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L94)

- [`db\document\mongoc_auto_encryption_opts_set_extra`](../../docs/core_catalog/bindings/db.lm2#L3773)

  **Форма вызова [`mongoc_auto_encryption_opts_set_extra`](../../docs/core_catalog/bindings/db.lm2#L3773):**

  ```lm2
  db\document\mongo_c_driver\mongoc_auto_encryption_opts_set_extra(input_opts input_extra)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-219)

  Источник: [mongoc-client-side-encryption.h:105](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L105) · [bson_t.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson_t.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_122b96452fa82c11).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_auto_encryption_opts_set_extra](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L105)

- [`db\document\mongoc_auto_encryption_opts_set_schema_map`](../../docs/core_catalog/bindings/db.lm2#L3795)

  **Форма вызова [`mongoc_auto_encryption_opts_set_schema_map`](../../docs/core_catalog/bindings/db.lm2#L3795):**

  ```lm2
  db\document\mongo_c_driver\mongoc_auto_encryption_opts_set_schema_map(input_opts input_schema_map)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-173)

  Источник: [mongoc-client-side-encryption.h:91](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L91) · [bson_t.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson_t.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_28016dffcafafe9f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_auto_encryption_opts_set_schema_map](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L91)

- [`db\document\mongoc_auto_encryption_opts_set_tls_opts`](../../docs/core_catalog/bindings/db.lm2#L3806)

  **Форма вызова [`mongoc_auto_encryption_opts_set_tls_opts`](../../docs/core_catalog/bindings/db.lm2#L3806):**

  ```lm2
  db\document\mongo_c_driver\mongoc_auto_encryption_opts_set_tls_opts(input_opts input_tls_opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-163)

  Источник: [mongoc-client-side-encryption.h:88](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L88) · [bson_t.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson_t.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_81af3e43f0e77ef4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_auto_encryption_opts_set_tls_opts](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L88)

- [`db\document\mongoc_client_enable_auto_encryption`](../../docs/core_catalog/bindings/db.lm2#L5985)

  **Форма вызова [`mongoc_client_enable_auto_encryption`](../../docs/core_catalog/bindings/db.lm2#L5985):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_enable_auto_encryption(input_client input_opts input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client.c:2721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2721)

  Источник: [mongoc-client.h:268](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L268) · [mongoc-client-private.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-client-private.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6b595e79514f96e3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_encryption_create_encrypted_collection`](../../docs/core_catalog/bindings/db.lm2#L5256)

  **Форма вызова [`mongoc_client_encryption_create_encrypted_collection`](../../docs/core_catalog/bindings/db.lm2#L5256):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_create_encrypted_collection(input_enc input_database input_name input_in_options input_opt_out_options input_kms_provider input_opt_masterkey input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [mongoc-client-side-encryption.c:1374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1374) · [mongoc-client-side-encryption.c:3263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-3263)

  Источник: [mongoc-client-side-encryption.h:408](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L408) · [mongoc-database-private.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-database-private.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0ef973e4ae26f1a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_create_encrypted_collection](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L408)

- [`db\document\mongoc_client_pool_enable_auto_encryption`](../../docs/core_catalog/bindings/db.lm2#L5375)

  **Форма вызова [`mongoc_client_pool_enable_auto_encryption`](../../docs/core_catalog/bindings/db.lm2#L5375):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_enable_auto_encryption(input_pool input_opts input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-pool.c:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=ru#line-658)

  Источник: [mongoc-client-pool.h:77](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-pool.h#L77) · [error.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/error.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d667c6e60fad2773).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Явное шифрование и расшифровка

| Аргументы | Назначение и использование |
| --- | --- |
| `client_encryption` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `opts` | Параметры запроса удостоверений, токен и его срок действия. Audience/resource выбирает сервис, для которого запрашивается токен. |
| `value`, `ciphertext`, `expr`, `expr_out`, `algorithm`, `query_type`, `contention_factor` | Открытое значение, шифротекст или выражение запроса. Выбранные algorithm/query_type задают способ шифрования; expr_out принимает преобразованное выражение. |
| `range_opts`, `str_min_query_length`, `str_max_query_length`, `case_sensitive`, `diacritic_sensitive`, `str_max_length`, `text_opts`, `string_opts` | Параметры диапазона или поиска по строке: границы, точность, разреженность и допустимые длины. Флаги регистра и диакритики задают сравнение строк. |

- [`db\document\mongoc_client_encryption_decrypt`](../../docs/core_catalog/bindings/db.lm2#L5169)

  **Форма вызова [`mongoc_client_encryption_decrypt`](../../docs/core_catalog/bindings/db.lm2#L5169):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_decrypt(input_client_encryption input_ciphertext input_value input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [mongoc-client-side-encryption.c:1350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1350) · [mongoc-client-side-encryption.c:3191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-3191)

  Источник: [mongoc-client-side-encryption.h:311](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L311) · [bson-types.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-types.h#L263)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8e4f5729326cd704).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_decrypt](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L311)

- [`db\document\mongoc_client_encryption_encrypt`](../../docs/core_catalog/bindings/db.lm2#L5227)

  **Форма вызова [`mongoc_client_encryption_encrypt`](../../docs/core_catalog/bindings/db.lm2#L5227):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt(input_client_encryption input_value input_opts input_ciphertext input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [mongoc-client-side-encryption.c:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1314) · [mongoc-client-side-encryption.c:3081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-3081)

  Источник: [mongoc-client-side-encryption.h:297](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L297) · [bson-types.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-types.h#L263)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_14a55b1d8a1b7552).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L297)

- [`db\document\mongoc_client_encryption_encrypt_expression`](../../docs/core_catalog/bindings/db.lm2#L5117)

  **Форма вызова [`mongoc_client_encryption_encrypt_expression`](../../docs/core_catalog/bindings/db.lm2#L5117):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_expression(input_client_encryption input_expr input_opts input_expr_out input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [mongoc-client-side-encryption.c:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1332) · [mongoc-client-side-encryption.c:3143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-3143)

  Источник: [mongoc-client-side-encryption.h:304](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L304) · [error.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/error.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_23ff1868c13bf948).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_expression](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L304)

- [`db\document\mongoc_client_encryption_encrypt_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12372)

  **Форма вызова [`mongoc_client_encryption_encrypt_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12372):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_opts_destroy(input_opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-836)

  Источник: [mongoc-client-side-encryption.h:320](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L320)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e09c60fa00e05013).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_opts_destroy](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L320)

- [`db\document\mongoc_client_encryption_encrypt_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9913)

  **Форма вызова [`mongoc_client_encryption_encrypt_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9913):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_opts_new()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [mongoc-client-side-encryption.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-513)

  Источник: [mongoc-client-side-encryption.h:317](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L317)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2114bb912794b0ef).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_opts_new](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L317)

- [`db\document\mongoc_client_encryption_encrypt_opts_set_algorithm`](../../docs/core_catalog/bindings/db.lm2#L4687)

  **Форма вызова [`mongoc_client_encryption_encrypt_opts_set_algorithm`](../../docs/core_catalog/bindings/db.lm2#L4687):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_opts_set_algorithm(input_opts input_algorithm)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-877)

  Источник: [mongoc-client-side-encryption.h:331](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L331)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fe4aa57bacc46a40).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_opts_set_algorithm](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L331)

- [`db\document\mongoc_client_encryption_encrypt_opts_set_contention_factor`](../../docs/core_catalog/bindings/db.lm2#L4718)

  **Форма вызова [`mongoc_client_encryption_encrypt_opts_set_contention_factor`](../../docs/core_catalog/bindings/db.lm2#L4718):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_opts_set_contention_factor(input_opts input_contention_factor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-889)

  Источник: [mongoc-client-side-encryption.h:335](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L335)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_424c08e09d1ba476).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_opts_set_contention_factor](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L335)

- [`db\document\mongoc_client_encryption_encrypt_opts_set_query_type`](../../docs/core_catalog/bindings/db.lm2#L4707)

  **Форма вызова [`mongoc_client_encryption_encrypt_opts_set_query_type`](../../docs/core_catalog/bindings/db.lm2#L4707):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_opts_set_query_type(input_opts input_query_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-900)

  Источник: [mongoc-client-side-encryption.h:351](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L351)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bd92fbe6d1d6d107).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_opts_set_query_type](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L351)

- [`db\document\mongoc_client_encryption_encrypt_opts_set_range_opts`](../../docs/core_catalog/bindings/db.lm2#L4754)

  **Форма вызова [`mongoc_client_encryption_encrypt_opts_set_range_opts`](../../docs/core_catalog/bindings/db.lm2#L4754):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_opts_set_range_opts(input_opts input_range_opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-998)

  Источник: [mongoc-client-side-encryption.h:381](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L381)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_270e15b32785a199).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_opts_set_range_opts](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L381)

- [`db\document\mongoc_client_encryption_encrypt_opts_set_string_opts`](../../docs/core_catalog/bindings/db.lm2#L4743)

  -------------------------------------------------------------------------- Параметры string явного шифрования --------------------------------------------------------------------------

  **Форма вызова [`mongoc_client_encryption_encrypt_opts_set_string_opts`](../../docs/core_catalog/bindings/db.lm2#L4743):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_opts_set_string_opts(input_opts input_string_opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1016)

  Источник: [mongoc-client-side-encryption.c:1011](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.c#L1011) · [mongoc-client-side-encryption.h:339](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L339)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9f87e0573f075002).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_opts_set_string_opts](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L339)

- [`db\document\mongoc_client_encryption_encrypt_opts_set_text_opts`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_45f9ca57cc1b7e00)

  **Форма вызова `mongoc_client_encryption_encrypt_opts_set_text_opts`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-799)

  Источник: [mongoc-client-side-encryption.h:497](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L497)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_45f9ca57cc1b7e00).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_opts_set_text_opts](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L497)

- [`db\document\mongoc_client_encryption_encrypt_range_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12381)

  **Форма вызова [`mongoc_client_encryption_encrypt_range_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12381):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_range_opts_destroy(input_range_opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-820)

  Источник: [mongoc-client-side-encryption.h:358](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L358)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_12f83b732303edb6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_range_opts_destroy](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L358)

- [`db\document\mongoc_client_encryption_encrypt_range_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9923)

  -------------------------------------------------------------------------- Параметры диапазона явного шифрования --------------------------------------------------------------------------

  **Форма вызова [`mongoc_client_encryption_encrypt_range_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9923):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_range_opts_new()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [mongoc-client-side-encryption.c:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-915)

  Источник: [mongoc-client-side-encryption.c:910](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.c#L910) · [mongoc-client-side-encryption.h:355](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L355)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_35113da66c0f1d7f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_range_opts_new](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L355)

- [`db\document\mongoc_client_encryption_encrypt_range_opts_set_max`](../../docs/core_catalog/bindings/db.lm2#L4798)

  **Форма вызова [`mongoc_client_encryption_encrypt_range_opts_set_max`](../../docs/core_catalog/bindings/db.lm2#L4798):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_range_opts_set_max(input_range_opts input_max)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-953)

  Источник: [mongoc-client-side-encryption.h:373](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L373) · [bson-types.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-types.h#L263)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1a3868e0ae432f85).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_range_opts_set_max](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L373)

- [`db\document\mongoc_client_encryption_encrypt_range_opts_set_min`](../../docs/core_catalog/bindings/db.lm2#L4809)

  **Форма вызова [`mongoc_client_encryption_encrypt_range_opts_set_min`](../../docs/core_catalog/bindings/db.lm2#L4809):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_range_opts_set_min(input_range_opts input_min)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-939)

  Источник: [mongoc-client-side-encryption.h:369](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L369) · [bson-types.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-types.h#L263)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_178e0bf8fd87c108).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_range_opts_set_min](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L369)

- [`db\document\mongoc_client_encryption_encrypt_range_opts_set_precision`](../../docs/core_catalog/bindings/db.lm2#L4765)

  **Форма вызова [`mongoc_client_encryption_encrypt_range_opts_set_precision`](../../docs/core_catalog/bindings/db.lm2#L4765):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_range_opts_set_precision(input_range_opts input_precision)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-967)

  Источник: [mongoc-client-side-encryption.h:377](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L377)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e598db16bb396b53).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_range_opts_set_precision](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L377)

- [`db\document\mongoc_client_encryption_encrypt_range_opts_set_sparsity`](../../docs/core_catalog/bindings/db.lm2#L4786)

  **Форма вызова [`mongoc_client_encryption_encrypt_range_opts_set_sparsity`](../../docs/core_catalog/bindings/db.lm2#L4786):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_range_opts_set_sparsity(input_range_opts input_sparsity)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-930)

  Источник: [mongoc-client-side-encryption.h:365](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L365)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6223ea201b5f86cd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_range_opts_set_sparsity](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L365)

- [`db\document\mongoc_client_encryption_encrypt_range_opts_set_trim_factor`](../../docs/core_catalog/bindings/db.lm2#L4775)

  **Форма вызова [`mongoc_client_encryption_encrypt_range_opts_set_trim_factor`](../../docs/core_catalog/bindings/db.lm2#L4775):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_range_opts_set_trim_factor(input_range_opts input_trim_factor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-921)

  Источник: [mongoc-client-side-encryption.h:361](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L361)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0e867ae8490cfc3c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_range_opts_set_trim_factor](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L361)

- [`db\document\mongoc_client_encryption_encrypt_string_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12390)

  **Форма вызова [`mongoc_client_encryption_encrypt_string_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12390):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_opts_destroy(input_topts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-661)

  Источник: [mongoc-client-side-encryption.h:271](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L271)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_536ddb4cf2d69f57).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_string_opts_destroy](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L271)

- [`db\document\mongoc_client_encryption_encrypt_string_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9931)

  **Форма вызова [`mongoc_client_encryption_encrypt_string_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9931):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_opts_new()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [mongoc-client-side-encryption.c:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-655)

  Источник: [mongoc-client-side-encryption.h:268](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L268)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_694d086335d3724d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_string_opts_new](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L268)

- [`db\document\mongoc_client_encryption_encrypt_string_opts_set_case_sensitive`](../../docs/core_catalog/bindings/db.lm2#L4820)

  **Форма вызова [`mongoc_client_encryption_encrypt_string_opts_set_case_sensitive`](../../docs/core_catalog/bindings/db.lm2#L4820):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_opts_set_case_sensitive(input_opts input_case_sensitive)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1039)

  Источник: [mongoc-client-side-encryption.h:343](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L343)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3dbd93fd477d45bd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_string_opts_set_case_sensitive](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L343)

- [`db\document\mongoc_client_encryption_encrypt_string_opts_set_diacritic_sensitive`](../../docs/core_catalog/bindings/db.lm2#L4830)

  **Форма вызова [`mongoc_client_encryption_encrypt_string_opts_set_diacritic_sensitive`](../../docs/core_catalog/bindings/db.lm2#L4830):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_opts_set_diacritic_sensitive(input_opts input_diacritic_sensitive)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:1048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1048)

  Источник: [mongoc-client-side-encryption.h:347](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L347)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_96f6e35751b28078).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_string_opts_set_diacritic_sensitive](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L347)

- [`db\document\mongoc_client_encryption_encrypt_string_opts_set_prefix`](../../docs/core_catalog/bindings/db.lm2#L4853)

  Сеттеры для текстовых опций

  **Форма вызова [`mongoc_client_encryption_encrypt_string_opts_set_prefix`](../../docs/core_catalog/bindings/db.lm2#L4853):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_opts_set_prefix(input_opts input_popts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-622)

  Источник: [mongoc-client-side-encryption.c:620](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.c#L620) · [mongoc-client-side-encryption.h:253](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L253)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e7536fed3737ae30).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_string_opts_set_prefix](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L253)

- [`db\document\mongoc_client_encryption_encrypt_string_opts_set_substring`](../../docs/core_catalog/bindings/db.lm2#L4864)

  **Форма вызова [`mongoc_client_encryption_encrypt_string_opts_set_substring`](../../docs/core_catalog/bindings/db.lm2#L4864):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_opts_set_substring(input_opts input_ssopts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-644)

  Источник: [mongoc-client-side-encryption.h:263](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L263)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_073f79e90119a034).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_string_opts_set_substring](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L263)

- [`db\document\mongoc_client_encryption_encrypt_string_opts_set_suffix`](../../docs/core_catalog/bindings/db.lm2#L4841)

  **Форма вызова [`mongoc_client_encryption_encrypt_string_opts_set_suffix`](../../docs/core_catalog/bindings/db.lm2#L4841):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_opts_set_suffix(input_opts input_sopts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-633)

  Источник: [mongoc-client-side-encryption.h:258](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L258)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f277ce74cc300558).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_string_opts_set_suffix](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L258)

- [`db\document\mongoc_client_encryption_encrypt_string_prefix_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12399)

  **Форма вызова [`mongoc_client_encryption_encrypt_string_prefix_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12399):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_prefix_opts_destroy(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-525)

  Источник: [mongoc-client-side-encryption.h:215](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L215) · [mongoc-client-side-encryption.c:525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-client-side-encryption.c#L525)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f4a9ec5a3e229d70).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_string_prefix_opts_destroy](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L215)

- [`db\document\mongoc_client_encryption_encrypt_string_prefix_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9939)

  **Форма вызова [`mongoc_client_encryption_encrypt_string_prefix_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9939):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_prefix_opts_new()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [mongoc-client-side-encryption.c:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-519)

  Источник: [mongoc-client-side-encryption.h:206](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L206)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e6f5ab3bee2103c0).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_string_prefix_opts_new](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L206)

- [`db\document\mongoc_client_encryption_encrypt_string_prefix_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/db.lm2#L4875)

  **Форма вызова [`mongoc_client_encryption_encrypt_string_prefix_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/db.lm2#L4875):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_prefix_opts_set_str_max_query_length(input_opts input_str_max_query_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-531)

  Источник: [mongoc-client-side-encryption.h:225](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L225)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2877e6433ba87e24).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_string_prefix_opts_set_str_max_query_length](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L225)

- [`db\document\mongoc_client_encryption_encrypt_string_prefix_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/db.lm2#L4885)

  **Форма вызова [`mongoc_client_encryption_encrypt_string_prefix_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/db.lm2#L4885):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_prefix_opts_set_str_min_query_length(input_opts input_str_min_query_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-540)

  Источник: [mongoc-client-side-encryption.h:229](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L229)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a578306c9d87546e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_string_prefix_opts_set_str_min_query_length](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L229)

- [`db\document\mongoc_client_encryption_encrypt_string_substring_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12408)

  **Форма вызова [`mongoc_client_encryption_encrypt_string_substring_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12408):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_substring_opts_destroy(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-587)

  Источник: [mongoc-client-side-encryption.h:221](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L221) · [mongoc-client-side-encryption.c:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-client-side-encryption.c#L587)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a5e26f763fe93182).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_string_substring_opts_destroy](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L221)

- [`db\document\mongoc_client_encryption_encrypt_string_substring_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9948)

  Параметры подстроки

  **Форма вызова [`mongoc_client_encryption_encrypt_string_substring_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9948):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_substring_opts_new()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [mongoc-client-side-encryption.c:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-581)

  Источник: [mongoc-client-side-encryption.c:579](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.c#L579) · [mongoc-client-side-encryption.h:212](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L212)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_78baec25eaf81e06).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_string_substring_opts_new](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L212)

- [`db\document\mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_length`](../../docs/core_catalog/bindings/db.lm2#L4896)

  **Форма вызова [`mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_length`](../../docs/core_catalog/bindings/db.lm2#L4896):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_length(input_opts input_str_max_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-594)

  Источник: [mongoc-client-side-encryption.h:241](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7bdbb52acfa6f9ea).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_length](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L241)

- [`db\document\mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/db.lm2#L4906)

  **Форма вызова [`mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/db.lm2#L4906):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_query_length(input_opts input_str_max_query_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-603)

  Источник: [mongoc-client-side-encryption.h:245](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L245)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_31ac4dc325d06158).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_query_length](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L245)

- [`db\document\mongoc_client_encryption_encrypt_string_substring_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/db.lm2#L4916)

  **Форма вызова [`mongoc_client_encryption_encrypt_string_substring_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/db.lm2#L4916):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_substring_opts_set_str_min_query_length(input_opts input_str_min_query_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-612)

  Источник: [mongoc-client-side-encryption.h:249](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L249)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_42578e086de3c277).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_string_substring_opts_set_str_min_query_length](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L249)

- [`db\document\mongoc_client_encryption_encrypt_string_suffix_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12417)

  **Форма вызова [`mongoc_client_encryption_encrypt_string_suffix_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12417):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_suffix_opts_destroy(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-556)

  Источник: [mongoc-client-side-encryption.h:218](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L218) · [mongoc-client-side-encryption.c:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-client-side-encryption.c#L556)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_aea404f04c36a769).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_string_suffix_opts_destroy](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L218)

- [`db\document\mongoc_client_encryption_encrypt_string_suffix_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9957)

  Суффикс выбирает

  **Форма вызова [`mongoc_client_encryption_encrypt_string_suffix_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9957):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_suffix_opts_new()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [mongoc-client-side-encryption.c:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-550)

  Источник: [mongoc-client-side-encryption.c:548](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.c#L548) · [mongoc-client-side-encryption.h:209](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L209)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e1c58a9ea9913773).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_string_suffix_opts_new](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L209)

- [`db\document\mongoc_client_encryption_encrypt_string_suffix_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/db.lm2#L4927)

  **Форма вызова [`mongoc_client_encryption_encrypt_string_suffix_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/db.lm2#L4927):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_suffix_opts_set_str_max_query_length(input_opts input_str_max_query_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-562)

  Источник: [mongoc-client-side-encryption.h:233](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L233)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_14b492fc86bc67b1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_string_suffix_opts_set_str_max_query_length](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L233)

- [`db\document\mongoc_client_encryption_encrypt_string_suffix_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/db.lm2#L4937)

  **Форма вызова [`mongoc_client_encryption_encrypt_string_suffix_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/db.lm2#L4937):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_encrypt_string_suffix_opts_set_str_min_query_length(input_opts input_str_min_query_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-571)

  Источник: [mongoc-client-side-encryption.h:237](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L237)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ebe543cce5242b13).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_string_suffix_opts_set_str_min_query_length](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L237)

- [`db\document\mongoc_client_encryption_encrypt_text_opts_destroy`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_251e5bf103bd9b61)

  **Форма вызова `mongoc_client_encryption_encrypt_text_opts_destroy`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-793)

  Источник: [mongoc-client-side-encryption.h:493](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L493)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_251e5bf103bd9b61).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_text_opts_destroy](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L493)

- [`db\document\mongoc_client_encryption_encrypt_text_opts_new`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5e4ea0c384a925ef)

  **Форма вызова `mongoc_client_encryption_encrypt_text_opts_new`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-787)

  Источник: [mongoc-client-side-encryption.h:489](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L489)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5e4ea0c384a925ef).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_text_opts_new](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L489)

- [`db\document\mongoc_client_encryption_encrypt_text_opts_set_case_sensitive`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_79760b47de1ba220)

  **Форма вызова `mongoc_client_encryption_encrypt_text_opts_set_case_sensitive`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-806)

  Источник: [mongoc-client-side-encryption.h:502](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L502)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_79760b47de1ba220).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_text_opts_set_case_sensitive](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L502)

- [`db\document\mongoc_client_encryption_encrypt_text_opts_set_diacritic_sensitive`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_eae5c74e339f711e)

  **Форма вызова `mongoc_client_encryption_encrypt_text_opts_set_diacritic_sensitive`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-813)

  Источник: [mongoc-client-side-encryption.h:506](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L506)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_eae5c74e339f711e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_text_opts_set_diacritic_sensitive](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L506)

- [`db\document\mongoc_client_encryption_encrypt_text_opts_set_prefix`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_150595cfb49429f9)

  **Форма вызова `mongoc_client_encryption_encrypt_text_opts_set_prefix`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-763)

  Источник: [mongoc-client-side-encryption.h:474](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L474)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_150595cfb49429f9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_text_opts_set_prefix](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L474)

- [`db\document\mongoc_client_encryption_encrypt_text_opts_set_substring`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cbd8f0858b600a66)

  **Форма вызова `mongoc_client_encryption_encrypt_text_opts_set_substring`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-779)

  Источник: [mongoc-client-side-encryption.h:484](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L484)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cbd8f0858b600a66).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_text_opts_set_substring](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L484)

- [`db\document\mongoc_client_encryption_encrypt_text_opts_set_suffix`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_d127e8697c2502f6)

  **Форма вызова `mongoc_client_encryption_encrypt_text_opts_set_suffix`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-771)

  Источник: [mongoc-client-side-encryption.h:479](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L479)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d127e8697c2502f6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_text_opts_set_suffix](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L479)

- [`db\document\mongoc_client_encryption_encrypt_text_prefix_opts_destroy`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3bf729e5c15e0c97)

  **Форма вызова `mongoc_client_encryption_encrypt_text_prefix_opts_destroy`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-695)

  Источник: [mongoc-client-side-encryption.h:435](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L435) · [mongoc-client-side-encryption.c:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-client-side-encryption.c#L695)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3bf729e5c15e0c97).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_text_prefix_opts_destroy](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L435)

- [`db\document\mongoc_client_encryption_encrypt_text_prefix_opts_new`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_508eb32a2855d172)

  -------------------------------------------------------------------------- Устаревшие оболочки "text" API . Они пересылаются на эквиваленты "string". --------------------------------------------------------------------------

  **Форма вызова `mongoc_client_encryption_encrypt_text_prefix_opts_new`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-677)

  Источник: [mongoc-client-side-encryption.c:672](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.c#L672) · [mongoc-client-side-encryption.h:423](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L423)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_508eb32a2855d172).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_text_prefix_opts_new](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L423)

- [`db\document\mongoc_client_encryption_encrypt_text_prefix_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0f4b67954e586ddc)

  **Форма вызова `mongoc_client_encryption_encrypt_text_prefix_opts_set_str_max_query_length`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-714)

  Источник: [mongoc-client-side-encryption.h:446](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L446)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0f4b67954e586ddc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_text_prefix_opts_set_str_max_query_length](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L446)

- [`db\document\mongoc_client_encryption_encrypt_text_prefix_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_1d9d0a9e8e69f56e)

  **Форма вызова `mongoc_client_encryption_encrypt_text_prefix_opts_set_str_min_query_length`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-721)

  Источник: [mongoc-client-side-encryption.h:450](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L450)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1d9d0a9e8e69f56e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_text_prefix_opts_set_str_min_query_length](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L450)

- [`db\document\mongoc_client_encryption_encrypt_text_substring_opts_destroy`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cde65274a181458c)

  **Форма вызова `mongoc_client_encryption_encrypt_text_substring_opts_destroy`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-707)

  Источник: [mongoc-client-side-encryption.h:442](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L442) · [mongoc-client-side-encryption.c:707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-client-side-encryption.c#L707)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cde65274a181458c).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_text_substring_opts_destroy](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L442)

- [`db\document\mongoc_client_encryption_encrypt_text_substring_opts_new`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_0ed7cae4f41e5a59)

  **Форма вызова `mongoc_client_encryption_encrypt_text_substring_opts_new`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-689)

  Источник: [mongoc-client-side-encryption.h:431](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L431)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0ed7cae4f41e5a59).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_text_substring_opts_new](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L431)

- [`db\document\mongoc_client_encryption_encrypt_text_substring_opts_set_str_max_length`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bcc5bc4ded5a6580)

  **Форма вызова `mongoc_client_encryption_encrypt_text_substring_opts_set_str_max_length`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-742)

  Источник: [mongoc-client-side-encryption.h:462](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L462)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bcc5bc4ded5a6580).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_text_substring_opts_set_str_max_length](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L462)

- [`db\document\mongoc_client_encryption_encrypt_text_substring_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e6a84daecb1c7856)

  **Форма вызова `mongoc_client_encryption_encrypt_text_substring_opts_set_str_max_query_length`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-749)

  Источник: [mongoc-client-side-encryption.h:466](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L466)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e6a84daecb1c7856).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_text_substring_opts_set_str_max_query_length](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L466)

- [`db\document\mongoc_client_encryption_encrypt_text_substring_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c92c65cf382c9a15)

  **Форма вызова `mongoc_client_encryption_encrypt_text_substring_opts_set_str_min_query_length`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-756)

  Источник: [mongoc-client-side-encryption.h:470](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L470)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c92c65cf382c9a15).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_text_substring_opts_set_str_min_query_length](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L470)

- [`db\document\mongoc_client_encryption_encrypt_text_suffix_opts_destroy`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7a7fcb2b0fa79edb)

  **Форма вызова `mongoc_client_encryption_encrypt_text_suffix_opts_destroy`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-701)

  Источник: [mongoc-client-side-encryption.h:439](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L439) · [mongoc-client-side-encryption.c:701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-client-side-encryption.c#L701)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7a7fcb2b0fa79edb).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_text_suffix_opts_destroy](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L439)

- [`db\document\mongoc_client_encryption_encrypt_text_suffix_opts_new`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_36e2bbbaee0a5e90)

  **Форма вызова `mongoc_client_encryption_encrypt_text_suffix_opts_new`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-683)

  Источник: [mongoc-client-side-encryption.h:427](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L427)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_36e2bbbaee0a5e90).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_text_suffix_opts_new](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L427)

- [`db\document\mongoc_client_encryption_encrypt_text_suffix_opts_set_str_max_query_length`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_45838d6580c18da0)

  **Форма вызова `mongoc_client_encryption_encrypt_text_suffix_opts_set_str_max_query_length`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-728)

  Источник: [mongoc-client-side-encryption.h:454](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L454)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_45838d6580c18da0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_text_suffix_opts_set_str_max_query_length](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L454)

- [`db\document\mongoc_client_encryption_encrypt_text_suffix_opts_set_str_min_query_length`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_669d38d6b9978504)

  **Форма вызова `mongoc_client_encryption_encrypt_text_suffix_opts_set_str_min_query_length`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client-side-encryption.c:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-735)

  Источник: [mongoc-client-side-encryption.h:458](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L458)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_669d38d6b9978504).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_encrypt_text_suffix_opts_set_str_min_query_length](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L458)

### Контекст и параметры шифрования

| Аргументы | Назначение и использование |
| --- | --- |
| `client`, `client_encryption`, `enc` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `opts` | Параметры запроса удостоверений, токен и его срок действия. Audience/resource выбирает сервис, для которого запрашивается токен. |
| `tls_opts` | Схемы защищаемых полей, параметры TLS и дополнительные настройки. bypass-флаги выбирают участие автоматического шифрования и анализа запросов. |

- [`db\document\mongoc_client_encryption_destroy`](../../docs/core_catalog/bindings/db.lm2#L12453)

  **Форма вызова [`mongoc_client_encryption_destroy`](../../docs/core_catalog/bindings/db.lm2#L12453):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_destroy(input_client_encryption)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [mongoc-client-side-encryption.c:1308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1308) · [mongoc-client-side-encryption.c:2511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-2511)

  Источник: [mongoc-client-side-encryption.h:176](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L176)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b083bd735cac30f7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_destroy](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L176)

- [`db\document\mongoc_client_encryption_get_crypt_shared_version`](../../docs/core_catalog/bindings/db.lm2#L12463)

  **Форма вызова [`mongoc_client_encryption_get_crypt_shared_version`](../../docs/core_catalog/bindings/db.lm2#L12463):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_get_crypt_shared_version(input_enc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:3472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-3472)

  Источник: [mongoc-client-side-encryption.h:405](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L405)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_42695f2b3c0c8887).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_get_crypt_shared_version](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L405)

- [`db\document\mongoc_client_encryption_new`](../../docs/core_catalog/bindings/db.lm2#L4976)

  **Форма вызова [`mongoc_client_encryption_new`](../../docs/core_catalog/bindings/db.lm2#L4976):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_new(input_opts input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [mongoc-client-side-encryption.c:1298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-1298) · [mongoc-client-side-encryption.c:2445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-2445)

  Источник: [mongoc-client-side-encryption.h:173](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L173) · [error.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/error.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a50ed8b5430bd28d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_new](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L173)

- [`db\document\mongoc_client_encryption_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12426)

  **Форма вызова [`mongoc_client_encryption_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L12426):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_opts_destroy(input_opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-260)

  Источник: [mongoc-client-side-encryption.h:136](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_317e33ac9fd02346).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_opts_destroy](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L136)

- [`db\document\mongoc_client_encryption_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9965)

  **Форма вызова [`mongoc_client_encryption_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9965):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_opts_new()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [mongoc-client-side-encryption.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-254)

  Источник: [mongoc-client-side-encryption.h:133](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c96899defe2a279b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_opts_new](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L133)

- [`db\document\mongoc_client_encryption_opts_set_tls_opts`](../../docs/core_catalog/bindings/db.lm2#L4999)

  **Форма вызова [`mongoc_client_encryption_opts_set_tls_opts`](../../docs/core_catalog/bindings/db.lm2#L4999):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_opts_set_tls_opts(input_opts input_tls_opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-313)

  Источник: [mongoc-client-side-encryption.h:151](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L151) · [bson_t.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson_t.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1bea4571014f9c9d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_opts_set_tls_opts](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L151)

- [`db\document\mongoc_client_get_crypt_shared_version`](../../docs/core_catalog/bindings/db.lm2#L11163)

  **Форма вызова [`mongoc_client_get_crypt_shared_version`](../../docs/core_catalog/bindings/db.lm2#L11163):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_crypt_shared_version(input_client)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:3483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-3483)

  Источник: [mongoc-client.h:271](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L271) · [mongoc-client-private.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-client-private.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8d6a1c5e53fa01c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)
