# Документные базы данных

Документные базы данных — библиотеки libbson, MongoDB C Driver и utf8proc.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\document`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libbson, MongoDB C Driver и utf8proc | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L959) | Построение BSON-документов и клиентский API MongoDB. |

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Клиенты, серверы и параметры соединения](db-document--connection.ru.md) | 89 |
| [Коллекции, запросы и индексы](db-document--collections.ru.md) | 73 |
| [Пакетные изменения](db-document--bulk.ru.md) | 114 |
| [Сессии, транзакции и гарантии](db-document--transactions.ru.md) | 99 |
| [Шифрование и управление ключами](db-document--encryption.ru.md) | 103 |
| [Наблюдение и диагностика](db-document--monitoring.ru.md) | 136 |
| [Протокол и сетевые потоки](db-document--protocol.ru.md) | 115 |

## Содержание

- [Удостоверения и токены доступа](#purpose-authentication)
- [Базы данных](#purpose-databases)
- [Документы и значения](#purpose-values)
- [Курсоры и change streams](#purpose-cursor)
- [Потоковое хранение файлов](#purpose-files)
- [Unicode и нормализация текста](#purpose-unicode)
- [Инициализация и ресурсы](#purpose-runtime)

<a id="purpose-authentication"></a>
## Удостоверения и токены доступа

Обработчик аутентификации получает параметры запроса и возвращает учётные данные. OIDC, GCP и Azure имеют отдельные объекты токенов, сроки действия и операции освобождения.

| Аргументы | Назначение и использование |
| --- | --- |
| `client`, `pool` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error`, `out` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `params`, `req`, `cred`, `opts`, `token`, `access_token`, `token_resource`, `metadata_path` | Параметры запроса удостоверений, токен и его срок действия. Audience/resource выбирает сервис, для которого запрашивается токен. |
| `callback`, `fn`, `opt_port`, `opt_extra_headers`, `userdata`, `user_data`, `opt_host`, `opt_imds_host` | Обработчик получения удостоверений, его пользовательские данные и параметры обращения к сервису токенов. |

