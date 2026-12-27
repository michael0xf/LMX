# Документные базы данных

Клиент [`db.mongodb`](db-mongodb.ru.md) находит [документы по условию](db-mongodb.ru.md#example) и передаёт их программе через [методы db.client](db-client.ru.md#methods). Для работы с коллекциями и полями доступны MongoDB C Driver и [libbson](document-bson.ru.md).

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `db.document`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| libbson, MongoDB C Driver и utf8proc | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/db.lm2#L922) | Построение BSON-документов и клиентский API MongoDB. |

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

- [`db.document\gcp_access_token_destroy`](../../docs/core_catalog/bindings/db.lm2#L10578)

  Уничтожить и обнулить token сервисной учетной записи GCP.

  **Форма вызова [`gcp_access_token_destroy`](../../docs/core_catalog/bindings/db.lm2#L10578):**

  ```lm2
  db.document\mongo_c_driver\gcp_access_token_destroy(input_token)
  ```

  **Реализация C:** [service-gcp.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.c&lang=ru#line-107)

  Источник: [service-gcp.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=ru#line-83) · [LMX adapter: db.lm2:10573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10573) · [service-gcp.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=ru#line-89) · [LMX adapter: db.lm2:10573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10573)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a6878b3a0c579308).

  <a id="reading-method-capi_a6878b3a0c579308"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\gcp_access_token_from_gcp_server`](../../docs/core_catalog/bindings/db.lm2#L2251)

  Попытайтесь получить новый token сервисной учетной записи GCP с сервера метаданных GCP.

  **Результат:** true При успехе false В противном случае. Устанавливает ошибку через `error`

  **Форма вызова [`gcp_access_token_from_gcp_server`](../../docs/core_catalog/bindings/db.lm2#L2251):**

  ```lm2
  db.document\mongo_c_driver\gcp_access_token_from_gcp_server(input_out input_opt_host input_opt_port input_opt_extra_headers input_error)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  pre: `*out` должен находиться в состоянии, не являющемся владельцем (например, неинициализирован или инициализирован нулем).

  </details>

  **Реализация C:** [service-gcp.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.c&lang=ru#line-162)

  Источник: [service-gcp.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=ru#line-108) · [LMX adapter: db.lm2:2236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2236) · [service-gcp.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=ru#line-126) · [LMX adapter: db.lm2:2236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2236)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9c0d881ae2ab1bd3).

  <a id="reading-method-capi_9c0d881ae2ab1bd3"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\gcp_access_token_try_parse_from_json`](../../docs/core_catalog/bindings/db.lm2#L2269)

  Попробуйте проанализировать token доступа GCP из ответа сервера метаданных JSON.

  **Результат:** true, если 'out' был успешно инициализирован token.
  ложь в противном случае

  **Форма вызова [`gcp_access_token_try_parse_from_json`](../../docs/core_catalog/bindings/db.lm2#L2269):**

  ```lm2
  db.document\mongo_c_driver\gcp_access_token_try_parse_from_json(input_out input_json input_len input_error)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  pre: `*out` должен находиться в состоянии, не являющемся владельцем (например, неинициализирован или инициализирован нулем).
  примечание: token 'out' позже должен быть передан gcp_access_token_destroy.

  </details>

  **Реализация C:** [service-gcp.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.c&lang=ru#line-116)

  Источник: [service-gcp.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=ru#line-92) · [LMX adapter: db.lm2:2256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2256) · [service-gcp.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=ru#line-106) · [LMX adapter: db.lm2:2256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2256)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_562d8007c6b25662).

  <a id="reading-method-capi_562d8007c6b25662"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\gcp_request_destroy`](../../docs/core_catalog/bindings/db.lm2#L10568)

  Уничтожить запрос GCP, созданный с помощью gcp_request_init().

  **Форма вызова [`gcp_request_destroy`](../../docs/core_catalog/bindings/db.lm2#L10568):**

  ```lm2
  db.document\mongo_c_driver\gcp_request_destroy(input_req)
  ```

  **Реализация C:** [service-gcp.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.c&lang=ru#line-92)

  Источник: [service-gcp.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=ru#line-75) · [LMX adapter: db.lm2:10562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10562) · [service-gcp.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=ru#line-81) · [LMX adapter: db.lm2:10562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10562)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a163e8c5103240e3).

  <a id="reading-method-capi_a163e8c5103240e3"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\gcp_request_init`](../../docs/core_catalog/bindings/db.lm2#L2231)

  Инициализируйте новый запрос GCP HTTP .

  **Результат:** true При успехе false В противном случае. Устанавливает ошибку через `error`

  **Форма вызова [`gcp_request_init`](../../docs/core_catalog/bindings/db.lm2#L2231):**

  ```lm2
  db.document\mongo_c_driver\gcp_request_init(input_req input_metadata_path input_opt_audience input_opt_host input_opt_port input_opt_extra_headers)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: позже запрос должен быть уничтожен с помощью gcp_request_destroy.

  </details>

  **Реализация C:** [service-gcp.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.c&lang=ru#line-31)

  Источник: [service-gcp.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=ru#line-50) · [LMX adapter: db.lm2:2215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2215) · [service-gcp.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=ru#line-67) · [LMX adapter: db.lm2:2215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2215)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_342e06d4c6a0c10c).

  <a id="reading-method-capi_342e06d4c6a0c10c"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mcd_azure_access_token_destroy`](../../docs/core_catalog/bindings/db.lm2#L10610)

  Уничтожить и обнулить object token доступа

  **Форма вызова [`mcd_azure_access_token_destroy`](../../docs/core_catalog/bindings/db.lm2#L10610):**

  ```lm2
  db.document\mongo_c_driver\mcd_azure_access_token_destroy(input_token)
  ```

  **Реализация C:** [mcd-azure.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.c&lang=ru#line-179)

  Источник: [mcd-azure.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.h&lang=ru#line-66) · [LMX adapter: db.lm2:10605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10605) · [mcd-azure.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.h&lang=ru#line-72) · [LMX adapter: db.lm2:10605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10605)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c6a0b364b1580501).

  <a id="reading-method-capi_c6a0b364b1580501"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mcd_azure_access_token_from_imds`](../../docs/core_catalog/bindings/db.lm2#L1465)

  Попытайтесь получить новый token доступа OAuth2 с сервера Azure IMDS HTTP .

  **Результат:** true При успехе false В противном случае. Устанавливает ошибку через `error`

  **Форма вызова [`mcd_azure_access_token_from_imds`](../../docs/core_catalog/bindings/db.lm2#L1465):**

  ```lm2
  db.document\mongo_c_driver\mcd_azure_access_token_from_imds(input_out input_token_resource input_opt_imds_host input_opt_port input_opt_extra_headers input_opt_timer input_opt_client_id input_error)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  pre: `*out` должен находиться в состоянии, не являющемся владельцем (например, неинициализирован или инициализирован нулем).

  </details>

  **Реализация C:** [mcd-azure.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.c&lang=ru#line-191)

  Источник: [mcd-azure.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.h&lang=ru#line-122) · [LMX adapter: db.lm2:1445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1445) · [mcd-azure.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.h&lang=ru#line-140) · [LMX adapter: db.lm2:1445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1445)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d72878e02fdc0003).

  <a id="reading-method-capi_d72878e02fdc0003"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mcd_azure_access_token_try_init_from_json_str`](../../docs/core_catalog/bindings/db.lm2#L2305)

  Попробуйте проанализировать token доступа Azure из ответа метаданных IMDS JSON.

  **Результат:** true, если 'out' был успешно инициализирован token.
  ложь в противном случае

  **Форма вызова [`mcd_azure_access_token_try_init_from_json_str`](../../docs/core_catalog/bindings/db.lm2#L2305):**

  ```lm2
  db.document\mongo_c_driver\mcd_azure_access_token_try_init_from_json_str(input_out input_json input_len input_error)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  pre: `*out` должен находиться в состоянии, не являющемся владельцем (например, неинициализирован или инициализирован нулем).
  Примечание. token 'out' позже необходимо передать @ref mcd_azure_access_token_destroy.

  </details>

  **Реализация C:** [mcd-azure.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.c&lang=ru#line-102)

  Источник: [mcd-azure.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.h&lang=ru#line-46) · [LMX adapter: db.lm2:2292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2292) · [mcd-azure.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.h&lang=ru#line-61) · [LMX adapter: db.lm2:2292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2292)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cab7d8908fef94df).

  <a id="reading-method-capi_cab7d8908fef94df"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mcd_azure_imds_request_destroy`](../../docs/core_catalog/bindings/db.lm2#L10621)

  Уничтожить запрос IMDS, созданный с помощью mcd_azure_imds_request_init().

  **Форма вызова [`mcd_azure_imds_request_destroy`](../../docs/core_catalog/bindings/db.lm2#L10621):**

  ```lm2
  db.document\mongo_c_driver\mcd_azure_imds_request_destroy(input_req)
  ```

  **Реализация C:** [mcd-azure.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.c&lang=ru#line-92)

  Источник: [mcd-azure.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.h&lang=ru#line-114) · [LMX adapter: db.lm2:10615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10615) · [mcd-azure.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.h&lang=ru#line-120) · [LMX adapter: db.lm2:10615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10615)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_03b9da6c1ab47a33).

  <a id="reading-method-capi_03b9da6c1ab47a33"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mcd_azure_imds_request_init`](../../docs/core_catalog/bindings/db.lm2#L2326)

  Инициализируйте новый запрос IMDS HTTP .

  **Результат:** true При успехе.
  ложь В противном случае.

  **Форма вызова [`mcd_azure_imds_request_init`](../../docs/core_catalog/bindings/db.lm2#L2326):**

  ```lm2
  db.document\mongo_c_driver\mcd_azure_imds_request_init(input_req input_token_resource input_opt_imds_host input_opt_port input_opt_extra_headers input_opt_client_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: позже запрос должен быть уничтожен с помощью mcd_azure_imds_request_destroy, даже в случае ошибки.

  </details>

  **Реализация C:** [mcd-azure.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.c&lang=ru#line-32)

  Источник: [mcd-azure.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.h&lang=ru#line-91) · [LMX adapter: db.lm2:2310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2310) · [mcd-azure.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.h&lang=ru#line-107) · [LMX adapter: db.lm2:2310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2310)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b3899b83a4ceb8f5).

  <a id="reading-method-capi_b3899b83a4ceb8f5"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_auto_encryption_opts_set_kms_credential_provider_callback`](../../docs/core_catalog/bindings/db.lm2#L3017)

  **Форма вызова [`mongoc_auto_encryption_opts_set_kms_credential_provider_callback`](../../docs/core_catalog/bindings/db.lm2#L3017):**

  ```lm2
  db.document\mongo_c_driver\mongoc_auto_encryption_opts_set_kms_credential_provider_callback(input_opts input_fn input_userdata)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-232)

  Источник: [mongoc-client-side-encryption.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-108) · [LMX adapter: db.lm2:3008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3008)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4ee225e7e687d999).

  <a id="reading-method-capi_4ee225e7e687d999"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_encryption_opts_set_kms_credential_provider_callback`](../../docs/core_catalog/bindings/db.lm2#L4284)

  **Форма вызова [`mongoc_client_encryption_opts_set_kms_credential_provider_callback`](../../docs/core_catalog/bindings/db.lm2#L4284):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_encryption_opts_set_kms_credential_provider_callback(input_opts input_fn input_userdata)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-323)

  Источник: [mongoc-client-side-encryption.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-154) · [LMX adapter: db.lm2:4275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4275)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_56f15609536fc29e).

  <a id="reading-method-capi_56f15609536fc29e"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_pool_set_oidc_callback`](../../docs/core_catalog/bindings/db.lm2#L4633)

  **Форма вызова [`mongoc_client_pool_set_oidc_callback`](../../docs/core_catalog/bindings/db.lm2#L4633):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_pool_set_oidc_callback(input_pool input_callback)
  ```

  **Реализация C:** [mongoc-client-pool.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=ru#line-695)

  Источник: [mongoc-client-pool.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=ru#line-88) · [LMX adapter: db.lm2:4625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4625)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0a755d94546b3eb8).

  <a id="reading-method-capi_0a755d94546b3eb8"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_set_oidc_callback`](../../docs/core_catalog/bindings/db.lm2#L5172)

  **Форма вызова [`mongoc_client_set_oidc_callback`](../../docs/core_catalog/bindings/db.lm2#L5172):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_set_oidc_callback(input_client input_callback)
  ```

  **Реализация C:** [mongoc-client.c:2800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2800)

  Источник: [mongoc-client.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-281) · [LMX adapter: db.lm2:5163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5163) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [LMX adapter: db.lm2:5163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5163)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ea67f03b8a6142a7).

  <a id="reading-method-capi_ea67f03b8a6142a7"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_oidc_callback_destroy`](../../docs/core_catalog/bindings/db.lm2#L11251)

  **Форма вызова [`mongoc_oidc_callback_destroy`](../../docs/core_catalog/bindings/db.lm2#L11251):**

  ```lm2
  db.document\mongo_c_driver\mongoc_oidc_callback_destroy(input_callback)
  ```

  **Реализация C:** [mongoc-oidc-callback.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-68)

  Источник: [mongoc-oidc-callback.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=ru#line-43) · [LMX adapter: db.lm2:11246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11246)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a356454075850683).

  <a id="reading-method-capi_a356454075850683"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_oidc_callback_get_fn`](../../docs/core_catalog/bindings/db.lm2#L9825)

  **Форма вызова [`mongoc_oidc_callback_get_fn`](../../docs/core_catalog/bindings/db.lm2#L9825):**

  ```lm2
  db.document\mongo_c_driver\mongoc_oidc_callback_get_fn(input_callback)
  ```

  **Реализация C:** [mongoc-oidc-callback.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-76)

  Источник: [mongoc-oidc-callback.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=ru#line-46) · [LMX adapter: db.lm2:9819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9819)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_995c1d334d8efa76).

  <a id="reading-method-capi_995c1d334d8efa76"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_oidc_callback_get_user_data`](../../docs/core_catalog/bindings/db.lm2#L9835)

  **Форма вызова [`mongoc_oidc_callback_get_user_data`](../../docs/core_catalog/bindings/db.lm2#L9835):**

  ```lm2
  db.document\mongo_c_driver\mongoc_oidc_callback_get_user_data(input_callback)
  ```

  **Реализация C:** [mongoc-oidc-callback.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-83)

  Источник: [mongoc-oidc-callback.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=ru#line-49) · [LMX adapter: db.lm2:9829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9829)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b33d529c9fcf0ece).

  <a id="reading-method-capi_b33d529c9fcf0ece"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_oidc_callback_new`](../../docs/core_catalog/bindings/db.lm2#L8003)

  **Форма вызова [`mongoc_oidc_callback_new`](../../docs/core_catalog/bindings/db.lm2#L8003):**

  ```lm2
  db.document\mongo_c_driver\mongoc_oidc_callback_new(input_fn)
  ```

  **Реализация C:** [mongoc-oidc-callback.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-44)

  Источник: [mongoc-oidc-callback.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=ru#line-37) · [LMX adapter: db.lm2:7998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7998)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_52ce8d64f2801344).

  <a id="reading-method-capi_52ce8d64f2801344"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_oidc_callback_new_with_user_data`](../../docs/core_catalog/bindings/db.lm2#L1502)

  **Форма вызова [`mongoc_oidc_callback_new_with_user_data`](../../docs/core_catalog/bindings/db.lm2#L1502):**

  ```lm2
  db.document\mongo_c_driver\mongoc_oidc_callback_new_with_user_data(input_fn input_user_data)
  ```

  **Реализация C:** [mongoc-oidc-callback.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-56)

  Источник: [mongoc-oidc-callback.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=ru#line-40) · [LMX adapter: db.lm2:1495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1495)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_be0ea1d344df17e2).

  <a id="reading-method-capi_be0ea1d344df17e2"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_oidc_callback_params_cancel_with_timeout`](../../docs/core_catalog/bindings/db.lm2#L11241)

  **Форма вызова [`mongoc_oidc_callback_params_cancel_with_timeout`](../../docs/core_catalog/bindings/db.lm2#L11241):**

  ```lm2
  db.document\mongo_c_driver\mongoc_oidc_callback_params_cancel_with_timeout(input_params)
  ```

  **Реализация C:** [mongoc-oidc-callback.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-181)

  Источник: [mongoc-oidc-callback.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=ru#line-67) · [LMX adapter: db.lm2:11235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11235)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d3b387a39ce2d63c).

  <a id="reading-method-capi_d3b387a39ce2d63c"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_oidc_callback_params_get_timeout`](../../docs/core_catalog/bindings/db.lm2#L9794)

  **Форма вызова [`mongoc_oidc_callback_params_get_timeout`](../../docs/core_catalog/bindings/db.lm2#L9794):**

  ```lm2
  db.document\mongo_c_driver\mongoc_oidc_callback_params_get_timeout(input_params)
  ```

  **Реализация C:** [mongoc-oidc-callback.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-144)

  Источник: [mongoc-oidc-callback.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=ru#line-61) · [LMX adapter: db.lm2:9788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9788)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c7ed0bef887e47b1).

  <a id="reading-method-capi_c7ed0bef887e47b1"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_oidc_callback_params_get_user_data`](../../docs/core_catalog/bindings/db.lm2#L9814)

  **Форма вызова [`mongoc_oidc_callback_params_get_user_data`](../../docs/core_catalog/bindings/db.lm2#L9814):**

  ```lm2
  db.document\mongo_c_driver\mongoc_oidc_callback_params_get_user_data(input_params)
  ```

  **Реализация C:** [mongoc-oidc-callback.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-130)

  Источник: [mongoc-oidc-callback.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=ru#line-58) · [LMX adapter: db.lm2:9808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9808)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ce44baf9e59a48f9).

  <a id="reading-method-capi_ce44baf9e59a48f9"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_oidc_callback_params_get_username`](../../docs/core_catalog/bindings/db.lm2#L9784)

  **Форма вызова [`mongoc_oidc_callback_params_get_username`](../../docs/core_catalog/bindings/db.lm2#L9784):**

  ```lm2
  db.document\mongo_c_driver\mongoc_oidc_callback_params_get_username(input_params)
  ```

  **Реализация C:** [mongoc-oidc-callback.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-166)

  Источник: [mongoc-oidc-callback.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=ru#line-64) · [LMX adapter: db.lm2:9778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9778)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9676240889dd5962).

  <a id="reading-method-capi_9676240889dd5962"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_oidc_callback_params_get_version`](../../docs/core_catalog/bindings/db.lm2#L9804)

  **Форма вызова [`mongoc_oidc_callback_params_get_version`](../../docs/core_catalog/bindings/db.lm2#L9804):**

  ```lm2
  db.document\mongo_c_driver\mongoc_oidc_callback_params_get_version(input_params)
  ```

  <a id="worked-capi_7f4e2ae11c2700bf"></a>
  **Пример на LMX · `mongoc_oidc_callback_params_get_version`**

  Проверим, совпадает ли числовая версия с сохранённой в `expectedVersion`.

  ```lm2
  versionCode :int32_t db.document\mongo_c_driver\mongoc_oidc_callback_params_get_version(params)
  sameVersion :int (versionCode = expectedVersion)
  ```

  При несовпадении у нас есть оба номера версии, их можно вывести вместе.

  **Реализация C:** [mongoc-oidc-callback.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-116)

  Источник: [mongoc-oidc-callback.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=ru#line-55) · [LMX adapter: db.lm2:9798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9798)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7f4e2ae11c2700bf).

  <a id="reading-method-capi_7f4e2ae11c2700bf"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_oidc_callback_set_user_data`](../../docs/core_catalog/bindings/db.lm2#L6961)

  **Форма вызова [`mongoc_oidc_callback_set_user_data`](../../docs/core_catalog/bindings/db.lm2#L6961):**

  ```lm2
  db.document\mongo_c_driver\mongoc_oidc_callback_set_user_data(input_callback input_user_data)
  ```

  **Реализация C:** [mongoc-oidc-callback.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-90)

  Источник: [mongoc-oidc-callback.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=ru#line-52) · [LMX adapter: db.lm2:6954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6954)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_161ad105451cfbb1).

  <a id="reading-method-capi_161ad105451cfbb1"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_oidc_credential_destroy`](../../docs/core_catalog/bindings/db.lm2#L11261)

  **Форма вызова [`mongoc_oidc_credential_destroy`](../../docs/core_catalog/bindings/db.lm2#L11261):**

  ```lm2
  db.document\mongo_c_driver\mongoc_oidc_credential_destroy(input_cred)
  ```

  **Реализация C:** [mongoc-oidc-callback.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-238)

  Источник: [mongoc-oidc-callback.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=ru#line-76) · [LMX adapter: db.lm2:11256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11256)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_818ec5aba9ad874a).

  <a id="reading-method-capi_818ec5aba9ad874a"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_oidc_credential_get_access_token`](../../docs/core_catalog/bindings/db.lm2#L9846)

  **Форма вызова [`mongoc_oidc_credential_get_access_token`](../../docs/core_catalog/bindings/db.lm2#L9846):**

  ```lm2
  db.document\mongo_c_driver\mongoc_oidc_credential_get_access_token(input_cred)
  ```

  **Реализация C:** [mongoc-oidc-callback.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-247)

  Источник: [mongoc-oidc-callback.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=ru#line-79) · [LMX adapter: db.lm2:9840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9840)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c24e56a89676c9b1).

  <a id="reading-method-capi_c24e56a89676c9b1"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_oidc_credential_get_expires_in`](../../docs/core_catalog/bindings/db.lm2#L9856)

  **Форма вызова [`mongoc_oidc_credential_get_expires_in`](../../docs/core_catalog/bindings/db.lm2#L9856):**

  ```lm2
  db.document\mongo_c_driver\mongoc_oidc_credential_get_expires_in(input_cred)
  ```

  **Реализация C:** [mongoc-oidc-callback.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-254)

  Источник: [mongoc-oidc-callback.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=ru#line-82) · [LMX adapter: db.lm2:9850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9850)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d9c646b9999cdc18).

  <a id="reading-method-capi_d9c646b9999cdc18"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_oidc_credential_new`](../../docs/core_catalog/bindings/db.lm2#L1153)

  **Форма вызова [`mongoc_oidc_credential_new`](../../docs/core_catalog/bindings/db.lm2#L1153):**

  ```lm2
  db.document\mongo_c_driver\mongoc_oidc_credential_new(input_access_token)
  ```

  **Реализация C:** [mongoc-oidc-callback.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-203)

  Источник: [mongoc-oidc-callback.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=ru#line-70) · [LMX adapter: db.lm2:1148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1148)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a6234ebf70003043).

  <a id="reading-method-capi_a6234ebf70003043"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_oidc_credential_new_with_expires_in`](../../docs/core_catalog/bindings/db.lm2#L1326)

  **Форма вызова [`mongoc_oidc_credential_new_with_expires_in`](../../docs/core_catalog/bindings/db.lm2#L1326):**

  ```lm2
  db.document\mongo_c_driver\mongoc_oidc_credential_new_with_expires_in(input_access_token input_expires_in)
  ```

  **Реализация C:** [mongoc-oidc-callback.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-218)

  Источник: [mongoc-oidc-callback.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=ru#line-73) · [LMX adapter: db.lm2:1319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1319)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6a79dcee09dbea18).

  <a id="reading-method-capi_6a79dcee09dbea18"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_get_credentials`](../../docs/core_catalog/bindings/db.lm2#L10337)

  **Форма вызова [`mongoc_uri_get_credentials`](../../docs/core_catalog/bindings/db.lm2#L10337):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_get_credentials(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2148)

  Источник: [mongoc-uri.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-189) · [LMX adapter: db.lm2:10325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10325) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b3133f8480074e3e).

  <a id="reading-method-capi_b3133f8480074e3e"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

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

- [`db.document\mongoc_client_find_databases`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e31ef7b9bb0807ff)

  **Форма вызова `mongoc_client_find_databases`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client.c:2318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2318)

  Источник: [mongoc-client.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-205) · [Описание LMX: databases_mongo_c_driver.lmx:1866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1866) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [Описание LMX: databases_mongo_c_driver.lmx:1866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1866)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e31ef7b9bb0807ff).

  <a id="reading-method-capi_e31ef7b9bb0807ff"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_find_databases_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5125)

  **Форма вызова [`mongoc_client_find_databases_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5125):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_find_databases_with_opts(input_client input_opts)
  ```

  **Реализация C:** [mongoc-client.c:2329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2329)

  Источник: [mongoc-client.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-209) · [LMX adapter: db.lm2:5116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5116) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [LMX adapter: db.lm2:5116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5116)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9d2f72bfe741a166).

  <a id="reading-method-capi_9d2f72bfe741a166"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_get_database`](../../docs/core_catalog/bindings/db.lm2#L4850)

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

  Используйте отдельную базу MongoDB без обязательных TLS и SCRAM. Адрес подключения задаётся в командной строке. Лицензия примера — Apache-2.0 plus bundled third-party notices.

  **Форма вызова [`mongoc_client_get_database`](../../docs/core_catalog/bindings/db.lm2#L4850):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_get_database(input_client input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_client_get_database --

  Возвращает новую выделенную database structure для взаимодействия
  с database через @client.

  Должно быть имя db, например "test".

  Закончив работу с этой structure, вызывающий код должен
  освободить её вызовом mongoc_database_destroy().

  </details>

  **Реализация C:** [mongoc-client.c:1359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1359)

  Источник: [mongoc-client.c:1336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1336) · [mongoc-client.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-183) · [LMX adapter: db.lm2:4839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4839)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_62a64e8fced6fc86).

  <a id="reading-method-capi_62a64e8fced6fc86"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_get_database_names`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cc35e4c18bdadda5)

  **Форма вызова `mongoc_client_get_database_names`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client.c:2273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2273)

  Источник: [mongoc-client.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-197) · [Описание LMX: databases_mongo_c_driver.lmx:1871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1871) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [Описание LMX: databases_mongo_c_driver.lmx:1871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1871)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cc35e4c18bdadda5).

  <a id="reading-method-capi_cc35e4c18bdadda5"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_get_database_names_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5142)

  **Форма вызова [`mongoc_client_get_database_names_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5142):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_get_database_names_with_opts(input_client input_opts input_error)
  ```

  **Реализация C:** [mongoc-client.c:2280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2280)

  Источник: [mongoc-client.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-201) · [LMX adapter: db.lm2:5130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5130) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [LMX adapter: db.lm2:5130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5130)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_191e2615c036862c).

  <a id="reading-method-capi_191e2615c036862c"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_client_get_default_database`](../../docs/core_catalog/bindings/db.lm2#L10958)

  --------------------------------------------------------------------------

  **Результат:** Недавно выделенный mongoc_database_t или NULL.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_client_get_default_database`](../../docs/core_catalog/bindings/db.lm2#L10958):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_get_default_database(input_client)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_client_get_default_database --

  Получает database, указанную в URI соединения MongoDB, либо NULL,
  если в URI не указана ни одна database.

  Когда caller завершит работу с этой structure, её следует освободить
  с помощью mongoc_database_destroy().

  </details>

  **Реализация C:** [mongoc-client.c:1389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1389)

  Источник: [mongoc-client.c:1368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1368) · [mongoc-client.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-186) · [LMX adapter: db.lm2:10949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10949)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5de5a4a5d003c75f).

  <a id="reading-method-capi_5de5a4a5d003c75f"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_database_add_user`](../../docs/core_catalog/bindings/db.lm2#L6146)

  mongoc_database_add_user:

  **Результат:** Нет.
  Побочные эффекты: Нет.

  **Форма вызова [`mongoc_database_add_user`](../../docs/core_catalog/bindings/db.lm2#L6146):**

  ```lm2
  db.document\mongo_c_driver\mongoc_database_add_user(input_database input_username input_password input_roles input_custom_data input_error)
  ```

  **Реализация C:** [mongoc-database.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-409)

  Источник: [mongoc-database.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-394) · [mongoc-database.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-49) · [LMX adapter: db.lm2:6130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6130)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b890b27a047bc83e).

  <a id="reading-method-capi_b890b27a047bc83e"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_database_command_simple`](../../docs/core_catalog/bindings/db.lm2#L6411)

  **Форма вызова [`mongoc_database_command_simple`](../../docs/core_catalog/bindings/db.lm2#L6411):**

  ```lm2
  db.document\mongo_c_driver\mongoc_database_command_simple(input_database input_command input_read_prefs input_reply input_error)
  ```

  **Реализация C:** [mongoc-database.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-181)

  Источник: [mongoc-database.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-97) · [LMX adapter: db.lm2:6393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6393) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:6393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6393)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_af6c2b9fdefc5832).

  <a id="reading-method-capi_af6c2b9fdefc5832"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_database_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6337)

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

  Используйте отдельную базу MongoDB без обязательных TLS и SCRAM. Адрес подключения задаётся в командной строке. Лицензия примера — Apache-2.0 plus bundled third-party notices.

  **Форма вызова [`mongoc_database_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6337):**

  ```lm2
  db.document\mongo_c_driver\mongoc_database_command_with_opts(input_database input_command input_read_prefs input_opts input_reply input_error)
  ```

  **Реализация C:** [mongoc-database.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-278)

  Источник: [mongoc-database.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-89) · [LMX adapter: db.lm2:6316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6316) · [mongoc-ping.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fmongoc-ping.c&lang=ru#line-72)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2e8917531b6840d1).

  <a id="reading-method-capi_2e8917531b6840d1"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_database_copy`](../../docs/core_catalog/bindings/db.lm2#L11053)

  --------------------------------------------------------------------------

  **Результат:** Копия этой базы данных.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_database_copy`](../../docs/core_catalog/bindings/db.lm2#L11053):**

  ```lm2
  db.document\mongo_c_driver\mongoc_database_copy(input_database)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_database_copy --

  Возвращает копию @database, которую необходимо освободить вызовом
  mongoc_database_destroy.

  </details>

  **Реализация C:** [mongoc-database.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-170)

  Источник: [mongoc-database.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-152) · [mongoc-database.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-66) · [LMX adapter: db.lm2:11044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11044)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_193af88b3674d7e0).

  <a id="reading-method-capi_193af88b3674d7e0"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_database_destroy`](../../docs/core_catalog/bindings/db.lm2#L11075)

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

  Используйте отдельную базу MongoDB без обязательных TLS и SCRAM. Адрес подключения задаётся в командной строке. Лицензия примера — Apache-2.0 plus bundled third-party notices.

  **Форма вызова [`mongoc_database_destroy`](../../docs/core_catalog/bindings/db.lm2#L11075):**

  ```lm2
  db.document\mongo_c_driver\mongoc_database_destroy(input_database)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_database_destroy --

  Освобождает resources, связанные с @database.

  </details>

  **Реализация C:** [mongoc-database.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-103)

  Источник: [mongoc-database.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-86) · [mongoc-database.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-57) · [LMX adapter: db.lm2:11067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11067)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2a3491a3c9cfa3ee).

  <a id="reading-method-capi_2a3491a3c9cfa3ee"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_database_drop`](../../docs/core_catalog/bindings/db.lm2#L6215)

  --------------------------------------------------------------------------

  **Результат:** true, если @database был удален.

  Побочные эффекты:

  **Форма вызова [`mongoc_database_drop`](../../docs/core_catalog/bindings/db.lm2#L6215):**

  ```lm2
  db.document\mongo_c_driver\mongoc_database_drop(input_database input_error)
  ```

  <a id="worked-capi_f0dd057c68bc239f"></a>
  **Пример на LMX · `mongoc_database_drop`**

  Сохраним ответ `mongoc_database_drop` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool db.document\mongo_c_driver\mongoc_database_drop(database givenError)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_database_drop --

  Запрашивает удаление @database сервером MongoDB, включая все
  collections и indexes, связанные с @database.

  Убедитесь, что вам действительно нужно именно это!

  Может быть задано.

  --------------------------------------------------------------------------

  </details>

  **Реализация C:** [mongoc-database.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-320)

  Источник: [mongoc-database.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-300) · [mongoc-database.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-104) · [LMX adapter: db.lm2:6204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6204)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f0dd057c68bc239f).

  <a id="reading-method-capi_f0dd057c68bc239f"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_database_drop_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6254)

  **Форма вызова [`mongoc_database_drop_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6254):**

  ```lm2
  db.document\mongo_c_driver\mongoc_database_drop_with_opts(input_database input_opts input_error)
  ```

  **Реализация C:** [mongoc-database.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-327)

  Источник: [mongoc-database.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-107) · [LMX adapter: db.lm2:6242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6242) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=ru#line-36) · [LMX adapter: db.lm2:6242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6242)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b0b0d4851d08390e).

  <a id="reading-method-capi_b0b0d4851d08390e"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_database_get_name`](../../docs/core_catalog/bindings/db.lm2#L11063)

  **Форма вызова [`mongoc_database_get_name`](../../docs/core_catalog/bindings/db.lm2#L11063):**

  ```lm2
  db.document\mongo_c_driver\mongoc_database_get_name(input_database)
  ```

  **Реализация C:** [mongoc-database.c:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-1229)

  Источник: [mongoc-database.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-40) · [LMX adapter: db.lm2:11057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11057) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=ru#line-36) · [LMX adapter: db.lm2:11057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11057)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_06d5ded3817bb2a9).

  <a id="reading-method-capi_06d5ded3817bb2a9"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_database_read_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6353)

  **Форма вызова [`mongoc_database_read_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6353):**

  ```lm2
  db.document\mongo_c_driver\mongoc_database_read_command_with_opts(input_database input_command input_read_prefs input_opts input_reply input_error)
  ```

  **Реализация C:** [mongoc-database.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-213)

  Источник: [mongoc-database.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-69) · [LMX adapter: db.lm2:6316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6316) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:6316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6316)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8cb4afc48659b70d).

  <a id="reading-method-capi_8cb4afc48659b70d"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_database_read_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6368)

  **Форма вызова [`mongoc_database_read_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6368):**

  ```lm2
  db.document\mongo_c_driver\mongoc_database_read_write_command_with_opts(input_database input_command input_read_prefs input_opts input_reply input_error)
  ```

  **Реализация C:** [mongoc-database.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-255)

  Источник: [mongoc-database.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-81) · [LMX adapter: db.lm2:6316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6316) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:6316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6316)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d7c7368204cd5863).

  <a id="reading-method-capi_d7c7368204cd5863"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_database_remove_all_users`](../../docs/core_catalog/bindings/db.lm2#L6223)

  **Форма вызова [`mongoc_database_remove_all_users`](../../docs/core_catalog/bindings/db.lm2#L6223):**

  ```lm2
  db.document\mongo_c_driver\mongoc_database_remove_all_users(input_database input_error)
  ```

  **Реализация C:** [mongoc-database.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-376)

  Источник: [mongoc-database.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-46) · [LMX adapter: db.lm2:6204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6204) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=ru#line-36) · [LMX adapter: db.lm2:6204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6204)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_261b6948e8df8afe).

  <a id="reading-method-capi_261b6948e8df8afe"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_database_remove_user`](../../docs/core_catalog/bindings/db.lm2#L6180)

  **Форма вызова [`mongoc_database_remove_user`](../../docs/core_catalog/bindings/db.lm2#L6180):**

  ```lm2
  db.document\mongo_c_driver\mongoc_database_remove_user(input_database input_username input_error)
  ```

  **Реализация C:** [mongoc-database.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-356)

  Источник: [mongoc-database.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-43) · [LMX adapter: db.lm2:6169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6169) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=ru#line-36) · [LMX adapter: db.lm2:6169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6169)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b3850f2da0a99c92).

  <a id="reading-method-capi_b3850f2da0a99c92"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_database_watch`](../../docs/core_catalog/bindings/db.lm2#L1859)

  **Форма вызова [`mongoc_database_watch`](../../docs/core_catalog/bindings/db.lm2#L1859):**

  ```lm2
  db.document\mongo_c_driver\mongoc_database_watch(input_db input_pipeline input_opts)
  ```

  **Реализация C:** [mongoc-database.c:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-1238)

  Источник: [mongoc-database.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-148) · [LMX adapter: db.lm2:1848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1848) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=ru#line-36) · [LMX adapter: db.lm2:1848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1848)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_33c9d0179f79e9c7).

  <a id="reading-method-capi_33c9d0179f79e9c7"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_database_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6292)

  **Форма вызова [`mongoc_database_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6292):**

  ```lm2
  db.document\mongo_c_driver\mongoc_database_write_command_with_opts(input_database input_command input_opts input_reply input_error)
  ```

  **Реализация C:** [mongoc-database.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-236)

  Источник: [mongoc-database.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-77) · [LMX adapter: db.lm2:6275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6275) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:6275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6275)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2f5afc8e46e6e86a).

  <a id="reading-method-capi_2f5afc8e46e6e86a"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_get_database`](../../docs/core_catalog/bindings/db.lm2#L10269)

  **Форма вызова [`mongoc_uri_get_database`](../../docs/core_catalog/bindings/db.lm2#L10269):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_get_database(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2506)

  Источник: [mongoc-uri.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-120) · [LMX adapter: db.lm2:10245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10245) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9ba9ca2ede083cba).

  <a id="reading-method-capi_9ba9ca2ede083cba"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_uri_set_database`](../../docs/core_catalog/bindings/db.lm2#L7562)

  **Форма вызова [`mongoc_uri_set_database`](../../docs/core_catalog/bindings/db.lm2#L7562):**

  ```lm2
  db.document\mongo_c_driver\mongoc_uri_set_database(input_uri input_database)
  ```

  **Реализация C:** [mongoc-uri.c:2513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2513)

  Источник: [mongoc-uri.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-123) · [LMX adapter: db.lm2:7554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7554) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b8292586ea5fbb18).

  <a id="reading-method-capi_b8292586ea5fbb18"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

<a id="purpose-values"></a>
## Документы и значения

BCON строит BSON из последовательности описаний полей. Вложенные документы и массивы оформляются собственными границами, а вспомогательные проверки уточняют тип передаваемого значения.

| Аргументы | Назначение и использование |
| --- | --- |
| `_t`, `bson`, `ctx`, `varargs`, `opt`, `val`, `va`, `ap` | BCON получает документ, контекст построения и последовательность маркеров с их значениями. Маркер определяет, как читать следующий аргумент; ctx сохраняет вложенность. |

- [`db.document\bcon_append`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_7ecf1043a04a5c44)

  **Форма вызова `bcon_append`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [bson-bcon.c:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=ru#line-929)

  Источник: [bson-bcon.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-197) · [Описание LMX: databases_mongo_c_driver.lmx:1017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1017) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Описание LMX: databases_mongo_c_driver.lmx:1017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1017)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7ecf1043a04a5c44).

  <a id="reading-method-capi_7ecf1043a04a5c44"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\bcon_append_ctx`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e9b28f4e23744b63)

  **Форма вызова `bcon_append_ctx`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [bson-bcon.c:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=ru#line-945)

  Источник: [bson-bcon.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-199) · [Описание LMX: databases_mongo_c_driver.lmx:1018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1018) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Описание LMX: databases_mongo_c_driver.lmx:1018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1018)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e9b28f4e23744b63).

  <a id="reading-method-capi_e9b28f4e23744b63"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\bcon_append_ctx_init`](../../docs/core_catalog/bindings/db.lm2#L8385)

  **Форма вызова [`bcon_append_ctx_init`](../../docs/core_catalog/bindings/db.lm2#L8385):**

  ```lm2
  db.document\mongo_c_driver\bcon_append_ctx_init(input_ctx)
  ```

  **Реализация C:** [bson-bcon.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=ru#line-970)

  Источник: [bson-bcon.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-203) · [LMX adapter: db.lm2:8380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8380)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3166ceee6269c4db).

  <a id="reading-method-capi_3166ceee6269c4db"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\bcon_append_ctx_va`](../../docs/core_catalog/bindings/db.lm2#L1520)

  Append_ctx_va использует va_list до тех пор, пока не будет найден NULL, добавляя его в bson по мере обнаружения token. Он может получать или возвращать незавершенный object bson через параметр ctx. Он также может работать с серединой va_list и поэтому может быть заключен в другую function с переменным числом аргументов.

  **Форма вызова [`bcon_append_ctx_va`](../../docs/core_catalog/bindings/db.lm2#L1520):**

  ```lm2
  db.document\mongo_c_driver\bcon_append_ctx_va(input_bson input_ctx input_va)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что передача va_list, который не идеально отформатирован для приема BCON, почти наверняка приведет к неопределенному поведению.

  Рабочий процесс опирается на переданный object ctx, который содержит stack object bson, а также метаданные (если встроенный слой является array, и в каком элементе он находится, если да).  Мы выполняем итерацию, генерируя token из va_list, пока не достигнем token END.  Если возникают какие-либо ошибки, мы просто взрываемся (материал var_args уже невероятно уязвим к ошибкам, и у нас нет возможности самоанализа, так что просто не облажайтесь).

  Здесь также есть несколько макросов STACK_*, которые манипулируют ctx, определенными сверху.

  </details>

  **Реализация C:** [bson-bcon.c:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=ru#line-740)

  Источник: [bson-bcon.c:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=ru#line-721) · [bson-bcon.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-201) · [LMX adapter: db.lm2:1507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1507)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1275133e15cd605f).

  <a id="reading-method-capi_1275133e15cd605f"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\bcon_ensure_bool`](../../docs/core_catalog/bindings/db.lm2#L8064)

  **Форма вызова [`bcon_ensure_bool`](../../docs/core_catalog/bindings/db.lm2#L8064):**

  ```lm2
  db.document\mongo_c_driver\bcon_ensure_bool(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:67 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-67) · [LMX adapter: db.lm2:8058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8058) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [LMX adapter: db.lm2:8058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8058)

  Источник: [bson-bcon.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-67) · [LMX adapter: db.lm2:8058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8058)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9335836ba5ef2fc1).

  <a id="reading-method-capi_9335836ba5ef2fc1"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\bcon_ensure_bool_ptr`](../../docs/core_catalog/bindings/db.lm2#L11553)

  **Форма вызова [`bcon_ensure_bool_ptr`](../../docs/core_catalog/bindings/db.lm2#L11553):**

  ```lm2
  db.document\mongo_c_driver\bcon_ensure_bool_ptr(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:68 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-68) · [LMX adapter: db.lm2:11547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11547) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [LMX adapter: db.lm2:11547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11547)

  Источник: [bson-bcon.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-68) · [LMX adapter: db.lm2:11547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11547)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8b32f2574fce5fa3).

  <a id="reading-method-capi_8b32f2574fce5fa3"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\bcon_ensure_bson_iter_ptr`](../../docs/core_catalog/bindings/db.lm2#L8405)

  **Форма вызова [`bcon_ensure_bson_iter_ptr`](../../docs/core_catalog/bindings/db.lm2#L8405):**

  ```lm2
  db.document\mongo_c_driver\bcon_ensure_bson_iter_ptr(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:70 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-70) · [LMX adapter: db.lm2:8399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8399) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [LMX adapter: db.lm2:8399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8399)

  Источник: [bson-bcon.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-70) · [LMX adapter: db.lm2:8399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8399) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: db.lm2:8399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8399)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_83f1d34f4106adaf).

  <a id="reading-method-capi_83f1d34f4106adaf"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`db.document\bcon_ensure_bson_ptr`](../../docs/core_catalog/bindings/db.lm2#L8427)

  **Форма вызова [`bcon_ensure_bson_ptr`](../../docs/core_catalog/bindings/db.lm2#L8427):**

  ```lm2
  db.document\mongo_c_driver\bcon_ensure_bson_ptr(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:53 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-53) · [LMX adapter: db.lm2:8421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8421) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [LMX adapter: db.lm2:8421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8421)

  Источник: [bson-bcon.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-53) · [LMX adapter: db.lm2:8421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8421) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:8421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8421)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f6c214e969092815).

  <a id="reading-method-capi_f6c214e969092815"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`db.document\bcon_ensure_bson_type`](../../docs/core_catalog/bindings/db.lm2#L1133)

  **Форма вызова [`bcon_ensure_bson_type`](../../docs/core_catalog/bindings/db.lm2#L1133):**

  ```lm2
  db.document\mongo_c_driver\bcon_ensure_bson_type(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:69 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-69) · [LMX adapter: db.lm2:1127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1127) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [LMX adapter: db.lm2:1127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1127)

  Источник: [bson-bcon.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-69) · [LMX adapter: db.lm2:1127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1127)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9a1a45f368aa7c40).

  <a id="reading-method-capi_9a1a45f368aa7c40"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`db.document\bcon_ensure_const_bson_iter_ptr`](../../docs/core_catalog/bindings/db.lm2#L8449)

  **Форма вызова [`bcon_ensure_const_bson_iter_ptr`](../../docs/core_catalog/bindings/db.lm2#L8449):**

  ```lm2
  db.document\mongo_c_driver\bcon_ensure_const_bson_iter_ptr(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:71 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-71) · [LMX adapter: db.lm2:8443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8443) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [LMX adapter: db.lm2:8443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8443)

  Источник: [bson-bcon.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-71) · [LMX adapter: db.lm2:8443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8443) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [LMX adapter: db.lm2:8443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8443)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8ba80de4dd270c40).

  <a id="reading-method-capi_8ba80de4dd270c40"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`db.document\bcon_ensure_const_bson_ptr`](../../docs/core_catalog/bindings/db.lm2#L8470)

  **Форма вызова [`bcon_ensure_const_bson_ptr`](../../docs/core_catalog/bindings/db.lm2#L8470):**

  ```lm2
  db.document\mongo_c_driver\bcon_ensure_const_bson_ptr(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:52 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-52) · [LMX adapter: db.lm2:8464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8464) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [LMX adapter: db.lm2:8464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8464)

  Источник: [bson-bcon.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-52) · [LMX adapter: db.lm2:8464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8464) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:8464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8464)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e3b4d78aedb6967e).

  <a id="reading-method-capi_e3b4d78aedb6967e"></a>

  [По теме: Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru)

- [`db.document\bcon_ensure_const_char_ptr`](../../docs/core_catalog/bindings/db.lm2#L1144)

  **Форма вызова [`bcon_ensure_const_char_ptr`](../../docs/core_catalog/bindings/db.lm2#L1144):**

  ```lm2
  db.document\mongo_c_driver\bcon_ensure_const_char_ptr(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:48 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-48) · [LMX adapter: db.lm2:1138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1138) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [LMX adapter: db.lm2:1138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1138)

  Источник: [bson-bcon.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-48) · [LMX adapter: db.lm2:1138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1138)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c199d417c8c57112).

  <a id="reading-method-capi_c199d417c8c57112"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\bcon_ensure_const_char_ptr_ptr`](../../docs/core_catalog/bindings/db.lm2#L1226)

  **Форма вызова [`bcon_ensure_const_char_ptr_ptr`](../../docs/core_catalog/bindings/db.lm2#L1226):**

  ```lm2
  db.document\mongo_c_driver\bcon_ensure_const_char_ptr_ptr(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:49 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-49) · [LMX adapter: db.lm2:1220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1220) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [LMX adapter: db.lm2:1220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1220)

  Источник: [bson-bcon.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-49) · [LMX adapter: db.lm2:1220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1220)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_979a1259bb22e72f).

  <a id="reading-method-capi_979a1259bb22e72f"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\bcon_ensure_const_decimal128_ptr`](../../docs/core_catalog/bindings/db.lm2#L8438)

  **Форма вызова [`bcon_ensure_const_decimal128_ptr`](../../docs/core_catalog/bindings/db.lm2#L8438):**

  ```lm2
  db.document\mongo_c_driver\bcon_ensure_const_decimal128_ptr(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:66 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-66) · [LMX adapter: db.lm2:8432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8432) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [LMX adapter: db.lm2:8432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8432)

  Источник: [bson-bcon.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-66) · [LMX adapter: db.lm2:8432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8432) · [bson-types.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-129) · [LMX adapter: db.lm2:8432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8432)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bf21ba39aef3fc55).

  <a id="reading-method-capi_bf21ba39aef3fc55"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\bcon_ensure_const_oid_ptr`](../../docs/core_catalog/bindings/db.lm2#L8459)

  **Форма вызова [`bcon_ensure_const_oid_ptr`](../../docs/core_catalog/bindings/db.lm2#L8459):**

  ```lm2
  db.document\mongo_c_driver\bcon_ensure_const_oid_ptr(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:60 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-60) · [LMX adapter: db.lm2:8454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8454) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [LMX adapter: db.lm2:8454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8454)

  Источник: [bson-bcon.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-60) · [LMX adapter: db.lm2:8454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8454)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_132ed5c6477efd15).

  <a id="reading-method-capi_132ed5c6477efd15"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\bcon_ensure_const_oid_ptr_ptr`](../../docs/core_catalog/bindings/db.lm2#L11563)

  **Форма вызова [`bcon_ensure_const_oid_ptr_ptr`](../../docs/core_catalog/bindings/db.lm2#L11563):**

  ```lm2
  db.document\mongo_c_driver\bcon_ensure_const_oid_ptr_ptr(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:61 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-61) · [LMX adapter: db.lm2:11558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11558) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [LMX adapter: db.lm2:11558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11558)

  Источник: [bson-bcon.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-61) · [LMX adapter: db.lm2:11558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11558)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1ff30035e255e1e4).

  <a id="reading-method-capi_1ff30035e255e1e4"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\bcon_ensure_const_uint8_ptr`](../../docs/core_catalog/bindings/db.lm2#L1237)

  **Форма вызова [`bcon_ensure_const_uint8_ptr`](../../docs/core_catalog/bindings/db.lm2#L1237):**

  ```lm2
  db.document\mongo_c_driver\bcon_ensure_const_uint8_ptr(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:56 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-56) · [LMX adapter: db.lm2:1231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1231) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [LMX adapter: db.lm2:1231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1231)

  Источник: [bson-bcon.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-56) · [LMX adapter: db.lm2:1231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1231)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a0afdbe2da5ba995).

  <a id="reading-method-capi_a0afdbe2da5ba995"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\bcon_ensure_const_uint8_ptr_ptr`](../../docs/core_catalog/bindings/db.lm2#L1248)

  **Форма вызова [`bcon_ensure_const_uint8_ptr_ptr`](../../docs/core_catalog/bindings/db.lm2#L1248):**

  ```lm2
  db.document\mongo_c_driver\bcon_ensure_const_uint8_ptr_ptr(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:57 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-57) · [LMX adapter: db.lm2:1242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1242) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [LMX adapter: db.lm2:1242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1242)

  Источник: [bson-bcon.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-57) · [LMX adapter: db.lm2:1242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1242)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1be354de664ff468).

  <a id="reading-method-capi_1be354de664ff468"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\bcon_ensure_double`](../../docs/core_catalog/bindings/db.lm2#L1259)

  **Форма вызова [`bcon_ensure_double`](../../docs/core_catalog/bindings/db.lm2#L1259):**

  ```lm2
  db.document\mongo_c_driver\bcon_ensure_double(input__t)
  ```

  <a id="worked-capi_5111e71aaf0ced66"></a>
  **Пример на LMX · `bcon_ensure_double`**

  Измерим отклонение результата `bcon_ensure_double` от опорного значения `reference`.

  ```lm2
  double:
      observed := db.document\mongo_c_driver\bcon_ensure_double(_t)
      difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация в заголовке:** [bson-bcon.h:50 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-50) · [LMX adapter: db.lm2:1253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1253) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [LMX adapter: db.lm2:1253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1253)

  Источник: [bson-bcon.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-50) · [LMX adapter: db.lm2:1253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1253)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5111e71aaf0ced66).

  <a id="reading-method-capi_5111e71aaf0ced66"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\bcon_ensure_double_ptr`](../../docs/core_catalog/bindings/db.lm2#L10557)

  **Форма вызова [`bcon_ensure_double_ptr`](../../docs/core_catalog/bindings/db.lm2#L10557):**

  ```lm2
  db.document\mongo_c_driver\bcon_ensure_double_ptr(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:51 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-51) · [LMX adapter: db.lm2:10551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10551) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [LMX adapter: db.lm2:10551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10551)

  Источник: [bson-bcon.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-51) · [LMX adapter: db.lm2:10551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10551)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_10873d84532d3fbf).

  <a id="reading-method-capi_10873d84532d3fbf"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\bcon_ensure_int32`](../../docs/core_catalog/bindings/db.lm2#L1303)

  **Форма вызова [`bcon_ensure_int32`](../../docs/core_catalog/bindings/db.lm2#L1303):**

  ```lm2
  db.document\mongo_c_driver\bcon_ensure_int32(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:62 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-62) · [LMX adapter: db.lm2:1297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1297) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [LMX adapter: db.lm2:1297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1297)

  Источник: [bson-bcon.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-62) · [LMX adapter: db.lm2:1297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1297)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c482c138c50f52e5).

  <a id="reading-method-capi_c482c138c50f52e5"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\bcon_ensure_int32_ptr`](../../docs/core_catalog/bindings/db.lm2#L10589)

  **Форма вызова [`bcon_ensure_int32_ptr`](../../docs/core_catalog/bindings/db.lm2#L10589):**

  ```lm2
  db.document\mongo_c_driver\bcon_ensure_int32_ptr(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:63 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-63) · [LMX adapter: db.lm2:10583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10583) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [LMX adapter: db.lm2:10583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10583)

  Источник: [bson-bcon.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-63) · [LMX adapter: db.lm2:10583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10583)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9ebfa1d3d191dfed).

  <a id="reading-method-capi_9ebfa1d3d191dfed"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\bcon_ensure_int64`](../../docs/core_catalog/bindings/db.lm2#L1314)

  **Форма вызова [`bcon_ensure_int64`](../../docs/core_catalog/bindings/db.lm2#L1314):**

  ```lm2
  db.document\mongo_c_driver\bcon_ensure_int64(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:64 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-64) · [LMX adapter: db.lm2:1308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1308) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [LMX adapter: db.lm2:1308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1308)

  Источник: [bson-bcon.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-64) · [LMX adapter: db.lm2:1308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1308)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c3e4f37a6b15d5b3).

  <a id="reading-method-capi_c3e4f37a6b15d5b3"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\bcon_ensure_int64_ptr`](../../docs/core_catalog/bindings/db.lm2#L10600)

  **Форма вызова [`bcon_ensure_int64_ptr`](../../docs/core_catalog/bindings/db.lm2#L10600):**

  ```lm2
  db.document\mongo_c_driver\bcon_ensure_int64_ptr(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:65 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-65) · [LMX adapter: db.lm2:10594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10594) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [LMX adapter: db.lm2:10594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10594)

  Источник: [bson-bcon.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-65) · [LMX adapter: db.lm2:10594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10594)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1b36825a4a6e8099).

  <a id="reading-method-capi_1b36825a4a6e8099"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\bcon_ensure_subtype`](../../docs/core_catalog/bindings/db.lm2#L1122)

  **Форма вызова [`bcon_ensure_subtype`](../../docs/core_catalog/bindings/db.lm2#L1122):**

  ```lm2
  db.document\mongo_c_driver\bcon_ensure_subtype(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:54 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-54) · [LMX adapter: db.lm2:1116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1116) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [LMX adapter: db.lm2:1116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1116)

  Источник: [bson-bcon.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-54) · [LMX adapter: db.lm2:1116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1116)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b0a4fb6aeee82da1).

  <a id="reading-method-capi_b0a4fb6aeee82da1"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\bcon_ensure_subtype_ptr`](../../docs/core_catalog/bindings/db.lm2#L8416)

  **Форма вызова [`bcon_ensure_subtype_ptr`](../../docs/core_catalog/bindings/db.lm2#L8416):**

  ```lm2
  db.document\mongo_c_driver\bcon_ensure_subtype_ptr(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:55 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-55) · [LMX adapter: db.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8410) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [LMX adapter: db.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8410)

  Источник: [bson-bcon.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-55) · [LMX adapter: db.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8410)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_16849c8d49f5a064).

  <a id="reading-method-capi_16849c8d49f5a064"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\bcon_ensure_uint32`](../../docs/core_catalog/bindings/db.lm2#L11585)

  **Форма вызова [`bcon_ensure_uint32`](../../docs/core_catalog/bindings/db.lm2#L11585):**

  ```lm2
  db.document\mongo_c_driver\bcon_ensure_uint32(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:58 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-58) · [LMX adapter: db.lm2:11579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11579) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [LMX adapter: db.lm2:11579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11579)

  Источник: [bson-bcon.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-58) · [LMX adapter: db.lm2:11579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11579)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_638398ceee5e1d52).

  <a id="reading-method-capi_638398ceee5e1d52"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\bcon_ensure_uint32_ptr`](../../docs/core_catalog/bindings/db.lm2#L11574)

  **Форма вызова [`bcon_ensure_uint32_ptr`](../../docs/core_catalog/bindings/db.lm2#L11574):**

  ```lm2
  db.document\mongo_c_driver\bcon_ensure_uint32_ptr(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:59 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-59) · [LMX adapter: db.lm2:11568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11568) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [LMX adapter: db.lm2:11568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11568)

  Источник: [bson-bcon.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-59) · [LMX adapter: db.lm2:11568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11568)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_970cbae537939559).

  <a id="reading-method-capi_970cbae537939559"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\bcon_extract`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6f3c47706d0bf320)

  **Форма вызова `bcon_extract`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [bson-bcon.c:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=ru#line-910)

  Источник: [bson-bcon.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-215) · [Описание LMX: databases_mongo_c_driver.lmx:1045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1045) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Описание LMX: databases_mongo_c_driver.lmx:1045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1045)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6f3c47706d0bf320).

  <a id="reading-method-capi_6f3c47706d0bf320"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\bcon_extract_ctx`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ac7180dff8ede5ab)

  **Форма вызова `bcon_extract_ctx`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [bson-bcon.c:958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=ru#line-958)

  Источник: [bson-bcon.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-209) · [Описание LMX: databases_mongo_c_driver.lmx:1046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1046) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Описание LMX: databases_mongo_c_driver.lmx:1046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1046)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ac7180dff8ede5ab).

  <a id="reading-method-capi_ac7180dff8ede5ab"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\bcon_extract_ctx_init`](../../docs/core_catalog/bindings/db.lm2#L8394)

  **Форма вызова [`bcon_extract_ctx_init`](../../docs/core_catalog/bindings/db.lm2#L8394):**

  ```lm2
  db.document\mongo_c_driver\bcon_extract_ctx_init(input_ctx)
  ```

  **Реализация C:** [bson-bcon.c:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=ru#line-903)

  Источник: [bson-bcon.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-206) · [LMX adapter: db.lm2:8390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3caad6a9bd8aaaa5).

  <a id="reading-method-capi_3caad6a9bd8aaaa5"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\bcon_extract_ctx_va`](../../docs/core_catalog/bindings/db.lm2#L1538)

  extract_ctx_va использует va_list до тех пор, пока не будет найден NULL, извлекая значения по мере обнаружения token. Он может получать или возвращать незавершенный object bson через параметр ctx. Он также может работать с серединой va_list и поэтому может быть заключен в другую function с переменным числом аргументов.

  **Форма вызова [`bcon_extract_ctx_va`](../../docs/core_catalog/bindings/db.lm2#L1538):**

  ```lm2
  db.document\mongo_c_driver\bcon_extract_ctx_va(input_bson input_ctx input_ap)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что передача va_list, который не идеально отформатирован для приема BCON, почти наверняка приведет к неопределенному поведению.

  Рабочий процесс опирается на переданный object ctx, который содержит stack object-iterator, а также метаданные (если встроенный слой является array, и на каком элементе он находится, если да).  Мы выполняем итерацию, генерируя token из va_list, пока не достигнем token END.  Если возникают какие-либо ошибки, мы просто взрываемся (материал var_args уже невероятно уязвим к ошибкам, и у нас нет возможности самоанализа, так что просто не облажайтесь).

  Здесь также есть несколько макросов STACK_*, которые манипулируют ctx, определенными сверху.

  function возвращает true, если все token удалось успешно сопоставить, в противном случае — false.

  </details>

  **Реализация C:** [bson-bcon.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=ru#line-826)

  Источник: [bson-bcon.c:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=ru#line-804) · [bson-bcon.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-212) · [LMX adapter: db.lm2:1525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1525)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_40a1080a9434d99e).

  <a id="reading-method-capi_40a1080a9434d99e"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\bcon_extract_va`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_44605e1b2053e5b7)

  **Форма вызова `bcon_extract_va`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [bson-bcon.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-218) · [Описание LMX: databases_mongo_c_driver.lmx:1049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1049) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Описание LMX: databases_mongo_c_driver.lmx:1049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1049)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_44605e1b2053e5b7).

  <a id="reading-method-capi_44605e1b2053e5b7"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\bcon_new`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5705ab69213b10d3)

  **Форма вызова `bcon_new`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [bson-bcon.c:978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=ru#line-978)

  Источник: [bson-bcon.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-221) · [Описание LMX: databases_mongo_c_driver.lmx:1050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1050)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5705ab69213b10d3).

  <a id="reading-method-capi_5705ab69213b10d3"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_optional_set_value`](../../docs/core_catalog/bindings/db.lm2#L6972)

  **Форма вызова [`mongoc_optional_set_value`](../../docs/core_catalog/bindings/db.lm2#L6972):**

  ```lm2
  db.document\mongo_c_driver\mongoc_optional_set_value(input_opt input_val)
  ```

  **Реализация C:** [mongoc-optional.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-optional.c&lang=ru#line-41)

  Источник: [mongoc-optional.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-optional.h&lang=ru#line-43) · [LMX adapter: db.lm2:6966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6966)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6c250905ece8cdd4).

  <a id="reading-method-capi_6c250905ece8cdd4"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_optional_value`](../../docs/core_catalog/bindings/db.lm2#L9873)

  **Форма вызова [`mongoc_optional_value`](../../docs/core_catalog/bindings/db.lm2#L9873):**

  ```lm2
  db.document\mongo_c_driver\mongoc_optional_value(input_opt)
  ```

  **Реализация C:** [mongoc-optional.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-optional.c&lang=ru#line-34)

  Источник: [mongoc-optional.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-optional.h&lang=ru#line-40) · [LMX adapter: db.lm2:9861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9861)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2eb6b37f84f9ec31).

  <a id="reading-method-capi_2eb6b37f84f9ec31"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

<a id="purpose-cursor"></a>
## Курсоры и change streams

Курсор последовательно выдаёт документы результата. Change stream выдаёт события изменений и токен продолжения. Идентификаторы курсоров в сетевых сообщениях — отдельное представление протокола.

| Аргументы | Назначение и использование |
| --- | --- |
| `cursor`, `rpc`, `client` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `reply` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `cursor_id`, `server_id`, `cursor_ids`, `number_of_cursor_ids`, `batch_size`, `limit`, `max_await_time_ms` | Идентификаторы курсора/сервера и пределы чтения: размер порции, общий limit и время ожидания в миллисекундах. Массив cursor_ids сопровождается числом элементов. |
| `arg1`, `arg2`, `bson`, `reply`, `opts` | В mongoc_change_stream_next arg1 — change stream, arg2 — место для ссылки на следующий BSON-документ. В mongoc_cursor_next эти же роли называются cursor и bson; документ остаётся во владении читающего объекта. |

- [`db.document\mcd_rpc_op_get_more_get_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L8728)

  Получите field OP_GET_MORE cursorID .

  **Форма вызова [`mcd_rpc_op_get_more_get_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L8728):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_get_more_get_cursor_id(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_GET_MORE.

  </details>

  **Реализация C:** [mcd-rpc.c:2370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2370)

  Источник: [mcd-rpc.h:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-654) · [LMX adapter: db.lm2:8722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8722) · [mcd-rpc.h:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-658) · [LMX adapter: db.lm2:8722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8722)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9cbd518207d35b47).

  <a id="reading-method-capi_9cbd518207d35b47"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mcd_rpc_op_get_more_set_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L2711)

  Установите field OP_GET_MORE cursorID .

  **Форма вызова [`mcd_rpc_op_get_more_set_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L2711):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_get_more_set_cursor_id(input_rpc input_cursor_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_GET_MORE.

  </details>

  **Реализация C:** [mcd-rpc.c:2402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2402)

  Источник: [mcd-rpc.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-672) · [LMX adapter: db.lm2:2703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2703) · [mcd-rpc.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-676) · [LMX adapter: db.lm2:2703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2703)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a321ea5b5b5d640c).

  <a id="reading-method-capi_a321ea5b5b5d640c"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mcd_rpc_op_kill_cursors_get_cursor_ids`](../../docs/core_catalog/bindings/db.lm2#L8550)

  Получите field OP_KILL_CURSORS cursorIDs .

  **Форма вызова [`mcd_rpc_op_kill_cursors_get_cursor_ids`](../../docs/core_catalog/bindings/db.lm2#L8550):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_kill_cursors_get_cursor_ids(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает `NULL`, если field OP_KILL_CURSORS numberOfCursorIDs  равно 0.

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_KILL_CURSORS.

  </details>

  **Реализация C:** [mcd-rpc.c:2478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2478)

  Источник: [mcd-rpc.h:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-722) · [LMX adapter: db.lm2:8544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8544) · [mcd-rpc.h:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-728) · [LMX adapter: db.lm2:8544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8544)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a375380e90aa0669).

  <a id="reading-method-capi_a375380e90aa0669"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mcd_rpc_op_kill_cursors_get_number_of_cursor_ids`](../../docs/core_catalog/bindings/db.lm2#L8676)

  Получите field OP_KILL_CURSORS numberOfCursorIDs .

  **Форма вызова [`mcd_rpc_op_kill_cursors_get_number_of_cursor_ids`](../../docs/core_catalog/bindings/db.lm2#L8676):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_kill_cursors_get_number_of_cursor_ids(input_rpc)
  ```

  <a id="worked-capi_bdcaaefc777d41ad"></a>
  **Пример на LMX · `mcd_rpc_op_kill_cursors_get_number_of_cursor_ids`**

  Сравним результат `mcd_rpc_op_kill_cursors_get_number_of_cursor_ids` с порогом 16, включая саму границу.

  ```lm2
  measured :int32_t db.document\mongo_c_driver\mcd_rpc_op_kill_cursors_get_number_of_cursor_ids(rpc)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_KILL_CURSORS.

  </details>

  **Реализация C:** [mcd-rpc.c:2470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2470)

  Источник: [mcd-rpc.h:716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-716) · [LMX adapter: db.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8616) · [mcd-rpc.h:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-720) · [LMX adapter: db.lm2:8616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8616)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bdcaaefc777d41ad).

  <a id="reading-method-capi_bdcaaefc777d41ad"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mcd_rpc_op_kill_cursors_set_cursor_ids`](../../docs/core_catalog/bindings/db.lm2#L2402)

  Установите field OP_KILL_CURSORS cursorIDs .

  **Форма вызова [`mcd_rpc_op_kill_cursors_set_cursor_ids`](../../docs/core_catalog/bindings/db.lm2#L2402):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_kill_cursors_set_cursor_ids(input_rpc input_cursor_ids input_number_of_cursor_ids)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_KILL_CURSORS.

  </details>

  **Реализация C:** [mcd-rpc.c:2486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2486)

  Источник: [mcd-rpc.h:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-730) · [LMX adapter: db.lm2:2391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2391) · [mcd-rpc.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-734) · [LMX adapter: db.lm2:2391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2391)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e42d83d5e2d2a29f).

  <a id="reading-method-capi_e42d83d5e2d2a29f"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mcd_rpc_op_reply_get_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L8734)

  Получите field OP_REPLY cursorID .

  **Форма вызова [`mcd_rpc_op_reply_get_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L8734):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_reply_get_cursor_id(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_REPLY.

  </details>

  **Реализация C:** [mcd-rpc.c:2018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2018)

  Источник: [mcd-rpc.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-402) · [LMX adapter: db.lm2:8722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8722) · [mcd-rpc.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-406) · [LMX adapter: db.lm2:8722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8722)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_73c2f14ed675c859).

  <a id="reading-method-capi_73c2f14ed675c859"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mcd_rpc_op_reply_set_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L2718)

  Установите field OP_REPLY cursorID .

  **Форма вызова [`mcd_rpc_op_reply_set_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L2718):**

  ```lm2
  db.document\mongo_c_driver\mcd_rpc_op_reply_set_cursor_id(input_rpc input_cursor_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_REPLY.

  </details>

  **Реализация C:** [mcd-rpc.c:2066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2066)

  Источник: [mcd-rpc.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-442) · [LMX adapter: db.lm2:2703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2703) · [mcd-rpc.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-446) · [LMX adapter: db.lm2:2703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2703)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_933a3a354ba745df).

  <a id="reading-method-capi_933a3a354ba745df"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_change_stream_destroy`](../../docs/core_catalog/bindings/db.lm2#L10786)

  **Форма вызова [`mongoc_change_stream_destroy`](../../docs/core_catalog/bindings/db.lm2#L10786):**

  ```lm2
  db.document\mongo_c_driver\mongoc_change_stream_destroy(input_arg1)
  ```

  **Реализация C:** [mongoc-change-stream.c:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.c&lang=ru#line-614)

  Источник: [mongoc-change-stream.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.h&lang=ru#line-31) · [LMX adapter: db.lm2:10781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10781) · [mongoc-change-stream.c:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.c&lang=ru#line-614)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1a6da18ef846a197).

  <a id="reading-method-capi_1a6da18ef846a197"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_change_stream_get_resume_token`](../../docs/core_catalog/bindings/db.lm2#L10777)

  **Форма вызова [`mongoc_change_stream_get_resume_token`](../../docs/core_catalog/bindings/db.lm2#L10777):**

  ```lm2
  db.document\mongo_c_driver\mongoc_change_stream_get_resume_token(input_arg1)
  ```

  **Реализация C:** [mongoc-change-stream.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.c&lang=ru#line-463)

  Источник: [mongoc-change-stream.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.h&lang=ru#line-34) · [LMX adapter: db.lm2:10771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10771) · [mongoc-change-stream.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.c&lang=ru#line-463)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2cf8f4211888c65e).

  <a id="reading-method-capi_2cf8f4211888c65e"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_change_stream_next`](../../docs/core_catalog/bindings/db.lm2#L3921)

  **Форма вызова [`mongoc_change_stream_next`](../../docs/core_catalog/bindings/db.lm2#L3921):**

  ```lm2
  db.document\mongo_c_driver\mongoc_change_stream_next(input_arg1 input_arg2)
  ```

  **Реализация C:** [mongoc-change-stream.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.c&lang=ru#line-474)

  Источник: [mongoc-change-stream.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.h&lang=ru#line-37) · [LMX adapter: db.lm2:3912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3912) · [mongoc-change-stream.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.c&lang=ru#line-474)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_500b74764a9d0fec).

  <a id="reading-method-capi_500b74764a9d0fec"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_cursor_clone`](../../docs/core_catalog/bindings/db.lm2#L9683)

  **Форма вызова [`mongoc_cursor_clone`](../../docs/core_catalog/bindings/db.lm2#L9683):**

  ```lm2
  db.document\mongo_c_driver\mongoc_cursor_clone(input_cursor)
  ```

  **Реализация C:** [mongoc-cursor.c:1210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1210)

  Источник: [mongoc-cursor.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-38) · [LMX adapter: db.lm2:9677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9677) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=ru#line-116) · [LMX adapter: db.lm2:9677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9677)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ae917c5e04f92232).

  <a id="reading-method-capi_ae917c5e04f92232"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_cursor_current`](../../docs/core_catalog/bindings/db.lm2#L9673)

  **Форма вызова [`mongoc_cursor_current`](../../docs/core_catalog/bindings/db.lm2#L9673):**

  ```lm2
  db.document\mongo_c_driver\mongoc_cursor_current(input_cursor)
  ```

  **Реализация C:** [mongoc-cursor.c:1258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1258)

  Источник: [mongoc-cursor.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-59) · [LMX adapter: db.lm2:9667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9667) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=ru#line-116) · [LMX adapter: db.lm2:9667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9667)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1aff4b24371f71c2).

  <a id="reading-method-capi_1aff4b24371f71c2"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_cursor_destroy`](../../docs/core_catalog/bindings/db.lm2#L11039)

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

  Используйте отдельную базу MongoDB без обязательных TLS и SCRAM. Адрес подключения задаётся в командной строке. Лицензия примера — Apache-2.0 plus bundled third-party notices.

  **Форма вызова [`mongoc_cursor_destroy`](../../docs/core_catalog/bindings/db.lm2#L11039):**

  ```lm2
  db.document\mongo_c_driver\mongoc_cursor_destroy(input_cursor)
  ```

  **Реализация C:** [mongoc-cursor.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-585)

  Источник: [mongoc-cursor.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-41) · [LMX adapter: db.lm2:11034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11034) · [example-client.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fexample-client.c&lang=ru#line-69)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7dc1af70a8fa6e64).

  <a id="reading-method-capi_7dc1af70a8fa6e64"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_cursor_get_batch_size`](../../docs/core_catalog/bindings/db.lm2#L9693)

  **Форма вызова [`mongoc_cursor_get_batch_size`](../../docs/core_catalog/bindings/db.lm2#L9693):**

  ```lm2
  db.document\mongo_c_driver\mongoc_cursor_get_batch_size(input_cursor)
  ```

  **Реализация C:** [mongoc-cursor.c:1297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1297)

  Источник: [mongoc-cursor.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-65) · [LMX adapter: db.lm2:9687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9687) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=ru#line-116) · [LMX adapter: db.lm2:9687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9687)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a505cb0398891797).

  <a id="reading-method-capi_a505cb0398891797"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_cursor_get_hint`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c61fab15c8dff43d)

  **Форма вызова `mongoc_cursor_get_hint`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  Источник: [mongoc-cursor.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-82) · [Описание LMX: databases_mongo_c_driver.lmx:2053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-2053) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=ru#line-116) · [Описание LMX: databases_mongo_c_driver.lmx:2053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-2053)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c61fab15c8dff43d).

  <a id="reading-method-capi_c61fab15c8dff43d"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_cursor_get_host`](../../docs/core_catalog/bindings/db.lm2#L6062)

  **Форма вызова [`mongoc_cursor_get_host`](../../docs/core_catalog/bindings/db.lm2#L6062):**

  ```lm2
  db.document\mongo_c_driver\mongoc_cursor_get_host(input_cursor input_host)
  ```

  **Реализация C:** [mongoc-cursor.c:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1183)

  Источник: [mongoc-cursor.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-56) · [LMX adapter: db.lm2:6055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6055) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=ru#line-116) · [LMX adapter: db.lm2:6055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6055)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7c1bfcb4f2cfeeb1).

  <a id="reading-method-capi_7c1bfcb4f2cfeeb1"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_cursor_get_id`](../../docs/core_catalog/bindings/db.lm2#L9657)

  **Форма вызова [`mongoc_cursor_get_id`](../../docs/core_catalog/bindings/db.lm2#L9657):**

  ```lm2
  db.document\mongo_c_driver\mongoc_cursor_get_id(input_cursor)
  ```

  **Реализация C:** [mongoc-cursor.c:1373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1373)

  Источник: [mongoc-cursor.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-88) · [LMX adapter: db.lm2:9651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9651) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=ru#line-116) · [LMX adapter: db.lm2:9651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9651)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_981992d8ec1cb0f0).

  <a id="reading-method-capi_981992d8ec1cb0f0"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_cursor_get_limit`](../../docs/core_catalog/bindings/db.lm2#L9663)

  **Форма вызова [`mongoc_cursor_get_limit`](../../docs/core_catalog/bindings/db.lm2#L9663):**

  ```lm2
  db.document\mongo_c_driver\mongoc_cursor_get_limit(input_cursor)
  ```

  **Реализация C:** [mongoc-cursor.c:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1324)

  Источник: [mongoc-cursor.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-71) · [LMX adapter: db.lm2:9651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9651) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=ru#line-116) · [LMX adapter: db.lm2:9651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9651)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ca5df3b7161f09be).

  <a id="reading-method-capi_ca5df3b7161f09be"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_cursor_get_max_await_time_ms`](../../docs/core_catalog/bindings/db.lm2#L9699)

  **Форма вызова [`mongoc_cursor_get_max_await_time_ms`](../../docs/core_catalog/bindings/db.lm2#L9699):**

  ```lm2
  db.document\mongo_c_driver\mongoc_cursor_get_max_await_time_ms(input_cursor)
  ```

  **Реализация C:** [mongoc-cursor.c:1393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1393)

  Источник: [mongoc-cursor.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-94) · [LMX adapter: db.lm2:9687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9687) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=ru#line-116) · [LMX adapter: db.lm2:9687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9687)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0be2c81fc54d5c28).

  <a id="reading-method-capi_0be2c81fc54d5c28"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_cursor_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L9705)

  **Форма вызова [`mongoc_cursor_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L9705):**

  ```lm2
  db.document\mongo_c_driver\mongoc_cursor_get_server_id(input_cursor)
  ```

  **Реализация C:** [mongoc-cursor.c:1364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1364)

  Источник: [mongoc-cursor.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-85) · [LMX adapter: db.lm2:9687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9687) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=ru#line-116) · [LMX adapter: db.lm2:9687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9687)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_adda518f6eff2a32).

  <a id="reading-method-capi_adda518f6eff2a32"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_cursor_more`](../../docs/core_catalog/bindings/db.lm2#L11030)

  **Форма вызова [`mongoc_cursor_more`](../../docs/core_catalog/bindings/db.lm2#L11030):**

  ```lm2
  db.document\mongo_c_driver\mongoc_cursor_more(input_cursor)
  ```

  **Реализация C:** [mongoc-cursor.c:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1168)

  Источник: [mongoc-cursor.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-44) · [LMX adapter: db.lm2:11024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11024) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=ru#line-116) · [LMX adapter: db.lm2:11024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11024)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_49392133d438422f).

  <a id="reading-method-capi_49392133d438422f"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_cursor_new_from_command_reply_with_opts`](../../docs/core_catalog/bindings/db.lm2#L7867)

  **Форма вызова [`mongoc_cursor_new_from_command_reply_with_opts`](../../docs/core_catalog/bindings/db.lm2#L7867):**

  ```lm2
  db.document\mongo_c_driver\mongoc_cursor_new_from_command_reply_with_opts(input_client input_reply input_opts)
  ```

  **Реализация C:** [mongoc-cursor.c:1408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1408)

  Источник: [mongoc-cursor.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-97) · [LMX adapter: db.lm2:7855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7855) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [LMX adapter: db.lm2:7855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7855)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9cdad3175dde782e).

  <a id="reading-method-capi_9cdad3175dde782e"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_cursor_next`](../../docs/core_catalog/bindings/db.lm2#L6076)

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

  Используйте отдельную базу MongoDB без обязательных TLS и SCRAM. Адрес подключения задаётся в командной строке. Лицензия примера — Apache-2.0 plus bundled third-party notices.

  **Форма вызова [`mongoc_cursor_next`](../../docs/core_catalog/bindings/db.lm2#L6076):**

  ```lm2
  db.document\mongo_c_driver\mongoc_cursor_next(input_cursor input_bson)
  ```

  <a id="worked-capi_a57a185d111ebbbc"></a>
  **Пример на LMX · `mongoc_cursor_next`**

  documentOut принимает borrowed bson_t. cursor уже создан предыдущим find.

  ```lm2
  documentOut :@document.bson\mongo_c_driver\bson_t
  db.document\mongo_c_driver\mongoc_cursor_next(cursor @documentOut)
  ```

  True даёт текущий document. Borrowed data действительны до следующего next или уничтожения cursor; для хранения дольше нужна независимая copy.

  **Реализация C:** [mongoc-cursor.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1080)

  Источник: [mongoc-cursor.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-47) · [LMX adapter: db.lm2:6067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6067) · [example-client.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fexample-client.c&lang=ru#line-57)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a57a185d111ebbbc).

  <a id="reading-method-capi_a57a185d111ebbbc"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_cursor_set_batch_size`](../../docs/core_catalog/bindings/db.lm2#L6088)

  **Форма вызова [`mongoc_cursor_set_batch_size`](../../docs/core_catalog/bindings/db.lm2#L6088):**

  ```lm2
  db.document\mongo_c_driver\mongoc_cursor_set_batch_size(input_cursor input_batch_size)
  ```

  **Реализация C:** [mongoc-cursor.c:1267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1267)

  Источник: [mongoc-cursor.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-62) · [LMX adapter: db.lm2:6081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6081) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=ru#line-116) · [LMX adapter: db.lm2:6081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6081)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fdaebfc2ff2c9d99).

  <a id="reading-method-capi_fdaebfc2ff2c9d99"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_cursor_set_hint`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2b3a0ea05905e46c)

  **Форма вызова `mongoc_cursor_set_hint`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  Источник: [mongoc-cursor.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-75) · [Описание LMX: databases_mongo_c_driver.lmx:2063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-2063) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=ru#line-116) · [Описание LMX: databases_mongo_c_driver.lmx:2063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-2063)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2b3a0ea05905e46c).

  <a id="reading-method-capi_2b3a0ea05905e46c"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_cursor_set_limit`](../../docs/core_catalog/bindings/db.lm2#L6019)

  **Форма вызова [`mongoc_cursor_set_limit`](../../docs/core_catalog/bindings/db.lm2#L6019):**

  ```lm2
  db.document\mongo_c_driver\mongoc_cursor_set_limit(input_cursor input_limit)
  ```

  **Реализация C:** [mongoc-cursor.c:1306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1306)

  Источник: [mongoc-cursor.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-68) · [LMX adapter: db.lm2:6011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6011) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=ru#line-116) · [LMX adapter: db.lm2:6011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6011)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_469220f7448f310e).

  <a id="reading-method-capi_469220f7448f310e"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_cursor_set_max_await_time_ms`](../../docs/core_catalog/bindings/db.lm2#L6100)

  **Форма вызова [`mongoc_cursor_set_max_await_time_ms`](../../docs/core_catalog/bindings/db.lm2#L6100):**

  ```lm2
  db.document\mongo_c_driver\mongoc_cursor_set_max_await_time_ms(input_cursor input_max_await_time_ms)
  ```

  **Реализация C:** [mongoc-cursor.c:1382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1382)

  Источник: [mongoc-cursor.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-91) · [LMX adapter: db.lm2:6092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6092) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=ru#line-116) · [LMX adapter: db.lm2:6092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6092)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_34b79c3fdea1850e).

  <a id="reading-method-capi_34b79c3fdea1850e"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_cursor_set_server_id`](../../docs/core_catalog/bindings/db.lm2#L6112)

  **Форма вызова [`mongoc_cursor_set_server_id`](../../docs/core_catalog/bindings/db.lm2#L6112):**

  ```lm2
  db.document\mongo_c_driver\mongoc_cursor_set_server_id(input_cursor input_server_id)
  ```

  **Реализация C:** [mongoc-cursor.c:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1343)

  Источник: [mongoc-cursor.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-78) · [LMX adapter: db.lm2:6104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6104) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=ru#line-116) · [LMX adapter: db.lm2:6104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6104)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4d68f693a436a0f1).

  <a id="reading-method-capi_4d68f693a436a0f1"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

<a id="purpose-files"></a>
## Потоковое хранение файлов

GridFS хранит файл частями в коллекциях MongoDB. Потоки загрузки и выгрузки передают байты, а объект файла содержит имя, размер и метаданные; завершение потока и освобождение объекта выполняются явно.

| Аргументы | Назначение и использование |
| --- | --- |
| `file`, `gridfs`, `bucket`, `db`, `stream`, `client` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `opts`, `file_id`, `filename`, `filter`, `opt`, `source`, `iov`, `iovcnt` | Идентификатор и имя файла, фильтр GridFS либо источник/назначение передачи. iov содержит массив буферов, iovcnt задаёт его длину. |
| `timeout_msec`, `min_bytes`, `delta`, `whence` | Предел ожидания в миллисекундах и минимальный объём чтения. delta вместе с whence задаёт перемещение позиции файла. |

- [`db.document\mongoc_client_get_gridfs`](../../docs/core_catalog/bindings/db.lm2#L4902)

  --------------------------------------------------------------------------

  **Результат:** Недавно выделенный mongoc_gridfs_t, который следует освободить с помощью mongoc_gridfs_destroy().

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_client_get_gridfs`](../../docs/core_catalog/bindings/db.lm2#L4902):**

  ```lm2
  db.document\mongo_c_driver\mongoc_client_get_gridfs(input_client input_db input_prefix input_error)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_client_get_gridfs --

  function возвращает вновь выделенную structure collection.

  Должно быть именем database, например "test".

  Необязательный prefix имён коллекций GridFS либо NULL. Значение по умолчанию —
  "fs", поэтому стандартные имена коллекций GridFS — "fs.files"
  и "fs.chunks".

  </details>

  **Реализация C:** [mongoc-client.c:1465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1465)

  Источник: [mongoc-client.c:1441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1441) · [mongoc-client.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-189) · [LMX adapter: db.lm2:4887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4887)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7222ee84bb09a0bb).

  <a id="reading-method-capi_7222ee84bb09a0bb"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_bucket_abort_upload`](../../docs/core_catalog/bindings/db.lm2#L11436)

  **Форма вызова [`mongoc_gridfs_bucket_abort_upload`](../../docs/core_catalog/bindings/db.lm2#L11436):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_bucket_abort_upload(input_stream)
  ```

  **Реализация C:** [mongoc-gridfs-bucket.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=ru#line-537)

  Источник: [mongoc-gridfs-bucket.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.h&lang=ru#line-93) · [LMX adapter: db.lm2:11431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11431)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f9240bcd11752087).

  <a id="reading-method-capi_f9240bcd11752087"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_bucket_delete_by_id`](../../docs/core_catalog/bindings/db.lm2#L6662)

  **Форма вызова [`mongoc_gridfs_bucket_delete_by_id`](../../docs/core_catalog/bindings/db.lm2#L6662):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_bucket_delete_by_id(input_bucket input_file_id input_error)
  ```

  **Реализация C:** [mongoc-gridfs-bucket.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=ru#line-445)

  Источник: [mongoc-gridfs-bucket.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.h&lang=ru#line-80) · [LMX adapter: db.lm2:6651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6651) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [LMX adapter: db.lm2:6651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6651)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_074f7f2fa914db63).

  <a id="reading-method-capi_074f7f2fa914db63"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_bucket_destroy`](../../docs/core_catalog/bindings/db.lm2#L11095)

  **Форма вызова [`mongoc_gridfs_bucket_destroy`](../../docs/core_catalog/bindings/db.lm2#L11095):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_bucket_destroy(input_bucket)
  ```

  **Реализация C:** [mongoc-gridfs-bucket.c:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=ru#line-526)

  Источник: [mongoc-gridfs-bucket.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.h&lang=ru#line-90) · [LMX adapter: db.lm2:11091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11091)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b1af96c26e84e076).

  <a id="reading-method-capi_b1af96c26e84e076"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_bucket_download_to_stream`](../../docs/core_catalog/bindings/db.lm2#L6695)

  **Форма вызова [`mongoc_gridfs_bucket_download_to_stream`](../../docs/core_catalog/bindings/db.lm2#L6695):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_bucket_download_to_stream(input_bucket input_file_id input_destination input_error)
  ```

  **Реализация C:** [mongoc-gridfs-bucket.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=ru#line-409)

  Источник: [mongoc-gridfs-bucket.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.h&lang=ru#line-74) · [LMX adapter: db.lm2:6682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6682) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [LMX adapter: db.lm2:6682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6682)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4543e49d1f3b8355).

  <a id="reading-method-capi_4543e49d1f3b8355"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_bucket_find`](../../docs/core_catalog/bindings/db.lm2#L6602)

  **Форма вызова [`mongoc_gridfs_bucket_find`](../../docs/core_catalog/bindings/db.lm2#L6602):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_bucket_find(input_bucket input_filter input_opts)
  ```

  **Реализация C:** [mongoc-gridfs-bucket.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=ru#line-487)

  Источник: [mongoc-gridfs-bucket.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.h&lang=ru#line-83) · [LMX adapter: db.lm2:6592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6592) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:6592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6592)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_721940f1fe5c15ad).

  <a id="reading-method-capi_721940f1fe5c15ad"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_bucket_new`](../../docs/core_catalog/bindings/db.lm2#L6388)

  **Форма вызова [`mongoc_gridfs_bucket_new`](../../docs/core_catalog/bindings/db.lm2#L6388):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_bucket_new(input_db input_opts input_read_prefs input_error)
  ```

  **Реализация C:** [mongoc-gridfs-bucket.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=ru#line-84)

  Источник: [mongoc-gridfs-bucket.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.h&lang=ru#line-33) · [LMX adapter: db.lm2:6373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6373) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=ru#line-36) · [LMX adapter: db.lm2:6373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6373)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7271c869d508151d).

  <a id="reading-method-capi_7271c869d508151d"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_bucket_open_download_stream`](../../docs/core_catalog/bindings/db.lm2#L6677)

  **Форма вызова [`mongoc_gridfs_bucket_open_download_stream`](../../docs/core_catalog/bindings/db.lm2#L6677):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_bucket_open_download_stream(input_bucket input_file_id input_error)
  ```

  **Реализация C:** [mongoc-gridfs-bucket.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=ru#line-334)

  Источник: [mongoc-gridfs-bucket.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.h&lang=ru#line-69) · [LMX adapter: db.lm2:6666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6666) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [LMX adapter: db.lm2:6666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6666)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cfa2f9d0eca53938).

  <a id="reading-method-capi_cfa2f9d0eca53938"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_bucket_open_upload_stream`](../../docs/core_catalog/bindings/db.lm2#L6564)

  **Форма вызова [`mongoc_gridfs_bucket_open_upload_stream`](../../docs/core_catalog/bindings/db.lm2#L6564):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_bucket_open_upload_stream(input_bucket input_filename input_opts input_file_id input_error)
  ```

  **Реализация C:** [mongoc-gridfs-bucket.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=ru#line-210)

  Источник: [mongoc-gridfs-bucket.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.h&lang=ru#line-39) · [LMX adapter: db.lm2:6548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6548) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [LMX adapter: db.lm2:6548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6548)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4469e4cb939ea5cc).

  <a id="reading-method-capi_4469e4cb939ea5cc"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_bucket_open_upload_stream_with_id`](../../docs/core_catalog/bindings/db.lm2#L6623)

  **Форма вызова [`mongoc_gridfs_bucket_open_upload_stream_with_id`](../../docs/core_catalog/bindings/db.lm2#L6623):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_bucket_open_upload_stream_with_id(input_bucket input_file_id input_filename input_opts input_error)
  ```

  **Реализация C:** [mongoc-gridfs-bucket.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=ru#line-163)

  Источник: [mongoc-gridfs-bucket.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.h&lang=ru#line-46) · [LMX adapter: db.lm2:6607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6607) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [LMX adapter: db.lm2:6607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6607)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d367139cff878870).

  <a id="reading-method-capi_d367139cff878870"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_bucket_upload_from_stream`](../../docs/core_catalog/bindings/db.lm2#L6587)

  **Форма вызова [`mongoc_gridfs_bucket_upload_from_stream`](../../docs/core_catalog/bindings/db.lm2#L6587):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_bucket_upload_from_stream(input_bucket input_filename input_source input_opts input_file_id input_error)
  ```

  **Реализация C:** [mongoc-gridfs-bucket.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=ru#line-299)

  Источник: [mongoc-gridfs-bucket.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.h&lang=ru#line-53) · [LMX adapter: db.lm2:6569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6569) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [LMX adapter: db.lm2:6569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6569)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8cd1d44264c05f13).

  <a id="reading-method-capi_8cd1d44264c05f13"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_bucket_upload_from_stream_with_id`](../../docs/core_catalog/bindings/db.lm2#L6646)

  **Форма вызова [`mongoc_gridfs_bucket_upload_from_stream_with_id`](../../docs/core_catalog/bindings/db.lm2#L6646):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_bucket_upload_from_stream_with_id(input_bucket input_file_id input_filename input_source input_opts input_error)
  ```

  **Реализация C:** [mongoc-gridfs-bucket.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=ru#line-242)

  Источник: [mongoc-gridfs-bucket.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.h&lang=ru#line-61) · [LMX adapter: db.lm2:6628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6628) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [LMX adapter: db.lm2:6628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6628)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b321167ad91f818c).

  <a id="reading-method-capi_b321167ad91f818c"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_create_file`](../../docs/core_catalog/bindings/db.lm2#L6933)

  создать пустой файл Gridfs

  **Форма вызова [`mongoc_gridfs_create_file`](../../docs/core_catalog/bindings/db.lm2#L6933):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_create_file(input_gridfs input_opt)
  ```

  **Реализация C:** [mongoc-gridfs.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-297)

  Источник: [mongoc-gridfs.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-295) · [mongoc-gridfs.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.h&lang=ru#line-41) · [LMX adapter: db.lm2:6924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6924)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_91a8c83dfb280e14).

  <a id="reading-method-capi_91a8c83dfb280e14"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_create_file_from_stream`](../../docs/core_catalog/bindings/db.lm2#L6949)

  создать файл Gridfs из stream

  **Форма вызова [`mongoc_gridfs_create_file_from_stream`](../../docs/core_catalog/bindings/db.lm2#L6949):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_create_file_from_stream(input_gridfs input_stream input_opt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  stream полностью используется при создании файла

  </details>

  **Реализация C:** [mongoc-gridfs.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-245)

  Источник: [mongoc-gridfs.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-240) · [mongoc-gridfs.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.h&lang=ru#line-37) · [LMX adapter: db.lm2:6938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6938)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_320b9d92fb824ce3).

  <a id="reading-method-capi_320b9d92fb824ce3"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_destroy`](../../docs/core_catalog/bindings/db.lm2#L11221)

  **Форма вызова [`mongoc_gridfs_destroy`](../../docs/core_catalog/bindings/db.lm2#L11221):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_destroy(input_gridfs)
  ```

  **Реализация C:** [mongoc-gridfs.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-162)

  Источник: [mongoc-gridfs.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.h&lang=ru#line-59) · [LMX adapter: db.lm2:11217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11217)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_083960b873e908e7).

  <a id="reading-method-capi_083960b873e908e7"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_drop`](../../docs/core_catalog/bindings/db.lm2#L6884)

  **Форма вызова [`mongoc_gridfs_drop`](../../docs/core_catalog/bindings/db.lm2#L6884):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_drop(input_gridfs input_error)
  ```

  **Реализация C:** [mongoc-gridfs.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-141)

  Источник: [mongoc-gridfs.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.h&lang=ru#line-56) · [LMX adapter: db.lm2:6876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6876) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [LMX adapter: db.lm2:6876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6876)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_dde95060a4c760a2).

  <a id="reading-method-capi_dde95060a4c760a2"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_file_destroy`](../../docs/core_catalog/bindings/db.lm2#L11197)

  **Форма вызова [`mongoc_gridfs_file_destroy`](../../docs/core_catalog/bindings/db.lm2#L11197):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_file_destroy(input_file)
  ```

  **Реализация C:** [mongoc-gridfs-file.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-371)

  Источник: [mongoc-gridfs-file.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-89) · [LMX adapter: db.lm2:11193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11193)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a8890d316e962de4).

  <a id="reading-method-capi_a8890d316e962de4"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_file_get_aliases`](../../docs/core_catalog/bindings/db.lm2#L11175)

  **Форма вызова [`mongoc_gridfs_file_get_aliases`](../../docs/core_catalog/bindings/db.lm2#L11175):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_file_get_aliases(input_file)
  ```

  **Реализация через макрос:** [mongoc-gridfs-file.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-105) · [тело макроса: mongoc-gridfs-file.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-82)

  Источник: [mongoc-gridfs-file.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-56) · [LMX adapter: db.lm2:11170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11170)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5459f896d947df57).

  <a id="reading-method-capi_5459f896d947df57"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_file_get_chunk_size`](../../docs/core_catalog/bindings/db.lm2#L11142)

  **Форма вызова [`mongoc_gridfs_file_get_chunk_size`](../../docs/core_catalog/bindings/db.lm2#L11142):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_file_get_chunk_size(input_file)
  ```

  **Реализация C:** [mongoc-gridfs-file.c:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-1104)

  Источник: [mongoc-gridfs-file.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-66) · [LMX adapter: db.lm2:11137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11137)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2a60a3189ee30421).

  <a id="reading-method-capi_2a60a3189ee30421"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_file_get_content_type`](../../docs/core_catalog/bindings/db.lm2#L11123)

  **Форма вызова [`mongoc_gridfs_file_get_content_type`](../../docs/core_catalog/bindings/db.lm2#L11123):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_file_get_content_type(input_file)
  ```

  **Реализация через макрос:** [mongoc-gridfs-file.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-104) · [тело макроса: mongoc-gridfs-file.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-68)

  Источник: [mongoc-gridfs-file.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-55) · [LMX adapter: db.lm2:11118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11118)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e3d8c5f8d24b7b58).

  <a id="reading-method-capi_e3d8c5f8d24b7b58"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_file_get_filename`](../../docs/core_catalog/bindings/db.lm2#L11128)

  **Форма вызова [`mongoc_gridfs_file_get_filename`](../../docs/core_catalog/bindings/db.lm2#L11128):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_file_get_filename(input_file)
  ```

  **Реализация через макрос:** [mongoc-gridfs-file.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-103) · [тело макроса: mongoc-gridfs-file.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-68)

  Источник: [mongoc-gridfs-file.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-54) · [LMX adapter: db.lm2:11118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11118)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_de491205046ce7f7).

  <a id="reading-method-capi_de491205046ce7f7"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_file_get_id`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e9c30f564c89aaac)

  **Форма вызова `mongoc_gridfs_file_get_id`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-gridfs-file.c:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-1088)

  Источник: [mongoc-gridfs-file.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-60) · [Описание LMX: databases_mongo_c_driver.lmx:2147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-2147)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e9c30f564c89aaac).

  <a id="reading-method-capi_e9c30f564c89aaac"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_file_get_length`](../../docs/core_catalog/bindings/db.lm2#L11151)

  **Форма вызова [`mongoc_gridfs_file_get_length`](../../docs/core_catalog/bindings/db.lm2#L11151):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_file_get_length(input_file)
  ```

  **Реализация C:** [mongoc-gridfs-file.c:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-1096)

  Источник: [mongoc-gridfs-file.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-63) · [LMX adapter: db.lm2:11146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11146)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f651570d237791e3).

  <a id="reading-method-capi_f651570d237791e3"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_file_get_md5`](../../docs/core_catalog/bindings/db.lm2#L11133)

  **Форма вызова [`mongoc_gridfs_file_get_md5`](../../docs/core_catalog/bindings/db.lm2#L11133):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_file_get_md5(input_file)
  ```

  **Реализация через макрос:** [mongoc-gridfs-file.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-102) · [тело макроса: mongoc-gridfs-file.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-68)

  Источник: [mongoc-gridfs-file.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-53) · [LMX adapter: db.lm2:11118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11118)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_022a8254e0c0a000).

  <a id="reading-method-capi_022a8254e0c0a000"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_file_get_metadata`](../../docs/core_catalog/bindings/db.lm2#L11180)

  **Форма вызова [`mongoc_gridfs_file_get_metadata`](../../docs/core_catalog/bindings/db.lm2#L11180):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_file_get_metadata(input_file)
  ```

  **Реализация через макрос:** [mongoc-gridfs-file.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-106) · [тело макроса: mongoc-gridfs-file.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-82)

  Источник: [mongoc-gridfs-file.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-57) · [LMX adapter: db.lm2:11170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11170)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e4b65a8c2d722e6d).

  <a id="reading-method-capi_e4b65a8c2d722e6d"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_file_get_upload_date`](../../docs/core_catalog/bindings/db.lm2#L11156)

  **Форма вызова [`mongoc_gridfs_file_get_upload_date`](../../docs/core_catalog/bindings/db.lm2#L11156):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_file_get_upload_date(input_file)
  ```

  **Реализация C:** [mongoc-gridfs-file.c:1112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-1112)

  Источник: [mongoc-gridfs-file.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-69) · [LMX adapter: db.lm2:11146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11146)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4c77e646154dffd7).

  <a id="reading-method-capi_4c77e646154dffd7"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_file_list_destroy`](../../docs/core_catalog/bindings/db.lm2#L11113)

  **Форма вызова [`mongoc_gridfs_file_list_destroy`](../../docs/core_catalog/bindings/db.lm2#L11113):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_file_list_destroy(input_list)
  ```

  **Реализация C:** [mongoc-gridfs-file-list.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file-list.c&lang=ru#line-120)

  Источник: [mongoc-gridfs-file-list.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file-list.h&lang=ru#line-37) · [LMX adapter: db.lm2:11109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11109)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3384d46db5ada6c9).

  <a id="reading-method-capi_3384d46db5ada6c9"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_file_list_next`](../../docs/core_catalog/bindings/db.lm2#L11105)

  **Форма вызова [`mongoc_gridfs_file_list_next`](../../docs/core_catalog/bindings/db.lm2#L11105):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_file_list_next(input_list)
  ```

  **Реализация C:** [mongoc-gridfs-file-list.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file-list.c&lang=ru#line-93)

  Источник: [mongoc-gridfs-file-list.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file-list.h&lang=ru#line-35) · [LMX adapter: db.lm2:11100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11100)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fd88a7b37d238cb4).

  <a id="reading-method-capi_fd88a7b37d238cb4"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_file_readv`](../../docs/core_catalog/bindings/db.lm2#L6841)

  readv для файла Gridfs timeout_msec не используется

  **Форма вызова [`mongoc_gridfs_file_readv`](../../docs/core_catalog/bindings/db.lm2#L6841):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_file_readv(input_file input_iov input_iovcnt input_min_bytes input_timeout_msec)
  ```

  **Реализация C:** [mongoc-gridfs-file.c:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-432)

  Источник: [mongoc-gridfs-file.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-429) · [mongoc-gridfs-file.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-74) · [LMX adapter: db.lm2:6828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6828)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5c00fe38b0b00cc4).

  <a id="reading-method-capi_5c00fe38b0b00cc4"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_file_remove`](../../docs/core_catalog/bindings/db.lm2#L6770)

  **Форма вызова [`mongoc_gridfs_file_remove`](../../docs/core_catalog/bindings/db.lm2#L6770):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_file_remove(input_file input_error)
  ```

  **Реализация C:** [mongoc-gridfs-file.c:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-1120)

  Источник: [mongoc-gridfs-file.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-95) · [LMX adapter: db.lm2:6755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6755) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [LMX adapter: db.lm2:6755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6755)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_de51d37abf98a933).

  <a id="reading-method-capi_de51d37abf98a933"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_file_save`](../../docs/core_catalog/bindings/db.lm2#L11166)

  сохранить файл Gridfs

  **Форма вызова [`mongoc_gridfs_file_save`](../../docs/core_catalog/bindings/db.lm2#L11166):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_file_save(input_file)
  ```

  <a id="worked-capi_bd2c6530f2e16e42"></a>
  **Пример на LMX · `mongoc_gridfs_file_save`**

  Сохраним ответ `mongoc_gridfs_file_save` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool db.document\mongo_c_driver\mongoc_gridfs_file_save(file)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [mongoc-gridfs-file.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-130)

  Источник: [mongoc-gridfs-file.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-128) · [mongoc-gridfs-file.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-86) · [LMX adapter: db.lm2:11160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11160)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bd2c6530f2e16e42).

  <a id="reading-method-capi_bd2c6530f2e16e42"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_file_seek`](../../docs/core_catalog/bindings/db.lm2#L6750)

  mongoc_gridfs_file_seek:

  **Результат:** 0 об успехе.
  -1 при ошибке и errno, указывающий на ошибку.

  **Форма вызова [`mongoc_gridfs_file_seek`](../../docs/core_catalog/bindings/db.lm2#L6750):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_file_seek(input_file input_delta input_whence)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Настройте pointer позиции файла в `file` на `delta`, начиная с позиции `whence`. argument `whence` интерпретируется как в fseek(2):

  SEEK_SET    Установить позицию относительно начала файла.
  SEEK_CUR Переместить `delta` из текущей позиции файла.
  SEEK_END Переместить `delta` из конца файла.

  parameter:

  </details>

  **Реализация C:** [mongoc-gridfs-file.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-991)

  Источник: [mongoc-gridfs-file.c:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-959) · [mongoc-gridfs-file.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-77) · [LMX adapter: db.lm2:6736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6736)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e863845ad338e6bb).

  <a id="reading-method-capi_e863845ad338e6bb"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_file_set_aliases`](../../docs/core_catalog/bindings/db.lm2#L6782)

  **Форма вызова [`mongoc_gridfs_file_set_aliases`](../../docs/core_catalog/bindings/db.lm2#L6782):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_file_set_aliases(input_file input_bson)
  ```

  **Реализация через макрос:** [mongoc-gridfs-file.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-105) · [тело макроса: mongoc-gridfs-file.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-82)

  Источник: [mongoc-gridfs-file.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-56) · [LMX adapter: db.lm2:6775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6775) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:6775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6775)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1ebaf24f54e09fd1).

  <a id="reading-method-capi_1ebaf24f54e09fd1"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_file_set_content_type`](../../docs/core_catalog/bindings/db.lm2#L6719)

  **Форма вызова [`mongoc_gridfs_file_set_content_type`](../../docs/core_catalog/bindings/db.lm2#L6719):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_file_set_content_type(input_file input_str)
  ```

  **Реализация через макрос:** [mongoc-gridfs-file.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-104) · [тело макроса: mongoc-gridfs-file.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-68)

  Источник: [mongoc-gridfs-file.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-55) · [LMX adapter: db.lm2:6713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6713)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_235f3847a018f1bf).

  <a id="reading-method-capi_235f3847a018f1bf"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_file_set_filename`](../../docs/core_catalog/bindings/db.lm2#L6725)

  **Форма вызова [`mongoc_gridfs_file_set_filename`](../../docs/core_catalog/bindings/db.lm2#L6725):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_file_set_filename(input_file input_str)
  ```

  **Реализация через макрос:** [mongoc-gridfs-file.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-103) · [тело макроса: mongoc-gridfs-file.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-68)

  Источник: [mongoc-gridfs-file.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-54) · [LMX adapter: db.lm2:6713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6713)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9b13a01392db0aff).

  <a id="reading-method-capi_9b13a01392db0aff"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_file_set_id`](../../docs/core_catalog/bindings/db.lm2#L6806)

  mongoc_gridfs_file_set_id:

  **Форма вызова [`mongoc_gridfs_file_set_id`](../../docs/core_catalog/bindings/db.lm2#L6806):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_file_set_id(input_file input_id input_error)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  пользователь может установить для files_id идентификатор любого type. Должен вызываться перед mongoc_gridfs_file_save.

  </details>

  **Реализация C:** [mongoc-gridfs-file.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-117)

  Источник: [mongoc-gridfs-file.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-108) · [mongoc-gridfs-file.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-83) · [LMX adapter: db.lm2:6794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6794)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a1343593185949e7).

  <a id="reading-method-capi_a1343593185949e7"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_file_set_md5`](../../docs/core_catalog/bindings/db.lm2#L6731)

  **Форма вызова [`mongoc_gridfs_file_set_md5`](../../docs/core_catalog/bindings/db.lm2#L6731):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_file_set_md5(input_file input_str)
  ```

  **Реализация через макрос:** [mongoc-gridfs-file.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-102) · [тело макроса: mongoc-gridfs-file.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-68)

  Источник: [mongoc-gridfs-file.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-53) · [LMX adapter: db.lm2:6713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6713)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_90e335749ff488bb).

  <a id="reading-method-capi_90e335749ff488bb"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_file_set_metadata`](../../docs/core_catalog/bindings/db.lm2#L6789)

  **Форма вызова [`mongoc_gridfs_file_set_metadata`](../../docs/core_catalog/bindings/db.lm2#L6789):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_file_set_metadata(input_file input_bson)
  ```

  **Реализация через макрос:** [mongoc-gridfs-file.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-106) · [тело макроса: mongoc-gridfs-file.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-82)

  Источник: [mongoc-gridfs-file.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-57) · [LMX adapter: db.lm2:6775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6775) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [LMX adapter: db.lm2:6775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6775)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c42b821de8ce9359).

  <a id="reading-method-capi_c42b821de8ce9359"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_file_tell`](../../docs/core_catalog/bindings/db.lm2#L11189)

  **Форма вызова [`mongoc_gridfs_file_tell`](../../docs/core_catalog/bindings/db.lm2#L11189):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_file_tell(input_file)
  ```

  **Реализация C:** [mongoc-gridfs-file.c:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-1064)

  Источник: [mongoc-gridfs-file.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-80) · [LMX adapter: db.lm2:11184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11184)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7638b1a76cb86438).

  <a id="reading-method-capi_7638b1a76cb86438"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_file_writev`](../../docs/core_catalog/bindings/db.lm2#L6823)

  запись в файл Gridfs timeout_msec не используется

  **Форма вызова [`mongoc_gridfs_file_writev`](../../docs/core_catalog/bindings/db.lm2#L6823):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_file_writev(input_file input_iov input_iovcnt input_timeout_msec)
  ```

  **Реализация C:** [mongoc-gridfs-file.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-500)

  Источник: [mongoc-gridfs-file.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-497) · [mongoc-gridfs-file.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-72) · [LMX adapter: db.lm2:6811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6811)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_02abac9502156dd5).

  <a id="reading-method-capi_02abac9502156dd5"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_find_one_by_filename`](../../docs/core_catalog/bindings/db.lm2#L6871)

  найти один файл Gridfs по имени файла

  **Форма вызова [`mongoc_gridfs_find_one_by_filename`](../../docs/core_catalog/bindings/db.lm2#L6871):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_find_one_by_filename(input_gridfs input_filename input_error)
  ```

  **Реализация C:** [mongoc-gridfs.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-222)

  Источник: [mongoc-gridfs.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-220) · [mongoc-gridfs.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.h&lang=ru#line-52) · [LMX adapter: db.lm2:6860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6860)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9e51e273062c524f).

  <a id="reading-method-capi_9e51e273062c524f"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_find_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6919)

  найти один файл Gridfs

  **Форма вызова [`mongoc_gridfs_find_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6919):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_find_one_with_opts(input_gridfs input_filter input_opts input_error)
  ```

  **Реализация C:** [mongoc-gridfs.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-189)

  Источник: [mongoc-gridfs.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-187) · [mongoc-gridfs.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.h&lang=ru#line-48) · [LMX adapter: db.lm2:6905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6905)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_32731cef5b4629d3).

  <a id="reading-method-capi_32731cef5b4629d3"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_find_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6900)

  найти все соответствующие файлы Gridfs

  **Форма вызова [`mongoc_gridfs_find_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6900):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_find_with_opts(input_gridfs input_filter input_opts)
  ```

  **Реализация C:** [mongoc-gridfs.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-181)

  Источник: [mongoc-gridfs.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-179) · [mongoc-gridfs.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.h&lang=ru#line-44) · [LMX adapter: db.lm2:6889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6889)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8dcf2ee906015526).

  <a id="reading-method-capi_8dcf2ee906015526"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_get_chunks`](../../docs/core_catalog/bindings/db.lm2#L11207)

  **Форма вызова [`mongoc_gridfs_get_chunks`](../../docs/core_catalog/bindings/db.lm2#L11207):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_get_chunks(input_gridfs)
  ```

  **Реализация C:** [mongoc-gridfs.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-320)

  Источник: [mongoc-gridfs.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.h&lang=ru#line-65) · [LMX adapter: db.lm2:11202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11202)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f2234f87b77b429c).

  <a id="reading-method-capi_f2234f87b77b429c"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_get_files`](../../docs/core_catalog/bindings/db.lm2#L11213)

  function доступа для коллекций

  **Форма вызова [`mongoc_gridfs_get_files`](../../docs/core_catalog/bindings/db.lm2#L11213):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_get_files(input_gridfs)
  ```

  **Реализация C:** [mongoc-gridfs.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-312)

  Источник: [mongoc-gridfs.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-310) · [mongoc-gridfs.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.h&lang=ru#line-62) · [LMX adapter: db.lm2:11202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11202)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f388a19506fedf40).

  <a id="reading-method-capi_f388a19506fedf40"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_gridfs_remove_by_filename`](../../docs/core_catalog/bindings/db.lm2#L6856)

  **Форма вызова [`mongoc_gridfs_remove_by_filename`](../../docs/core_catalog/bindings/db.lm2#L6856):**

  ```lm2
  db.document\mongo_c_driver\mongoc_gridfs_remove_by_filename(input_gridfs input_filename input_error)
  ```

  **Реализация C:** [mongoc-gridfs.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-329)

  Источник: [mongoc-gridfs.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.h&lang=ru#line-68) · [LMX adapter: db.lm2:6846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6846) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [LMX adapter: db.lm2:6846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6846)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_380cd369d5b0f655).

  <a id="reading-method-capi_380cd369d5b0f655"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_stream_gridfs_new`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_64f41dce47923f0a)

  **Форма вызова `mongoc_stream_gridfs_new`:** Не удалось разрешить извлечённое исходное объявление

  **Реализация C:** [mongoc-stream-gridfs.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-gridfs.c&lang=ru#line-162)

  Источник: [mongoc-stream-gridfs.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-gridfs.h&lang=ru#line-33) · [Описание LMX: databases_mongo_c_driver.lmx:2414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-2414)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_64f41dce47923f0a).

  <a id="reading-method-capi_64f41dce47923f0a"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

<a id="purpose-unicode"></a>
## Unicode и нормализация текста

utf8proc декодирует UTF-8, классифицирует кодовые точки и выполняет нормализацию. NFC и NFD различаются композицией, NFKC и NFKD дополнительно учитывают совместимость символов.

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `strlen`, `buffer`, `bufsize`, `length`, `dst`, `dstptr` | Входной текст с длиной и место для преобразованного текста/кодовых точек. В utf8proc длины UTF-8 измеряются в байтах, буфер UTF-32 — числом кодовых точек. |
| `codepoint`, `options`, `c`, `codepoint1`, `codepoint2`, `custom_func`, `custom_data`, `state` | Кодовые точки, флаги преобразования и состояние поиска границ. custom_func получает кодовую точку и custom_data для пользовательского преобразования. |

- [`db.document\utf8proc_NFC`](../../docs/core_catalog/bindings/db.lm2#L10517)

  Нормализация NFC (`UTF8PROC_COMPOSE`).

  **Форма вызова [`utf8proc_NFC`](../../docs/core_catalog/bindings/db.lm2#L10517):**

  ```lm2
  db.document\mongo_c_driver\utf8proc_NFC(input_str)
  ```

  **Реализация C:** [utf8proc.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-812)

  Источник: [utf8proc.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-783) · [LMX adapter: db.lm2:10510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10510) · [utf8proc.h:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-784) · [LMX adapter: db.lm2:10510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10510)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_329171859d0f692b).

  <a id="reading-method-capi_329171859d0f692b"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\utf8proc_NFD`](../../docs/core_catalog/bindings/db.lm2#L10524)

  Нормализация NFD (`UTF8PROC_DECOMPOSE`).

  **Форма вызова [`utf8proc_NFD`](../../docs/core_catalog/bindings/db.lm2#L10524):**

  ```lm2
  db.document\mongo_c_driver\utf8proc_NFD(input_str)
  ```

  **Реализация C:** [utf8proc.c:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-805)

  Источник: [utf8proc.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-781) · [LMX adapter: db.lm2:10510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10510) · [utf8proc.h:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-782) · [LMX adapter: db.lm2:10510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10510)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8fd4fdb0a0bf56e6).

  <a id="reading-method-capi_8fd4fdb0a0bf56e6"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\utf8proc_NFKC`](../../docs/core_catalog/bindings/db.lm2#L10531)

  Нормализация NFKC (`UTF8PROC_COMPOSE` и `UTF8PROC_COMPAT`).

  **Форма вызова [`utf8proc_NFKC`](../../docs/core_catalog/bindings/db.lm2#L10531):**

  ```lm2
  db.document\mongo_c_driver\utf8proc_NFKC(input_str)
  ```

  **Реализация C:** [utf8proc.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-826)

  Источник: [utf8proc.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-787) · [LMX adapter: db.lm2:10510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10510) · [utf8proc.h:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-788) · [LMX adapter: db.lm2:10510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10510)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_47457c8313e2a3e3).

  <a id="reading-method-capi_47457c8313e2a3e3"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\utf8proc_NFKC_Casefold`](../../docs/core_catalog/bindings/db.lm2#L10539)

  Нормализация NFKC_Casefold (`UTF8PROC_COMPOSE` и `UTF8PROC_COMPAT` и `UTF8PROC_CASEFOLD` и `UTF8PROC_IGNORE`).

  **Форма вызова [`utf8proc_NFKC_Casefold`](../../docs/core_catalog/bindings/db.lm2#L10539):**

  ```lm2
  db.document\mongo_c_driver\utf8proc_NFKC_Casefold(input_str)
  ```

  **Реализация C:** [utf8proc.c:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-833)

  Источник: [utf8proc.h:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-789) · [LMX adapter: db.lm2:10510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10510) · [utf8proc.h:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-793) · [LMX adapter: db.lm2:10510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10510)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6251c380104a17be).

  <a id="reading-method-capi_6251c380104a17be"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\utf8proc_NFKD`](../../docs/core_catalog/bindings/db.lm2#L10546)

  Нормализация NFKD (`UTF8PROC_DECOMPOSE` и `UTF8PROC_COMPAT`).

  **Форма вызова [`utf8proc_NFKD`](../../docs/core_catalog/bindings/db.lm2#L10546):**

  ```lm2
  db.document\mongo_c_driver\utf8proc_NFKD(input_str)
  ```

  **Реализация C:** [utf8proc.c:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-819)

  Источник: [utf8proc.h:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-785) · [LMX adapter: db.lm2:10510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10510) · [utf8proc.h:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-786) · [LMX adapter: db.lm2:10510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10510)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b07ea85172dd134f).

  <a id="reading-method-capi_b07ea85172dd134f"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\utf8proc_category`](../../docs/core_catalog/bindings/db.lm2#L11680)

  Возвращает категорию Юникода для кодовой точки (одну из констант utf8proc_category_t).

  **Форма вызова [`utf8proc_category`](../../docs/core_catalog/bindings/db.lm2#L11680):**

  ```lm2
  db.document\mongo_c_driver\utf8proc_category(input_codepoint)
  ```

  **Реализация C:** [utf8proc.c:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-439)

  Источник: [utf8proc.h:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-723) · [LMX adapter: db.lm2:11674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11674) · [utf8proc.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-727) · [LMX adapter: db.lm2:11674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11674)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b319f83b739af18b).

  <a id="reading-method-capi_b319f83b739af18b"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\utf8proc_category_string`](../../docs/core_catalog/bindings/db.lm2#L11690)

  Возвращает двухбуквенную (оканчивающуюся нулем) string категории Юникода для кодовой точки (например, `"Lu"` или `"Co"`).

  **Форма вызова [`utf8proc_category_string`](../../docs/core_catalog/bindings/db.lm2#L11690):**

  ```lm2
  db.document\mongo_c_driver\utf8proc_category_string(input_codepoint)
  ```

  **Реализация C:** [utf8proc.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-443)

  Источник: [utf8proc.h:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-729) · [LMX adapter: db.lm2:11684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11684) · [utf8proc.h:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-733) · [LMX adapter: db.lm2:11684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11684)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_47e9acee088f5550).

  <a id="reading-method-capi_47e9acee088f5550"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\utf8proc_charwidth`](../../docs/core_catalog/bindings/db.lm2#L11652)

  Учитывая кодовую точку, верните ширину символа, аналогичную `wcwidth(codepoint)`, за исключением того, что для непечатаемых кодовых точек возвращается ширина 0 вместо -1, как в `wcwidth`.

  **Форма вызова [`utf8proc_charwidth`](../../docs/core_catalog/bindings/db.lm2#L11652):**

  ```lm2
  db.document\mongo_c_driver\utf8proc_charwidth(input_codepoint)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  возвращать ширину символа, аналогичную wcwidth (за исключением переносимой и, надеюсь, менее ошибочной, чем большинство системных function wcwidth).

  примечание:
  Если вы хотите проверить определенные type непечатаемых символов (аналог `isprint` или `iscntrl`), используйте utf8proc_category().

  </details>

  **Реализация C:** [utf8proc.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-431)

  Источник: [utf8proc.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-429) · [utf8proc.h:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-705) · [LMX adapter: db.lm2:11645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11645)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_24562ebef5ccc4c8).

  <a id="reading-method-capi_24562ebef5ccc4c8"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\utf8proc_charwidth_ambiguous`](../../docs/core_catalog/bindings/db.lm2#L11662)

  Учитывая кодовую точку, выведите информацию о том, имеет ли она class ширины A в Восточной Азии (неоднозначно).

  **Форма вызова [`utf8proc_charwidth_ambiguous`](../../docs/core_catalog/bindings/db.lm2#L11662):**

  ```lm2
  db.document\mongo_c_driver\utf8proc_charwidth_ambiguous(input_codepoint)
  ```

  <a id="worked-capi_5ba8a95f36fa0c7f"></a>
  **Пример на LMX · `utf8proc_charwidth_ambiguous`**

  Соберём входные данные для `utf8proc_charwidth_ambiguous` в одном описании метода.

  ```lm2
  ReadUtf8procCharwidthAmbiguous:
      codepoint :db.document\mongo_c_driver\utf8proc_int32_t
      return: db.document\mongo_c_driver\UTF8PROC_DLLEXPORT_utf8proc_bool
      run:
          return: db.document\mongo_c_driver\utf8proc_charwidth_ambiguous(codepoint)
  ```

  При вызове `run` получим значение типа `UTF8PROC_DLLEXPORT_utf8proc_bool`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Считается, что кодовые точки с этим свойством имеют ширину 1 (если они пригодны для печати), но некоторые восточноазиатские шрифты отображают их как ширину double.

  </details>

  **Реализация C:** [utf8proc.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-435)

  Источник: [utf8proc.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-715) · [LMX adapter: db.lm2:11656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11656) · [utf8proc.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-721) · [LMX adapter: db.lm2:11656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11656)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5ba8a95f36fa0c7f).

  <a id="reading-method-capi_5ba8a95f36fa0c7f"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\utf8proc_codepoint_valid`](../../docs/core_catalog/bindings/db.lm2#L11670)

  Проверьте, действителен ли код (независимо от того, присвоено ли ему значение текущим стандартом Unicode).

  **Результат:** 1, если заданный `codepoint` действителен, в противном случае верните 0.

  **Форма вызова [`utf8proc_codepoint_valid`](../../docs/core_catalog/bindings/db.lm2#L11670):**

  ```lm2
  db.document\mongo_c_driver\utf8proc_codepoint_valid(input_codepoint)
  ```

  **Реализация C:** [utf8proc.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-173)

  Источник: [utf8proc.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-483) · [LMX adapter: db.lm2:11656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11656) · [utf8proc.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-489) · [LMX adapter: db.lm2:11656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11656)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b9f1ff32f311b790).

  <a id="reading-method-capi_b9f1ff32f311b790"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\utf8proc_decompose`](../../docs/core_catalog/bindings/db.lm2#L2165)

  То же, что utf8proc_decompose_char(), но действует на всю string UTF-8  и правильно упорядочивает разложенные последовательности.

  **Форма вызова [`utf8proc_decompose`](../../docs/core_catalog/bindings/db.lm2#L2165):**

  ```lm2
  db.document\mongo_c_driver\utf8proc_decompose(input_str input_strlen input_buffer input_bufsize input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если в `options` установлен flag `UTF8PROC_NULLTERM`, обработка будет остановлена при обнаружении byte NULL, в противном случае обрабатываются byte `strlen`.  Результат (в виде 32-битных кодовых точек Юникода) записывается в buffer, на который указывает `buffer` (который должен содержать как минимум записи `bufsize`).  В случае успеха возвращается количество записанных кодовых точек; в случае ошибки возвращается отрицательный error code (utf8proc_errmsg()).
  См. utf8proc_decompose_custom() для предоставления дополнительных преобразований.

  Если количество записанных кодовых точек будет больше `bufsize`, возвращается требуемый размер buffer, при этом buffer будет перезаписан неопределенными данными.

  </details>

  **Реализация C:** [utf8proc.c:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-540)

  Источник: [utf8proc.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-555) · [LMX adapter: db.lm2:2148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2148) · [utf8proc.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-572) · [LMX adapter: db.lm2:2148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2148)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3ec442a5f22dfbbe).

  <a id="reading-method-capi_3ec442a5f22dfbbe"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\utf8proc_decompose_char`](../../docs/core_catalog/bindings/db.lm2#L7951)

  Разложить кодовую точку на array кодовых точек.

  **Результат:** В случае успеха возвращается количество записанных кодовых точек; в случае ошибки возвращается отрицательный error code (utf8proc_errmsg()).

  **Форма вызова [`utf8proc_decompose_char`](../../docs/core_catalog/bindings/db.lm2#L7951):**

  ```lm2
  db.document\mongo_c_driver\utf8proc_decompose_char(input_codepoint input_dst input_bufsize input_options input_last_boundclass)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если количество записанных кодовых точек будет больше `bufsize`, возвращается требуемый размер buffer, при этом buffer будет перезаписан неопределенными данными.

  </details>

  **Реализация C:** [utf8proc.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-452)

  Источник: [utf8proc.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-516) · [LMX adapter: db.lm2:7924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7924) · [utf8proc.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-550) · [LMX adapter: db.lm2:7924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7924)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a47074aea67ce536).

  <a id="reading-method-capi_a47074aea67ce536"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\utf8proc_decompose_custom`](../../docs/core_catalog/bindings/db.lm2#L2193)

  То же, что и utf8proc_decompose(), но также использует function сопоставления `custom_func`, которая вызывается для каждой кодовой точки в `str` перед любыми другими преобразованиями (вместе с pointer `custom_data`, который передается в `custom_func`). argument `custom_func` игнорируется, если это `NULL`. См. также utf8proc_map_custom().

  **Форма вызова [`utf8proc_decompose_custom`](../../docs/core_catalog/bindings/db.lm2#L2193):**

  ```lm2
  db.document\mongo_c_driver\utf8proc_decompose_custom(input_str input_strlen input_buffer input_bufsize input_options input_custom_func input_custom_data)
  ```

  **Реализация C:** [utf8proc.c:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-547)

  Источник: [utf8proc.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-577) · [LMX adapter: db.lm2:2170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2170) · [utf8proc.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-583) · [LMX adapter: db.lm2:2170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2170)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2112c6517444a5da).

  <a id="reading-method-capi_2112c6517444a5da"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\utf8proc_encode_char`](../../docs/core_catalog/bindings/db.lm2#L7965)

  Кодирует кодовую точку как string UTF-8  в array byte, на который указывает `dst`. Длина этого array должна быть не менее 4 byte.

  **Форма вызова [`utf8proc_encode_char`](../../docs/core_catalog/bindings/db.lm2#L7965):**

  ```lm2
  db.document\mongo_c_driver\utf8proc_encode_char(input_codepoint input_dst)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В случае успеха возвращается количество записанных byte, в противном случае возвращается 0.

  Эта function не проверяет, является ли `codepoint` действительным Unicode.

  </details>

  **Реализация C:** [utf8proc.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-177)

  Источник: [utf8proc.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-491) · [LMX adapter: db.lm2:7956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7956) · [utf8proc.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-500) · [LMX adapter: db.lm2:7956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7956)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a5b5766b590ec912).

  <a id="reading-method-capi_a5b5766b590ec912"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\utf8proc_errmsg`](../../docs/core_catalog/bindings/db.lm2#L11713)

  Возвращает информативную string ошибки для данного error code utf8proc (например, error code, возвращаемые utf8proc_map()).

  **Форма вызова [`utf8proc_errmsg`](../../docs/core_catalog/bindings/db.lm2#L11713):**

  ```lm2
  db.document\mongo_c_driver\utf8proc_errmsg(input_errcode)
  ```

  **Реализация C:** [utf8proc.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-107)

  Источник: [utf8proc.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-465) · [LMX adapter: db.lm2:11706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11706) · [utf8proc.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-469) · [LMX adapter: db.lm2:11706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11706)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5b0a2f11be4ecc20).

  <a id="reading-method-capi_5b0a2f11be4ecc20"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\utf8proc_get_property`](../../docs/core_catalog/bindings/db.lm2#L11701)

  Найдите свойства для данного кода.

  **Результат:** pointer на (постоянную) структуру, содержащую информацию о кодовой точке.

  **Форма вызова [`utf8proc_get_property`](../../docs/core_catalog/bindings/db.lm2#L11701):**

  ```lm2
  db.document\mongo_c_driver\utf8proc_get_property(input_codepoint)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если кодовая точка не назначена или недействительна, возвращается pointer на специальную структуру, в которой `category` — 0 (`UTF8PROC_CATEGORY_CN`)..

  </details>

  **Реализация C:** [utf8proc.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-242)

  Источник: [utf8proc.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-502) · [LMX adapter: db.lm2:11694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11694) · [utf8proc.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-514) · [LMX adapter: db.lm2:11694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11694)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_187f01fc52e41d80).

  <a id="reading-method-capi_187f01fc52e41d80"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\utf8proc_grapheme_break`](../../docs/core_catalog/bindings/db.lm2#L11641)

  То же, что utf8proc_grapheme_break_stateful(), за исключением того, что без поддержки дополнений Unicode 9 к алгоритму. Поддерживается по причинам наследия.

  **Форма вызова [`utf8proc_grapheme_break`](../../docs/core_catalog/bindings/db.lm2#L11641):**

  ```lm2
  db.document\mongo_c_driver\utf8proc_grapheme_break(input_codepoint1 input_codepoint2)
  ```

  **Реализация C:** [utf8proc.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-358)

  Источник: [utf8proc.h:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-664) · [LMX adapter: db.lm2:11631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11631) · [utf8proc.h:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-668) · [LMX adapter: db.lm2:11631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11631)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_29ed428e05813d8c).

  <a id="reading-method-capi_29ed428e05813d8c"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\utf8proc_grapheme_break_stateful`](../../docs/core_catalog/bindings/db.lm2#L7983)

  Учитывая пару последовательных кодовых точек, сообщите, разрешен ли между ними разрыв графемы (как определено расширенными кластерами графем в UAX#29).

  **Форма вызова [`utf8proc_grapheme_break_stateful`](../../docs/core_catalog/bindings/db.lm2#L7983):**

  ```lm2
  db.document\mongo_c_driver\utf8proc_grapheme_break_stateful(input_codepoint1 input_codepoint2 input_state)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: если используется parameter состояния, `utf8proc_grapheme_break_stateful` должен называться IN ORDER on ALL, возможны разрывы string.  Однако безопасно сбросить состояние до нуля после разрыва графемы.

  </details>

  **Реализация C:** [utf8proc.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-345)

  Источник: [utf8proc.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-644) · [LMX adapter: db.lm2:7970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7970) · [utf8proc.h:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-661) · [LMX adapter: db.lm2:7970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7970)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d8773e77c0554808).

  <a id="reading-method-capi_d8773e77c0554808"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\utf8proc_islower`](../../docs/core_catalog/bindings/db.lm2#L11596)

  Учитывая кодовую точку `c`, верните `1`, если кодовая точка соответствует символу нижнего регистра, и `0` в противном случае.

  **Форма вызова [`utf8proc_islower`](../../docs/core_catalog/bindings/db.lm2#L11596):**

  ```lm2
  db.document\mongo_c_driver\utf8proc_islower(input_c)
  ```

  **Реализация C:** [utf8proc.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-417)

  Источник: [utf8proc.h:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-693) · [LMX adapter: db.lm2:11590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11590) · [utf8proc.h:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-697) · [LMX adapter: db.lm2:11590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11590)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b1f4d3728d6f9ef8).

  <a id="reading-method-capi_b1f4d3728d6f9ef8"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\utf8proc_isupper`](../../docs/core_catalog/bindings/db.lm2#L11602)

  Учитывая кодовую точку `c`, верните `1`, если кодовая точка соответствует символу верхнего регистра, и `0` в противном случае.

  **Форма вызова [`utf8proc_isupper`](../../docs/core_catalog/bindings/db.lm2#L11602):**

  ```lm2
  db.document\mongo_c_driver\utf8proc_isupper(input_c)
  ```

  **Реализация C:** [utf8proc.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-423)

  Источник: [utf8proc.h:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-699) · [LMX adapter: db.lm2:11590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11590) · [utf8proc.h:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-703) · [LMX adapter: db.lm2:11590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11590)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_abee0fd94a657bd3).

  <a id="reading-method-capi_abee0fd94a657bd3"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\utf8proc_iterate`](../../docs/core_catalog/bindings/db.lm2#L2210)

  Считывает один код из последовательности UTF-8 , на которую указывает `str`. Максимальное количество читаемых byte равно `strlen`, если `strlen` не является отрицательным (в этом случае считывается до 4 byte).

  **Форма вызова [`utf8proc_iterate`](../../docs/core_catalog/bindings/db.lm2#L2210):**

  ```lm2
  db.document\mongo_c_driver\utf8proc_iterate(input_str input_strlen input_codepoint_ref)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если допустимый код можно прочитать, он сохраняется в переменной, на которую указывает `codepoint_ref`, в противном случае этой переменной будет присвоено значение -1.
  В случае успеха возвращается количество прочитанных byte; в противном случае возвращается отрицательный error code.

  </details>

  **Реализация C:** [utf8proc.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-125)

  Источник: [utf8proc.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-471) · [LMX adapter: db.lm2:2198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2198) · [utf8proc.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-481) · [LMX adapter: db.lm2:2198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2198)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a828f1829fc736ce).

  <a id="reading-method-capi_a828f1829fc736ce"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\utf8proc_map`](../../docs/core_catalog/bindings/db.lm2#L2143)

  Сопоставляет заданную string UTF-8 , на которую указывает `str`, с новой string UTF-8 , динамически выделяемой `malloc` и возвращаемой через `dstptr`.

  **Форма вызова [`utf8proc_map`](../../docs/core_catalog/bindings/db.lm2#L2143):**

  ```lm2
  db.document\mongo_c_driver\utf8proc_map(input_str input_strlen input_dstptr input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если flag `UTF8PROC_NULLTERM` в field `options` установлен, длина определяется терминатором NULL, в противном случае для определения длины string оценивается parameter `strlen`, но в любом случае результатом будет завершенный NULL (хотя он может содержать символы NULL со string, если `str` содержал символы NULL). Другие flag в field `options` передаются function, определенным выше, и рассматриваются как описано.  См. также utf8proc_map_custom(), чтобы предоставить собственное преобразование кодовой точки.

  В случае успеха возвращается длина новой string, в противном случае возвращается отрицательный error code.

  Примечание. memory новой string UTF-8  будет выделена с помощью `malloc` и, следовательно, должна быть освобождена с помощью `free`.

  примечание: `utf8proc_map` просто вызывает `utf8proc_decompose`, за которым следует `utf8proc_reencode`, и приложения, требующие большего контроля над распределением memory, должны вместо этого вызывать эти две function напрямую.

  </details>

  **Реализация C:** [utf8proc.c:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-769)

  Источник: [utf8proc.h:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-735) · [LMX adapter: db.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2128) · [utf8proc.h:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-758) · [LMX adapter: db.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2128)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_155562dce25c9461).

  <a id="reading-method-capi_155562dce25c9461"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\utf8proc_map_custom`](../../docs/core_catalog/bindings/db.lm2#L2123)

  Подобно utf8proc_map(), но также принимает function сопоставления `custom_func`, которая вызывается для каждой кодовой точки в `str` перед любыми другими преобразованиями (вместе с pointer `custom_data`, который передается в `custom_func`). argument `custom_func` игнорируется, если это `NULL`.

  **Форма вызова [`utf8proc_map_custom`](../../docs/core_catalog/bindings/db.lm2#L2123):**

  ```lm2
  db.document\mongo_c_driver\utf8proc_map_custom(input_str input_strlen input_dstptr input_options input_custom_func input_custom_data)
  ```

  **Реализация C:** [utf8proc.c:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-775)

  Источник: [utf8proc.h:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-762) · [LMX adapter: db.lm2:2102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2102) · [utf8proc.h:768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-768) · [LMX adapter: db.lm2:2102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2102)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_274a03dab3fd4ce4).

  <a id="reading-method-capi_274a03dab3fd4ce4"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\utf8proc_normalize_utf32`](../../docs/core_catalog/bindings/db.lm2#L7903)

  Нормализует последовательность кодовых точек `length`, на которые указывает `buffer`, на месте (т. е. результат также сохраняется в `buffer`).

  **Результат:** В случае успеха возвращается длина (в кодовых точках) нормализованной string UTF-32 ; в противном случае возвращается отрицательный error code (utf8proc_errmsg()).

  **Форма вызова [`utf8proc_normalize_utf32`](../../docs/core_catalog/bindings/db.lm2#L7903):**

  ```lm2
  db.document\mongo_c_driver\utf8proc_normalize_utf32(input_buffer input_length input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: элементы array, на которые указывает `str`, должны находиться в диапазоне от `0x0000` до `0x10FFFF`. В противном случае программа может выйти из строя!

  </details>

  **Реализация C:** [utf8proc.c:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-624)

  Источник: [utf8proc.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-589) · [LMX adapter: db.lm2:7885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7885) · [utf8proc.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-612) · [LMX adapter: db.lm2:7885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7885)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_04e23a11d7a45f9e).

  <a id="reading-method-capi_04e23a11d7a45f9e"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\utf8proc_reencode`](../../docs/core_catalog/bindings/db.lm2#L7919)

  Перекодирует последовательность кодовых точек `length`, на которые указывают данные `buffer` UTF-8 , на месте (т. е. результат также сохраняется в `buffer`). При необходимости можно нормализовать последовательность UTF-32  перед преобразованием UTF-8 .

  **Результат:** В случае успеха возвращается длина (в byte) результирующей string UTF-8 , завершающейся нулем; в противном случае возвращается отрицательный error code (utf8proc_errmsg()).

  **Форма вызова [`utf8proc_reencode`](../../docs/core_catalog/bindings/db.lm2#L7919):**

  ```lm2
  db.document\mongo_c_driver\utf8proc_reencode(input_buffer input_length input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: объем свободного пространства, на который указывает `buffer`, должен превышать объем входных данных на один byte, а записи array, на который указывает `str`, должны находиться в диапазоне от `0x0000` до `0x10FFFF`. В противном случае программа может выйти из строя!

  </details>

  **Реализация C:** [utf8proc.c:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-745)

  Источник: [utf8proc.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-614) · [LMX adapter: db.lm2:7885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7885) · [utf8proc.h:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-642) · [LMX adapter: db.lm2:7885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7885)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d12adc8ee9c004cc).

  <a id="reading-method-capi_d12adc8ee9c004cc"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\utf8proc_tolower`](../../docs/core_catalog/bindings/db.lm2#L11613)

  Учитывая кодовую точку `c`, верните кодовую точку соответствующего символа нижнего регистра, если таковой имеется; в противном случае (если вариант в нижнем регистре отсутствует или `c` не является допустимым кодом) верните `c`.

  **Форма вызова [`utf8proc_tolower`](../../docs/core_catalog/bindings/db.lm2#L11613):**

  ```lm2
  db.document\mongo_c_driver\utf8proc_tolower(input_c)
  ```

  **Реализация C:** [utf8proc.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-399)

  Источник: [utf8proc.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-672) · [LMX adapter: db.lm2:11606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11606) · [utf8proc.h:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-677) · [LMX adapter: db.lm2:11606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11606)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b78ca6b49158731e).

  <a id="reading-method-capi_b78ca6b49158731e"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\utf8proc_totitle`](../../docs/core_catalog/bindings/db.lm2#L11620)

  Учитывая кодовую точку `c`, верните кодовую точку соответствующего символа регистра заголовка, если таковой имеется; в противном случае (если вариант регистра заголовка отсутствует или если `c` не является допустимым кодом) верните `c`.

  **Форма вызова [`utf8proc_totitle`](../../docs/core_catalog/bindings/db.lm2#L11620):**

  ```lm2
  db.document\mongo_c_driver\utf8proc_totitle(input_c)
  ```

  **Реализация C:** [utf8proc.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-411)

  Источник: [utf8proc.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-686) · [LMX adapter: db.lm2:11606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11606) · [utf8proc.h:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-691) · [LMX adapter: db.lm2:11606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11606)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5fcf02370ae7a758).

  <a id="reading-method-capi_5fcf02370ae7a758"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\utf8proc_toupper`](../../docs/core_catalog/bindings/db.lm2#L11627)

  Учитывая кодовую точку `c`, верните кодовую точку соответствующего символа верхнего регистра, если таковой имеется; в противном случае (если нет варианта в верхнем регистре или если `c` не является допустимым кодом) верните `c`.

  **Форма вызова [`utf8proc_toupper`](../../docs/core_catalog/bindings/db.lm2#L11627):**

  ```lm2
  db.document\mongo_c_driver\utf8proc_toupper(input_c)
  ```

  **Реализация C:** [utf8proc.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-405)

  Источник: [utf8proc.h:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-679) · [LMX adapter: db.lm2:11606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11606) · [utf8proc.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-684) · [LMX adapter: db.lm2:11606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11606)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4579a07f100be6cc).

  <a id="reading-method-capi_4579a07f100be6cc"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\utf8proc_unicode_version`](../../docs/core_catalog/bindings/db.lm2#L8114)

  Возвращает поддерживаемую utf8proc версию Юникода в виде string MAJOR.MINOR.PATCH..

  **Форма вызова [`utf8proc_unicode_version`](../../docs/core_catalog/bindings/db.lm2#L8114):**

  ```lm2
  db.document\mongo_c_driver\utf8proc_unicode_version()
  ```

  **Реализация C:** [utf8proc.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-103)

  Источник: [utf8proc.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-460) · [LMX adapter: db.lm2:8108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8108) · [utf8proc.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-463) · [LMX adapter: db.lm2:8108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8108)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_175b8d0f76fb30b3).

  <a id="reading-method-capi_175b8d0f76fb30b3"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\utf8proc_version`](../../docs/core_catalog/bindings/db.lm2#L8121)

  Возвращает версию utf8proc API в виде string format MAJOR.MINOR.PATCH (http://semver.org ), возможно, с суффиксом "-dev" для версий разработки.

  **Форма вызова [`utf8proc_version`](../../docs/core_catalog/bindings/db.lm2#L8121):**

  ```lm2
  db.document\mongo_c_driver\utf8proc_version()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Должен следовать правилам семантического управления версиями (semver.org), основанным на совместимости с API.  (Обратите внимание, что номер версии общей библиотеки будет другим, поскольку он основан на совместимости ABI.):

  </details>

  **Реализация C:** [utf8proc.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-99)

  Источник: [utf8proc.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-94) · [utf8proc.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-453) · [LMX adapter: db.lm2:8108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8108)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0b24fe675a5187b0).

  <a id="reading-method-capi_0b24fe675a5187b0"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

<a id="purpose-runtime"></a>
## Инициализация и ресурсы

Инициализация и завершение относятся к драйверу целиком. Запросы версии читают его сведения, а вспомогательные объекты optional хранят отдельно значение и признак его присутствия.

| Аргументы | Назначение и использование |
| --- | --- |
| `opt`, `buf`, `num`, `source`, `copy`, `required_major`, `required_minor`, `required_micro` | Optional-объект и копируемое значение, буфер случайных данных либо проверяемая тройка версии. usec задаёт интервал в микросекундах. |

- [`db.document\mongoc_check_version`](../../docs/core_catalog/bindings/db.lm2#L1292)

  mongoc_check_version:

  **Форма вызова [`mongoc_check_version`](../../docs/core_catalog/bindings/db.lm2#L1292):**

  ```lm2
  db.document\mongo_c_driver\mongoc_check_version(input_required_major input_required_minor input_required_micro)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Истинно, если версия libmongoc больше или равна требуемой версии.

  </details>

  **Реализация C:** [mongoc-version-functions.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.c&lang=ru#line-74)

  Источник: [mongoc-version-functions.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.c&lang=ru#line-67) · [mongoc-version-functions.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.h&lang=ru#line-38) · [LMX adapter: db.lm2:1284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1284)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_28011e0e1cccaf35).

  <a id="reading-method-capi_28011e0e1cccaf35"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_cleanup`](../../docs/core_catalog/bindings/db.lm2#L8365)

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

  **Форма вызова [`mongoc_cleanup`](../../docs/core_catalog/bindings/db.lm2#L8365):**

  ```lm2
  db.document\mongo_c_driver\mongoc_cleanup()
  ```

  **Реализация C:** [mongoc-init.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-init.c&lang=ru#line-205)

  Источник: [mongoc-init.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-init.h&lang=ru#line-32) · [LMX adapter: db.lm2:8361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8361) · [example-client.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fexample-client.c&lang=ru#line-73)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_85aafcdd359a0f5b).

  <a id="reading-method-capi_85aafcdd359a0f5b"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_get_major_version`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_708b6ea3ca496f2e)

  mongoc_get_major_version:

  **Форма вызова `mongoc_get_major_version`:** Не удалось разрешить извлечённое исходное объявление

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вспомогательная function для возврата основной версии библиотеки во время выполнения.

  </details>

  **Реализация C:** [mongoc-version-functions.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.c&lang=ru#line-28)

  Источник: [mongoc-version-functions.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.c&lang=ru#line-22) · [mongoc-version-functions.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.h&lang=ru#line-30) · [Описание LMX: databases_mongo_c_driver.lmx:2121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-2121)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_708b6ea3ca496f2e).

  <a id="reading-method-capi_708b6ea3ca496f2e"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_get_micro_version`](../../docs/core_catalog/bindings/db.lm2#L8094)

  mongoc_get_micro_version:

  **Форма вызова [`mongoc_get_micro_version`](../../docs/core_catalog/bindings/db.lm2#L8094):**

  ```lm2
  db.document\mongo_c_driver\mongoc_get_micro_version()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вспомогательная function для возврата микроверсии библиотеки во время выполнения.

  </details>

  **Реализация C:** [mongoc-version-functions.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.c&lang=ru#line-51)

  Источник: [mongoc-version-functions.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.c&lang=ru#line-45) · [mongoc-version-functions.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.h&lang=ru#line-34) · [LMX adapter: db.lm2:8088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8088)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d8f7acbed96bcb13).

  <a id="reading-method-capi_d8f7acbed96bcb13"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_get_minor_version`](../../docs/core_catalog/bindings/db.lm2#L8100)

  mongoc_get_minor_version:

  **Форма вызова [`mongoc_get_minor_version`](../../docs/core_catalog/bindings/db.lm2#L8100):**

  ```lm2
  db.document\mongo_c_driver\mongoc_get_minor_version()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вспомогательная function для возврата дополнительной версии библиотеки во время выполнения.

  </details>

  **Реализация C:** [mongoc-version-functions.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.c&lang=ru#line-40)

  Источник: [mongoc-version-functions.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.c&lang=ru#line-34) · [mongoc-version-functions.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.h&lang=ru#line-32) · [LMX adapter: db.lm2:8088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8088)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2d2a1fdcf00c9800).

  <a id="reading-method-capi_2d2a1fdcf00c9800"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_get_version`](../../docs/core_catalog/bindings/db.lm2#L8085)

  mongoc_get_version:

  **Форма вызова [`mongoc_get_version`](../../docs/core_catalog/bindings/db.lm2#L8085):**

  ```lm2
  db.document\mongo_c_driver\mongoc_get_version()
  ```

  <a id="worked-capi_3413b52c6eb58a36"></a>
  **Пример на LMX · `mongoc_get_version`**

  Сохраним адрес, возвращённый `mongoc_get_version`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@char db.document\mongo_c_driver\mongoc_get_version()
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вспомогательная function для возврата строковой версии библиотеки во время выполнения.

  </details>

  **Реализация C:** [mongoc-version-functions.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.c&lang=ru#line-62)

  Источник: [mongoc-version-functions.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.c&lang=ru#line-56) · [mongoc-version-functions.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.h&lang=ru#line-36) · [LMX adapter: db.lm2:8079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8079)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3413b52c6eb58a36).

  <a id="reading-method-capi_3413b52c6eb58a36"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_init`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5efa5b1f4dc30017)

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

  Используйте отдельную базу MongoDB без обязательных TLS и SCRAM. Адрес подключения задаётся в командной строке. Лицензия примера — Apache-2.0 plus bundled third-party notices.

  **Реализация C:** [mongoc-init.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-init.c&lang=ru#line-159)

  Источник: [mongoc-init.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-init.h&lang=ru#line-30) · [Описание LMX: databases_mongo_c_driver.lmx:2176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-2176) · [example-client.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fexample-client.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5efa5b1f4dc30017).

  <a id="reading-method-capi_5efa5b1f4dc30017"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_optional_copy`](../../docs/core_catalog/bindings/db.lm2#L1919)

  **Форма вызова [`mongoc_optional_copy`](../../docs/core_catalog/bindings/db.lm2#L1919):**

  ```lm2
  db.document\mongo_c_driver\mongoc_optional_copy(input_source input_copy)
  ```

  **Реализация C:** [mongoc-optional.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-optional.c&lang=ru#line-49)

  Источник: [mongoc-optional.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-optional.h&lang=ru#line-46) · [LMX adapter: db.lm2:1913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1913)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7d9424b1dbbccffc).

  <a id="reading-method-capi_7d9424b1dbbccffc"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_optional_init`](../../docs/core_catalog/bindings/db.lm2#L11270)

  **Форма вызова [`mongoc_optional_init`](../../docs/core_catalog/bindings/db.lm2#L11270):**

  ```lm2
  db.document\mongo_c_driver\mongoc_optional_init(input_opt)
  ```

  **Реализация C:** [mongoc-optional.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-optional.c&lang=ru#line-20)

  Источник: [mongoc-optional.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-optional.h&lang=ru#line-34) · [LMX adapter: db.lm2:11266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11266)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f4481a14ed02bda4).

  <a id="reading-method-capi_f4481a14ed02bda4"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_optional_is_set`](../../docs/core_catalog/bindings/db.lm2#L9867)

  **Форма вызова [`mongoc_optional_is_set`](../../docs/core_catalog/bindings/db.lm2#L9867):**

  ```lm2
  db.document\mongo_c_driver\mongoc_optional_is_set(input_opt)
  ```

  **Реализация C:** [mongoc-optional.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-optional.c&lang=ru#line-27)

  Источник: [mongoc-optional.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-optional.h&lang=ru#line-37) · [LMX adapter: db.lm2:9861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9861)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c5d664604fe9cb2e).

  <a id="reading-method-capi_c5d664604fe9cb2e"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_rand_add`](../../docs/core_catalog/bindings/db.lm2#L1413)

  **Форма вызова [`mongoc_rand_add`](../../docs/core_catalog/bindings/db.lm2#L1413):**

  ```lm2
  db.document\mongo_c_driver\mongoc_rand_add(input_buf input_num input_entropy)
  ```

  **Реализация C — варианты исходников:** [mongoc-rand-cng.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand-cng.c&lang=ru#line-67) · [mongoc-rand-common-crypto.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand-common-crypto.c&lang=ru#line-43) · [mongoc-rand-openssl.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand-openssl.c&lang=ru#line-54)

  Источник: [mongoc-rand.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand.h&lang=ru#line-33) · [LMX adapter: db.lm2:1405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1405)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2b9a0052b6cb0da8).

  <a id="reading-method-capi_2b9a0052b6cb0da8"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_rand_seed`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cc410caa12d965e2)

  **Форма вызова `mongoc_rand_seed`:** Не удалось разрешить извлечённое исходное объявление

  **Реализация C — варианты исходников:** [mongoc-rand-cng.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand-cng.c&lang=ru#line-59) · [mongoc-rand-common-crypto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand-common-crypto.c&lang=ru#line-37) · [mongoc-rand-openssl.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand-openssl.c&lang=ru#line-48)

  Источник: [mongoc-rand.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand.h&lang=ru#line-31) · [Описание LMX: databases_mongo_c_driver.lmx:2252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-2252)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cc410caa12d965e2).

  <a id="reading-method-capi_cc410caa12d965e2"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

- [`db.document\mongoc_usleep_default_impl`](../../docs/core_catalog/bindings/db.lm2#L1440)

  **Форма вызова [`mongoc_usleep_default_impl`](../../docs/core_catalog/bindings/db.lm2#L1440):**

  ```lm2
  db.document\mongo_c_driver\mongoc_usleep_default_impl(input_usec input_user_data)
  ```

  **Реализация C:** [mongoc-util.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-util.c&lang=ru#line-120)

  Источник: [mongoc-sleep.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-sleep.h&lang=ru#line-35) · [LMX adapter: db.lm2:1434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1434)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_295994f10c1fc334).

  <a id="reading-method-capi_295994f10c1fc334"></a>

  [По теме: Как document database хранит вложенные записи и выполняет query](../read.html?doc=html/reading/document-database.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md)