- [`db\document\gcp_access_token_destroy`](../../docs/core_catalog/bindings/db.lm2#L12153)

  Уничтожить и обнулить token сервисной учетной записи GCP.

  **Форма вызова [`gcp_access_token_destroy`](../../docs/core_catalog/bindings/db.lm2#L12153):**

  ```lm2
  db\document\mongo_c_driver\gcp_access_token_destroy(input_token)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [service-gcp.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.c&lang=ru#line-107)

  Источник: [service-gcp.h:83](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/service-gcp.h#L83) · [service-gcp.h:89](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/service-gcp.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a6878b3a0c579308).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\gcp_access_token_from_gcp_server`](../../docs/core_catalog/bindings/db.lm2#L2965)

  Попытайтесь получить новый token сервисной учетной записи GCP с сервера метаданных GCP.

  **Результат:** true При успехе false В противном случае. Устанавливает ошибку через `error`

  **Форма вызова [`gcp_access_token_from_gcp_server`](../../docs/core_catalog/bindings/db.lm2#L2965):**

  ```lm2
  db\document\mongo_c_driver\gcp_access_token_from_gcp_server(input_out input_opt_host input_opt_port input_opt_extra_headers input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [service-gcp.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.c&lang=ru#line-162)

  Источник: [service-gcp.h:108](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/service-gcp.h#L108) · [service-gcp.h:126](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/service-gcp.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9c0d881ae2ab1bd3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\gcp_access_token_try_parse_from_json`](../../docs/core_catalog/bindings/db.lm2#L2983)

  Попробуйте проанализировать token доступа GCP из ответа сервера метаданных JSON.

  **Результат:** true, если 'out' был успешно инициализирован token.
  ложь в противном случае

  **Форма вызова [`gcp_access_token_try_parse_from_json`](../../docs/core_catalog/bindings/db.lm2#L2983):**

  ```lm2
  db\document\mongo_c_driver\gcp_access_token_try_parse_from_json(input_out input_json input_len input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [service-gcp.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.c&lang=ru#line-116)

  Источник: [service-gcp.h:92](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/service-gcp.h#L92) · [service-gcp.h:106](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/service-gcp.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_562d8007c6b25662).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\gcp_request_destroy`](../../docs/core_catalog/bindings/db.lm2#L12143)

  Уничтожить запрос GCP, созданный с помощью gcp_request_init().

  **Форма вызова [`gcp_request_destroy`](../../docs/core_catalog/bindings/db.lm2#L12143):**

  ```lm2
  db\document\mongo_c_driver\gcp_request_destroy(input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [service-gcp.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.c&lang=ru#line-92)

  Источник: [service-gcp.h:75](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/service-gcp.h#L75) · [service-gcp.h:81](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/service-gcp.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a163e8c5103240e3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\gcp_request_init`](../../docs/core_catalog/bindings/db.lm2#L2945)

  Инициализируйте новый запрос GCP HTTP .

  **Результат:** true При успехе false В противном случае. Устанавливает ошибку через `error`

  **Форма вызова [`gcp_request_init`](../../docs/core_catalog/bindings/db.lm2#L2945):**

  ```lm2
  db\document\mongo_c_driver\gcp_request_init(input_req input_metadata_path input_opt_audience input_opt_host input_opt_port input_opt_extra_headers)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [service-gcp.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.c&lang=ru#line-31)

  Источник: [service-gcp.h:50](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/service-gcp.h#L50) · [service-gcp.h:67](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/service-gcp.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_342e06d4c6a0c10c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mcd_azure_access_token_destroy`](../../docs/core_catalog/bindings/db.lm2#L12183)

  Уничтожить и обнулить object token доступа

  **Форма вызова [`mcd_azure_access_token_destroy`](../../docs/core_catalog/bindings/db.lm2#L12183):**

  ```lm2
  db\document\mongo_c_driver\mcd_azure_access_token_destroy(input_token)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mcd-azure.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.c&lang=ru#line-179)

  Источник: [mcd-azure.h:66](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-azure.h#L66) · [mcd-azure.h:72](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-azure.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c6a0b364b1580501).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mcd_azure_access_token_from_imds`](../../docs/core_catalog/bindings/db.lm2#L2198)

  Попытайтесь получить новый token доступа OAuth2 с сервера Azure IMDS HTTP .

  **Результат:** true При успехе false В противном случае. Устанавливает ошибку через `error`

  **Форма вызова [`mcd_azure_access_token_from_imds`](../../docs/core_catalog/bindings/db.lm2#L2198):**

  ```lm2
  db\document\mongo_c_driver\mcd_azure_access_token_from_imds(input_out input_token_resource input_opt_imds_host input_opt_port input_opt_extra_headers input_opt_timer input_opt_client_id input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mcd-azure.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.c&lang=ru#line-191)

  Источник: [mcd-azure.h:122](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-azure.h#L122) · [mcd-azure.h:140](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-azure.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d72878e02fdc0003).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mcd_azure_access_token_try_init_from_json_str`](../../docs/core_catalog/bindings/db.lm2#L3019)

  Попробуйте проанализировать token доступа Azure из ответа метаданных IMDS JSON.

  **Результат:** true, если 'out' был успешно инициализирован token.
  ложь в противном случае

  **Форма вызова [`mcd_azure_access_token_try_init_from_json_str`](../../docs/core_catalog/bindings/db.lm2#L3019):**

  ```lm2
  db\document\mongo_c_driver\mcd_azure_access_token_try_init_from_json_str(input_out input_json input_len input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mcd-azure.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.c&lang=ru#line-102)

  Источник: [mcd-azure.h:46](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-azure.h#L46) · [mcd-azure.h:61](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-azure.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cab7d8908fef94df).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mcd_azure_imds_request_destroy`](../../docs/core_catalog/bindings/db.lm2#L12193)

  Уничтожить запрос IMDS, созданный с помощью mcd_azure_imds_request_init().

  **Форма вызова [`mcd_azure_imds_request_destroy`](../../docs/core_catalog/bindings/db.lm2#L12193):**

  ```lm2
  db\document\mongo_c_driver\mcd_azure_imds_request_destroy(input_req)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mcd-azure.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.c&lang=ru#line-92)

  Источник: [mcd-azure.h:114](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-azure.h#L114) · [mcd-azure.h:120](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-azure.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_03b9da6c1ab47a33).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mcd_azure_imds_request_init`](../../docs/core_catalog/bindings/db.lm2#L3041)

  Инициализируйте новый запрос IMDS HTTP .

  **Результат:** true При успехе.
  ложь В противном случае.

  **Форма вызова [`mcd_azure_imds_request_init`](../../docs/core_catalog/bindings/db.lm2#L3041):**

  ```lm2
  db\document\mongo_c_driver\mcd_azure_imds_request_init(input_req input_token_resource input_opt_imds_host input_opt_port input_opt_extra_headers input_opt_client_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mcd-azure.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.c&lang=ru#line-32)

  Источник: [mcd-azure.h:91](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-azure.h#L91) · [mcd-azure.h:107](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-azure.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b3899b83a4ceb8f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_auto_encryption_opts_set_kms_credential_provider_callback`](../../docs/core_catalog/bindings/db.lm2#L3729)

  **Форма вызова [`mongoc_auto_encryption_opts_set_kms_credential_provider_callback`](../../docs/core_catalog/bindings/db.lm2#L3729):**

  ```lm2
  db\document\mongo_c_driver\mongoc_auto_encryption_opts_set_kms_credential_provider_callback(input_opts input_fn input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-232)

  Источник: [mongoc-client-side-encryption.h:108](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4ee225e7e687d999).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_auto_encryption_opts_set_kms_credential_provider_callback](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L108)

- [`db\document\mongoc_client_encryption_opts_set_kms_credential_provider_callback`](../../docs/core_catalog/bindings/db.lm2#L4963)

  **Форма вызова [`mongoc_client_encryption_opts_set_kms_credential_provider_callback`](../../docs/core_catalog/bindings/db.lm2#L4963):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_opts_set_kms_credential_provider_callback(input_opts input_fn input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-side-encryption.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-323)

  Источник: [mongoc-client-side-encryption.h:154](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_56f15609536fc29e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mongoc_client_encryption_opts_set_kms_credential_provider_callback](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-side-encryption.h#L154)

- [`db\document\mongoc_client_pool_set_oidc_callback`](../../docs/core_catalog/bindings/db.lm2#L5308)

  **Форма вызова [`mongoc_client_pool_set_oidc_callback`](../../docs/core_catalog/bindings/db.lm2#L5308):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_set_oidc_callback(input_pool input_callback)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client-pool.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=ru#line-695)

  Источник: [mongoc-client-pool.h:88](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-pool.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0a755d94546b3eb8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_set_oidc_callback`](../../docs/core_catalog/bindings/db.lm2#L5849)

  **Форма вызова [`mongoc_client_set_oidc_callback`](../../docs/core_catalog/bindings/db.lm2#L5849):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_oidc_callback(input_client input_callback)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client.c:2800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2800)

  Источник: [mongoc-client.h:281](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L281) · [mongoc-client-private.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-client-private.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ea67f03b8a6142a7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_callback_destroy`](../../docs/core_catalog/bindings/db.lm2#L12811)

  **Форма вызова [`mongoc_oidc_callback_destroy`](../../docs/core_catalog/bindings/db.lm2#L12811):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_callback_destroy(input_callback)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-oidc-callback.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-68)

  Источник: [mongoc-oidc-callback.h:43](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-oidc-callback.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a356454075850683).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_callback_get_fn`](../../docs/core_catalog/bindings/db.lm2#L11425)

  **Форма вызова [`mongoc_oidc_callback_get_fn`](../../docs/core_catalog/bindings/db.lm2#L11425):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_callback_get_fn(input_callback)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-oidc-callback.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-76)

  Источник: [mongoc-oidc-callback.h:46](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-oidc-callback.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_995c1d334d8efa76).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_callback_get_user_data`](../../docs/core_catalog/bindings/db.lm2#L11434)

  **Форма вызова [`mongoc_oidc_callback_get_user_data`](../../docs/core_catalog/bindings/db.lm2#L11434):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_callback_get_user_data(input_callback)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-oidc-callback.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-83)

  Источник: [mongoc-oidc-callback.h:49](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-oidc-callback.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b33d529c9fcf0ece).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_callback_new`](../../docs/core_catalog/bindings/db.lm2#L9344)

  **Форма вызова [`mongoc_oidc_callback_new`](../../docs/core_catalog/bindings/db.lm2#L9344):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_callback_new(input_fn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-oidc-callback.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-44)

  Источник: [mongoc-oidc-callback.h:37](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-oidc-callback.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_52ce8d64f2801344).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_callback_new_with_user_data`](../../docs/core_catalog/bindings/db.lm2#L2236)

  **Форма вызова [`mongoc_oidc_callback_new_with_user_data`](../../docs/core_catalog/bindings/db.lm2#L2236):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_callback_new_with_user_data(input_fn input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-oidc-callback.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-56)

  Источник: [mongoc-oidc-callback.h:40](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-oidc-callback.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_be0ea1d344df17e2).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_callback_params_cancel_with_timeout`](../../docs/core_catalog/bindings/db.lm2#L12802)

  **Форма вызова [`mongoc_oidc_callback_params_cancel_with_timeout`](../../docs/core_catalog/bindings/db.lm2#L12802):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_callback_params_cancel_with_timeout(input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-oidc-callback.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-181)

  Источник: [mongoc-oidc-callback.h:67](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-oidc-callback.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d3b387a39ce2d63c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_callback_params_get_timeout`](../../docs/core_catalog/bindings/db.lm2#L11397)

  **Форма вызова [`mongoc_oidc_callback_params_get_timeout`](../../docs/core_catalog/bindings/db.lm2#L11397):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_callback_params_get_timeout(input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-oidc-callback.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-144)

  Источник: [mongoc-oidc-callback.h:61](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-oidc-callback.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c7ed0bef887e47b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_callback_params_get_user_data`](../../docs/core_catalog/bindings/db.lm2#L11415)

  **Форма вызова [`mongoc_oidc_callback_params_get_user_data`](../../docs/core_catalog/bindings/db.lm2#L11415):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_callback_params_get_user_data(input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-oidc-callback.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-130)

  Источник: [mongoc-oidc-callback.h:58](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-oidc-callback.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ce44baf9e59a48f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_callback_params_get_username`](../../docs/core_catalog/bindings/db.lm2#L11388)

  **Форма вызова [`mongoc_oidc_callback_params_get_username`](../../docs/core_catalog/bindings/db.lm2#L11388):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_callback_params_get_username(input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-oidc-callback.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-166)

  Источник: [mongoc-oidc-callback.h:64](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-oidc-callback.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9676240889dd5962).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_callback_params_get_version`](../../docs/core_catalog/bindings/db.lm2#L11406)

  **Форма вызова [`mongoc_oidc_callback_params_get_version`](../../docs/core_catalog/bindings/db.lm2#L11406):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_callback_params_get_version(input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-oidc-callback.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-116)

  Источник: [mongoc-oidc-callback.h:55](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-oidc-callback.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7f4e2ae11c2700bf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_callback_set_user_data`](../../docs/core_catalog/bindings/db.lm2#L7654)

  **Форма вызова [`mongoc_oidc_callback_set_user_data`](../../docs/core_catalog/bindings/db.lm2#L7654):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_callback_set_user_data(input_callback input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-oidc-callback.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-90)

  Источник: [mongoc-oidc-callback.h:52](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-oidc-callback.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_161ad105451cfbb1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_credential_destroy`](../../docs/core_catalog/bindings/db.lm2#L12820)

  **Форма вызова [`mongoc_oidc_credential_destroy`](../../docs/core_catalog/bindings/db.lm2#L12820):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_credential_destroy(input_cred)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-oidc-callback.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-238)

  Источник: [mongoc-oidc-callback.h:76](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-oidc-callback.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_818ec5aba9ad874a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_credential_get_access_token`](../../docs/core_catalog/bindings/db.lm2#L11444)

  **Форма вызова [`mongoc_oidc_credential_get_access_token`](../../docs/core_catalog/bindings/db.lm2#L11444):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_credential_get_access_token(input_cred)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-oidc-callback.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-247)

  Источник: [mongoc-oidc-callback.h:79](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-oidc-callback.h#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c24e56a89676c9b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_credential_get_expires_in`](../../docs/core_catalog/bindings/db.lm2#L11453)

  **Форма вызова [`mongoc_oidc_credential_get_expires_in`](../../docs/core_catalog/bindings/db.lm2#L11453):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_credential_get_expires_in(input_cred)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-oidc-callback.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-254)

  Источник: [mongoc-oidc-callback.h:82](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-oidc-callback.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d9c646b9999cdc18).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_credential_new`](../../docs/core_catalog/bindings/db.lm2#L1226)

  **Форма вызова [`mongoc_oidc_credential_new`](../../docs/core_catalog/bindings/db.lm2#L1226):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_credential_new(input_access_token)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-oidc-callback.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-203)

  Источник: [mongoc-oidc-callback.h:70](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-oidc-callback.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a6234ebf70003043).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_credential_new_with_expires_in`](../../docs/core_catalog/bindings/db.lm2#L2057)

  **Форма вызова [`mongoc_oidc_credential_new_with_expires_in`](../../docs/core_catalog/bindings/db.lm2#L2057):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_credential_new_with_expires_in(input_access_token input_expires_in)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-oidc-callback.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-218)

  Источник: [mongoc-oidc-callback.h:73](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-oidc-callback.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6a79dcee09dbea18).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_credentials`](../../docs/core_catalog/bindings/db.lm2#L11919)

  **Форма вызова [`mongoc_uri_get_credentials`](../../docs/core_catalog/bindings/db.lm2#L11919):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_credentials(input_uri)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-uri.c:2148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2148)

  Источник: [mongoc-uri.h:189](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L189) · [mongoc-uri.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.c#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b3133f8480074e3e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

<a id="purpose-databases"></a>
## Базы данных

Объект базы получают у клиента по имени. Через него выполняют команды, находят коллекции и читают метаданные; освобождение клиентского объекта базы отделено от удаления базы на сервере.

| Аргументы | Назначение и использование |
| --- | --- |
| `database`, `client`, `db` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error`, `reply` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `uri`, `username`, `name`, `password` | Имя базы/коллекции либо адрес и параметры подключения. URI-методы читают или меняют отдельную option; fallback возвращается при отсутствии значения. |
| `command`, `pipeline` | BSON-описание команды, pipeline, условия выбора или новых данных. Для нескольких документов n_documents задаёт число элементов массива. |
| `opts`, `read_prefs` | Опции выполнения и правила чтения/подтверждения записи. Передают готовый документ опций или подготовленный объект read/write concern нужной операции. |

- [`db\document\mongoc_client_find_databases`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e31ef7b9bb0807ff)

  **Форма вызова `mongoc_client_find_databases`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client.c:2318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2318)

  Источник: [mongoc-client.h:205](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L205) · [mongoc-client-private.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-client-private.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e31ef7b9bb0807ff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_find_databases_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5802)

  **Форма вызова [`mongoc_client_find_databases_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5802):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_find_databases_with_opts(input_client input_opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client.c:2329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2329)

  Источник: [mongoc-client.h:209](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L209) · [mongoc-client-private.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-client-private.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9d2f72bfe741a166).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_get_database`](../../docs/core_catalog/bindings/db.lm2#L5523)

  --------------------------------------------------------------------------

  **Результат:** Недавно выделенный mongoc_database_t.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Фрагмент исходного примера:**

  ```c

  mongoc_client_set_error_api(client, 2);

  bson_init(&ping);
  bson_append_int32(&ping, "ping", 4, 1);
  database = mongoc_client_get_database(client, "test");
  r = mongoc_database_command_with_opts(database, &ping, NULL, NULL, &reply, &error);

  if (r) {
     str = bson_as_canonical_extended_json(&reply, NULL);
     fprintf(stdout, "%s\n", str);
     bson_free(str);
  } else {
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0 и включённые уведомления о сторонних компонентах. Пример не запускался (NOT_RUN). Условия запуска: Локальный или тестовый MongoDB без обязательных TLS и SCRAM; URI/host/port задаются через argv.

  **Форма вызова [`mongoc_client_get_database`](../../docs/core_catalog/bindings/db.lm2#L5523):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_database(input_client input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client.c:1359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1359)

  Источник: [mongoc-client.c:1336](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.c#L1336) · [mongoc-client.h:183](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L183)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_62a64e8fced6fc86).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_get_database_names`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cc35e4c18bdadda5)

  **Форма вызова `mongoc_client_get_database_names`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client.c:2273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2273)

  Источник: [mongoc-client.h:197](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L197) · [mongoc-client-private.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-client-private.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cc35e4c18bdadda5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_get_database_names_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5819)

  **Форма вызова [`mongoc_client_get_database_names_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5819):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_database_names_with_opts(input_client input_opts input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client.c:2280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2280)

  Источник: [mongoc-client.h:201](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L201) · [mongoc-client-private.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-client-private.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_191e2615c036862c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_get_default_database`](../../docs/core_catalog/bindings/db.lm2#L12520)

  --------------------------------------------------------------------------

  **Результат:** Недавно выделенный mongoc_database_t или NULL.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_client_get_default_database`](../../docs/core_catalog/bindings/db.lm2#L12520):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_default_database(input_client)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client.c:1389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1389)

  Источник: [mongoc-client.c:1368](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.c#L1368) · [mongoc-client.h:186](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L186)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5de5a4a5d003c75f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_add_user`](../../docs/core_catalog/bindings/db.lm2#L6838)

  mongoc_database_add_user:

  **Результат:** Нет.
  Побочные эффекты: Нет.

  **Форма вызова [`mongoc_database_add_user`](../../docs/core_catalog/bindings/db.lm2#L6838):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_add_user(input_database input_username input_password input_roles input_custom_data input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-database.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-409)

  Источник: [mongoc-database.c:394](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.c#L394) · [mongoc-database.h:49](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b890b27a047bc83e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_command_simple`](../../docs/core_catalog/bindings/db.lm2#L7105)

  **Форма вызова [`mongoc_database_command_simple`](../../docs/core_catalog/bindings/db.lm2#L7105):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_command_simple(input_database input_command input_read_prefs input_reply input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-database.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-181)

  Источник: [mongoc-database.h:97](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L97) · [bson_t.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson_t.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_af6c2b9fdefc5832).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L7031)

  **Фрагмент исходного примера:**

  ```c
  mongoc_client_set_error_api(client, 2);

  bson_init(&ping);
  bson_append_int32(&ping, "ping", 4, 1);
  database = mongoc_client_get_database(client, "test");
  r = mongoc_database_command_with_opts(database, &ping, NULL, NULL, &reply, &error);

  if (r) {
     str = bson_as_canonical_extended_json(&reply, NULL);
     fprintf(stdout, "%s\n", str);
     bson_free(str);
  } else {
     fprintf(stderr, "Ping failure: %s\n", error.message);
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0 и включённые уведомления о сторонних компонентах. Пример не запускался (NOT_RUN). Условия запуска: Локальный или тестовый MongoDB без обязательных TLS и SCRAM; URI/host/port задаются через argv.

  **Форма вызова [`mongoc_database_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L7031):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_command_with_opts(input_database input_command input_read_prefs input_opts input_reply input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-database.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-278)

  Источник: [mongoc-database.h:89](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L89) · [mongoc-ping.c:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/mongo_c_driver/src/libmongoc/examples/mongoc-ping.c#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2e8917531b6840d1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_copy`](../../docs/core_catalog/bindings/db.lm2#L12615)

  --------------------------------------------------------------------------

  **Результат:** Копия этой базы данных.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_database_copy`](../../docs/core_catalog/bindings/db.lm2#L12615):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_copy(input_database)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-database.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-170)

  Источник: [mongoc-database.c:152](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.c#L152) · [mongoc-database.h:66](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_193af88b3674d7e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_destroy`](../../docs/core_catalog/bindings/db.lm2#L12637)

  --------------------------------------------------------------------------

  **Результат:** Нет.

  Побочные эффекты:
  Всё.

  --------------------------------------------------------------------------

  **Фрагмент исходного примера:**

  ```c
        fprintf(stderr, "Ping failure: %s\n", error.message);
     }

     bson_destroy(&ping);
     bson_destroy(&reply);
     mongoc_database_destroy(database);
     mongoc_uri_destroy(uri);
     mongoc_client_destroy(client);

     return r ? 0 : 3;
  }
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0 и включённые уведомления о сторонних компонентах. Пример не запускался (NOT_RUN). Условия запуска: Локальный или тестовый MongoDB без обязательных TLS и SCRAM; URI/host/port задаются через argv.

  **Форма вызова [`mongoc_database_destroy`](../../docs/core_catalog/bindings/db.lm2#L12637):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_destroy(input_database)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-database.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-103)

  Источник: [mongoc-database.c:86](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.c#L86) · [mongoc-database.h:57](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2a3491a3c9cfa3ee).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_drop`](../../docs/core_catalog/bindings/db.lm2#L6907)

  --------------------------------------------------------------------------

  **Результат:** true, если @database был удален.

  Побочные эффекты:

  **Форма вызова [`mongoc_database_drop`](../../docs/core_catalog/bindings/db.lm2#L6907):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_drop(input_database input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-database.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-320)

  Источник: [mongoc-database.c:300](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.c#L300) · [mongoc-database.h:104](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f0dd057c68bc239f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_drop_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6946)

  **Форма вызова [`mongoc_database_drop_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6946):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_drop_with_opts(input_database input_opts input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-database.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-327)

  Источник: [mongoc-database.h:107](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L107) · [mongoc-database-private.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-database-private.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b0b0d4851d08390e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_get_name`](../../docs/core_catalog/bindings/db.lm2#L12625)

  **Форма вызова [`mongoc_database_get_name`](../../docs/core_catalog/bindings/db.lm2#L12625):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_get_name(input_database)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-database.c:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-1229)

  Источник: [mongoc-database.h:40](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L40) · [mongoc-database-private.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-database-private.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_06d5ded3817bb2a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_read_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L7047)

  **Форма вызова [`mongoc_database_read_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L7047):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_read_command_with_opts(input_database input_command input_read_prefs input_opts input_reply input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-database.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-213)

  Источник: [mongoc-database.h:69](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L69) · [bson_t.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson_t.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8cb4afc48659b70d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_read_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L7062)

  **Форма вызова [`mongoc_database_read_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L7062):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_read_write_command_with_opts(input_database input_command input_read_prefs input_opts input_reply input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-database.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-255)

  Источник: [mongoc-database.h:81](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L81) · [bson_t.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson_t.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d7c7368204cd5863).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_remove_all_users`](../../docs/core_catalog/bindings/db.lm2#L6915)

  **Форма вызова [`mongoc_database_remove_all_users`](../../docs/core_catalog/bindings/db.lm2#L6915):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_remove_all_users(input_database input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-database.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-376)

  Источник: [mongoc-database.h:46](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L46) · [mongoc-database-private.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-database-private.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_261b6948e8df8afe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_remove_user`](../../docs/core_catalog/bindings/db.lm2#L6872)

  **Форма вызова [`mongoc_database_remove_user`](../../docs/core_catalog/bindings/db.lm2#L6872):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_remove_user(input_database input_username input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-database.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-356)

  Источник: [mongoc-database.h:43](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L43) · [mongoc-database-private.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-database-private.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b3850f2da0a99c92).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_watch`](../../docs/core_catalog/bindings/db.lm2#L2586)

  **Форма вызова [`mongoc_database_watch`](../../docs/core_catalog/bindings/db.lm2#L2586):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_watch(input_db input_pipeline input_opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-database.c:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-1238)

  Источник: [mongoc-database.h:148](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L148) · [mongoc-database-private.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-database-private.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_33c9d0179f79e9c7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6985)

  **Форма вызова [`mongoc_database_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6985):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_write_command_with_opts(input_database input_command input_opts input_reply input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-database.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-236)

  Источник: [mongoc-database.h:77](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L77) · [bson_t.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson_t.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2f5afc8e46e6e86a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_database`](../../docs/core_catalog/bindings/db.lm2#L11851)

  **Форма вызова [`mongoc_uri_get_database`](../../docs/core_catalog/bindings/db.lm2#L11851):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_database(input_uri)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-uri.c:2506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2506)

  Источник: [mongoc-uri.h:120](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L120) · [mongoc-uri.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.c#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9ba9ca2ede083cba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_database`](../../docs/core_catalog/bindings/db.lm2#L8253)

  **Форма вызова [`mongoc_uri_set_database`](../../docs/core_catalog/bindings/db.lm2#L8253):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_database(input_uri input_database)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-uri.c:2513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2513)

  Источник: [mongoc-uri.h:123](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L123) · [mongoc-uri.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-uri.c#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b8292586ea5fbb18).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

<a id="purpose-values"></a>
## Документы и значения

BCON строит BSON из последовательности описаний полей. Вложенные документы и массивы оформляются собственными границами, а вспомогательные проверки уточняют тип передаваемого значения.

| Аргументы | Назначение и использование |
| --- | --- |
| `_t`, `bson`, `ctx`, `varargs`, `opt`, `val`, `va`, `ap` | BCON получает документ, контекст построения и последовательность маркеров с их значениями. Маркер определяет, как читать следующий аргумент; ctx сохраняет вложенность. |

- [`db\document\bcon_append`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7ecf1043a04a5c44)

  **Форма вызова `bcon_append`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [bson-bcon.c:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=ru#line-929)

  Источник: [bson-bcon.h:197](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.h#L197) · [bson_t.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson_t.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7ecf1043a04a5c44).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_append_ctx`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e9b28f4e23744b63)

  **Форма вызова `bcon_append_ctx`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [bson-bcon.c:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=ru#line-945)

  Источник: [bson-bcon.h:199](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.h#L199) · [bson_t.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson_t.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e9b28f4e23744b63).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_append_ctx_init`](../../docs/core_catalog/bindings/db.lm2#L10053)

  **Форма вызова [`bcon_append_ctx_init`](../../docs/core_catalog/bindings/db.lm2#L10053):**

  ```lm2
  db\document\mongo_c_driver\bcon_append_ctx_init(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bson-bcon.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=ru#line-970)

  Источник: [bson-bcon.h:203](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.h#L203)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3166ceee6269c4db).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_append_ctx_va`](../../docs/core_catalog/bindings/db.lm2#L2253)

  Append_ctx_va использует va_list до тех пор, пока не будет найден NULL, добавляя его в bson по мере обнаружения token. Он может получать или возвращать незавершенный object bson через параметр ctx. Он также может работать с серединой va_list и поэтому может быть заключен в другую function с переменным числом аргументов.

  **Форма вызова [`bcon_append_ctx_va`](../../docs/core_catalog/bindings/db.lm2#L2253):**

  ```lm2
  db\document\mongo_c_driver\bcon_append_ctx_va(input_bson input_ctx input_va)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bson-bcon.c:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=ru#line-740)

  Источник: [bson-bcon.c:721](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.c#L721) · [bson-bcon.h:201](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.h#L201)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1275133e15cd605f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_bool`](../../docs/core_catalog/bindings/db.lm2#L9733)

  **Форма вызова [`bcon_ensure_bool`](../../docs/core_catalog/bindings/db.lm2#L9733):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_bool(input__t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [bson-bcon.h:67 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-67) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38)

  Источник: [bson-bcon.h:67](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9335836ba5ef2fc1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_bool_ptr`](../../docs/core_catalog/bindings/db.lm2#L13111)

  **Форма вызова [`bcon_ensure_bool_ptr`](../../docs/core_catalog/bindings/db.lm2#L13111):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_bool_ptr(input__t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [bson-bcon.h:68 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-68) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38)

  Источник: [bson-bcon.h:68](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8b32f2574fce5fa3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_bson_iter_ptr`](../../docs/core_catalog/bindings/db.lm2#L10073)

  **Форма вызова [`bcon_ensure_bson_iter_ptr`](../../docs/core_catalog/bindings/db.lm2#L10073):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_bson_iter_ptr(input__t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [bson-bcon.h:70 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-70) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38)

  Источник: [bson-bcon.h:70](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.h#L70) · [bson-types.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-types.h#L322)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_83f1d34f4106adaf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_bson_ptr`](../../docs/core_catalog/bindings/db.lm2#L10094)

  **Форма вызова [`bcon_ensure_bson_ptr`](../../docs/core_catalog/bindings/db.lm2#L10094):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_bson_ptr(input__t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [bson-bcon.h:53 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-53) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38)

  Источник: [bson-bcon.h:53](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.h#L53) · [bson_t.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson_t.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f6c214e969092815).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_bson_type`](../../docs/core_catalog/bindings/db.lm2#L1147)

  **Форма вызова [`bcon_ensure_bson_type`](../../docs/core_catalog/bindings/db.lm2#L1147):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_bson_type(input__t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [bson-bcon.h:69 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-69) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38)

  Источник: [bson-bcon.h:69](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9a1a45f368aa7c40).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_const_bson_iter_ptr`](../../docs/core_catalog/bindings/db.lm2#L10115)

  **Форма вызова [`bcon_ensure_const_bson_iter_ptr`](../../docs/core_catalog/bindings/db.lm2#L10115):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_const_bson_iter_ptr(input__t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [bson-bcon.h:71 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-71) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38)

  Источник: [bson-bcon.h:71](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.h#L71) · [bson-types.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-types.h#L322)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8ba80de4dd270c40).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_const_bson_ptr`](../../docs/core_catalog/bindings/db.lm2#L10136)

  **Форма вызова [`bcon_ensure_const_bson_ptr`](../../docs/core_catalog/bindings/db.lm2#L10136):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_const_bson_ptr(input__t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [bson-bcon.h:52 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-52) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38)

  Источник: [bson-bcon.h:52](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.h#L52) · [bson_t.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson_t.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e3b4d78aedb6967e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_const_char_ptr`](../../docs/core_catalog/bindings/db.lm2#L1217)

  **Форма вызова [`bcon_ensure_const_char_ptr`](../../docs/core_catalog/bindings/db.lm2#L1217):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_const_char_ptr(input__t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [bson-bcon.h:48 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-48) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38)

  Источник: [bson-bcon.h:48](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c199d417c8c57112).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_const_char_ptr_ptr`](../../docs/core_catalog/bindings/db.lm2#L1298)

  **Форма вызова [`bcon_ensure_const_char_ptr_ptr`](../../docs/core_catalog/bindings/db.lm2#L1298):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_const_char_ptr_ptr(input__t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [bson-bcon.h:49 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-49) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38)

  Источник: [bson-bcon.h:49](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_979a1259bb22e72f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_const_decimal128_ptr`](../../docs/core_catalog/bindings/db.lm2#L10104)

  **Форма вызова [`bcon_ensure_const_decimal128_ptr`](../../docs/core_catalog/bindings/db.lm2#L10104):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_const_decimal128_ptr(input__t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [bson-bcon.h:66 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-66) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38)

  Источник: [bson-bcon.h:66](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.h#L66) · [bson-types.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson-types.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bf21ba39aef3fc55).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_const_oid_ptr`](../../docs/core_catalog/bindings/db.lm2#L10125)

  **Форма вызова [`bcon_ensure_const_oid_ptr`](../../docs/core_catalog/bindings/db.lm2#L10125):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_const_oid_ptr(input__t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [bson-bcon.h:60 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-60) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38)

  Источник: [bson-bcon.h:60](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_132ed5c6477efd15).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_const_oid_ptr_ptr`](../../docs/core_catalog/bindings/db.lm2#L13121)

  **Форма вызова [`bcon_ensure_const_oid_ptr_ptr`](../../docs/core_catalog/bindings/db.lm2#L13121):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_const_oid_ptr_ptr(input__t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [bson-bcon.h:61 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-61) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38)

  Источник: [bson-bcon.h:61](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1ff30035e255e1e4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_const_uint8_ptr`](../../docs/core_catalog/bindings/db.lm2#L1888)

  **Форма вызова [`bcon_ensure_const_uint8_ptr`](../../docs/core_catalog/bindings/db.lm2#L1888):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_const_uint8_ptr(input__t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [bson-bcon.h:56 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-56) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38)

  Источник: [bson-bcon.h:56](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a0afdbe2da5ba995).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_const_uint8_ptr_ptr`](../../docs/core_catalog/bindings/db.lm2#L1898)

  **Форма вызова [`bcon_ensure_const_uint8_ptr_ptr`](../../docs/core_catalog/bindings/db.lm2#L1898):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_const_uint8_ptr_ptr(input__t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [bson-bcon.h:57 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-57) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38)

  Источник: [bson-bcon.h:57](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1be354de664ff468).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_double`](../../docs/core_catalog/bindings/db.lm2#L1918)

  **Форма вызова [`bcon_ensure_double`](../../docs/core_catalog/bindings/db.lm2#L1918):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_double(input__t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [bson-bcon.h:50 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-50) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38)

  Источник: [bson-bcon.h:50](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5111e71aaf0ced66).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_double_ptr`](../../docs/core_catalog/bindings/db.lm2#L12133)

  **Форма вызова [`bcon_ensure_double_ptr`](../../docs/core_catalog/bindings/db.lm2#L12133):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_double_ptr(input__t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [bson-bcon.h:51 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-51) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38)

  Источник: [bson-bcon.h:51](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_10873d84532d3fbf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_int32`](../../docs/core_catalog/bindings/db.lm2#L1985)

  **Форма вызова [`bcon_ensure_int32`](../../docs/core_catalog/bindings/db.lm2#L1985):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_int32(input__t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [bson-bcon.h:62 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-62) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38)

  Источник: [bson-bcon.h:62](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c482c138c50f52e5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_int32_ptr`](../../docs/core_catalog/bindings/db.lm2#L12163)

  **Форма вызова [`bcon_ensure_int32_ptr`](../../docs/core_catalog/bindings/db.lm2#L12163):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_int32_ptr(input__t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [bson-bcon.h:63 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-63) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38)

  Источник: [bson-bcon.h:63](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9ebfa1d3d191dfed).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_int64`](../../docs/core_catalog/bindings/db.lm2#L1995)

  **Форма вызова [`bcon_ensure_int64`](../../docs/core_catalog/bindings/db.lm2#L1995):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_int64(input__t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [bson-bcon.h:64 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-64) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38)

  Источник: [bson-bcon.h:64](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c3e4f37a6b15d5b3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_int64_ptr`](../../docs/core_catalog/bindings/db.lm2#L12173)

  **Форма вызова [`bcon_ensure_int64_ptr`](../../docs/core_catalog/bindings/db.lm2#L12173):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_int64_ptr(input__t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [bson-bcon.h:65 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-65) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38)

  Источник: [bson-bcon.h:65](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1b36825a4a6e8099).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_subtype`](../../docs/core_catalog/bindings/db.lm2#L1117)

  **Форма вызова [`bcon_ensure_subtype`](../../docs/core_catalog/bindings/db.lm2#L1117):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_subtype(input__t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [bson-bcon.h:54 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-54) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38)

  Источник: [bson-bcon.h:54](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b0a4fb6aeee82da1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_subtype_ptr`](../../docs/core_catalog/bindings/db.lm2#L10083)

  **Форма вызова [`bcon_ensure_subtype_ptr`](../../docs/core_catalog/bindings/db.lm2#L10083):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_subtype_ptr(input__t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [bson-bcon.h:55 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-55) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38)

  Источник: [bson-bcon.h:55](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_16849c8d49f5a064).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_uint32`](../../docs/core_catalog/bindings/db.lm2#L13221)

  **Форма вызова [`bcon_ensure_uint32`](../../docs/core_catalog/bindings/db.lm2#L13221):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_uint32(input__t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [bson-bcon.h:58 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-58) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38)

  Источник: [bson-bcon.h:58](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_638398ceee5e1d52).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_uint32_ptr`](../../docs/core_catalog/bindings/db.lm2#L13131)

  **Форма вызова [`bcon_ensure_uint32_ptr`](../../docs/core_catalog/bindings/db.lm2#L13131):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_uint32_ptr(input__t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [bson-bcon.h:59 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-59) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38)

  Источник: [bson-bcon.h:59](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_970cbae537939559).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_extract`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6f3c47706d0bf320)

  **Форма вызова `bcon_extract`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [bson-bcon.c:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=ru#line-910)

  Источник: [bson-bcon.h:215](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.h#L215) · [bson_t.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson_t.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6f3c47706d0bf320).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_extract_ctx`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ac7180dff8ede5ab)

  **Форма вызова `bcon_extract_ctx`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [bson-bcon.c:958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=ru#line-958)

  Источник: [bson-bcon.h:209](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.h#L209) · [bson_t.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson_t.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ac7180dff8ede5ab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_extract_ctx_init`](../../docs/core_catalog/bindings/db.lm2#L10062)

  **Форма вызова [`bcon_extract_ctx_init`](../../docs/core_catalog/bindings/db.lm2#L10062):**

  ```lm2
  db\document\mongo_c_driver\bcon_extract_ctx_init(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bson-bcon.c:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=ru#line-903)

  Источник: [bson-bcon.h:206](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.h#L206)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3caad6a9bd8aaaa5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_extract_ctx_va`](../../docs/core_catalog/bindings/db.lm2#L2271)

  extract_ctx_va использует va_list до тех пор, пока не будет найден NULL, извлекая значения по мере обнаружения token. Он может получать или возвращать незавершенный object bson через параметр ctx. Он также может работать с серединой va_list и поэтому может быть заключен в другую function с переменным числом аргументов.

  **Форма вызова [`bcon_extract_ctx_va`](../../docs/core_catalog/bindings/db.lm2#L2271):**

  ```lm2
  db\document\mongo_c_driver\bcon_extract_ctx_va(input_bson input_ctx input_ap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bson-bcon.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=ru#line-826)

  Источник: [bson-bcon.c:804](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.c#L804) · [bson-bcon.h:212](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.h#L212)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_40a1080a9434d99e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_extract_va`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_44605e1b2053e5b7)

  **Форма вызова `bcon_extract_va`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [bson-bcon.h:218](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.h#L218) · [bson_t.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson_t.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_44605e1b2053e5b7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_new`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5705ab69213b10d3)

  **Форма вызова `bcon_new`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [bson-bcon.c:978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=ru#line-978)

  Источник: [bson-bcon.h:221](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libbson/src/bson/bson-bcon.h#L221)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5705ab69213b10d3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_optional_set_value`](../../docs/core_catalog/bindings/db.lm2#L7665)

  **Форма вызова [`mongoc_optional_set_value`](../../docs/core_catalog/bindings/db.lm2#L7665):**

  ```lm2
  db\document\mongo_c_driver\mongoc_optional_set_value(input_opt input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-optional.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-optional.c&lang=ru#line-41)

  Источник: [mongoc-optional.h:43](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-optional.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6c250905ece8cdd4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_optional_value`](../../docs/core_catalog/bindings/db.lm2#L11468)

  **Форма вызова [`mongoc_optional_value`](../../docs/core_catalog/bindings/db.lm2#L11468):**

  ```lm2
  db\document\mongo_c_driver\mongoc_optional_value(input_opt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-optional.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-optional.c&lang=ru#line-34)

  Источник: [mongoc-optional.h:40](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-optional.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2eb6b37f84f9ec31).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

<a id="purpose-cursor"></a>
## Курсоры и change streams

Курсор последовательно выдаёт документы результата. Change stream выдаёт события изменений и токен продолжения. Идентификаторы курсоров в сетевых сообщениях — отдельное представление протокола.

| Аргументы | Назначение и использование |
| --- | --- |
| `cursor`, `rpc`, `client` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `reply` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `cursor_id`, `server_id`, `cursor_ids`, `number_of_cursor_ids`, `batch_size`, `limit`, `max_await_time_ms` | Идентификаторы курсора/сервера и пределы чтения: размер порции, общий limit и время ожидания в миллисекундах. Массив cursor_ids сопровождается числом элементов. |
| `arg1`, `arg2`, `bson`, `reply`, `opts` | В mongoc_change_stream_next arg1 — change stream, arg2 — место для ссылки на следующий BSON-документ. В mongoc_cursor_next эти же роли называются cursor и bson; документ остаётся во владении читающего объекта. |

- [`db\document\mcd_rpc_op_get_more_get_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L10394)

  Получите field OP_GET_MORE cursorID .

  **Форма вызова [`mcd_rpc_op_get_more_get_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L10394):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_get_more_get_cursor_id(input_rpc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mcd-rpc.c:2370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2370)

  Источник: [mcd-rpc.h:654](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L654) · [mcd-rpc.h:658](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L658)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9cbd518207d35b47).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mcd_rpc_op_get_more_get_cursor_id](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L658)

- [`db\document\mcd_rpc_op_get_more_set_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L3423)

  Установите field OP_GET_MORE cursorID .

  **Форма вызова [`mcd_rpc_op_get_more_set_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L3423):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_get_more_set_cursor_id(input_rpc input_cursor_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mcd-rpc.c:2402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2402)

  Источник: [mcd-rpc.h:672](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L672) · [mcd-rpc.h:676](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L676)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a321ea5b5b5d640c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mcd_rpc_op_get_more_set_cursor_id](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L676)

- [`db\document\mcd_rpc_op_kill_cursors_get_cursor_ids`](../../docs/core_catalog/bindings/db.lm2#L10216)

  Получите field OP_KILL_CURSORS cursorIDs .

  **Форма вызова [`mcd_rpc_op_kill_cursors_get_cursor_ids`](../../docs/core_catalog/bindings/db.lm2#L10216):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_kill_cursors_get_cursor_ids(input_rpc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mcd-rpc.c:2478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2478)

  Источник: [mcd-rpc.h:722](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L722) · [mcd-rpc.h:728](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L728)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a375380e90aa0669).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mcd_rpc_op_kill_cursors_get_cursor_ids](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L728)

- [`db\document\mcd_rpc_op_kill_cursors_get_number_of_cursor_ids`](../../docs/core_catalog/bindings/db.lm2#L10342)

  Получите field OP_KILL_CURSORS numberOfCursorIDs .

  **Форма вызова [`mcd_rpc_op_kill_cursors_get_number_of_cursor_ids`](../../docs/core_catalog/bindings/db.lm2#L10342):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_kill_cursors_get_number_of_cursor_ids(input_rpc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mcd-rpc.c:2470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2470)

  Источник: [mcd-rpc.h:716](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L716) · [mcd-rpc.h:720](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L720)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bdcaaefc777d41ad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mcd_rpc_op_kill_cursors_get_number_of_cursor_ids](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L720)

- [`db\document\mcd_rpc_op_kill_cursors_set_cursor_ids`](../../docs/core_catalog/bindings/db.lm2#L3115)

  Установите field OP_KILL_CURSORS cursorIDs .

  **Форма вызова [`mcd_rpc_op_kill_cursors_set_cursor_ids`](../../docs/core_catalog/bindings/db.lm2#L3115):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_kill_cursors_set_cursor_ids(input_rpc input_cursor_ids input_number_of_cursor_ids)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mcd-rpc.c:2486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2486)

  Источник: [mcd-rpc.h:730](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L730) · [mcd-rpc.h:734](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L734)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e42d83d5e2d2a29f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mcd_rpc_op_kill_cursors_set_cursor_ids](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L734)

- [`db\document\mcd_rpc_op_reply_get_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L10400)

  Получите field OP_REPLY cursorID .

  **Форма вызова [`mcd_rpc_op_reply_get_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L10400):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_reply_get_cursor_id(input_rpc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mcd-rpc.c:2018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2018)

  Источник: [mcd-rpc.h:402](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L402) · [mcd-rpc.h:406](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L406)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_73c2f14ed675c859).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mcd_rpc_op_reply_get_cursor_id](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L406)

- [`db\document\mcd_rpc_op_reply_set_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L3430)

  Установите field OP_REPLY cursorID .

  **Форма вызова [`mcd_rpc_op_reply_set_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L3430):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_reply_set_cursor_id(input_rpc input_cursor_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mcd-rpc.c:2066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2066)

  Источник: [mcd-rpc.h:442](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L442) · [mcd-rpc.h:446](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L446)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_933a3a354ba745df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver: mcd_rpc_op_reply_set_cursor_id](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mcd-rpc.h#L446)

- [`db\document\mongoc_change_stream_destroy`](../../docs/core_catalog/bindings/db.lm2#L12354)

  **Форма вызова [`mongoc_change_stream_destroy`](../../docs/core_catalog/bindings/db.lm2#L12354):**

  ```lm2
  db\document\mongo_c_driver\mongoc_change_stream_destroy(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-change-stream.c:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.c&lang=ru#line-614)

  Источник: [mongoc-change-stream.h:31](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-change-stream.h#L31) · [mongoc-change-stream.c:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-change-stream.c#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1a6da18ef846a197).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_change_stream_get_resume_token`](../../docs/core_catalog/bindings/db.lm2#L12346)

  **Форма вызова [`mongoc_change_stream_get_resume_token`](../../docs/core_catalog/bindings/db.lm2#L12346):**

  ```lm2
  db\document\mongo_c_driver\mongoc_change_stream_get_resume_token(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-change-stream.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.c&lang=ru#line-463)

  Источник: [mongoc-change-stream.h:34](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-change-stream.h#L34) · [mongoc-change-stream.c:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-change-stream.c#L463)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2cf8f4211888c65e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_change_stream_next`](../../docs/core_catalog/bindings/db.lm2#L4638)

  **Форма вызова [`mongoc_change_stream_next`](../../docs/core_catalog/bindings/db.lm2#L4638):**

  ```lm2
  db\document\mongo_c_driver\mongoc_change_stream_next(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-change-stream.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.c&lang=ru#line-474)

  Источник: [mongoc-change-stream.h:37](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-change-stream.h#L37) · [mongoc-change-stream.c:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-change-stream.c#L474)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_500b74764a9d0fec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_clone`](../../docs/core_catalog/bindings/db.lm2#L11291)

  **Форма вызова [`mongoc_cursor_clone`](../../docs/core_catalog/bindings/db.lm2#L11291):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_clone(input_cursor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-cursor.c:1210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1210)

  Источник: [mongoc-cursor.h:38](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-cursor.h#L38) · [mongoc-cursor-private.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-cursor-private.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ae917c5e04f92232).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_current`](../../docs/core_catalog/bindings/db.lm2#L11281)

  **Форма вызова [`mongoc_cursor_current`](../../docs/core_catalog/bindings/db.lm2#L11281):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_current(input_cursor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-cursor.c:1258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1258)

  Источник: [mongoc-cursor.h:59](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-cursor.h#L59) · [mongoc-cursor-private.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-cursor-private.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1aff4b24371f71c2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_destroy`](../../docs/core_catalog/bindings/db.lm2#L12601)

  **Фрагмент исходного примера:**

  ```c
        fprintf(stderr, "Cursor Failure: %s\n", error.message);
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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0 и включённые уведомления о сторонних компонентах. Пример не запускался (NOT_RUN). Условия запуска: Локальный или тестовый MongoDB без обязательных TLS и SCRAM; URI/host/port задаются через argv.

  **Форма вызова [`mongoc_cursor_destroy`](../../docs/core_catalog/bindings/db.lm2#L12601):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_destroy(input_cursor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-cursor.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-585)

  Источник: [mongoc-cursor.h:41](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-cursor.h#L41) · [example-client.c:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/mongo_c_driver/src/libmongoc/examples/example-client.c#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7dc1af70a8fa6e64).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_get_batch_size`](../../docs/core_catalog/bindings/db.lm2#L11301)

  **Форма вызова [`mongoc_cursor_get_batch_size`](../../docs/core_catalog/bindings/db.lm2#L11301):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_get_batch_size(input_cursor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-cursor.c:1297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1297)

  Источник: [mongoc-cursor.h:65](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-cursor.h#L65) · [mongoc-cursor-private.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-cursor-private.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a505cb0398891797).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_get_hint`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c61fab15c8dff43d)

  **Форма вызова `mongoc_cursor_get_hint`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  Источник: [mongoc-cursor.h:82](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-cursor.h#L82) · [mongoc-cursor-private.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-cursor-private.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c61fab15c8dff43d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_get_host`](../../docs/core_catalog/bindings/db.lm2#L6753)

  **Форма вызова [`mongoc_cursor_get_host`](../../docs/core_catalog/bindings/db.lm2#L6753):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_get_host(input_cursor input_host)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-cursor.c:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1183)

  Источник: [mongoc-cursor.h:56](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-cursor.h#L56) · [mongoc-cursor-private.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-cursor-private.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7c1bfcb4f2cfeeb1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_get_id`](../../docs/core_catalog/bindings/db.lm2#L11265)

  **Форма вызова [`mongoc_cursor_get_id`](../../docs/core_catalog/bindings/db.lm2#L11265):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_get_id(input_cursor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-cursor.c:1373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1373)

  Источник: [mongoc-cursor.h:88](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-cursor.h#L88) · [mongoc-cursor-private.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-cursor-private.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_981992d8ec1cb0f0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_get_limit`](../../docs/core_catalog/bindings/db.lm2#L11271)

  **Форма вызова [`mongoc_cursor_get_limit`](../../docs/core_catalog/bindings/db.lm2#L11271):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_get_limit(input_cursor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-cursor.c:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1324)

  Источник: [mongoc-cursor.h:71](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-cursor.h#L71) · [mongoc-cursor-private.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-cursor-private.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ca5df3b7161f09be).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_get_max_await_time_ms`](../../docs/core_catalog/bindings/db.lm2#L11307)

  **Форма вызова [`mongoc_cursor_get_max_await_time_ms`](../../docs/core_catalog/bindings/db.lm2#L11307):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_get_max_await_time_ms(input_cursor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-cursor.c:1393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1393)

  Источник: [mongoc-cursor.h:94](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-cursor.h#L94) · [mongoc-cursor-private.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-cursor-private.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0be2c81fc54d5c28).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L11313)

  **Форма вызова [`mongoc_cursor_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L11313):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_get_server_id(input_cursor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-cursor.c:1364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1364)

  Источник: [mongoc-cursor.h:85](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-cursor.h#L85) · [mongoc-cursor-private.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-cursor-private.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_adda518f6eff2a32).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_more`](../../docs/core_catalog/bindings/db.lm2#L12592)

  **Форма вызова [`mongoc_cursor_more`](../../docs/core_catalog/bindings/db.lm2#L12592):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_more(input_cursor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-cursor.c:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1168)

  Источник: [mongoc-cursor.h:44](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-cursor.h#L44) · [mongoc-cursor-private.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-cursor-private.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_49392133d438422f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_new_from_command_reply_with_opts`](../../docs/core_catalog/bindings/db.lm2#L8557)

  **Форма вызова [`mongoc_cursor_new_from_command_reply_with_opts`](../../docs/core_catalog/bindings/db.lm2#L8557):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_new_from_command_reply_with_opts(input_client input_reply input_opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-cursor.c:1408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1408)

  Источник: [mongoc-cursor.h:97](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-cursor.h#L97) · [mongoc-client-private.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-client-private.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9cdad3175dde782e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_next`](../../docs/core_catalog/bindings/db.lm2#L6767)

  **Фрагмент исходного примера:**

  ```c
  cursor = mongoc_collection_find_with_opts(collection,
                                            &query,
                                            NULL,  /* additional options */
                                            NULL); /* read prefs, NULL for default */

  while (mongoc_cursor_next(cursor, &doc)) {
     str = bson_as_canonical_extended_json(doc, NULL);
     fprintf(stdout, "%s\n", str);
     bson_free(str);
  }

  if (mongoc_cursor_error(cursor, &error)) {
     fprintf(stderr, "Cursor Failure: %s\n", error.message);
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0 и включённые уведомления о сторонних компонентах. Пример не запускался (NOT_RUN). Условия запуска: Локальный или тестовый MongoDB без обязательных TLS и SCRAM; URI/host/port задаются через argv.

  **Форма вызова [`mongoc_cursor_next`](../../docs/core_catalog/bindings/db.lm2#L6767):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_next(input_cursor input_bson)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-cursor.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1080)

  Источник: [mongoc-cursor.h:47](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-cursor.h#L47) · [example-client.c:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/mongo_c_driver/src/libmongoc/examples/example-client.c#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a57a185d111ebbbc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_set_batch_size`](../../docs/core_catalog/bindings/db.lm2#L6779)

  **Форма вызова [`mongoc_cursor_set_batch_size`](../../docs/core_catalog/bindings/db.lm2#L6779):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_set_batch_size(input_cursor input_batch_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-cursor.c:1267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1267)

  Источник: [mongoc-cursor.h:62](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-cursor.h#L62) · [mongoc-cursor-private.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-cursor-private.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fdaebfc2ff2c9d99).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_set_hint`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2b3a0ea05905e46c)

  **Форма вызова `mongoc_cursor_set_hint`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  Источник: [mongoc-cursor.h:75](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-cursor.h#L75) · [mongoc-cursor-private.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-cursor-private.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2b3a0ea05905e46c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_set_limit`](../../docs/core_catalog/bindings/db.lm2#L6710)

  **Форма вызова [`mongoc_cursor_set_limit`](../../docs/core_catalog/bindings/db.lm2#L6710):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_set_limit(input_cursor input_limit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-cursor.c:1306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1306)

  Источник: [mongoc-cursor.h:68](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-cursor.h#L68) · [mongoc-cursor-private.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-cursor-private.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_469220f7448f310e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_set_max_await_time_ms`](../../docs/core_catalog/bindings/db.lm2#L6790)

  **Форма вызова [`mongoc_cursor_set_max_await_time_ms`](../../docs/core_catalog/bindings/db.lm2#L6790):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_set_max_await_time_ms(input_cursor input_max_await_time_ms)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-cursor.c:1382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1382)

  Источник: [mongoc-cursor.h:91](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-cursor.h#L91) · [mongoc-cursor-private.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-cursor-private.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_34b79c3fdea1850e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_set_server_id`](../../docs/core_catalog/bindings/db.lm2#L6802)

  **Форма вызова [`mongoc_cursor_set_server_id`](../../docs/core_catalog/bindings/db.lm2#L6802):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_set_server_id(input_cursor input_server_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-cursor.c:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1343)

  Источник: [mongoc-cursor.h:78](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-cursor.h#L78) · [mongoc-cursor-private.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-cursor-private.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4d68f693a436a0f1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

<a id="purpose-files"></a>
## Потоковое хранение файлов

GridFS хранит файл частями в коллекциях MongoDB. Потоки загрузки и выгрузки передают байты, а объект файла содержит имя, размер и метаданные; завершение потока и освобождение объекта выполняются явно.

| Аргументы | Назначение и использование |
| --- | --- |
| `file`, `gridfs`, `bucket`, `db`, `stream`, `client` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `opts`, `file_id`, `filename`, `filter`, `opt`, `source`, `iov`, `iovcnt` | Идентификатор и имя файла, фильтр GridFS либо источник/назначение передачи. iov содержит массив буферов, iovcnt задаёт его длину. |
| `timeout_msec`, `min_bytes`, `delta`, `whence` | Предел ожидания в миллисекундах и минимальный объём чтения. delta вместе с whence задаёт перемещение позиции файла. |

- [`db\document\mongoc_client_get_gridfs`](../../docs/core_catalog/bindings/db.lm2#L5579)

  --------------------------------------------------------------------------

  **Результат:** Недавно выделенный mongoc_gridfs_t, который следует освободить с помощью mongoc_gridfs_destroy().

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_client_get_gridfs`](../../docs/core_catalog/bindings/db.lm2#L5579):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_gridfs(input_client input_db input_prefix input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-client.c:1465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1465)

  Источник: [mongoc-client.c:1441](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.c#L1441) · [mongoc-client.h:189](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7222ee84bb09a0bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_bucket_abort_upload`](../../docs/core_catalog/bindings/db.lm2#L12995)

  **Форма вызова [`mongoc_gridfs_bucket_abort_upload`](../../docs/core_catalog/bindings/db.lm2#L12995):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_bucket_abort_upload(input_stream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-gridfs-bucket.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=ru#line-537)

  Источник: [mongoc-gridfs-bucket.h:93](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-bucket.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f9240bcd11752087).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_bucket_delete_by_id`](../../docs/core_catalog/bindings/db.lm2#L7355)

  **Форма вызова [`mongoc_gridfs_bucket_delete_by_id`](../../docs/core_catalog/bindings/db.lm2#L7355):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_bucket_delete_by_id(input_bucket input_file_id input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-gridfs-bucket.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=ru#line-445)

  Источник: [mongoc-gridfs-bucket.h:80](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-bucket.h#L80) · [error.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/error.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_074f7f2fa914db63).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_bucket_destroy`](../../docs/core_catalog/bindings/db.lm2#L12657)

  **Форма вызова [`mongoc_gridfs_bucket_destroy`](../../docs/core_catalog/bindings/db.lm2#L12657):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_bucket_destroy(input_bucket)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-gridfs-bucket.c:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=ru#line-526)

  Источник: [mongoc-gridfs-bucket.h:90](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-bucket.h#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b1af96c26e84e076).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_bucket_download_to_stream`](../../docs/core_catalog/bindings/db.lm2#L7388)

  **Форма вызова [`mongoc_gridfs_bucket_download_to_stream`](../../docs/core_catalog/bindings/db.lm2#L7388):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_bucket_download_to_stream(input_bucket input_file_id input_destination input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-gridfs-bucket.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=ru#line-409)

  Источник: [mongoc-gridfs-bucket.h:74](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-bucket.h#L74) · [error.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/error.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4543e49d1f3b8355).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_bucket_find`](../../docs/core_catalog/bindings/db.lm2#L7295)

  **Форма вызова [`mongoc_gridfs_bucket_find`](../../docs/core_catalog/bindings/db.lm2#L7295):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_bucket_find(input_bucket input_filter input_opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-gridfs-bucket.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=ru#line-487)

  Источник: [mongoc-gridfs-bucket.h:83](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-bucket.h#L83) · [bson_t.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson_t.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_721940f1fe5c15ad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_bucket_new`](../../docs/core_catalog/bindings/db.lm2#L7082)

  **Форма вызова [`mongoc_gridfs_bucket_new`](../../docs/core_catalog/bindings/db.lm2#L7082):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_bucket_new(input_db input_opts input_read_prefs input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-gridfs-bucket.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=ru#line-84)

  Источник: [mongoc-gridfs-bucket.h:33](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-bucket.h#L33) · [mongoc-database-private.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libmongoc/src/mongoc/mongoc-database-private.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7271c869d508151d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_bucket_open_download_stream`](../../docs/core_catalog/bindings/db.lm2#L7370)

  **Форма вызова [`mongoc_gridfs_bucket_open_download_stream`](../../docs/core_catalog/bindings/db.lm2#L7370):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_bucket_open_download_stream(input_bucket input_file_id input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-gridfs-bucket.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=ru#line-334)

  Источник: [mongoc-gridfs-bucket.h:69](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-bucket.h#L69) · [error.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/error.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cfa2f9d0eca53938).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_bucket_open_upload_stream`](../../docs/core_catalog/bindings/db.lm2#L7256)

  **Форма вызова [`mongoc_gridfs_bucket_open_upload_stream`](../../docs/core_catalog/bindings/db.lm2#L7256):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_bucket_open_upload_stream(input_bucket input_filename input_opts input_file_id input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-gridfs-bucket.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=ru#line-210)

  Источник: [mongoc-gridfs-bucket.h:39](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-bucket.h#L39) · [error.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/error.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4469e4cb939ea5cc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_bucket_open_upload_stream_with_id`](../../docs/core_catalog/bindings/db.lm2#L7316)

  **Форма вызова [`mongoc_gridfs_bucket_open_upload_stream_with_id`](../../docs/core_catalog/bindings/db.lm2#L7316):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_bucket_open_upload_stream_with_id(input_bucket input_file_id input_filename input_opts input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-gridfs-bucket.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=ru#line-163)

  Источник: [mongoc-gridfs-bucket.h:46](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-bucket.h#L46) · [error.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/error.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d367139cff878870).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_bucket_upload_from_stream`](../../docs/core_catalog/bindings/db.lm2#L7279)

  **Форма вызова [`mongoc_gridfs_bucket_upload_from_stream`](../../docs/core_catalog/bindings/db.lm2#L7279):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_bucket_upload_from_stream(input_bucket input_filename input_source input_opts input_file_id input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-gridfs-bucket.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=ru#line-299)

  Источник: [mongoc-gridfs-bucket.h:53](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-bucket.h#L53) · [error.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/error.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8cd1d44264c05f13).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_bucket_upload_from_stream_with_id`](../../docs/core_catalog/bindings/db.lm2#L7339)

  **Форма вызова [`mongoc_gridfs_bucket_upload_from_stream_with_id`](../../docs/core_catalog/bindings/db.lm2#L7339):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_bucket_upload_from_stream_with_id(input_bucket input_file_id input_filename input_source input_opts input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-gridfs-bucket.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=ru#line-242)

  Источник: [mongoc-gridfs-bucket.h:61](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-bucket.h#L61) · [error.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/error.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b321167ad91f818c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_create_file`](../../docs/core_catalog/bindings/db.lm2#L7628)

  создать пустой файл Gridfs

  **Форма вызова [`mongoc_gridfs_create_file`](../../docs/core_catalog/bindings/db.lm2#L7628):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_create_file(input_gridfs input_opt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-gridfs.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-297)

  Источник: [mongoc-gridfs.c:295](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs.c#L295) · [mongoc-gridfs.h:41](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_91a8c83dfb280e14).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_create_file_from_stream`](../../docs/core_catalog/bindings/db.lm2#L7643)

  создать файл Gridfs из stream

  **Форма вызова [`mongoc_gridfs_create_file_from_stream`](../../docs/core_catalog/bindings/db.lm2#L7643):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_create_file_from_stream(input_gridfs input_stream input_opt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-gridfs.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-245)

  Источник: [mongoc-gridfs.c:240](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs.c#L240) · [mongoc-gridfs.h:37](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_320b9d92fb824ce3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_destroy`](../../docs/core_catalog/bindings/db.lm2#L12783)

  **Форма вызова [`mongoc_gridfs_destroy`](../../docs/core_catalog/bindings/db.lm2#L12783):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_destroy(input_gridfs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-gridfs.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-162)

  Источник: [mongoc-gridfs.h:59](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_083960b873e908e7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_drop`](../../docs/core_catalog/bindings/db.lm2#L7578)

  **Форма вызова [`mongoc_gridfs_drop`](../../docs/core_catalog/bindings/db.lm2#L7578):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_drop(input_gridfs input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-gridfs.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-141)

  Источник: [mongoc-gridfs.h:56](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs.h#L56) · [error.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/error.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_dde95060a4c760a2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_destroy`](../../docs/core_catalog/bindings/db.lm2#L12759)

  **Форма вызова [`mongoc_gridfs_file_destroy`](../../docs/core_catalog/bindings/db.lm2#L12759):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_destroy(input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-gridfs-file.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-371)

  Источник: [mongoc-gridfs-file.h:89](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-file.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a8890d316e962de4).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_get_aliases`](../../docs/core_catalog/bindings/db.lm2#L12737)

  **Форма вызова [`mongoc_gridfs_file_get_aliases`](../../docs/core_catalog/bindings/db.lm2#L12737):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_get_aliases(input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [mongoc-gridfs-file.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-105) · [тело макроса: mongoc-gridfs-file.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-82)

  Источник: [mongoc-gridfs-file.h:56](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-file.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5459f896d947df57).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_get_chunk_size`](../../docs/core_catalog/bindings/db.lm2#L12704)

  **Форма вызова [`mongoc_gridfs_file_get_chunk_size`](../../docs/core_catalog/bindings/db.lm2#L12704):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_get_chunk_size(input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-gridfs-file.c:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-1104)

  Источник: [mongoc-gridfs-file.h:66](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-file.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2a60a3189ee30421).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_get_content_type`](../../docs/core_catalog/bindings/db.lm2#L12685)

  **Форма вызова [`mongoc_gridfs_file_get_content_type`](../../docs/core_catalog/bindings/db.lm2#L12685):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_get_content_type(input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [mongoc-gridfs-file.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-104) · [тело макроса: mongoc-gridfs-file.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-68)

  Источник: [mongoc-gridfs-file.h:55](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-file.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e3d8c5f8d24b7b58).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_get_filename`](../../docs/core_catalog/bindings/db.lm2#L12690)

  **Форма вызова [`mongoc_gridfs_file_get_filename`](../../docs/core_catalog/bindings/db.lm2#L12690):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_get_filename(input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [mongoc-gridfs-file.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-103) · [тело макроса: mongoc-gridfs-file.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-68)

  Источник: [mongoc-gridfs-file.h:54](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-file.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_de491205046ce7f7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_get_id`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e9c30f564c89aaac)

  **Форма вызова `mongoc_gridfs_file_get_id`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-gridfs-file.c:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-1088)

  Источник: [mongoc-gridfs-file.h:60](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-file.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e9c30f564c89aaac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_get_length`](../../docs/core_catalog/bindings/db.lm2#L12713)

  **Форма вызова [`mongoc_gridfs_file_get_length`](../../docs/core_catalog/bindings/db.lm2#L12713):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_get_length(input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-gridfs-file.c:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-1096)

  Источник: [mongoc-gridfs-file.h:63](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-file.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f651570d237791e3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_get_md5`](../../docs/core_catalog/bindings/db.lm2#L12695)

  **Форма вызова [`mongoc_gridfs_file_get_md5`](../../docs/core_catalog/bindings/db.lm2#L12695):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_get_md5(input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [mongoc-gridfs-file.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-102) · [тело макроса: mongoc-gridfs-file.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-68)

  Источник: [mongoc-gridfs-file.h:53](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-file.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_022a8254e0c0a000).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_get_metadata`](../../docs/core_catalog/bindings/db.lm2#L12742)

  **Форма вызова [`mongoc_gridfs_file_get_metadata`](../../docs/core_catalog/bindings/db.lm2#L12742):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_get_metadata(input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [mongoc-gridfs-file.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-106) · [тело макроса: mongoc-gridfs-file.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-82)

  Источник: [mongoc-gridfs-file.h:57](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-file.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e4b65a8c2d722e6d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_get_upload_date`](../../docs/core_catalog/bindings/db.lm2#L12718)

  **Форма вызова [`mongoc_gridfs_file_get_upload_date`](../../docs/core_catalog/bindings/db.lm2#L12718):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_get_upload_date(input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-gridfs-file.c:1112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-1112)

  Источник: [mongoc-gridfs-file.h:69](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-file.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4c77e646154dffd7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_list_destroy`](../../docs/core_catalog/bindings/db.lm2#L12675)

  **Форма вызова [`mongoc_gridfs_file_list_destroy`](../../docs/core_catalog/bindings/db.lm2#L12675):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_list_destroy(input_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-gridfs-file-list.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file-list.c&lang=ru#line-120)

  Источник: [mongoc-gridfs-file-list.h:37](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-file-list.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3384d46db5ada6c9).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_list_next`](../../docs/core_catalog/bindings/db.lm2#L12667)

  **Форма вызова [`mongoc_gridfs_file_list_next`](../../docs/core_catalog/bindings/db.lm2#L12667):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_list_next(input_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-gridfs-file-list.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file-list.c&lang=ru#line-93)

  Источник: [mongoc-gridfs-file-list.h:35](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-file-list.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fd88a7b37d238cb4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_readv`](../../docs/core_catalog/bindings/db.lm2#L7535)

  readv для файла Gridfs timeout_msec не используется

  **Форма вызова [`mongoc_gridfs_file_readv`](../../docs/core_catalog/bindings/db.lm2#L7535):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_readv(input_file input_iov input_iovcnt input_min_bytes input_timeout_msec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-gridfs-file.c:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-432)

  Источник: [mongoc-gridfs-file.c:429](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-file.c#L429) · [mongoc-gridfs-file.h:74](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-file.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5c00fe38b0b00cc4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_remove`](../../docs/core_catalog/bindings/db.lm2#L7463)

  **Форма вызова [`mongoc_gridfs_file_remove`](../../docs/core_catalog/bindings/db.lm2#L7463):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_remove(input_file input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-gridfs-file.c:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-1120)

  Источник: [mongoc-gridfs-file.h:95](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-file.h#L95) · [error.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/error.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_de51d37abf98a933).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_save`](../../docs/core_catalog/bindings/db.lm2#L12728)

  сохранить файл Gridfs

  **Форма вызова [`mongoc_gridfs_file_save`](../../docs/core_catalog/bindings/db.lm2#L12728):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_save(input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-gridfs-file.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-130)

  Источник: [mongoc-gridfs-file.c:128](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-file.c#L128) · [mongoc-gridfs-file.h:86](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-file.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bd2c6530f2e16e42).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_seek`](../../docs/core_catalog/bindings/db.lm2#L7443)

  mongoc_gridfs_file_seek:

  **Результат:** 0 об успехе.
  -1 при ошибке и errno, указывающий на ошибку.

  **Форма вызова [`mongoc_gridfs_file_seek`](../../docs/core_catalog/bindings/db.lm2#L7443):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_seek(input_file input_delta input_whence)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-gridfs-file.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-991)

  Источник: [mongoc-gridfs-file.c:959](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-file.c#L959) · [mongoc-gridfs-file.h:77](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-file.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e863845ad338e6bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_set_aliases`](../../docs/core_catalog/bindings/db.lm2#L7475)

  **Форма вызова [`mongoc_gridfs_file_set_aliases`](../../docs/core_catalog/bindings/db.lm2#L7475):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_set_aliases(input_file input_bson)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [mongoc-gridfs-file.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-105) · [тело макроса: mongoc-gridfs-file.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-82)

  Источник: [mongoc-gridfs-file.h:56](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-file.h#L56) · [bson_t.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson_t.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1ebaf24f54e09fd1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_set_content_type`](../../docs/core_catalog/bindings/db.lm2#L7412)

  **Форма вызова [`mongoc_gridfs_file_set_content_type`](../../docs/core_catalog/bindings/db.lm2#L7412):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_set_content_type(input_file input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [mongoc-gridfs-file.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-104) · [тело макроса: mongoc-gridfs-file.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-68)

  Источник: [mongoc-gridfs-file.h:55](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-file.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_235f3847a018f1bf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_set_filename`](../../docs/core_catalog/bindings/db.lm2#L7418)

  **Форма вызова [`mongoc_gridfs_file_set_filename`](../../docs/core_catalog/bindings/db.lm2#L7418):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_set_filename(input_file input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [mongoc-gridfs-file.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-103) · [тело макроса: mongoc-gridfs-file.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-68)

  Источник: [mongoc-gridfs-file.h:54](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-file.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9b13a01392db0aff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_set_id`](../../docs/core_catalog/bindings/db.lm2#L7499)

  mongoc_gridfs_file_set_id:

  **Форма вызова [`mongoc_gridfs_file_set_id`](../../docs/core_catalog/bindings/db.lm2#L7499):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_set_id(input_file input_id input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-gridfs-file.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-117)

  Источник: [mongoc-gridfs-file.c:108](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-file.c#L108) · [mongoc-gridfs-file.h:83](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-file.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a1343593185949e7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_set_md5`](../../docs/core_catalog/bindings/db.lm2#L7424)

  **Форма вызова [`mongoc_gridfs_file_set_md5`](../../docs/core_catalog/bindings/db.lm2#L7424):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_set_md5(input_file input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [mongoc-gridfs-file.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-102) · [тело макроса: mongoc-gridfs-file.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-68)

  Источник: [mongoc-gridfs-file.h:53](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-file.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_90e335749ff488bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_set_metadata`](../../docs/core_catalog/bindings/db.lm2#L7482)

  **Форма вызова [`mongoc_gridfs_file_set_metadata`](../../docs/core_catalog/bindings/db.lm2#L7482):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_set_metadata(input_file input_bson)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [mongoc-gridfs-file.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-106) · [тело макроса: mongoc-gridfs-file.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-82)

  Источник: [mongoc-gridfs-file.h:57](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-file.h#L57) · [bson_t.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/bson_t.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c42b821de8ce9359).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_tell`](../../docs/core_catalog/bindings/db.lm2#L12751)

  **Форма вызова [`mongoc_gridfs_file_tell`](../../docs/core_catalog/bindings/db.lm2#L12751):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_tell(input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-gridfs-file.c:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-1064)

  Источник: [mongoc-gridfs-file.h:80](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-file.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7638b1a76cb86438).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_writev`](../../docs/core_catalog/bindings/db.lm2#L7516)

  запись в файл Gridfs timeout_msec не используется

  **Форма вызова [`mongoc_gridfs_file_writev`](../../docs/core_catalog/bindings/db.lm2#L7516):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_writev(input_file input_iov input_iovcnt input_timeout_msec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-gridfs-file.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-500)

  Источник: [mongoc-gridfs-file.c:497](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-file.c#L497) · [mongoc-gridfs-file.h:72](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs-file.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_02abac9502156dd5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_find_one_by_filename`](../../docs/core_catalog/bindings/db.lm2#L7565)

  найти один файл Gridfs по имени файла

  **Форма вызова [`mongoc_gridfs_find_one_by_filename`](../../docs/core_catalog/bindings/db.lm2#L7565):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_find_one_by_filename(input_gridfs input_filename input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-gridfs.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-222)

  Источник: [mongoc-gridfs.c:220](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs.c#L220) · [mongoc-gridfs.h:52](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9e51e273062c524f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_find_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L7615)

  найти один файл Gridfs

  **Форма вызова [`mongoc_gridfs_find_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L7615):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_find_one_with_opts(input_gridfs input_filter input_opts input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-gridfs.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-189)

  Источник: [mongoc-gridfs.c:187](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs.c#L187) · [mongoc-gridfs.h:48](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_32731cef5b4629d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_find_with_opts`](../../docs/core_catalog/bindings/db.lm2#L7595)

  найти все соответствующие файлы Gridfs

  **Форма вызова [`mongoc_gridfs_find_with_opts`](../../docs/core_catalog/bindings/db.lm2#L7595):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_find_with_opts(input_gridfs input_filter input_opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-gridfs.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-181)

  Источник: [mongoc-gridfs.c:179](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs.c#L179) · [mongoc-gridfs.h:44](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8dcf2ee906015526).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_get_chunks`](../../docs/core_catalog/bindings/db.lm2#L12769)

  **Форма вызова [`mongoc_gridfs_get_chunks`](../../docs/core_catalog/bindings/db.lm2#L12769):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_get_chunks(input_gridfs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-gridfs.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-320)

  Источник: [mongoc-gridfs.h:65](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f2234f87b77b429c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_get_files`](../../docs/core_catalog/bindings/db.lm2#L12775)

  function доступа для коллекций

  **Форма вызова [`mongoc_gridfs_get_files`](../../docs/core_catalog/bindings/db.lm2#L12775):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_get_files(input_gridfs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-gridfs.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-312)

  Источник: [mongoc-gridfs.c:310](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs.c#L310) · [mongoc-gridfs.h:62](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f388a19506fedf40).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_remove_by_filename`](../../docs/core_catalog/bindings/db.lm2#L7550)

  **Форма вызова [`mongoc_gridfs_remove_by_filename`](../../docs/core_catalog/bindings/db.lm2#L7550):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_remove_by_filename(input_gridfs input_filename input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-gridfs.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-329)

  Источник: [mongoc-gridfs.h:68](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-gridfs.h#L68) · [error.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/error.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_380cd369d5b0f655).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_gridfs_new`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_64f41dce47923f0a)

  **Форма вызова `mongoc_stream_gridfs_new`:** Не удалось разрешить извлечённое исходное объявление

  **Реализация C:** [mongoc-stream-gridfs.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-gridfs.c&lang=ru#line-162)

  Источник: [mongoc-stream-gridfs.h:33](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-stream-gridfs.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_64f41dce47923f0a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

<a id="purpose-unicode"></a>
## Unicode и нормализация текста

utf8proc декодирует UTF-8, классифицирует кодовые точки и выполняет нормализацию. NFC и NFD различаются композицией, NFKC и NFKD дополнительно учитывают совместимость символов.

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `strlen`, `buffer`, `bufsize`, `length`, `dst`, `dstptr` | Входной текст с длиной и место для преобразованного текста/кодовых точек. В utf8proc длины UTF-8 измеряются в байтах, буфер UTF-32 — числом кодовых точек. |
| `codepoint`, `options`, `c`, `codepoint1`, `codepoint2`, `custom_func`, `custom_data`, `state` | Кодовые точки, флаги преобразования и состояние поиска границ. custom_func получает кодовую точку и custom_data для пользовательского преобразования. |

- [`db\document\utf8proc_NFC`](../../docs/core_catalog/bindings/db.lm2#L12098)

  Нормализация NFC (`UTF8PROC_COMPOSE`).

  **Форма вызова [`utf8proc_NFC`](../../docs/core_catalog/bindings/db.lm2#L12098):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_NFC(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf8proc.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-812)

  Источник: [utf8proc.h:783](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L783) · [utf8proc.h:784](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L784)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_329171859d0f692b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_NFD`](../../docs/core_catalog/bindings/db.lm2#L12104)

  Нормализация NFD (`UTF8PROC_DECOMPOSE`).

  **Форма вызова [`utf8proc_NFD`](../../docs/core_catalog/bindings/db.lm2#L12104):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_NFD(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf8proc.c:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-805)

  Источник: [utf8proc.h:781](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L781) · [utf8proc.h:782](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L782)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8fd4fdb0a0bf56e6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_NFKC`](../../docs/core_catalog/bindings/db.lm2#L12110)

  Нормализация NFKC (`UTF8PROC_COMPOSE` и `UTF8PROC_COMPAT`).

  **Форма вызова [`utf8proc_NFKC`](../../docs/core_catalog/bindings/db.lm2#L12110):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_NFKC(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf8proc.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-826)

  Источник: [utf8proc.h:787](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L787) · [utf8proc.h:788](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L788)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_47457c8313e2a3e3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_NFKC_Casefold`](../../docs/core_catalog/bindings/db.lm2#L12117)

  Нормализация NFKC_Casefold (`UTF8PROC_COMPOSE` и `UTF8PROC_COMPAT` и `UTF8PROC_CASEFOLD` и `UTF8PROC_IGNORE`).

  **Форма вызова [`utf8proc_NFKC_Casefold`](../../docs/core_catalog/bindings/db.lm2#L12117):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_NFKC_Casefold(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf8proc.c:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-833)

  Источник: [utf8proc.h:789](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L789) · [utf8proc.h:793](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L793)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6251c380104a17be).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_NFKD`](../../docs/core_catalog/bindings/db.lm2#L12123)

  Нормализация NFKD (`UTF8PROC_DECOMPOSE` и `UTF8PROC_COMPAT`).

  **Форма вызова [`utf8proc_NFKD`](../../docs/core_catalog/bindings/db.lm2#L12123):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_NFKD(input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf8proc.c:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-819)

  Источник: [utf8proc.h:785](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L785) · [utf8proc.h:786](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L786)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b07ea85172dd134f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_category`](../../docs/core_catalog/bindings/db.lm2#L13335)

  Возвращает категорию Юникода для кодовой точки (одну из констант utf8proc_category_t).

  **Форма вызова [`utf8proc_category`](../../docs/core_catalog/bindings/db.lm2#L13335):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_category(input_codepoint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf8proc.c:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-439)

  Источник: [utf8proc.h:723](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L723) · [utf8proc.h:727](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L727)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b319f83b739af18b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_category_string`](../../docs/core_catalog/bindings/db.lm2#L13345)

  Возвращает двухбуквенную (оканчивающуюся нулем) string категории Юникода для кодовой точки (например, `"Lu"` или `"Co"`).

  **Форма вызова [`utf8proc_category_string`](../../docs/core_catalog/bindings/db.lm2#L13345):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_category_string(input_codepoint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf8proc.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-443)

  Источник: [utf8proc.h:729](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L729) · [utf8proc.h:733](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L733)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_47e9acee088f5550).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_charwidth`](../../docs/core_catalog/bindings/db.lm2#L13307)

  Учитывая кодовую точку, верните ширину символа, аналогичную `wcwidth(codepoint)`, за исключением того, что для непечатаемых кодовых точек возвращается ширина 0 вместо -1, как в `wcwidth`.

  **Форма вызова [`utf8proc_charwidth`](../../docs/core_catalog/bindings/db.lm2#L13307):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_charwidth(input_codepoint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf8proc.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-431)

  Источник: [utf8proc.c:429](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.c#L429) · [utf8proc.h:705](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L705)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_24562ebef5ccc4c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_charwidth_ambiguous`](../../docs/core_catalog/bindings/db.lm2#L13317)

  Учитывая кодовую точку, выведите информацию о том, имеет ли она class ширины A в Восточной Азии (неоднозначно).

  **Форма вызова [`utf8proc_charwidth_ambiguous`](../../docs/core_catalog/bindings/db.lm2#L13317):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_charwidth_ambiguous(input_codepoint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf8proc.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-435)

  Источник: [utf8proc.h:715](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L715) · [utf8proc.h:721](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L721)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5ba8a95f36fa0c7f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_codepoint_valid`](../../docs/core_catalog/bindings/db.lm2#L13325)

  Проверьте, действителен ли код (независимо от того, присвоено ли ему значение текущим стандартом Unicode).

  **Результат:** 1, если заданный `codepoint` действителен, в противном случае верните 0.

  **Форма вызова [`utf8proc_codepoint_valid`](../../docs/core_catalog/bindings/db.lm2#L13325):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_codepoint_valid(input_codepoint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf8proc.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-173)

  Источник: [utf8proc.h:483](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L483) · [utf8proc.h:489](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L489)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b9f1ff32f311b790).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_decompose`](../../docs/core_catalog/bindings/db.lm2#L2881)

  То же, что utf8proc_decompose_char(), но действует на всю string UTF-8  и правильно упорядочивает разложенные последовательности.

  **Форма вызова [`utf8proc_decompose`](../../docs/core_catalog/bindings/db.lm2#L2881):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_decompose(input_str input_strlen input_buffer input_bufsize input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf8proc.c:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-540)

  Источник: [utf8proc.h:555](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L555) · [utf8proc.h:572](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L572)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3ec442a5f22dfbbe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_decompose_char`](../../docs/core_catalog/bindings/db.lm2#L8641)

  Разложить кодовую точку на array кодовых точек.

  **Результат:** В случае успеха возвращается количество записанных кодовых точек; в случае ошибки возвращается отрицательный error code (utf8proc_errmsg()).

  **Форма вызова [`utf8proc_decompose_char`](../../docs/core_catalog/bindings/db.lm2#L8641):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_decompose_char(input_codepoint input_dst input_bufsize input_options input_last_boundclass)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf8proc.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-452)

  Источник: [utf8proc.h:516](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L516) · [utf8proc.h:550](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L550)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a47074aea67ce536).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_decompose_custom`](../../docs/core_catalog/bindings/db.lm2#L2906)

  То же, что и utf8proc_decompose(), но также использует function сопоставления `custom_func`, которая вызывается для каждой кодовой точки в `str` перед любыми другими преобразованиями (вместе с pointer `custom_data`, который передается в `custom_func`). argument `custom_func` игнорируется, если это `NULL`. См. также utf8proc_map_custom().

  **Форма вызова [`utf8proc_decompose_custom`](../../docs/core_catalog/bindings/db.lm2#L2906):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_decompose_custom(input_str input_strlen input_buffer input_bufsize input_options input_custom_func input_custom_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf8proc.c:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-547)

  Источник: [utf8proc.h:577](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L577) · [utf8proc.h:583](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L583)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2112c6517444a5da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_encode_char`](../../docs/core_catalog/bindings/db.lm2#L8655)

  Кодирует кодовую точку как string UTF-8  в array byte, на который указывает `dst`. Длина этого array должна быть не менее 4 byte.

  **Форма вызова [`utf8proc_encode_char`](../../docs/core_catalog/bindings/db.lm2#L8655):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_encode_char(input_codepoint input_dst)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf8proc.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-177)

  Источник: [utf8proc.h:491](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L491) · [utf8proc.h:500](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L500)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a5b5766b590ec912).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_errmsg`](../../docs/core_catalog/bindings/db.lm2#L13388)

  Возвращает информативную string ошибки для данного error code utf8proc (например, error code, возвращаемые utf8proc_map()).

  **Форма вызова [`utf8proc_errmsg`](../../docs/core_catalog/bindings/db.lm2#L13388):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_errmsg(input_errcode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf8proc.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-107)

  Источник: [utf8proc.h:465](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L465) · [utf8proc.h:469](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L469)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5b0a2f11be4ecc20).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_get_property`](../../docs/core_catalog/bindings/db.lm2#L13356)

  Найдите свойства для данного кода.

  **Результат:** pointer на (постоянную) структуру, содержащую информацию о кодовой точке.

  **Форма вызова [`utf8proc_get_property`](../../docs/core_catalog/bindings/db.lm2#L13356):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_get_property(input_codepoint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf8proc.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-242)

  Источник: [utf8proc.h:502](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L502) · [utf8proc.h:514](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_187f01fc52e41d80).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_grapheme_break`](../../docs/core_catalog/bindings/db.lm2#L13296)

  То же, что utf8proc_grapheme_break_stateful(), за исключением того, что без поддержки дополнений Unicode 9 к алгоритму. Поддерживается по причинам наследия.

  **Форма вызова [`utf8proc_grapheme_break`](../../docs/core_catalog/bindings/db.lm2#L13296):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_grapheme_break(input_codepoint1 input_codepoint2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf8proc.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-358)

  Источник: [utf8proc.h:664](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L664) · [utf8proc.h:668](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L668)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_29ed428e05813d8c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_grapheme_break_stateful`](../../docs/core_catalog/bindings/db.lm2#L8674)

  Учитывая пару последовательных кодовых точек, сообщите, разрешен ли между ними разрыв графемы (как определено расширенными кластерами графем в UAX#29).

  **Форма вызова [`utf8proc_grapheme_break_stateful`](../../docs/core_catalog/bindings/db.lm2#L8674):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_grapheme_break_stateful(input_codepoint1 input_codepoint2 input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf8proc.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-345)

  Источник: [utf8proc.h:644](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L644) · [utf8proc.h:661](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L661)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d8773e77c0554808).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_islower`](../../docs/core_catalog/bindings/db.lm2#L13252)

  Учитывая кодовую точку `c`, верните `1`, если кодовая точка соответствует символу нижнего регистра, и `0` в противном случае.

  **Форма вызова [`utf8proc_islower`](../../docs/core_catalog/bindings/db.lm2#L13252):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_islower(input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf8proc.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-417)

  Источник: [utf8proc.h:693](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L693) · [utf8proc.h:697](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L697)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b1f4d3728d6f9ef8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_isupper`](../../docs/core_catalog/bindings/db.lm2#L13258)

  Учитывая кодовую точку `c`, верните `1`, если кодовая точка соответствует символу верхнего регистра, и `0` в противном случае.

  **Форма вызова [`utf8proc_isupper`](../../docs/core_catalog/bindings/db.lm2#L13258):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_isupper(input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf8proc.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-423)

  Источник: [utf8proc.h:699](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L699) · [utf8proc.h:703](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L703)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_abee0fd94a657bd3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_iterate`](../../docs/core_catalog/bindings/db.lm2#L2922)

  Считывает один код из последовательности UTF-8 , на которую указывает `str`. Максимальное количество читаемых byte равно `strlen`, если `strlen` не является отрицательным (в этом случае считывается до 4 byte).

  **Форма вызова [`utf8proc_iterate`](../../docs/core_catalog/bindings/db.lm2#L2922):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_iterate(input_str input_strlen input_codepoint_ref)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf8proc.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-125)

  Источник: [utf8proc.h:471](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L471) · [utf8proc.h:481](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L481)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a828f1829fc736ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_map`](../../docs/core_catalog/bindings/db.lm2#L2861)

  Сопоставляет заданную string UTF-8 , на которую указывает `str`, с новой string UTF-8 , динамически выделяемой `malloc` и возвращаемой через `dstptr`.

  **Форма вызова [`utf8proc_map`](../../docs/core_catalog/bindings/db.lm2#L2861):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_map(input_str input_strlen input_dstptr input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf8proc.c:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-769)

  Источник: [utf8proc.h:735](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L735) · [utf8proc.h:758](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L758)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_155562dce25c9461).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_map_custom`](../../docs/core_catalog/bindings/db.lm2#L2843)

  Подобно utf8proc_map(), но также принимает function сопоставления `custom_func`, которая вызывается для каждой кодовой точки в `str` перед любыми другими преобразованиями (вместе с pointer `custom_data`, который передается в `custom_func`). argument `custom_func` игнорируется, если это `NULL`.

  **Форма вызова [`utf8proc_map_custom`](../../docs/core_catalog/bindings/db.lm2#L2843):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_map_custom(input_str input_strlen input_dstptr input_options input_custom_func input_custom_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf8proc.c:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-775)

  Источник: [utf8proc.h:762](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L762) · [utf8proc.h:768](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L768)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_274a03dab3fd4ce4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_normalize_utf32`](../../docs/core_catalog/bindings/db.lm2#L8593)

  Нормализует последовательность кодовых точек `length`, на которые указывает `buffer`, на месте (т. е. результат также сохраняется в `buffer`).

  **Результат:** В случае успеха возвращается длина (в кодовых точках) нормализованной string UTF-32 ; в противном случае возвращается отрицательный error code (utf8proc_errmsg()).

  **Форма вызова [`utf8proc_normalize_utf32`](../../docs/core_catalog/bindings/db.lm2#L8593):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_normalize_utf32(input_buffer input_length input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf8proc.c:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-624)

  Источник: [utf8proc.h:589](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L589) · [utf8proc.h:612](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L612)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_04e23a11d7a45f9e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_reencode`](../../docs/core_catalog/bindings/db.lm2#L8609)

  Перекодирует последовательность кодовых точек `length`, на которые указывают данные `buffer` UTF-8 , на месте (т. е. результат также сохраняется в `buffer`). При необходимости можно нормализовать последовательность UTF-32  перед преобразованием UTF-8 .

  **Результат:** В случае успеха возвращается длина (в byte) результирующей string UTF-8 , завершающейся нулем; в противном случае возвращается отрицательный error code (utf8proc_errmsg()).

  **Форма вызова [`utf8proc_reencode`](../../docs/core_catalog/bindings/db.lm2#L8609):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_reencode(input_buffer input_length input_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf8proc.c:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-745)

  Источник: [utf8proc.h:614](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L614) · [utf8proc.h:642](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L642)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d12adc8ee9c004cc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_tolower`](../../docs/core_catalog/bindings/db.lm2#L13269)

  Учитывая кодовую точку `c`, верните кодовую точку соответствующего символа нижнего регистра, если таковой имеется; в противном случае (если вариант в нижнем регистре отсутствует или `c` не является допустимым кодом) верните `c`.

  **Форма вызова [`utf8proc_tolower`](../../docs/core_catalog/bindings/db.lm2#L13269):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_tolower(input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf8proc.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-399)

  Источник: [utf8proc.h:672](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L672) · [utf8proc.h:677](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L677)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b78ca6b49158731e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_totitle`](../../docs/core_catalog/bindings/db.lm2#L13276)

  Учитывая кодовую точку `c`, верните кодовую точку соответствующего символа регистра заголовка, если таковой имеется; в противном случае (если вариант регистра заголовка отсутствует или если `c` не является допустимым кодом) верните `c`.

  **Форма вызова [`utf8proc_totitle`](../../docs/core_catalog/bindings/db.lm2#L13276):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_totitle(input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf8proc.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-411)

  Источник: [utf8proc.h:686](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L686) · [utf8proc.h:691](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L691)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5fcf02370ae7a758).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_toupper`](../../docs/core_catalog/bindings/db.lm2#L13283)

  Учитывая кодовую точку `c`, верните кодовую точку соответствующего символа верхнего регистра, если таковой имеется; в противном случае (если нет варианта в верхнем регистре или если `c` не является допустимым кодом) верните `c`.

  **Форма вызова [`utf8proc_toupper`](../../docs/core_catalog/bindings/db.lm2#L13283):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_toupper(input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utf8proc.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-405)

  Источник: [utf8proc.h:679](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L679) · [utf8proc.h:684](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L684)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4579a07f100be6cc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_unicode_version`](../../docs/core_catalog/bindings/db.lm2#L9783)

  Возвращает поддерживаемую utf8proc версию Юникода в виде string MAJOR.MINOR.PATCH..

  **Форма вызова [`utf8proc_unicode_version`](../../docs/core_catalog/bindings/db.lm2#L9783):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_unicode_version()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [utf8proc.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-103)

  Источник: [utf8proc.h:460](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L460) · [utf8proc.h:463](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L463)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_175b8d0f76fb30b3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_version`](../../docs/core_catalog/bindings/db.lm2#L9790)

  Возвращает версию utf8proc API в виде string format MAJOR.MINOR.PATCH (http://semver.org ), возможно, с суффиксом "-dev" для версий разработки.

  **Форма вызова [`utf8proc_version`](../../docs/core_catalog/bindings/db.lm2#L9790):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_version()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [utf8proc.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-99)

  Источник: [utf8proc.c:94](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.c#L94) · [utf8proc.h:453](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/utf8proc-2.11.3/utf8proc.h#L453)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0b24fe675a5187b0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

<a id="purpose-runtime"></a>
## Инициализация и ресурсы

Инициализация и завершение относятся к драйверу целиком. Запросы версии читают его сведения, а вспомогательные объекты optional хранят отдельно значение и признак его присутствия.

| Аргументы | Назначение и использование |
| --- | --- |
| `opt`, `buf`, `num`, `source`, `copy`, `required_major`, `required_minor`, `required_micro` | Optional-объект и копируемое значение, буфер случайных данных либо проверяемая тройка версии. usec задаёт интервал в микросекундах. |

- [`db\document\mongoc_check_version`](../../docs/core_catalog/bindings/db.lm2#L1975)

  mongoc_check_version:

  **Форма вызова [`mongoc_check_version`](../../docs/core_catalog/bindings/db.lm2#L1975):**

  ```lm2
  db\document\mongo_c_driver\mongoc_check_version(input_required_major input_required_minor input_required_micro)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-version-functions.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.c&lang=ru#line-74)

  Источник: [mongoc-version-functions.c:67](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-version-functions.c#L67) · [mongoc-version-functions.h:38](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-version-functions.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_28011e0e1cccaf35).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cleanup`](../../docs/core_catalog/bindings/db.lm2#L10034)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0 и включённые уведомления о сторонних компонентах. Пример не запускался (NOT_RUN). Условия запуска: Локальный или тестовый MongoDB без обязательных TLS и SCRAM; URI/host/port задаются через argv.

  **Форма вызова [`mongoc_cleanup`](../../docs/core_catalog/bindings/db.lm2#L10034):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cleanup()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [mongoc-init.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-init.c&lang=ru#line-205)

  Источник: [mongoc-init.h:32](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-init.h#L32) · [example-client.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/mongo_c_driver/src/libmongoc/examples/example-client.c#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_85aafcdd359a0f5b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_get_major_version`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_708b6ea3ca496f2e)

  mongoc_get_major_version:

  **Форма вызова `mongoc_get_major_version`:** Не удалось разрешить извлечённое исходное объявление

  **Реализация C:** [mongoc-version-functions.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.c&lang=ru#line-28)

  Источник: [mongoc-version-functions.c:22](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-version-functions.c#L22) · [mongoc-version-functions.h:30](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-version-functions.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_708b6ea3ca496f2e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_get_micro_version`](../../docs/core_catalog/bindings/db.lm2#L9763)

  mongoc_get_micro_version:

  **Форма вызова [`mongoc_get_micro_version`](../../docs/core_catalog/bindings/db.lm2#L9763):**

  ```lm2
  db\document\mongo_c_driver\mongoc_get_micro_version()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [mongoc-version-functions.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.c&lang=ru#line-51)

  Источник: [mongoc-version-functions.c:45](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-version-functions.c#L45) · [mongoc-version-functions.h:34](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-version-functions.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d8f7acbed96bcb13).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_get_minor_version`](../../docs/core_catalog/bindings/db.lm2#L9769)

  mongoc_get_minor_version:

  **Форма вызова [`mongoc_get_minor_version`](../../docs/core_catalog/bindings/db.lm2#L9769):**

  ```lm2
  db\document\mongo_c_driver\mongoc_get_minor_version()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [mongoc-version-functions.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.c&lang=ru#line-40)

  Источник: [mongoc-version-functions.c:34](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-version-functions.c#L34) · [mongoc-version-functions.h:32](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-version-functions.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2d2a1fdcf00c9800).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_get_version`](../../docs/core_catalog/bindings/db.lm2#L9754)

  mongoc_get_version:

  **Форма вызова [`mongoc_get_version`](../../docs/core_catalog/bindings/db.lm2#L9754):**

  ```lm2
  db\document\mongo_c_driver\mongoc_get_version()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [mongoc-version-functions.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.c&lang=ru#line-62)

  Источник: [mongoc-version-functions.c:56](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-version-functions.c#L56) · [mongoc-version-functions.h:36](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-version-functions.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3413b52c6eb58a36).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_init`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5efa5b1f4dc30017)

  **Форма вызова `mongoc_init`:** Не удалось разрешить извлечённое исходное объявление

  **Фрагмент исходного примера:**

  ```c
  bson_t query;
  char *str;
  const char *uri_string = "mongodb://127.0.0.1/?appname=client-example";
  mongoc_uri_t *uri;

  mongoc_init();
  if (argc > 1) {
     uri_string = argv[1];
  }

  if (argc > 2) {
     collection_name = argv[2];
  }
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0 и включённые уведомления о сторонних компонентах. Пример не запускался (NOT_RUN). Условия запуска: Локальный или тестовый MongoDB без обязательных TLS и SCRAM; URI/host/port задаются через argv.

  **Реализация C:** [mongoc-init.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-init.c&lang=ru#line-159)

  Источник: [mongoc-init.h:30](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-init.h#L30) · [example-client.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/mongo_c_driver/src/libmongoc/examples/example-client.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5efa5b1f4dc30017).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_optional_copy`](../../docs/core_catalog/bindings/db.lm2#L2642)

  **Форма вызова [`mongoc_optional_copy`](../../docs/core_catalog/bindings/db.lm2#L2642):**

  ```lm2
  db\document\mongo_c_driver\mongoc_optional_copy(input_source input_copy)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-optional.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-optional.c&lang=ru#line-49)

  Источник: [mongoc-optional.h:46](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-optional.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7d9424b1dbbccffc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_optional_init`](../../docs/core_catalog/bindings/db.lm2#L12829)

  **Форма вызова [`mongoc_optional_init`](../../docs/core_catalog/bindings/db.lm2#L12829):**

  ```lm2
  db\document\mongo_c_driver\mongoc_optional_init(input_opt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-optional.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-optional.c&lang=ru#line-20)

  Источник: [mongoc-optional.h:34](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-optional.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f4481a14ed02bda4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_optional_is_set`](../../docs/core_catalog/bindings/db.lm2#L11463)

  **Форма вызова [`mongoc_optional_is_set`](../../docs/core_catalog/bindings/db.lm2#L11463):**

  ```lm2
  db\document\mongo_c_driver\mongoc_optional_is_set(input_opt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-optional.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-optional.c&lang=ru#line-27)

  Источник: [mongoc-optional.h:37](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-optional.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c5d664604fe9cb2e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_rand_add`](../../docs/core_catalog/bindings/db.lm2#L2145)

  **Форма вызова [`mongoc_rand_add`](../../docs/core_catalog/bindings/db.lm2#L2145):**

  ```lm2
  db\document\mongo_c_driver\mongoc_rand_add(input_buf input_num input_entropy)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [mongoc-rand-cng.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand-cng.c&lang=ru#line-67) · [mongoc-rand-common-crypto.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand-common-crypto.c&lang=ru#line-43) · [mongoc-rand-openssl.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand-openssl.c&lang=ru#line-54)

  Источник: [mongoc-rand.h:33](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-rand.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2b9a0052b6cb0da8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_rand_seed`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cc410caa12d965e2)

  **Форма вызова `mongoc_rand_seed`:** Не удалось разрешить извлечённое исходное объявление

  **Реализация C — варианты исходников:** [mongoc-rand-cng.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand-cng.c&lang=ru#line-59) · [mongoc-rand-common-crypto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand-common-crypto.c&lang=ru#line-37) · [mongoc-rand-openssl.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand-openssl.c&lang=ru#line-48)

  Источник: [mongoc-rand.h:31](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-rand.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cc410caa12d965e2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_usleep_default_impl`](../../docs/core_catalog/bindings/db.lm2#L2172)

  **Форма вызова [`mongoc_usleep_default_impl`](../../docs/core_catalog/bindings/db.lm2#L2172):**

  ```lm2
  db\document\mongo_c_driver\mongoc_usleep_default_impl(input_usec input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mongoc-util.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-util.c&lang=ru#line-120)

  Источник: [mongoc-sleep.h:35](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-sleep.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_295994f10c1fc334).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

[Все группы операторов](../operators.ru.md)
