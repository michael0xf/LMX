# Документные базы данных

Документные базы данных — библиотеки libbson, MongoDB C Driver и utf8proc.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\document`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libbson, MongoDB C Driver и utf8proc | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L956) | Построение BSON-документов и клиентский API MongoDB. |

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

- [`db\document\gcp_access_token_destroy`](../../docs/core_catalog/bindings/db.lm2#L12041)

  Уничтожить и обнулить token сервисной учетной записи GCP.

  **Форма вызова [`gcp_access_token_destroy`](../../docs/core_catalog/bindings/db.lm2#L12041):**

  ```lm2
  db\document\mongo_c_driver\gcp_access_token_destroy(input_token)
  ```

  **Реализация C:** [service-gcp.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.c&lang=ru#line-107)

  Источник: [service-gcp.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=ru#line-83) · [Адаптер LMX: db.lm2:12036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12036) · [service-gcp.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=ru#line-89) · [Адаптер LMX: db.lm2:12036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12036)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a6878b3a0c579308).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\gcp_access_token_from_gcp_server`](../../docs/core_catalog/bindings/db.lm2#L2394)

  Попытайтесь получить новый token сервисной учетной записи GCP с сервера метаданных GCP.

  **Результат:** true При успехе false В противном случае. Устанавливает ошибку через `error`

  **Форма вызова [`gcp_access_token_from_gcp_server`](../../docs/core_catalog/bindings/db.lm2#L2394):**

  ```lm2
  db\document\mongo_c_driver\gcp_access_token_from_gcp_server(input_out input_opt_host input_opt_port input_opt_extra_headers input_error)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  pre: `*out` должен находиться в состоянии, не являющемся владельцем (например, неинициализирован или инициализирован нулем).

  </details>

  **Реализация C:** [service-gcp.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.c&lang=ru#line-162)

  Источник: [service-gcp.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=ru#line-108) · [Адаптер LMX: db.lm2:2379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2379) · [service-gcp.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=ru#line-126) · [Адаптер LMX: db.lm2:2379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2379)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9c0d881ae2ab1bd3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\gcp_access_token_try_parse_from_json`](../../docs/core_catalog/bindings/db.lm2#L2412)

  Попробуйте проанализировать token доступа GCP из ответа сервера метаданных JSON.

  **Результат:** true, если 'out' был успешно инициализирован token.
  ложь в противном случае

  **Форма вызова [`gcp_access_token_try_parse_from_json`](../../docs/core_catalog/bindings/db.lm2#L2412):**

  ```lm2
  db\document\mongo_c_driver\gcp_access_token_try_parse_from_json(input_out input_json input_len input_error)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  pre: `*out` должен находиться в состоянии, не являющемся владельцем (например, неинициализирован или инициализирован нулем).
  примечание: token 'out' позже должен быть передан gcp_access_token_destroy.

  </details>

  **Реализация C:** [service-gcp.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.c&lang=ru#line-116)

  Источник: [service-gcp.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=ru#line-92) · [Адаптер LMX: db.lm2:2399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2399) · [service-gcp.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=ru#line-106) · [Адаптер LMX: db.lm2:2399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2399)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_562d8007c6b25662).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\gcp_request_destroy`](../../docs/core_catalog/bindings/db.lm2#L12031)

  Уничтожить запрос GCP, созданный с помощью gcp_request_init().

  **Форма вызова [`gcp_request_destroy`](../../docs/core_catalog/bindings/db.lm2#L12031):**

  ```lm2
  db\document\mongo_c_driver\gcp_request_destroy(input_req)
  ```

  **Реализация C:** [service-gcp.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.c&lang=ru#line-92)

  Источник: [service-gcp.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=ru#line-75) · [Адаптер LMX: db.lm2:12025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12025) · [service-gcp.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=ru#line-81) · [Адаптер LMX: db.lm2:12025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12025)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a163e8c5103240e3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\gcp_request_init`](../../docs/core_catalog/bindings/db.lm2#L2374)

  Инициализируйте новый запрос GCP HTTP .

  **Результат:** true При успехе false В противном случае. Устанавливает ошибку через `error`

  **Форма вызова [`gcp_request_init`](../../docs/core_catalog/bindings/db.lm2#L2374):**

  ```lm2
  db\document\mongo_c_driver\gcp_request_init(input_req input_metadata_path input_opt_audience input_opt_host input_opt_port input_opt_extra_headers)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: позже запрос должен быть уничтожен с помощью gcp_request_destroy.

  </details>

  **Реализация C:** [service-gcp.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.c&lang=ru#line-31)

  Источник: [service-gcp.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=ru#line-50) · [Адаптер LMX: db.lm2:2358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2358) · [service-gcp.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fservice-gcp.h&lang=ru#line-67) · [Адаптер LMX: db.lm2:2358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2358)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_342e06d4c6a0c10c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mcd_azure_access_token_destroy`](../../docs/core_catalog/bindings/db.lm2#L12073)

  Уничтожить и обнулить object token доступа

  **Форма вызова [`mcd_azure_access_token_destroy`](../../docs/core_catalog/bindings/db.lm2#L12073):**

  ```lm2
  db\document\mongo_c_driver\mcd_azure_access_token_destroy(input_token)
  ```

  **Реализация C:** [mcd-azure.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.c&lang=ru#line-179)

  Источник: [mcd-azure.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.h&lang=ru#line-66) · [Адаптер LMX: db.lm2:12068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12068) · [mcd-azure.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.h&lang=ru#line-72) · [Адаптер LMX: db.lm2:12068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12068)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c6a0b364b1580501).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mcd_azure_access_token_from_imds`](../../docs/core_catalog/bindings/db.lm2#L1608)

  Попытайтесь получить новый token доступа OAuth2 с сервера Azure IMDS HTTP .

  **Результат:** true При успехе false В противном случае. Устанавливает ошибку через `error`

  **Форма вызова [`mcd_azure_access_token_from_imds`](../../docs/core_catalog/bindings/db.lm2#L1608):**

  ```lm2
  db\document\mongo_c_driver\mcd_azure_access_token_from_imds(input_out input_token_resource input_opt_imds_host input_opt_port input_opt_extra_headers input_opt_timer input_opt_client_id input_error)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  pre: `*out` должен находиться в состоянии, не являющемся владельцем (например, неинициализирован или инициализирован нулем).

  </details>

  **Реализация C:** [mcd-azure.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.c&lang=ru#line-191)

  Источник: [mcd-azure.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.h&lang=ru#line-122) · [Адаптер LMX: db.lm2:1588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1588) · [mcd-azure.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.h&lang=ru#line-140) · [Адаптер LMX: db.lm2:1588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1588)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d72878e02fdc0003).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mcd_azure_access_token_try_init_from_json_str`](../../docs/core_catalog/bindings/db.lm2#L2448)

  Попробуйте проанализировать token доступа Azure из ответа метаданных IMDS JSON.

  **Результат:** true, если 'out' был успешно инициализирован token.
  ложь в противном случае

  **Форма вызова [`mcd_azure_access_token_try_init_from_json_str`](../../docs/core_catalog/bindings/db.lm2#L2448):**

  ```lm2
  db\document\mongo_c_driver\mcd_azure_access_token_try_init_from_json_str(input_out input_json input_len input_error)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  pre: `*out` должен находиться в состоянии, не являющемся владельцем (например, неинициализирован или инициализирован нулем).
  Примечание. token 'out' позже необходимо передать @ref mcd_azure_access_token_destroy.

  </details>

  **Реализация C:** [mcd-azure.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.c&lang=ru#line-102)

  Источник: [mcd-azure.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.h&lang=ru#line-46) · [Адаптер LMX: db.lm2:2435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2435) · [mcd-azure.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.h&lang=ru#line-61) · [Адаптер LMX: db.lm2:2435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2435)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cab7d8908fef94df).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mcd_azure_imds_request_destroy`](../../docs/core_catalog/bindings/db.lm2#L12084)

  Уничтожить запрос IMDS, созданный с помощью mcd_azure_imds_request_init().

  **Форма вызова [`mcd_azure_imds_request_destroy`](../../docs/core_catalog/bindings/db.lm2#L12084):**

  ```lm2
  db\document\mongo_c_driver\mcd_azure_imds_request_destroy(input_req)
  ```

  **Реализация C:** [mcd-azure.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.c&lang=ru#line-92)

  Источник: [mcd-azure.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.h&lang=ru#line-114) · [Адаптер LMX: db.lm2:12078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12078) · [mcd-azure.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.h&lang=ru#line-120) · [Адаптер LMX: db.lm2:12078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12078)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_03b9da6c1ab47a33).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mcd_azure_imds_request_init`](../../docs/core_catalog/bindings/db.lm2#L2469)

  Инициализируйте новый запрос IMDS HTTP .

  **Результат:** true При успехе.
  ложь В противном случае.

  **Форма вызова [`mcd_azure_imds_request_init`](../../docs/core_catalog/bindings/db.lm2#L2469):**

  ```lm2
  db\document\mongo_c_driver\mcd_azure_imds_request_init(input_req input_token_resource input_opt_imds_host input_opt_port input_opt_extra_headers input_opt_client_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: позже запрос должен быть уничтожен с помощью mcd_azure_imds_request_destroy, даже в случае ошибки.

  </details>

  **Реализация C:** [mcd-azure.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.c&lang=ru#line-32)

  Источник: [mcd-azure.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.h&lang=ru#line-91) · [Адаптер LMX: db.lm2:2453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2453) · [mcd-azure.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-azure.h&lang=ru#line-107) · [Адаптер LMX: db.lm2:2453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2453)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b3899b83a4ceb8f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_auto_encryption_opts_set_kms_credential_provider_callback`](../../docs/core_catalog/bindings/db.lm2#L3160)

  **Форма вызова [`mongoc_auto_encryption_opts_set_kms_credential_provider_callback`](../../docs/core_catalog/bindings/db.lm2#L3160):**

  ```lm2
  db\document\mongo_c_driver\mongoc_auto_encryption_opts_set_kms_credential_provider_callback(input_opts input_fn input_userdata)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-232)

  Источник: [mongoc-client-side-encryption.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-108) · [Адаптер LMX: db.lm2:3151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3151)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4ee225e7e687d999).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mongoc-client-side-encryption.h:108 (mongo_c_driver: mongoc_auto_encryption_opts_set_kms_credential_provider_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-108) · [Адаптер LMX: db.lm2:3151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-3151)

- [`db\document\mongoc_client_encryption_opts_set_kms_credential_provider_callback`](../../docs/core_catalog/bindings/db.lm2#L4427)

  **Форма вызова [`mongoc_client_encryption_opts_set_kms_credential_provider_callback`](../../docs/core_catalog/bindings/db.lm2#L4427):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_encryption_opts_set_kms_credential_provider_callback(input_opts input_fn input_userdata)
  ```

  **Реализация C:** [mongoc-client-side-encryption.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.c&lang=ru#line-323)

  Источник: [mongoc-client-side-encryption.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-154) · [Адаптер LMX: db.lm2:4418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4418)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_56f15609536fc29e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mongoc-client-side-encryption.h:154 (mongo_c_driver: mongoc_client_encryption_opts_set_kms_credential_provider_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-side-encryption.h&lang=ru#line-154) · [Адаптер LMX: db.lm2:4418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4418)

- [`db\document\mongoc_client_pool_set_oidc_callback`](../../docs/core_catalog/bindings/db.lm2#L4776)

  **Форма вызова [`mongoc_client_pool_set_oidc_callback`](../../docs/core_catalog/bindings/db.lm2#L4776):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_pool_set_oidc_callback(input_pool input_callback)
  ```

  **Реализация C:** [mongoc-client-pool.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.c&lang=ru#line-695)

  Источник: [mongoc-client-pool.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-pool.h&lang=ru#line-88) · [Адаптер LMX: db.lm2:4768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4768)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0a755d94546b3eb8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_set_oidc_callback`](../../docs/core_catalog/bindings/db.lm2#L5315)

  **Форма вызова [`mongoc_client_set_oidc_callback`](../../docs/core_catalog/bindings/db.lm2#L5315):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_oidc_callback(input_client input_callback)
  ```

  **Реализация C:** [mongoc-client.c:2800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2800)

  Источник: [mongoc-client.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-281) · [Адаптер LMX: db.lm2:5306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5306) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [Адаптер LMX: db.lm2:5306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5306)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ea67f03b8a6142a7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_callback_destroy`](../../docs/core_catalog/bindings/db.lm2#L12714)

  **Форма вызова [`mongoc_oidc_callback_destroy`](../../docs/core_catalog/bindings/db.lm2#L12714):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_callback_destroy(input_callback)
  ```

  **Реализация C:** [mongoc-oidc-callback.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-68)

  Источник: [mongoc-oidc-callback.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=ru#line-43) · [Адаптер LMX: db.lm2:12709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12709)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a356454075850683).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_callback_get_fn`](../../docs/core_catalog/bindings/db.lm2#L11288)

  **Форма вызова [`mongoc_oidc_callback_get_fn`](../../docs/core_catalog/bindings/db.lm2#L11288):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_callback_get_fn(input_callback)
  ```

  **Реализация C:** [mongoc-oidc-callback.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-76)

  Источник: [mongoc-oidc-callback.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=ru#line-46) · [Адаптер LMX: db.lm2:11282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11282)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_995c1d334d8efa76).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_callback_get_user_data`](../../docs/core_catalog/bindings/db.lm2#L11298)

  **Форма вызова [`mongoc_oidc_callback_get_user_data`](../../docs/core_catalog/bindings/db.lm2#L11298):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_callback_get_user_data(input_callback)
  ```

  **Реализация C:** [mongoc-oidc-callback.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-83)

  Источник: [mongoc-oidc-callback.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=ru#line-49) · [Адаптер LMX: db.lm2:11292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11292)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b33d529c9fcf0ece).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_callback_new`](../../docs/core_catalog/bindings/db.lm2#L9058)

  **Форма вызова [`mongoc_oidc_callback_new`](../../docs/core_catalog/bindings/db.lm2#L9058):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_callback_new(input_fn)
  ```

  **Реализация C:** [mongoc-oidc-callback.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-44)

  Источник: [mongoc-oidc-callback.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=ru#line-37) · [Адаптер LMX: db.lm2:9053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9053)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_52ce8d64f2801344).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_callback_new_with_user_data`](../../docs/core_catalog/bindings/db.lm2#L1645)

  **Форма вызова [`mongoc_oidc_callback_new_with_user_data`](../../docs/core_catalog/bindings/db.lm2#L1645):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_callback_new_with_user_data(input_fn input_user_data)
  ```

  **Реализация C:** [mongoc-oidc-callback.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-56)

  Источник: [mongoc-oidc-callback.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=ru#line-40) · [Адаптер LMX: db.lm2:1638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1638)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_be0ea1d344df17e2).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_callback_params_cancel_with_timeout`](../../docs/core_catalog/bindings/db.lm2#L12704)

  **Форма вызова [`mongoc_oidc_callback_params_cancel_with_timeout`](../../docs/core_catalog/bindings/db.lm2#L12704):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_callback_params_cancel_with_timeout(input_params)
  ```

  **Реализация C:** [mongoc-oidc-callback.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-181)

  Источник: [mongoc-oidc-callback.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=ru#line-67) · [Адаптер LMX: db.lm2:12698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12698)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d3b387a39ce2d63c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_callback_params_get_timeout`](../../docs/core_catalog/bindings/db.lm2#L11257)

  **Форма вызова [`mongoc_oidc_callback_params_get_timeout`](../../docs/core_catalog/bindings/db.lm2#L11257):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_callback_params_get_timeout(input_params)
  ```

  **Реализация C:** [mongoc-oidc-callback.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-144)

  Источник: [mongoc-oidc-callback.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=ru#line-61) · [Адаптер LMX: db.lm2:11251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11251)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c7ed0bef887e47b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_callback_params_get_user_data`](../../docs/core_catalog/bindings/db.lm2#L11277)

  **Форма вызова [`mongoc_oidc_callback_params_get_user_data`](../../docs/core_catalog/bindings/db.lm2#L11277):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_callback_params_get_user_data(input_params)
  ```

  **Реализация C:** [mongoc-oidc-callback.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-130)

  Источник: [mongoc-oidc-callback.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=ru#line-58) · [Адаптер LMX: db.lm2:11271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11271)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ce44baf9e59a48f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_callback_params_get_username`](../../docs/core_catalog/bindings/db.lm2#L11247)

  **Форма вызова [`mongoc_oidc_callback_params_get_username`](../../docs/core_catalog/bindings/db.lm2#L11247):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_callback_params_get_username(input_params)
  ```

  **Реализация C:** [mongoc-oidc-callback.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-166)

  Источник: [mongoc-oidc-callback.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=ru#line-64) · [Адаптер LMX: db.lm2:11241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11241)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9676240889dd5962).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_callback_params_get_version`](../../docs/core_catalog/bindings/db.lm2#L11267)

  **Форма вызова [`mongoc_oidc_callback_params_get_version`](../../docs/core_catalog/bindings/db.lm2#L11267):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_callback_params_get_version(input_params)
  ```

  <a id="worked-capi_7f4e2ae11c2700bf"></a>
  **Пример на LMX · `mongoc_oidc_callback_params_get_version`**

  Проверим, совпадает ли числовая версия с сохранённой в `expectedVersion`.

  ```lm2
  int32_t: versionCode := db\document\mongo_c_driver\mongoc_oidc_callback_params_get_version(params)
  int: sameVersion := versionCode = expectedVersion
  ```

  При несовпадении у нас есть оба номера версии, их можно вывести вместе.

  **Реализация C:** [mongoc-oidc-callback.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-116)

  Источник: [mongoc-oidc-callback.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=ru#line-55) · [Адаптер LMX: db.lm2:11261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11261)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7f4e2ae11c2700bf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_callback_set_user_data`](../../docs/core_catalog/bindings/db.lm2#L7104)

  **Форма вызова [`mongoc_oidc_callback_set_user_data`](../../docs/core_catalog/bindings/db.lm2#L7104):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_callback_set_user_data(input_callback input_user_data)
  ```

  **Реализация C:** [mongoc-oidc-callback.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-90)

  Источник: [mongoc-oidc-callback.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=ru#line-52) · [Адаптер LMX: db.lm2:7097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7097)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_161ad105451cfbb1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_credential_destroy`](../../docs/core_catalog/bindings/db.lm2#L12724)

  **Форма вызова [`mongoc_oidc_credential_destroy`](../../docs/core_catalog/bindings/db.lm2#L12724):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_credential_destroy(input_cred)
  ```

  **Реализация C:** [mongoc-oidc-callback.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-238)

  Источник: [mongoc-oidc-callback.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=ru#line-76) · [Адаптер LMX: db.lm2:12719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12719)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_818ec5aba9ad874a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_credential_get_access_token`](../../docs/core_catalog/bindings/db.lm2#L11309)

  **Форма вызова [`mongoc_oidc_credential_get_access_token`](../../docs/core_catalog/bindings/db.lm2#L11309):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_credential_get_access_token(input_cred)
  ```

  **Реализация C:** [mongoc-oidc-callback.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-247)

  Источник: [mongoc-oidc-callback.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=ru#line-79) · [Адаптер LMX: db.lm2:11303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11303)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c24e56a89676c9b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_credential_get_expires_in`](../../docs/core_catalog/bindings/db.lm2#L11319)

  **Форма вызова [`mongoc_oidc_credential_get_expires_in`](../../docs/core_catalog/bindings/db.lm2#L11319):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_credential_get_expires_in(input_cred)
  ```

  **Реализация C:** [mongoc-oidc-callback.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-254)

  Источник: [mongoc-oidc-callback.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=ru#line-82) · [Адаптер LMX: db.lm2:11313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11313)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d9c646b9999cdc18).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_credential_new`](../../docs/core_catalog/bindings/db.lm2#L1224)

  **Форма вызова [`mongoc_oidc_credential_new`](../../docs/core_catalog/bindings/db.lm2#L1224):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_credential_new(input_access_token)
  ```

  **Реализация C:** [mongoc-oidc-callback.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-203)

  Источник: [mongoc-oidc-callback.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=ru#line-70) · [Адаптер LMX: db.lm2:1219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1219)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a6234ebf70003043).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_oidc_credential_new_with_expires_in`](../../docs/core_catalog/bindings/db.lm2#L1469)

  **Форма вызова [`mongoc_oidc_credential_new_with_expires_in`](../../docs/core_catalog/bindings/db.lm2#L1469):**

  ```lm2
  db\document\mongo_c_driver\mongoc_oidc_credential_new_with_expires_in(input_access_token input_expires_in)
  ```

  **Реализация C:** [mongoc-oidc-callback.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.c&lang=ru#line-218)

  Источник: [mongoc-oidc-callback.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-oidc-callback.h&lang=ru#line-73) · [Адаптер LMX: db.lm2:1462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1462)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6a79dcee09dbea18).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_credentials`](../../docs/core_catalog/bindings/db.lm2#L11800)

  **Форма вызова [`mongoc_uri_get_credentials`](../../docs/core_catalog/bindings/db.lm2#L11800):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_credentials(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2148)

  Источник: [mongoc-uri.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-189) · [Адаптер LMX: db.lm2:11788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11788) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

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

  Источник: [mongoc-client.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-205) · [Описание LMX: databases_mongo_c_driver.lmx:1866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1866) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [Описание LMX: databases_mongo_c_driver.lmx:1866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1866)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e31ef7b9bb0807ff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_find_databases_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5268)

  **Форма вызова [`mongoc_client_find_databases_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5268):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_find_databases_with_opts(input_client input_opts)
  ```

  **Реализация C:** [mongoc-client.c:2329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2329)

  Источник: [mongoc-client.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-209) · [Адаптер LMX: db.lm2:5259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5259) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [Адаптер LMX: db.lm2:5259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5259)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9d2f72bfe741a166).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_get_database`](../../docs/core_catalog/bindings/db.lm2#L4993)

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

  **Форма вызова [`mongoc_client_get_database`](../../docs/core_catalog/bindings/db.lm2#L4993):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_database(input_client input_name)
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

  Источник: [mongoc-client.c:1336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1336) · [mongoc-client.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-183) · [Адаптер LMX: db.lm2:4982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4982)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_62a64e8fced6fc86).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_get_database_names`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cc35e4c18bdadda5)

  **Форма вызова `mongoc_client_get_database_names`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-client.c:2273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2273)

  Источник: [mongoc-client.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-197) · [Описание LMX: databases_mongo_c_driver.lmx:1871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1871) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [Описание LMX: databases_mongo_c_driver.lmx:1871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1871)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cc35e4c18bdadda5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_get_database_names_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5285)

  **Форма вызова [`mongoc_client_get_database_names_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5285):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_database_names_with_opts(input_client input_opts input_error)
  ```

  **Реализация C:** [mongoc-client.c:2280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-2280)

  Источник: [mongoc-client.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-201) · [Адаптер LMX: db.lm2:5273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5273) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [Адаптер LMX: db.lm2:5273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5273)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_191e2615c036862c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_client_get_default_database`](../../docs/core_catalog/bindings/db.lm2#L12421)

  --------------------------------------------------------------------------

  **Результат:** Недавно выделенный mongoc_database_t или NULL.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_client_get_default_database`](../../docs/core_catalog/bindings/db.lm2#L12421):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_default_database(input_client)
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

  Источник: [mongoc-client.c:1368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1368) · [mongoc-client.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-186) · [Адаптер LMX: db.lm2:12412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12412)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5de5a4a5d003c75f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_add_user`](../../docs/core_catalog/bindings/db.lm2#L6289)

  mongoc_database_add_user:

  **Результат:** Нет.
  Побочные эффекты: Нет.

  **Форма вызова [`mongoc_database_add_user`](../../docs/core_catalog/bindings/db.lm2#L6289):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_add_user(input_database input_username input_password input_roles input_custom_data input_error)
  ```

  **Реализация C:** [mongoc-database.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-409)

  Источник: [mongoc-database.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-394) · [mongoc-database.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-49) · [Адаптер LMX: db.lm2:6273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6273)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b890b27a047bc83e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_command_simple`](../../docs/core_catalog/bindings/db.lm2#L6554)

  **Форма вызова [`mongoc_database_command_simple`](../../docs/core_catalog/bindings/db.lm2#L6554):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_command_simple(input_database input_command input_read_prefs input_reply input_error)
  ```

  **Реализация C:** [mongoc-database.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-181)

  Источник: [mongoc-database.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-97) · [Адаптер LMX: db.lm2:6536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6536) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: db.lm2:6536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6536)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_af6c2b9fdefc5832).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6480)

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

  **Форма вызова [`mongoc_database_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6480):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_command_with_opts(input_database input_command input_read_prefs input_opts input_reply input_error)
  ```

  **Реализация C:** [mongoc-database.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-278)

  Источник: [mongoc-database.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-89) · [Адаптер LMX: db.lm2:6459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6459) · [mongoc-ping.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fmongoc-ping.c&lang=ru#line-72)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2e8917531b6840d1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_copy`](../../docs/core_catalog/bindings/db.lm2#L12516)

  --------------------------------------------------------------------------

  **Результат:** Копия этой базы данных.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_database_copy`](../../docs/core_catalog/bindings/db.lm2#L12516):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_copy(input_database)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_database_copy --

  Возвращает копию @database, которую необходимо освободить вызовом
  mongoc_database_destroy.

  </details>

  **Реализация C:** [mongoc-database.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-170)

  Источник: [mongoc-database.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-152) · [mongoc-database.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-66) · [Адаптер LMX: db.lm2:12507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12507)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_193af88b3674d7e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_destroy`](../../docs/core_catalog/bindings/db.lm2#L12538)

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

  **Форма вызова [`mongoc_database_destroy`](../../docs/core_catalog/bindings/db.lm2#L12538):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_destroy(input_database)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mongoc_database_destroy --

  Освобождает resources, связанные с @database.

  </details>

  **Реализация C:** [mongoc-database.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-103)

  Источник: [mongoc-database.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-86) · [mongoc-database.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-57) · [Адаптер LMX: db.lm2:12530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12530)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2a3491a3c9cfa3ee).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_drop`](../../docs/core_catalog/bindings/db.lm2#L6358)

  --------------------------------------------------------------------------

  **Результат:** true, если @database был удален.

  Побочные эффекты:

  **Форма вызова [`mongoc_database_drop`](../../docs/core_catalog/bindings/db.lm2#L6358):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_drop(input_database input_error)
  ```

  <a id="worked-capi_f0dd057c68bc239f"></a>
  **Пример на LMX · `mongoc_database_drop`**

  Сохраним ответ `mongoc_database_drop` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := db\document\mongo_c_driver\mongoc_database_drop(database givenError)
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

  Источник: [mongoc-database.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-300) · [mongoc-database.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-104) · [Адаптер LMX: db.lm2:6347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6347)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f0dd057c68bc239f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_drop_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6397)

  **Форма вызова [`mongoc_database_drop_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6397):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_drop_with_opts(input_database input_opts input_error)
  ```

  **Реализация C:** [mongoc-database.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-327)

  Источник: [mongoc-database.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-107) · [Адаптер LMX: db.lm2:6385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6385) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=ru#line-36) · [Адаптер LMX: db.lm2:6385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6385)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b0b0d4851d08390e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_get_name`](../../docs/core_catalog/bindings/db.lm2#L12526)

  **Форма вызова [`mongoc_database_get_name`](../../docs/core_catalog/bindings/db.lm2#L12526):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_get_name(input_database)
  ```

  **Реализация C:** [mongoc-database.c:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-1229)

  Источник: [mongoc-database.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-40) · [Адаптер LMX: db.lm2:12520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12520) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=ru#line-36) · [Адаптер LMX: db.lm2:12520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12520)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_06d5ded3817bb2a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_read_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6496)

  **Форма вызова [`mongoc_database_read_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6496):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_read_command_with_opts(input_database input_command input_read_prefs input_opts input_reply input_error)
  ```

  **Реализация C:** [mongoc-database.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-213)

  Источник: [mongoc-database.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-69) · [Адаптер LMX: db.lm2:6459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6459) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: db.lm2:6459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6459)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8cb4afc48659b70d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_read_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6511)

  **Форма вызова [`mongoc_database_read_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6511):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_read_write_command_with_opts(input_database input_command input_read_prefs input_opts input_reply input_error)
  ```

  **Реализация C:** [mongoc-database.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-255)

  Источник: [mongoc-database.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-81) · [Адаптер LMX: db.lm2:6459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6459) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: db.lm2:6459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6459)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d7c7368204cd5863).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_remove_all_users`](../../docs/core_catalog/bindings/db.lm2#L6366)

  **Форма вызова [`mongoc_database_remove_all_users`](../../docs/core_catalog/bindings/db.lm2#L6366):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_remove_all_users(input_database input_error)
  ```

  **Реализация C:** [mongoc-database.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-376)

  Источник: [mongoc-database.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-46) · [Адаптер LMX: db.lm2:6347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6347) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=ru#line-36) · [Адаптер LMX: db.lm2:6347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6347)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_261b6948e8df8afe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_remove_user`](../../docs/core_catalog/bindings/db.lm2#L6323)

  **Форма вызова [`mongoc_database_remove_user`](../../docs/core_catalog/bindings/db.lm2#L6323):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_remove_user(input_database input_username input_error)
  ```

  **Реализация C:** [mongoc-database.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-356)

  Источник: [mongoc-database.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-43) · [Адаптер LMX: db.lm2:6312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6312) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=ru#line-36) · [Адаптер LMX: db.lm2:6312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6312)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b3850f2da0a99c92).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_watch`](../../docs/core_catalog/bindings/db.lm2#L2002)

  **Форма вызова [`mongoc_database_watch`](../../docs/core_catalog/bindings/db.lm2#L2002):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_watch(input_db input_pipeline input_opts)
  ```

  **Реализация C:** [mongoc-database.c:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-1238)

  Источник: [mongoc-database.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-148) · [Адаптер LMX: db.lm2:1991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1991) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=ru#line-36) · [Адаптер LMX: db.lm2:1991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1991)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_33c9d0179f79e9c7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_database_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6435)

  **Форма вызова [`mongoc_database_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L6435):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_write_command_with_opts(input_database input_command input_opts input_reply input_error)
  ```

  **Реализация C:** [mongoc-database.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.c&lang=ru#line-236)

  Источник: [mongoc-database.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database.h&lang=ru#line-77) · [Адаптер LMX: db.lm2:6418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6418) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: db.lm2:6418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6418)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2f5afc8e46e6e86a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_get_database`](../../docs/core_catalog/bindings/db.lm2#L11732)

  **Форма вызова [`mongoc_uri_get_database`](../../docs/core_catalog/bindings/db.lm2#L11732):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_database(input_uri)
  ```

  **Реализация C:** [mongoc-uri.c:2506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2506)

  Источник: [mongoc-uri.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-120) · [Адаптер LMX: db.lm2:11708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11708) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9ba9ca2ede083cba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_uri_set_database`](../../docs/core_catalog/bindings/db.lm2#L7705)

  **Форма вызова [`mongoc_uri_set_database`](../../docs/core_catalog/bindings/db.lm2#L7705):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_database(input_uri input_database)
  ```

  **Реализация C:** [mongoc-uri.c:2513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-2513)

  Источник: [mongoc-uri.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.h&lang=ru#line-123) · [Адаптер LMX: db.lm2:7697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7697) · [mongoc-uri.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-uri.c&lang=ru#line-49)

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

  Источник: [bson-bcon.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-197) · [Описание LMX: databases_mongo_c_driver.lmx:1017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1017) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Описание LMX: databases_mongo_c_driver.lmx:1017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1017)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7ecf1043a04a5c44).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_append_ctx`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e9b28f4e23744b63)

  **Форма вызова `bcon_append_ctx`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [bson-bcon.c:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=ru#line-945)

  Источник: [bson-bcon.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-199) · [Описание LMX: databases_mongo_c_driver.lmx:1018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1018) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Описание LMX: databases_mongo_c_driver.lmx:1018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1018)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e9b28f4e23744b63).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_append_ctx_init`](../../docs/core_catalog/bindings/db.lm2#L9848)

  **Форма вызова [`bcon_append_ctx_init`](../../docs/core_catalog/bindings/db.lm2#L9848):**

  ```lm2
  db\document\mongo_c_driver\bcon_append_ctx_init(input_ctx)
  ```

  **Реализация C:** [bson-bcon.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=ru#line-970)

  Источник: [bson-bcon.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-203) · [Адаптер LMX: db.lm2:9843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9843)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3166ceee6269c4db).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_append_ctx_va`](../../docs/core_catalog/bindings/db.lm2#L1663)

  Append_ctx_va использует va_list до тех пор, пока не будет найден NULL, добавляя его в bson по мере обнаружения token. Он может получать или возвращать незавершенный object bson через параметр ctx. Он также может работать с серединой va_list и поэтому может быть заключен в другую function с переменным числом аргументов.

  **Форма вызова [`bcon_append_ctx_va`](../../docs/core_catalog/bindings/db.lm2#L1663):**

  ```lm2
  db\document\mongo_c_driver\bcon_append_ctx_va(input_bson input_ctx input_va)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что передача va_list, который не идеально отформатирован для приема BCON, почти наверняка приведет к неопределенному поведению.

  Рабочий процесс опирается на переданный object ctx, который содержит stack object bson, а также метаданные (если встроенный слой является array, и в каком элементе он находится, если да).  Мы выполняем итерацию, генерируя token из va_list, пока не достигнем token END.  Если возникают какие-либо ошибки, мы просто взрываемся (материал var_args уже невероятно уязвим к ошибкам, и у нас нет возможности самоанализа, так что просто не облажайтесь).

  Здесь также есть несколько макросов STACK_*, которые манипулируют ctx, определенными сверху.

  </details>

  **Реализация C:** [bson-bcon.c:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=ru#line-740)

  Источник: [bson-bcon.c:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=ru#line-721) · [bson-bcon.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-201) · [Адаптер LMX: db.lm2:1650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1650)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1275133e15cd605f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_bool`](../../docs/core_catalog/bindings/db.lm2#L9527)

  **Форма вызова [`bcon_ensure_bool`](../../docs/core_catalog/bindings/db.lm2#L9527):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_bool(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:67 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-67) · [Адаптер LMX: db.lm2:9521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9521) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [Адаптер LMX: db.lm2:9521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9521)

  Источник: [bson-bcon.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-67) · [Адаптер LMX: db.lm2:9521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9521)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9335836ba5ef2fc1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_bool_ptr`](../../docs/core_catalog/bindings/db.lm2#L13016)

  **Форма вызова [`bcon_ensure_bool_ptr`](../../docs/core_catalog/bindings/db.lm2#L13016):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_bool_ptr(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:68 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-68) · [Адаптер LMX: db.lm2:13010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13010) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [Адаптер LMX: db.lm2:13010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13010)

  Источник: [bson-bcon.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-68) · [Адаптер LMX: db.lm2:13010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13010)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8b32f2574fce5fa3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_bson_iter_ptr`](../../docs/core_catalog/bindings/db.lm2#L9868)

  **Форма вызова [`bcon_ensure_bson_iter_ptr`](../../docs/core_catalog/bindings/db.lm2#L9868):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_bson_iter_ptr(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:70 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-70) · [Адаптер LMX: db.lm2:9862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9862) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [Адаптер LMX: db.lm2:9862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9862)

  Источник: [bson-bcon.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-70) · [Адаптер LMX: db.lm2:9862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9862) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: db.lm2:9862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9862)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_83f1d34f4106adaf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_bson_ptr`](../../docs/core_catalog/bindings/db.lm2#L9890)

  **Форма вызова [`bcon_ensure_bson_ptr`](../../docs/core_catalog/bindings/db.lm2#L9890):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_bson_ptr(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:53 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-53) · [Адаптер LMX: db.lm2:9884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9884) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [Адаптер LMX: db.lm2:9884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9884)

  Источник: [bson-bcon.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-53) · [Адаптер LMX: db.lm2:9884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9884) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: db.lm2:9884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9884)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f6c214e969092815).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_bson_type`](../../docs/core_catalog/bindings/db.lm2#L1192)

  **Форма вызова [`bcon_ensure_bson_type`](../../docs/core_catalog/bindings/db.lm2#L1192):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_bson_type(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:69 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-69) · [Адаптер LMX: db.lm2:1186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1186) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [Адаптер LMX: db.lm2:1186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1186)

  Источник: [bson-bcon.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-69) · [Адаптер LMX: db.lm2:1186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1186)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9a1a45f368aa7c40).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_const_bson_iter_ptr`](../../docs/core_catalog/bindings/db.lm2#L9912)

  **Форма вызова [`bcon_ensure_const_bson_iter_ptr`](../../docs/core_catalog/bindings/db.lm2#L9912):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_const_bson_iter_ptr(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:71 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-71) · [Адаптер LMX: db.lm2:9906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9906) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [Адаптер LMX: db.lm2:9906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9906)

  Источник: [bson-bcon.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-71) · [Адаптер LMX: db.lm2:9906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9906) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: db.lm2:9906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9906)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8ba80de4dd270c40).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_const_bson_ptr`](../../docs/core_catalog/bindings/db.lm2#L9933)

  **Форма вызова [`bcon_ensure_const_bson_ptr`](../../docs/core_catalog/bindings/db.lm2#L9933):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_const_bson_ptr(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:52 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-52) · [Адаптер LMX: db.lm2:9927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9927) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [Адаптер LMX: db.lm2:9927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9927)

  Источник: [bson-bcon.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-52) · [Адаптер LMX: db.lm2:9927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9927) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: db.lm2:9927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9927)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e3b4d78aedb6967e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_const_char_ptr`](../../docs/core_catalog/bindings/db.lm2#L1215)

  **Форма вызова [`bcon_ensure_const_char_ptr`](../../docs/core_catalog/bindings/db.lm2#L1215):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_const_char_ptr(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:48 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-48) · [Адаптер LMX: db.lm2:1209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1209) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [Адаптер LMX: db.lm2:1209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1209)

  Источник: [bson-bcon.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-48) · [Адаптер LMX: db.lm2:1209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1209)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c199d417c8c57112).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_const_char_ptr_ptr`](../../docs/core_catalog/bindings/db.lm2#L1297)

  **Форма вызова [`bcon_ensure_const_char_ptr_ptr`](../../docs/core_catalog/bindings/db.lm2#L1297):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_const_char_ptr_ptr(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:49 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-49) · [Адаптер LMX: db.lm2:1291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1291) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [Адаптер LMX: db.lm2:1291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1291)

  Источник: [bson-bcon.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-49) · [Адаптер LMX: db.lm2:1291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1291)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_979a1259bb22e72f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_const_decimal128_ptr`](../../docs/core_catalog/bindings/db.lm2#L9901)

  **Форма вызова [`bcon_ensure_const_decimal128_ptr`](../../docs/core_catalog/bindings/db.lm2#L9901):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_const_decimal128_ptr(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:66 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-66) · [Адаптер LMX: db.lm2:9895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9895) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [Адаптер LMX: db.lm2:9895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9895)

  Источник: [bson-bcon.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-66) · [Адаптер LMX: db.lm2:9895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9895) · [bson-types.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-129) · [Адаптер LMX: db.lm2:9895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9895)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bf21ba39aef3fc55).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_const_oid_ptr`](../../docs/core_catalog/bindings/db.lm2#L9922)

  **Форма вызова [`bcon_ensure_const_oid_ptr`](../../docs/core_catalog/bindings/db.lm2#L9922):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_const_oid_ptr(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:60 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-60) · [Адаптер LMX: db.lm2:9917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9917) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [Адаптер LMX: db.lm2:9917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9917)

  Источник: [bson-bcon.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-60) · [Адаптер LMX: db.lm2:9917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9917)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_132ed5c6477efd15).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_const_oid_ptr_ptr`](../../docs/core_catalog/bindings/db.lm2#L13026)

  **Форма вызова [`bcon_ensure_const_oid_ptr_ptr`](../../docs/core_catalog/bindings/db.lm2#L13026):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_const_oid_ptr_ptr(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:61 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-61) · [Адаптер LMX: db.lm2:13021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13021) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [Адаптер LMX: db.lm2:13021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13021)

  Источник: [bson-bcon.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-61) · [Адаптер LMX: db.lm2:13021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13021)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1ff30035e255e1e4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_const_uint8_ptr`](../../docs/core_catalog/bindings/db.lm2#L1308)

  **Форма вызова [`bcon_ensure_const_uint8_ptr`](../../docs/core_catalog/bindings/db.lm2#L1308):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_const_uint8_ptr(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:56 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-56) · [Адаптер LMX: db.lm2:1302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1302) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [Адаптер LMX: db.lm2:1302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1302)

  Источник: [bson-bcon.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-56) · [Адаптер LMX: db.lm2:1302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1302)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a0afdbe2da5ba995).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_const_uint8_ptr_ptr`](../../docs/core_catalog/bindings/db.lm2#L1319)

  **Форма вызова [`bcon_ensure_const_uint8_ptr_ptr`](../../docs/core_catalog/bindings/db.lm2#L1319):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_const_uint8_ptr_ptr(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:57 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-57) · [Адаптер LMX: db.lm2:1313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1313) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [Адаптер LMX: db.lm2:1313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1313)

  Источник: [bson-bcon.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-57) · [Адаптер LMX: db.lm2:1313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1313)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1be354de664ff468).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_double`](../../docs/core_catalog/bindings/db.lm2#L1330)

  **Форма вызова [`bcon_ensure_double`](../../docs/core_catalog/bindings/db.lm2#L1330):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_double(input__t)
  ```

  <a id="worked-capi_5111e71aaf0ced66"></a>
  **Пример на LMX · `bcon_ensure_double`**

  Измерим отклонение результата `bcon_ensure_double` от опорного значения `reference`.

  ```lm2
  double:
      observed := db\document\mongo_c_driver\bcon_ensure_double(_t)
      difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация в заголовке:** [bson-bcon.h:50 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-50) · [Адаптер LMX: db.lm2:1324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1324) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [Адаптер LMX: db.lm2:1324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1324)

  Источник: [bson-bcon.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-50) · [Адаптер LMX: db.lm2:1324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1324)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5111e71aaf0ced66).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_double_ptr`](../../docs/core_catalog/bindings/db.lm2#L12020)

  **Форма вызова [`bcon_ensure_double_ptr`](../../docs/core_catalog/bindings/db.lm2#L12020):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_double_ptr(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:51 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-51) · [Адаптер LMX: db.lm2:12014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12014) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [Адаптер LMX: db.lm2:12014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12014)

  Источник: [bson-bcon.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-51) · [Адаптер LMX: db.lm2:12014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12014)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_10873d84532d3fbf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_int32`](../../docs/core_catalog/bindings/db.lm2#L1398)

  **Форма вызова [`bcon_ensure_int32`](../../docs/core_catalog/bindings/db.lm2#L1398):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_int32(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:62 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-62) · [Адаптер LMX: db.lm2:1392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1392) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [Адаптер LMX: db.lm2:1392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1392)

  Источник: [bson-bcon.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-62) · [Адаптер LMX: db.lm2:1392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1392)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c482c138c50f52e5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_int32_ptr`](../../docs/core_catalog/bindings/db.lm2#L12052)

  **Форма вызова [`bcon_ensure_int32_ptr`](../../docs/core_catalog/bindings/db.lm2#L12052):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_int32_ptr(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:63 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-63) · [Адаптер LMX: db.lm2:12046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12046) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [Адаптер LMX: db.lm2:12046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12046)

  Источник: [bson-bcon.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-63) · [Адаптер LMX: db.lm2:12046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12046)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9ebfa1d3d191dfed).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_int64`](../../docs/core_catalog/bindings/db.lm2#L1409)

  **Форма вызова [`bcon_ensure_int64`](../../docs/core_catalog/bindings/db.lm2#L1409):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_int64(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:64 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-64) · [Адаптер LMX: db.lm2:1403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1403) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [Адаптер LMX: db.lm2:1403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1403)

  Источник: [bson-bcon.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-64) · [Адаптер LMX: db.lm2:1403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1403)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c3e4f37a6b15d5b3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_int64_ptr`](../../docs/core_catalog/bindings/db.lm2#L12063)

  **Форма вызова [`bcon_ensure_int64_ptr`](../../docs/core_catalog/bindings/db.lm2#L12063):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_int64_ptr(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:65 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-65) · [Адаптер LMX: db.lm2:12057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12057) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [Адаптер LMX: db.lm2:12057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12057)

  Источник: [bson-bcon.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-65) · [Адаптер LMX: db.lm2:12057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12057)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1b36825a4a6e8099).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_subtype`](../../docs/core_catalog/bindings/db.lm2#L1157)

  **Форма вызова [`bcon_ensure_subtype`](../../docs/core_catalog/bindings/db.lm2#L1157):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_subtype(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:54 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-54) · [Адаптер LMX: db.lm2:1151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1151) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [Адаптер LMX: db.lm2:1151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1151)

  Источник: [bson-bcon.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-54) · [Адаптер LMX: db.lm2:1151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1151)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b0a4fb6aeee82da1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_subtype_ptr`](../../docs/core_catalog/bindings/db.lm2#L9879)

  **Форма вызова [`bcon_ensure_subtype_ptr`](../../docs/core_catalog/bindings/db.lm2#L9879):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_subtype_ptr(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:55 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-55) · [Адаптер LMX: db.lm2:9873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9873) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [Адаптер LMX: db.lm2:9873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9873)

  Источник: [bson-bcon.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-55) · [Адаптер LMX: db.lm2:9873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9873)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_16849c8d49f5a064).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_uint32`](../../docs/core_catalog/bindings/db.lm2#L13144)

  **Форма вызова [`bcon_ensure_uint32`](../../docs/core_catalog/bindings/db.lm2#L13144):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_uint32(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:58 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-58) · [Адаптер LMX: db.lm2:13138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13138) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [Адаптер LMX: db.lm2:13138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13138)

  Источник: [bson-bcon.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-58) · [Адаптер LMX: db.lm2:13138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13138)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_638398ceee5e1d52).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_ensure_uint32_ptr`](../../docs/core_catalog/bindings/db.lm2#L13037)

  **Форма вызова [`bcon_ensure_uint32_ptr`](../../docs/core_catalog/bindings/db.lm2#L13037):**

  ```lm2
  db\document\mongo_c_driver\bcon_ensure_uint32_ptr(input__t)
  ```

  **Реализация в заголовке:** [bson-bcon.h:59 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-59) · [Адаптер LMX: db.lm2:13031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13031) · [тело макроса: bson-bcon.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-38) · [Адаптер LMX: db.lm2:13031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13031)

  Источник: [bson-bcon.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-59) · [Адаптер LMX: db.lm2:13031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13031)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_970cbae537939559).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_extract`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_6f3c47706d0bf320)

  **Форма вызова `bcon_extract`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [bson-bcon.c:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=ru#line-910)

  Источник: [bson-bcon.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-215) · [Описание LMX: databases_mongo_c_driver.lmx:1045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1045) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Описание LMX: databases_mongo_c_driver.lmx:1045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1045)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6f3c47706d0bf320).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_extract_ctx`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_ac7180dff8ede5ab)

  **Форма вызова `bcon_extract_ctx`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [bson-bcon.c:958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=ru#line-958)

  Источник: [bson-bcon.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-209) · [Описание LMX: databases_mongo_c_driver.lmx:1046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1046) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Описание LMX: databases_mongo_c_driver.lmx:1046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1046)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ac7180dff8ede5ab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_extract_ctx_init`](../../docs/core_catalog/bindings/db.lm2#L9857)

  **Форма вызова [`bcon_extract_ctx_init`](../../docs/core_catalog/bindings/db.lm2#L9857):**

  ```lm2
  db\document\mongo_c_driver\bcon_extract_ctx_init(input_ctx)
  ```

  **Реализация C:** [bson-bcon.c:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=ru#line-903)

  Источник: [bson-bcon.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-206) · [Адаптер LMX: db.lm2:9853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9853)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3caad6a9bd8aaaa5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_extract_ctx_va`](../../docs/core_catalog/bindings/db.lm2#L1681)

  extract_ctx_va использует va_list до тех пор, пока не будет найден NULL, извлекая значения по мере обнаружения token. Он может получать или возвращать незавершенный object bson через параметр ctx. Он также может работать с серединой va_list и поэтому может быть заключен в другую function с переменным числом аргументов.

  **Форма вызова [`bcon_extract_ctx_va`](../../docs/core_catalog/bindings/db.lm2#L1681):**

  ```lm2
  db\document\mongo_c_driver\bcon_extract_ctx_va(input_bson input_ctx input_ap)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что передача va_list, который не идеально отформатирован для приема BCON, почти наверняка приведет к неопределенному поведению.

  Рабочий процесс опирается на переданный object ctx, который содержит stack object-iterator, а также метаданные (если встроенный слой является array, и на каком элементе он находится, если да).  Мы выполняем итерацию, генерируя token из va_list, пока не достигнем token END.  Если возникают какие-либо ошибки, мы просто взрываемся (материал var_args уже невероятно уязвим к ошибкам, и у нас нет возможности самоанализа, так что просто не облажайтесь).

  Здесь также есть несколько макросов STACK_*, которые манипулируют ctx, определенными сверху.

  function возвращает true, если все token удалось успешно сопоставить, в противном случае — false.

  </details>

  **Реализация C:** [bson-bcon.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=ru#line-826)

  Источник: [bson-bcon.c:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=ru#line-804) · [bson-bcon.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-212) · [Адаптер LMX: db.lm2:1668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1668)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_40a1080a9434d99e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_extract_va`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_44605e1b2053e5b7)

  **Форма вызова `bcon_extract_va`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [bson-bcon.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-218) · [Описание LMX: databases_mongo_c_driver.lmx:1049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1049) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Описание LMX: databases_mongo_c_driver.lmx:1049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1049)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_44605e1b2053e5b7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\bcon_new`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5705ab69213b10d3)

  **Форма вызова `bcon_new`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [bson-bcon.c:978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=ru#line-978)

  Источник: [bson-bcon.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-221) · [Описание LMX: databases_mongo_c_driver.lmx:1050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1050)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5705ab69213b10d3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_optional_set_value`](../../docs/core_catalog/bindings/db.lm2#L7115)

  **Форма вызова [`mongoc_optional_set_value`](../../docs/core_catalog/bindings/db.lm2#L7115):**

  ```lm2
  db\document\mongo_c_driver\mongoc_optional_set_value(input_opt input_val)
  ```

  **Реализация C:** [mongoc-optional.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-optional.c&lang=ru#line-41)

  Источник: [mongoc-optional.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-optional.h&lang=ru#line-43) · [Адаптер LMX: db.lm2:7109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7109)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6c250905ece8cdd4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_optional_value`](../../docs/core_catalog/bindings/db.lm2#L11336)

  **Форма вызова [`mongoc_optional_value`](../../docs/core_catalog/bindings/db.lm2#L11336):**

  ```lm2
  db\document\mongo_c_driver\mongoc_optional_value(input_opt)
  ```

  **Реализация C:** [mongoc-optional.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-optional.c&lang=ru#line-34)

  Источник: [mongoc-optional.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-optional.h&lang=ru#line-40) · [Адаптер LMX: db.lm2:11324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11324)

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

- [`db\document\mcd_rpc_op_get_more_get_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L10191)

  Получите field OP_GET_MORE cursorID .

  **Форма вызова [`mcd_rpc_op_get_more_get_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L10191):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_get_more_get_cursor_id(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_GET_MORE.

  </details>

  **Реализация C:** [mcd-rpc.c:2370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2370)

  Источник: [mcd-rpc.h:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-654) · [Адаптер LMX: db.lm2:10185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10185) · [mcd-rpc.h:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-658) · [Адаптер LMX: db.lm2:10185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10185)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9cbd518207d35b47).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:658 (mongo_c_driver: mcd_rpc_op_get_more_get_cursor_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-658) · [Адаптер LMX: db.lm2:10185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10185)

- [`db\document\mcd_rpc_op_get_more_set_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L2854)

  Установите field OP_GET_MORE cursorID .

  **Форма вызова [`mcd_rpc_op_get_more_set_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L2854):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_get_more_set_cursor_id(input_rpc input_cursor_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_GET_MORE.

  </details>

  **Реализация C:** [mcd-rpc.c:2402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2402)

  Источник: [mcd-rpc.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-672) · [Адаптер LMX: db.lm2:2846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2846) · [mcd-rpc.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-676) · [Адаптер LMX: db.lm2:2846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2846)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a321ea5b5b5d640c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:676 (mongo_c_driver: mcd_rpc_op_get_more_set_cursor_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-676) · [Адаптер LMX: db.lm2:2846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2846)

- [`db\document\mcd_rpc_op_kill_cursors_get_cursor_ids`](../../docs/core_catalog/bindings/db.lm2#L10013)

  Получите field OP_KILL_CURSORS cursorIDs .

  **Форма вызова [`mcd_rpc_op_kill_cursors_get_cursor_ids`](../../docs/core_catalog/bindings/db.lm2#L10013):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_kill_cursors_get_cursor_ids(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает `NULL`, если field OP_KILL_CURSORS numberOfCursorIDs  равно 0.

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_KILL_CURSORS.

  </details>

  **Реализация C:** [mcd-rpc.c:2478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2478)

  Источник: [mcd-rpc.h:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-722) · [Адаптер LMX: db.lm2:10007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10007) · [mcd-rpc.h:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-728) · [Адаптер LMX: db.lm2:10007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10007)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a375380e90aa0669).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:728 (mongo_c_driver: mcd_rpc_op_kill_cursors_get_cursor_ids)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-728) · [Адаптер LMX: db.lm2:10007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10007)

- [`db\document\mcd_rpc_op_kill_cursors_get_number_of_cursor_ids`](../../docs/core_catalog/bindings/db.lm2#L10139)

  Получите field OP_KILL_CURSORS numberOfCursorIDs .

  **Форма вызова [`mcd_rpc_op_kill_cursors_get_number_of_cursor_ids`](../../docs/core_catalog/bindings/db.lm2#L10139):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_kill_cursors_get_number_of_cursor_ids(input_rpc)
  ```

  <a id="worked-capi_bdcaaefc777d41ad"></a>
  **Пример на LMX · `mcd_rpc_op_kill_cursors_get_number_of_cursor_ids`**

  Сравним результат `mcd_rpc_op_kill_cursors_get_number_of_cursor_ids` с порогом 16, включая саму границу.

  ```lm2
  int32_t: measured := db\document\mongo_c_driver\mcd_rpc_op_kill_cursors_get_number_of_cursor_ids(rpc)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_KILL_CURSORS.

  </details>

  **Реализация C:** [mcd-rpc.c:2470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2470)

  Источник: [mcd-rpc.h:716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-716) · [Адаптер LMX: db.lm2:10079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10079) · [mcd-rpc.h:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-720) · [Адаптер LMX: db.lm2:10079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10079)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bdcaaefc777d41ad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:720 (mongo_c_driver: mcd_rpc_op_kill_cursors_get_number_of_cursor_ids)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-720) · [Адаптер LMX: db.lm2:10079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10079)

- [`db\document\mcd_rpc_op_kill_cursors_set_cursor_ids`](../../docs/core_catalog/bindings/db.lm2#L2545)

  Установите field OP_KILL_CURSORS cursorIDs .

  **Форма вызова [`mcd_rpc_op_kill_cursors_set_cursor_ids`](../../docs/core_catalog/bindings/db.lm2#L2545):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_kill_cursors_set_cursor_ids(input_rpc input_cursor_ids input_number_of_cursor_ids)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_KILL_CURSORS.

  </details>

  **Реализация C:** [mcd-rpc.c:2486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2486)

  Источник: [mcd-rpc.h:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-730) · [Адаптер LMX: db.lm2:2534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2534) · [mcd-rpc.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-734) · [Адаптер LMX: db.lm2:2534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2534)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e42d83d5e2d2a29f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:734 (mongo_c_driver: mcd_rpc_op_kill_cursors_set_cursor_ids)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-734) · [Адаптер LMX: db.lm2:2534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2534)

- [`db\document\mcd_rpc_op_reply_get_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L10197)

  Получите field OP_REPLY cursorID .

  **Форма вызова [`mcd_rpc_op_reply_get_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L10197):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_reply_get_cursor_id(input_rpc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_REPLY.

  </details>

  **Реализация C:** [mcd-rpc.c:2018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2018)

  Источник: [mcd-rpc.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-402) · [Адаптер LMX: db.lm2:10185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10185) · [mcd-rpc.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-406) · [Адаптер LMX: db.lm2:10185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10185)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_73c2f14ed675c859).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:406 (mongo_c_driver: mcd_rpc_op_reply_get_cursor_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-406) · [Адаптер LMX: db.lm2:10185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-10185)

- [`db\document\mcd_rpc_op_reply_set_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L2861)

  Установите field OP_REPLY cursorID .

  **Форма вызова [`mcd_rpc_op_reply_set_cursor_id`](../../docs/core_catalog/bindings/db.lm2#L2861):**

  ```lm2
  db\document\mongo_c_driver\mcd_rpc_op_reply_set_cursor_id(input_rpc input_cursor_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field msgHeader.opCode  должно быть равно MONGOC_OP_CODE_REPLY.

  </details>

  **Реализация C:** [mcd-rpc.c:2066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.c&lang=ru#line-2066)

  Источник: [mcd-rpc.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-442) · [Адаптер LMX: db.lm2:2846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2846) · [mcd-rpc.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-446) · [Адаптер LMX: db.lm2:2846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2846)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_933a3a354ba745df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: mcd-rpc.h:446 (mongo_c_driver: mcd_rpc_op_reply_set_cursor_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmcd-rpc.h&lang=ru#line-446) · [Адаптер LMX: db.lm2:2846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2846)

- [`db\document\mongoc_change_stream_destroy`](../../docs/core_catalog/bindings/db.lm2#L12249)

  **Форма вызова [`mongoc_change_stream_destroy`](../../docs/core_catalog/bindings/db.lm2#L12249):**

  ```lm2
  db\document\mongo_c_driver\mongoc_change_stream_destroy(input_arg1)
  ```

  **Реализация C:** [mongoc-change-stream.c:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.c&lang=ru#line-614)

  Источник: [mongoc-change-stream.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.h&lang=ru#line-31) · [Адаптер LMX: db.lm2:12244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12244) · [mongoc-change-stream.c:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.c&lang=ru#line-614)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1a6da18ef846a197).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_change_stream_get_resume_token`](../../docs/core_catalog/bindings/db.lm2#L12240)

  **Форма вызова [`mongoc_change_stream_get_resume_token`](../../docs/core_catalog/bindings/db.lm2#L12240):**

  ```lm2
  db\document\mongo_c_driver\mongoc_change_stream_get_resume_token(input_arg1)
  ```

  **Реализация C:** [mongoc-change-stream.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.c&lang=ru#line-463)

  Источник: [mongoc-change-stream.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.h&lang=ru#line-34) · [Адаптер LMX: db.lm2:12234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12234) · [mongoc-change-stream.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.c&lang=ru#line-463)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2cf8f4211888c65e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_change_stream_next`](../../docs/core_catalog/bindings/db.lm2#L4064)

  **Форма вызова [`mongoc_change_stream_next`](../../docs/core_catalog/bindings/db.lm2#L4064):**

  ```lm2
  db\document\mongo_c_driver\mongoc_change_stream_next(input_arg1 input_arg2)
  ```

  **Реализация C:** [mongoc-change-stream.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.c&lang=ru#line-474)

  Источник: [mongoc-change-stream.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.h&lang=ru#line-37) · [Адаптер LMX: db.lm2:4055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-4055) · [mongoc-change-stream.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-change-stream.c&lang=ru#line-474)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_500b74764a9d0fec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_clone`](../../docs/core_catalog/bindings/db.lm2#L11146)

  **Форма вызова [`mongoc_cursor_clone`](../../docs/core_catalog/bindings/db.lm2#L11146):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_clone(input_cursor)
  ```

  **Реализация C:** [mongoc-cursor.c:1210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1210)

  Источник: [mongoc-cursor.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-38) · [Адаптер LMX: db.lm2:11140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11140) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=ru#line-116) · [Адаптер LMX: db.lm2:11140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11140)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ae917c5e04f92232).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_current`](../../docs/core_catalog/bindings/db.lm2#L11136)

  **Форма вызова [`mongoc_cursor_current`](../../docs/core_catalog/bindings/db.lm2#L11136):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_current(input_cursor)
  ```

  **Реализация C:** [mongoc-cursor.c:1258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1258)

  Источник: [mongoc-cursor.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-59) · [Адаптер LMX: db.lm2:11130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11130) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=ru#line-116) · [Адаптер LMX: db.lm2:11130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11130)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1aff4b24371f71c2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_destroy`](../../docs/core_catalog/bindings/db.lm2#L12502)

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

  **Форма вызова [`mongoc_cursor_destroy`](../../docs/core_catalog/bindings/db.lm2#L12502):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_destroy(input_cursor)
  ```

  **Реализация C:** [mongoc-cursor.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-585)

  Источник: [mongoc-cursor.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-41) · [Адаптер LMX: db.lm2:12497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12497) · [example-client.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fexample-client.c&lang=ru#line-69)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7dc1af70a8fa6e64).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_get_batch_size`](../../docs/core_catalog/bindings/db.lm2#L11156)

  **Форма вызова [`mongoc_cursor_get_batch_size`](../../docs/core_catalog/bindings/db.lm2#L11156):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_get_batch_size(input_cursor)
  ```

  **Реализация C:** [mongoc-cursor.c:1297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1297)

  Источник: [mongoc-cursor.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-65) · [Адаптер LMX: db.lm2:11150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11150) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=ru#line-116) · [Адаптер LMX: db.lm2:11150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11150)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a505cb0398891797).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_get_hint`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c61fab15c8dff43d)

  **Форма вызова `mongoc_cursor_get_hint`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  Источник: [mongoc-cursor.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-82) · [Описание LMX: databases_mongo_c_driver.lmx:2053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-2053) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=ru#line-116) · [Описание LMX: databases_mongo_c_driver.lmx:2053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-2053)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c61fab15c8dff43d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_get_host`](../../docs/core_catalog/bindings/db.lm2#L6205)

  **Форма вызова [`mongoc_cursor_get_host`](../../docs/core_catalog/bindings/db.lm2#L6205):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_get_host(input_cursor input_host)
  ```

  **Реализация C:** [mongoc-cursor.c:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1183)

  Источник: [mongoc-cursor.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-56) · [Адаптер LMX: db.lm2:6198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6198) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=ru#line-116) · [Адаптер LMX: db.lm2:6198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6198)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7c1bfcb4f2cfeeb1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_get_id`](../../docs/core_catalog/bindings/db.lm2#L11120)

  **Форма вызова [`mongoc_cursor_get_id`](../../docs/core_catalog/bindings/db.lm2#L11120):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_get_id(input_cursor)
  ```

  **Реализация C:** [mongoc-cursor.c:1373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1373)

  Источник: [mongoc-cursor.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-88) · [Адаптер LMX: db.lm2:11114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11114) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=ru#line-116) · [Адаптер LMX: db.lm2:11114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11114)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_981992d8ec1cb0f0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_get_limit`](../../docs/core_catalog/bindings/db.lm2#L11126)

  **Форма вызова [`mongoc_cursor_get_limit`](../../docs/core_catalog/bindings/db.lm2#L11126):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_get_limit(input_cursor)
  ```

  **Реализация C:** [mongoc-cursor.c:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1324)

  Источник: [mongoc-cursor.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-71) · [Адаптер LMX: db.lm2:11114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11114) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=ru#line-116) · [Адаптер LMX: db.lm2:11114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11114)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ca5df3b7161f09be).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_get_max_await_time_ms`](../../docs/core_catalog/bindings/db.lm2#L11162)

  **Форма вызова [`mongoc_cursor_get_max_await_time_ms`](../../docs/core_catalog/bindings/db.lm2#L11162):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_get_max_await_time_ms(input_cursor)
  ```

  **Реализация C:** [mongoc-cursor.c:1393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1393)

  Источник: [mongoc-cursor.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-94) · [Адаптер LMX: db.lm2:11150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11150) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=ru#line-116) · [Адаптер LMX: db.lm2:11150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11150)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0be2c81fc54d5c28).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L11168)

  **Форма вызова [`mongoc_cursor_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L11168):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_get_server_id(input_cursor)
  ```

  **Реализация C:** [mongoc-cursor.c:1364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1364)

  Источник: [mongoc-cursor.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-85) · [Адаптер LMX: db.lm2:11150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11150) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=ru#line-116) · [Адаптер LMX: db.lm2:11150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11150)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_adda518f6eff2a32).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_more`](../../docs/core_catalog/bindings/db.lm2#L12493)

  **Форма вызова [`mongoc_cursor_more`](../../docs/core_catalog/bindings/db.lm2#L12493):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_more(input_cursor)
  ```

  **Реализация C:** [mongoc-cursor.c:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1168)

  Источник: [mongoc-cursor.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-44) · [Адаптер LMX: db.lm2:12487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12487) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=ru#line-116) · [Адаптер LMX: db.lm2:12487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12487)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_49392133d438422f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_new_from_command_reply_with_opts`](../../docs/core_catalog/bindings/db.lm2#L8010)

  **Форма вызова [`mongoc_cursor_new_from_command_reply_with_opts`](../../docs/core_catalog/bindings/db.lm2#L8010):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_new_from_command_reply_with_opts(input_client input_reply input_opts)
  ```

  **Реализация C:** [mongoc-cursor.c:1408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1408)

  Источник: [mongoc-cursor.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-97) · [Адаптер LMX: db.lm2:7998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7998) · [mongoc-client-private.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client-private.h&lang=ru#line-101) · [Адаптер LMX: db.lm2:7998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7998)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9cdad3175dde782e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_next`](../../docs/core_catalog/bindings/db.lm2#L6219)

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

  **Форма вызова [`mongoc_cursor_next`](../../docs/core_catalog/bindings/db.lm2#L6219):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_next(input_cursor input_bson)
  ```

  **Реализация C:** [mongoc-cursor.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1080)

  Источник: [mongoc-cursor.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-47) · [Адаптер LMX: db.lm2:6210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6210) · [example-client.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fexample-client.c&lang=ru#line-57)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a57a185d111ebbbc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_set_batch_size`](../../docs/core_catalog/bindings/db.lm2#L6231)

  **Форма вызова [`mongoc_cursor_set_batch_size`](../../docs/core_catalog/bindings/db.lm2#L6231):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_set_batch_size(input_cursor input_batch_size)
  ```

  **Реализация C:** [mongoc-cursor.c:1267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1267)

  Источник: [mongoc-cursor.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-62) · [Адаптер LMX: db.lm2:6224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6224) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=ru#line-116) · [Адаптер LMX: db.lm2:6224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6224)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fdaebfc2ff2c9d99).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_set_hint`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_2b3a0ea05905e46c)

  **Форма вызова `mongoc_cursor_set_hint`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  Источник: [mongoc-cursor.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-75) · [Описание LMX: databases_mongo_c_driver.lmx:2063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-2063) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=ru#line-116) · [Описание LMX: databases_mongo_c_driver.lmx:2063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-2063)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2b3a0ea05905e46c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_set_limit`](../../docs/core_catalog/bindings/db.lm2#L6162)

  **Форма вызова [`mongoc_cursor_set_limit`](../../docs/core_catalog/bindings/db.lm2#L6162):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_set_limit(input_cursor input_limit)
  ```

  **Реализация C:** [mongoc-cursor.c:1306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1306)

  Источник: [mongoc-cursor.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-68) · [Адаптер LMX: db.lm2:6154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6154) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=ru#line-116) · [Адаптер LMX: db.lm2:6154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6154)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_469220f7448f310e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_set_max_await_time_ms`](../../docs/core_catalog/bindings/db.lm2#L6243)

  **Форма вызова [`mongoc_cursor_set_max_await_time_ms`](../../docs/core_catalog/bindings/db.lm2#L6243):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_set_max_await_time_ms(input_cursor input_max_await_time_ms)
  ```

  **Реализация C:** [mongoc-cursor.c:1382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1382)

  Источник: [mongoc-cursor.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-91) · [Адаптер LMX: db.lm2:6235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6235) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=ru#line-116) · [Адаптер LMX: db.lm2:6235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6235)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_34b79c3fdea1850e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Курсор (базы данных)](https://ru.wikipedia.org/wiki/%D0%9A%D1%83%D1%80%D1%81%D0%BE%D1%80_%28%D0%B1%D0%B0%D0%B7%D1%8B_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cursor_set_server_id`](../../docs/core_catalog/bindings/db.lm2#L6255)

  **Форма вызова [`mongoc_cursor_set_server_id`](../../docs/core_catalog/bindings/db.lm2#L6255):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cursor_set_server_id(input_cursor input_server_id)
  ```

  **Реализация C:** [mongoc-cursor.c:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.c&lang=ru#line-1343)

  Источник: [mongoc-cursor.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor.h&lang=ru#line-78) · [Адаптер LMX: db.lm2:6247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6247) · [mongoc-cursor-private.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-cursor-private.h&lang=ru#line-116) · [Адаптер LMX: db.lm2:6247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6247)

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

- [`db\document\mongoc_client_get_gridfs`](../../docs/core_catalog/bindings/db.lm2#L5045)

  --------------------------------------------------------------------------

  **Результат:** Недавно выделенный mongoc_gridfs_t, который следует освободить с помощью mongoc_gridfs_destroy().

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_client_get_gridfs`](../../docs/core_catalog/bindings/db.lm2#L5045):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_gridfs(input_client input_db input_prefix input_error)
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

  Источник: [mongoc-client.c:1441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.c&lang=ru#line-1441) · [mongoc-client.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-client.h&lang=ru#line-189) · [Адаптер LMX: db.lm2:5030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-5030)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7222ee84bb09a0bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_bucket_abort_upload`](../../docs/core_catalog/bindings/db.lm2#L12899)

  **Форма вызова [`mongoc_gridfs_bucket_abort_upload`](../../docs/core_catalog/bindings/db.lm2#L12899):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_bucket_abort_upload(input_stream)
  ```

  **Реализация C:** [mongoc-gridfs-bucket.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=ru#line-537)

  Источник: [mongoc-gridfs-bucket.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.h&lang=ru#line-93) · [Адаптер LMX: db.lm2:12894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12894)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f9240bcd11752087).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_bucket_delete_by_id`](../../docs/core_catalog/bindings/db.lm2#L6805)

  **Форма вызова [`mongoc_gridfs_bucket_delete_by_id`](../../docs/core_catalog/bindings/db.lm2#L6805):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_bucket_delete_by_id(input_bucket input_file_id input_error)
  ```

  **Реализация C:** [mongoc-gridfs-bucket.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=ru#line-445)

  Источник: [mongoc-gridfs-bucket.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.h&lang=ru#line-80) · [Адаптер LMX: db.lm2:6794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6794) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [Адаптер LMX: db.lm2:6794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6794)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_074f7f2fa914db63).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_bucket_destroy`](../../docs/core_catalog/bindings/db.lm2#L12558)

  **Форма вызова [`mongoc_gridfs_bucket_destroy`](../../docs/core_catalog/bindings/db.lm2#L12558):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_bucket_destroy(input_bucket)
  ```

  **Реализация C:** [mongoc-gridfs-bucket.c:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=ru#line-526)

  Источник: [mongoc-gridfs-bucket.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.h&lang=ru#line-90) · [Адаптер LMX: db.lm2:12554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12554)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b1af96c26e84e076).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_bucket_download_to_stream`](../../docs/core_catalog/bindings/db.lm2#L6838)

  **Форма вызова [`mongoc_gridfs_bucket_download_to_stream`](../../docs/core_catalog/bindings/db.lm2#L6838):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_bucket_download_to_stream(input_bucket input_file_id input_destination input_error)
  ```

  **Реализация C:** [mongoc-gridfs-bucket.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=ru#line-409)

  Источник: [mongoc-gridfs-bucket.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.h&lang=ru#line-74) · [Адаптер LMX: db.lm2:6825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6825) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [Адаптер LMX: db.lm2:6825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6825)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4543e49d1f3b8355).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_bucket_find`](../../docs/core_catalog/bindings/db.lm2#L6745)

  **Форма вызова [`mongoc_gridfs_bucket_find`](../../docs/core_catalog/bindings/db.lm2#L6745):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_bucket_find(input_bucket input_filter input_opts)
  ```

  **Реализация C:** [mongoc-gridfs-bucket.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=ru#line-487)

  Источник: [mongoc-gridfs-bucket.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.h&lang=ru#line-83) · [Адаптер LMX: db.lm2:6735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6735) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: db.lm2:6735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6735)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_721940f1fe5c15ad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_bucket_new`](../../docs/core_catalog/bindings/db.lm2#L6531)

  **Форма вызова [`mongoc_gridfs_bucket_new`](../../docs/core_catalog/bindings/db.lm2#L6531):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_bucket_new(input_db input_opts input_read_prefs input_error)
  ```

  **Реализация C:** [mongoc-gridfs-bucket.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=ru#line-84)

  Источник: [mongoc-gridfs-bucket.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.h&lang=ru#line-33) · [Адаптер LMX: db.lm2:6516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6516) · [mongoc-database-private.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-database-private.h&lang=ru#line-36) · [Адаптер LMX: db.lm2:6516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6516)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7271c869d508151d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_bucket_open_download_stream`](../../docs/core_catalog/bindings/db.lm2#L6820)

  **Форма вызова [`mongoc_gridfs_bucket_open_download_stream`](../../docs/core_catalog/bindings/db.lm2#L6820):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_bucket_open_download_stream(input_bucket input_file_id input_error)
  ```

  **Реализация C:** [mongoc-gridfs-bucket.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=ru#line-334)

  Источник: [mongoc-gridfs-bucket.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.h&lang=ru#line-69) · [Адаптер LMX: db.lm2:6809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6809) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [Адаптер LMX: db.lm2:6809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6809)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cfa2f9d0eca53938).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_bucket_open_upload_stream`](../../docs/core_catalog/bindings/db.lm2#L6707)

  **Форма вызова [`mongoc_gridfs_bucket_open_upload_stream`](../../docs/core_catalog/bindings/db.lm2#L6707):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_bucket_open_upload_stream(input_bucket input_filename input_opts input_file_id input_error)
  ```

  **Реализация C:** [mongoc-gridfs-bucket.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=ru#line-210)

  Источник: [mongoc-gridfs-bucket.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.h&lang=ru#line-39) · [Адаптер LMX: db.lm2:6691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6691) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [Адаптер LMX: db.lm2:6691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6691)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4469e4cb939ea5cc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_bucket_open_upload_stream_with_id`](../../docs/core_catalog/bindings/db.lm2#L6766)

  **Форма вызова [`mongoc_gridfs_bucket_open_upload_stream_with_id`](../../docs/core_catalog/bindings/db.lm2#L6766):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_bucket_open_upload_stream_with_id(input_bucket input_file_id input_filename input_opts input_error)
  ```

  **Реализация C:** [mongoc-gridfs-bucket.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=ru#line-163)

  Источник: [mongoc-gridfs-bucket.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.h&lang=ru#line-46) · [Адаптер LMX: db.lm2:6750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6750) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [Адаптер LMX: db.lm2:6750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6750)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d367139cff878870).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_bucket_upload_from_stream`](../../docs/core_catalog/bindings/db.lm2#L6730)

  **Форма вызова [`mongoc_gridfs_bucket_upload_from_stream`](../../docs/core_catalog/bindings/db.lm2#L6730):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_bucket_upload_from_stream(input_bucket input_filename input_source input_opts input_file_id input_error)
  ```

  **Реализация C:** [mongoc-gridfs-bucket.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=ru#line-299)

  Источник: [mongoc-gridfs-bucket.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.h&lang=ru#line-53) · [Адаптер LMX: db.lm2:6712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6712) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [Адаптер LMX: db.lm2:6712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6712)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8cd1d44264c05f13).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_bucket_upload_from_stream_with_id`](../../docs/core_catalog/bindings/db.lm2#L6789)

  **Форма вызова [`mongoc_gridfs_bucket_upload_from_stream_with_id`](../../docs/core_catalog/bindings/db.lm2#L6789):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_bucket_upload_from_stream_with_id(input_bucket input_file_id input_filename input_source input_opts input_error)
  ```

  **Реализация C:** [mongoc-gridfs-bucket.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.c&lang=ru#line-242)

  Источник: [mongoc-gridfs-bucket.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-bucket.h&lang=ru#line-61) · [Адаптер LMX: db.lm2:6771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6771) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [Адаптер LMX: db.lm2:6771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6771)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b321167ad91f818c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_create_file`](../../docs/core_catalog/bindings/db.lm2#L7076)

  создать пустой файл Gridfs

  **Форма вызова [`mongoc_gridfs_create_file`](../../docs/core_catalog/bindings/db.lm2#L7076):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_create_file(input_gridfs input_opt)
  ```

  **Реализация C:** [mongoc-gridfs.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-297)

  Источник: [mongoc-gridfs.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-295) · [mongoc-gridfs.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.h&lang=ru#line-41) · [Адаптер LMX: db.lm2:7067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7067)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_91a8c83dfb280e14).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_create_file_from_stream`](../../docs/core_catalog/bindings/db.lm2#L7092)

  создать файл Gridfs из stream

  **Форма вызова [`mongoc_gridfs_create_file_from_stream`](../../docs/core_catalog/bindings/db.lm2#L7092):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_create_file_from_stream(input_gridfs input_stream input_opt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  stream полностью используется при создании файла

  </details>

  **Реализация C:** [mongoc-gridfs.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-245)

  Источник: [mongoc-gridfs.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-240) · [mongoc-gridfs.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.h&lang=ru#line-37) · [Адаптер LMX: db.lm2:7081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7081)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_320b9d92fb824ce3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_destroy`](../../docs/core_catalog/bindings/db.lm2#L12684)

  **Форма вызова [`mongoc_gridfs_destroy`](../../docs/core_catalog/bindings/db.lm2#L12684):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_destroy(input_gridfs)
  ```

  **Реализация C:** [mongoc-gridfs.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-162)

  Источник: [mongoc-gridfs.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.h&lang=ru#line-59) · [Адаптер LMX: db.lm2:12680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12680)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_083960b873e908e7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_drop`](../../docs/core_catalog/bindings/db.lm2#L7027)

  **Форма вызова [`mongoc_gridfs_drop`](../../docs/core_catalog/bindings/db.lm2#L7027):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_drop(input_gridfs input_error)
  ```

  **Реализация C:** [mongoc-gridfs.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-141)

  Источник: [mongoc-gridfs.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.h&lang=ru#line-56) · [Адаптер LMX: db.lm2:7019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7019) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [Адаптер LMX: db.lm2:7019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7019)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_dde95060a4c760a2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_destroy`](../../docs/core_catalog/bindings/db.lm2#L12660)

  **Форма вызова [`mongoc_gridfs_file_destroy`](../../docs/core_catalog/bindings/db.lm2#L12660):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_destroy(input_file)
  ```

  **Реализация C:** [mongoc-gridfs-file.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-371)

  Источник: [mongoc-gridfs-file.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-89) · [Адаптер LMX: db.lm2:12656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12656)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a8890d316e962de4).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_get_aliases`](../../docs/core_catalog/bindings/db.lm2#L12638)

  **Форма вызова [`mongoc_gridfs_file_get_aliases`](../../docs/core_catalog/bindings/db.lm2#L12638):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_get_aliases(input_file)
  ```

  **Реализация через макрос:** [mongoc-gridfs-file.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-105) · [тело макроса: mongoc-gridfs-file.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-82)

  Источник: [mongoc-gridfs-file.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-56) · [Адаптер LMX: db.lm2:12633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12633)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5459f896d947df57).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_get_chunk_size`](../../docs/core_catalog/bindings/db.lm2#L12605)

  **Форма вызова [`mongoc_gridfs_file_get_chunk_size`](../../docs/core_catalog/bindings/db.lm2#L12605):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_get_chunk_size(input_file)
  ```

  **Реализация C:** [mongoc-gridfs-file.c:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-1104)

  Источник: [mongoc-gridfs-file.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-66) · [Адаптер LMX: db.lm2:12600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12600)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2a60a3189ee30421).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_get_content_type`](../../docs/core_catalog/bindings/db.lm2#L12586)

  **Форма вызова [`mongoc_gridfs_file_get_content_type`](../../docs/core_catalog/bindings/db.lm2#L12586):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_get_content_type(input_file)
  ```

  **Реализация через макрос:** [mongoc-gridfs-file.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-104) · [тело макроса: mongoc-gridfs-file.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-68)

  Источник: [mongoc-gridfs-file.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-55) · [Адаптер LMX: db.lm2:12581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12581)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e3d8c5f8d24b7b58).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_get_filename`](../../docs/core_catalog/bindings/db.lm2#L12591)

  **Форма вызова [`mongoc_gridfs_file_get_filename`](../../docs/core_catalog/bindings/db.lm2#L12591):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_get_filename(input_file)
  ```

  **Реализация через макрос:** [mongoc-gridfs-file.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-103) · [тело макроса: mongoc-gridfs-file.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-68)

  Источник: [mongoc-gridfs-file.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-54) · [Адаптер LMX: db.lm2:12581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12581)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_de491205046ce7f7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_get_id`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e9c30f564c89aaac)

  **Форма вызова `mongoc_gridfs_file_get_id`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [mongoc-gridfs-file.c:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-1088)

  Источник: [mongoc-gridfs-file.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-60) · [Описание LMX: databases_mongo_c_driver.lmx:2147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-2147)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e9c30f564c89aaac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_get_length`](../../docs/core_catalog/bindings/db.lm2#L12614)

  **Форма вызова [`mongoc_gridfs_file_get_length`](../../docs/core_catalog/bindings/db.lm2#L12614):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_get_length(input_file)
  ```

  **Реализация C:** [mongoc-gridfs-file.c:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-1096)

  Источник: [mongoc-gridfs-file.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-63) · [Адаптер LMX: db.lm2:12609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12609)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f651570d237791e3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_get_md5`](../../docs/core_catalog/bindings/db.lm2#L12596)

  **Форма вызова [`mongoc_gridfs_file_get_md5`](../../docs/core_catalog/bindings/db.lm2#L12596):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_get_md5(input_file)
  ```

  **Реализация через макрос:** [mongoc-gridfs-file.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-102) · [тело макроса: mongoc-gridfs-file.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-68)

  Источник: [mongoc-gridfs-file.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-53) · [Адаптер LMX: db.lm2:12581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12581)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_022a8254e0c0a000).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_get_metadata`](../../docs/core_catalog/bindings/db.lm2#L12643)

  **Форма вызова [`mongoc_gridfs_file_get_metadata`](../../docs/core_catalog/bindings/db.lm2#L12643):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_get_metadata(input_file)
  ```

  **Реализация через макрос:** [mongoc-gridfs-file.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-106) · [тело макроса: mongoc-gridfs-file.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-82)

  Источник: [mongoc-gridfs-file.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-57) · [Адаптер LMX: db.lm2:12633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12633)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e4b65a8c2d722e6d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_get_upload_date`](../../docs/core_catalog/bindings/db.lm2#L12619)

  **Форма вызова [`mongoc_gridfs_file_get_upload_date`](../../docs/core_catalog/bindings/db.lm2#L12619):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_get_upload_date(input_file)
  ```

  **Реализация C:** [mongoc-gridfs-file.c:1112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-1112)

  Источник: [mongoc-gridfs-file.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-69) · [Адаптер LMX: db.lm2:12609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12609)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4c77e646154dffd7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_list_destroy`](../../docs/core_catalog/bindings/db.lm2#L12576)

  **Форма вызова [`mongoc_gridfs_file_list_destroy`](../../docs/core_catalog/bindings/db.lm2#L12576):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_list_destroy(input_list)
  ```

  **Реализация C:** [mongoc-gridfs-file-list.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file-list.c&lang=ru#line-120)

  Источник: [mongoc-gridfs-file-list.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file-list.h&lang=ru#line-37) · [Адаптер LMX: db.lm2:12572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12572)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3384d46db5ada6c9).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_list_next`](../../docs/core_catalog/bindings/db.lm2#L12568)

  **Форма вызова [`mongoc_gridfs_file_list_next`](../../docs/core_catalog/bindings/db.lm2#L12568):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_list_next(input_list)
  ```

  **Реализация C:** [mongoc-gridfs-file-list.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file-list.c&lang=ru#line-93)

  Источник: [mongoc-gridfs-file-list.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file-list.h&lang=ru#line-35) · [Адаптер LMX: db.lm2:12563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12563)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fd88a7b37d238cb4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_readv`](../../docs/core_catalog/bindings/db.lm2#L6984)

  readv для файла Gridfs timeout_msec не используется

  **Форма вызова [`mongoc_gridfs_file_readv`](../../docs/core_catalog/bindings/db.lm2#L6984):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_readv(input_file input_iov input_iovcnt input_min_bytes input_timeout_msec)
  ```

  **Реализация C:** [mongoc-gridfs-file.c:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-432)

  Источник: [mongoc-gridfs-file.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-429) · [mongoc-gridfs-file.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-74) · [Адаптер LMX: db.lm2:6971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6971)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5c00fe38b0b00cc4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_remove`](../../docs/core_catalog/bindings/db.lm2#L6913)

  **Форма вызова [`mongoc_gridfs_file_remove`](../../docs/core_catalog/bindings/db.lm2#L6913):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_remove(input_file input_error)
  ```

  **Реализация C:** [mongoc-gridfs-file.c:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-1120)

  Источник: [mongoc-gridfs-file.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-95) · [Адаптер LMX: db.lm2:6898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6898) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [Адаптер LMX: db.lm2:6898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6898)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_de51d37abf98a933).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_save`](../../docs/core_catalog/bindings/db.lm2#L12629)

  сохранить файл Gridfs

  **Форма вызова [`mongoc_gridfs_file_save`](../../docs/core_catalog/bindings/db.lm2#L12629):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_save(input_file)
  ```

  <a id="worked-capi_bd2c6530f2e16e42"></a>
  **Пример на LMX · `mongoc_gridfs_file_save`**

  Сохраним ответ `mongoc_gridfs_file_save` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := db\document\mongo_c_driver\mongoc_gridfs_file_save(file)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [mongoc-gridfs-file.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-130)

  Источник: [mongoc-gridfs-file.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-128) · [mongoc-gridfs-file.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-86) · [Адаптер LMX: db.lm2:12623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12623)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bd2c6530f2e16e42).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_seek`](../../docs/core_catalog/bindings/db.lm2#L6893)

  mongoc_gridfs_file_seek:

  **Результат:** 0 об успехе.
  -1 при ошибке и errno, указывающий на ошибку.

  **Форма вызова [`mongoc_gridfs_file_seek`](../../docs/core_catalog/bindings/db.lm2#L6893):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_seek(input_file input_delta input_whence)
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

  Источник: [mongoc-gridfs-file.c:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-959) · [mongoc-gridfs-file.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-77) · [Адаптер LMX: db.lm2:6879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6879)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e863845ad338e6bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_set_aliases`](../../docs/core_catalog/bindings/db.lm2#L6925)

  **Форма вызова [`mongoc_gridfs_file_set_aliases`](../../docs/core_catalog/bindings/db.lm2#L6925):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_set_aliases(input_file input_bson)
  ```

  **Реализация через макрос:** [mongoc-gridfs-file.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-105) · [тело макроса: mongoc-gridfs-file.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-82)

  Источник: [mongoc-gridfs-file.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-56) · [Адаптер LMX: db.lm2:6918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6918) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: db.lm2:6918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6918)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1ebaf24f54e09fd1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_set_content_type`](../../docs/core_catalog/bindings/db.lm2#L6862)

  **Форма вызова [`mongoc_gridfs_file_set_content_type`](../../docs/core_catalog/bindings/db.lm2#L6862):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_set_content_type(input_file input_str)
  ```

  **Реализация через макрос:** [mongoc-gridfs-file.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-104) · [тело макроса: mongoc-gridfs-file.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-68)

  Источник: [mongoc-gridfs-file.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-55) · [Адаптер LMX: db.lm2:6856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6856)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_235f3847a018f1bf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_set_filename`](../../docs/core_catalog/bindings/db.lm2#L6868)

  **Форма вызова [`mongoc_gridfs_file_set_filename`](../../docs/core_catalog/bindings/db.lm2#L6868):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_set_filename(input_file input_str)
  ```

  **Реализация через макрос:** [mongoc-gridfs-file.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-103) · [тело макроса: mongoc-gridfs-file.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-68)

  Источник: [mongoc-gridfs-file.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-54) · [Адаптер LMX: db.lm2:6856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6856)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9b13a01392db0aff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_set_id`](../../docs/core_catalog/bindings/db.lm2#L6949)

  mongoc_gridfs_file_set_id:

  **Форма вызова [`mongoc_gridfs_file_set_id`](../../docs/core_catalog/bindings/db.lm2#L6949):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_set_id(input_file input_id input_error)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  пользователь может установить для files_id идентификатор любого type. Должен вызываться перед mongoc_gridfs_file_save.

  </details>

  **Реализация C:** [mongoc-gridfs-file.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-117)

  Источник: [mongoc-gridfs-file.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-108) · [mongoc-gridfs-file.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-83) · [Адаптер LMX: db.lm2:6937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6937)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a1343593185949e7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_set_md5`](../../docs/core_catalog/bindings/db.lm2#L6874)

  **Форма вызова [`mongoc_gridfs_file_set_md5`](../../docs/core_catalog/bindings/db.lm2#L6874):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_set_md5(input_file input_str)
  ```

  **Реализация через макрос:** [mongoc-gridfs-file.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-102) · [тело макроса: mongoc-gridfs-file.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-68)

  Источник: [mongoc-gridfs-file.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-53) · [Адаптер LMX: db.lm2:6856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6856)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_90e335749ff488bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_set_metadata`](../../docs/core_catalog/bindings/db.lm2#L6932)

  **Форма вызова [`mongoc_gridfs_file_set_metadata`](../../docs/core_catalog/bindings/db.lm2#L6932):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_set_metadata(input_file input_bson)
  ```

  **Реализация через макрос:** [mongoc-gridfs-file.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-106) · [тело макроса: mongoc-gridfs-file.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-82)

  Источник: [mongoc-gridfs-file.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-57) · [Адаптер LMX: db.lm2:6918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6918) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: db.lm2:6918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6918)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c42b821de8ce9359).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_tell`](../../docs/core_catalog/bindings/db.lm2#L12652)

  **Форма вызова [`mongoc_gridfs_file_tell`](../../docs/core_catalog/bindings/db.lm2#L12652):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_tell(input_file)
  ```

  **Реализация C:** [mongoc-gridfs-file.c:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-1064)

  Источник: [mongoc-gridfs-file.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-80) · [Адаптер LMX: db.lm2:12647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12647)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7638b1a76cb86438).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_file_writev`](../../docs/core_catalog/bindings/db.lm2#L6966)

  запись в файл Gridfs timeout_msec не используется

  **Форма вызова [`mongoc_gridfs_file_writev`](../../docs/core_catalog/bindings/db.lm2#L6966):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_file_writev(input_file input_iov input_iovcnt input_timeout_msec)
  ```

  **Реализация C:** [mongoc-gridfs-file.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-500)

  Источник: [mongoc-gridfs-file.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.c&lang=ru#line-497) · [mongoc-gridfs-file.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs-file.h&lang=ru#line-72) · [Адаптер LMX: db.lm2:6954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6954)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_02abac9502156dd5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_find_one_by_filename`](../../docs/core_catalog/bindings/db.lm2#L7014)

  найти один файл Gridfs по имени файла

  **Форма вызова [`mongoc_gridfs_find_one_by_filename`](../../docs/core_catalog/bindings/db.lm2#L7014):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_find_one_by_filename(input_gridfs input_filename input_error)
  ```

  **Реализация C:** [mongoc-gridfs.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-222)

  Источник: [mongoc-gridfs.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-220) · [mongoc-gridfs.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.h&lang=ru#line-52) · [Адаптер LMX: db.lm2:7003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7003)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9e51e273062c524f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_find_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L7062)

  найти один файл Gridfs

  **Форма вызова [`mongoc_gridfs_find_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L7062):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_find_one_with_opts(input_gridfs input_filter input_opts input_error)
  ```

  **Реализация C:** [mongoc-gridfs.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-189)

  Источник: [mongoc-gridfs.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-187) · [mongoc-gridfs.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.h&lang=ru#line-48) · [Адаптер LMX: db.lm2:7048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7048)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_32731cef5b4629d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_find_with_opts`](../../docs/core_catalog/bindings/db.lm2#L7043)

  найти все соответствующие файлы Gridfs

  **Форма вызова [`mongoc_gridfs_find_with_opts`](../../docs/core_catalog/bindings/db.lm2#L7043):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_find_with_opts(input_gridfs input_filter input_opts)
  ```

  **Реализация C:** [mongoc-gridfs.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-181)

  Источник: [mongoc-gridfs.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-179) · [mongoc-gridfs.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.h&lang=ru#line-44) · [Адаптер LMX: db.lm2:7032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-7032)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8dcf2ee906015526).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Документоориентированная СУБД](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BA%D1%83%D0%BC%D0%B5%D0%BD%D1%82%D0%BE%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F_%D0%A1%D0%A3%D0%91%D0%94) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_get_chunks`](../../docs/core_catalog/bindings/db.lm2#L12670)

  **Форма вызова [`mongoc_gridfs_get_chunks`](../../docs/core_catalog/bindings/db.lm2#L12670):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_get_chunks(input_gridfs)
  ```

  **Реализация C:** [mongoc-gridfs.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-320)

  Источник: [mongoc-gridfs.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.h&lang=ru#line-65) · [Адаптер LMX: db.lm2:12665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12665)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f2234f87b77b429c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_get_files`](../../docs/core_catalog/bindings/db.lm2#L12676)

  function доступа для коллекций

  **Форма вызова [`mongoc_gridfs_get_files`](../../docs/core_catalog/bindings/db.lm2#L12676):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_get_files(input_gridfs)
  ```

  **Реализация C:** [mongoc-gridfs.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-312)

  Источник: [mongoc-gridfs.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-310) · [mongoc-gridfs.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.h&lang=ru#line-62) · [Адаптер LMX: db.lm2:12665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12665)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f388a19506fedf40).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_gridfs_remove_by_filename`](../../docs/core_catalog/bindings/db.lm2#L6999)

  **Форма вызова [`mongoc_gridfs_remove_by_filename`](../../docs/core_catalog/bindings/db.lm2#L6999):**

  ```lm2
  db\document\mongo_c_driver\mongoc_gridfs_remove_by_filename(input_gridfs input_filename input_error)
  ```

  **Реализация C:** [mongoc-gridfs.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.c&lang=ru#line-329)

  Источник: [mongoc-gridfs.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-gridfs.h&lang=ru#line-68) · [Адаптер LMX: db.lm2:6989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6989) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [Адаптер LMX: db.lm2:6989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-6989)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_380cd369d5b0f655).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_stream_gridfs_new`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_64f41dce47923f0a)

  **Форма вызова `mongoc_stream_gridfs_new`:** Не удалось разрешить извлечённое исходное объявление

  **Реализация C:** [mongoc-stream-gridfs.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-gridfs.c&lang=ru#line-162)

  Источник: [mongoc-stream-gridfs.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-stream-gridfs.h&lang=ru#line-33) · [Описание LMX: databases_mongo_c_driver.lmx:2414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-2414)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_64f41dce47923f0a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

<a id="purpose-unicode"></a>
## Unicode и нормализация текста

utf8proc декодирует UTF-8, классифицирует кодовые точки и выполняет нормализацию. NFC и NFD различаются композицией, NFKC и NFKD дополнительно учитывают совместимость символов.

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `strlen`, `buffer`, `bufsize`, `length`, `dst`, `dstptr` | Входной текст с длиной и место для преобразованного текста/кодовых точек. В utf8proc длины UTF-8 измеряются в байтах, буфер UTF-32 — числом кодовых точек. |
| `codepoint`, `options`, `c`, `codepoint1`, `codepoint2`, `custom_func`, `custom_data`, `state` | Кодовые точки, флаги преобразования и состояние поиска границ. custom_func получает кодовую точку и custom_data для пользовательского преобразования. |

- [`db\document\utf8proc_NFC`](../../docs/core_catalog/bindings/db.lm2#L11980)

  Нормализация NFC (`UTF8PROC_COMPOSE`).

  **Форма вызова [`utf8proc_NFC`](../../docs/core_catalog/bindings/db.lm2#L11980):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_NFC(input_str)
  ```

  **Реализация C:** [utf8proc.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-812)

  Источник: [utf8proc.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-783) · [Адаптер LMX: db.lm2:11973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11973) · [utf8proc.h:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-784) · [Адаптер LMX: db.lm2:11973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11973)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_329171859d0f692b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_NFD`](../../docs/core_catalog/bindings/db.lm2#L11987)

  Нормализация NFD (`UTF8PROC_DECOMPOSE`).

  **Форма вызова [`utf8proc_NFD`](../../docs/core_catalog/bindings/db.lm2#L11987):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_NFD(input_str)
  ```

  **Реализация C:** [utf8proc.c:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-805)

  Источник: [utf8proc.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-781) · [Адаптер LMX: db.lm2:11973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11973) · [utf8proc.h:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-782) · [Адаптер LMX: db.lm2:11973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11973)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8fd4fdb0a0bf56e6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_NFKC`](../../docs/core_catalog/bindings/db.lm2#L11994)

  Нормализация NFKC (`UTF8PROC_COMPOSE` и `UTF8PROC_COMPAT`).

  **Форма вызова [`utf8proc_NFKC`](../../docs/core_catalog/bindings/db.lm2#L11994):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_NFKC(input_str)
  ```

  **Реализация C:** [utf8proc.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-826)

  Источник: [utf8proc.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-787) · [Адаптер LMX: db.lm2:11973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11973) · [utf8proc.h:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-788) · [Адаптер LMX: db.lm2:11973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11973)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_47457c8313e2a3e3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_NFKC_Casefold`](../../docs/core_catalog/bindings/db.lm2#L12002)

  Нормализация NFKC_Casefold (`UTF8PROC_COMPOSE` и `UTF8PROC_COMPAT` и `UTF8PROC_CASEFOLD` и `UTF8PROC_IGNORE`).

  **Форма вызова [`utf8proc_NFKC_Casefold`](../../docs/core_catalog/bindings/db.lm2#L12002):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_NFKC_Casefold(input_str)
  ```

  **Реализация C:** [utf8proc.c:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-833)

  Источник: [utf8proc.h:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-789) · [Адаптер LMX: db.lm2:11973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11973) · [utf8proc.h:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-793) · [Адаптер LMX: db.lm2:11973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11973)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6251c380104a17be).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_NFKD`](../../docs/core_catalog/bindings/db.lm2#L12009)

  Нормализация NFKD (`UTF8PROC_DECOMPOSE` и `UTF8PROC_COMPAT`).

  **Форма вызова [`utf8proc_NFKD`](../../docs/core_catalog/bindings/db.lm2#L12009):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_NFKD(input_str)
  ```

  **Реализация C:** [utf8proc.c:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-819)

  Источник: [utf8proc.h:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-785) · [Адаптер LMX: db.lm2:11973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11973) · [utf8proc.h:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-786) · [Адаптер LMX: db.lm2:11973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11973)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b07ea85172dd134f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_category`](../../docs/core_catalog/bindings/db.lm2#L13263)

  Возвращает категорию Юникода для кодовой точки (одну из констант utf8proc_category_t).

  **Форма вызова [`utf8proc_category`](../../docs/core_catalog/bindings/db.lm2#L13263):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_category(input_codepoint)
  ```

  **Реализация C:** [utf8proc.c:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-439)

  Источник: [utf8proc.h:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-723) · [Адаптер LMX: db.lm2:13257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13257) · [utf8proc.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-727) · [Адаптер LMX: db.lm2:13257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13257)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b319f83b739af18b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_category_string`](../../docs/core_catalog/bindings/db.lm2#L13273)

  Возвращает двухбуквенную (оканчивающуюся нулем) string категории Юникода для кодовой точки (например, `"Lu"` или `"Co"`).

  **Форма вызова [`utf8proc_category_string`](../../docs/core_catalog/bindings/db.lm2#L13273):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_category_string(input_codepoint)
  ```

  **Реализация C:** [utf8proc.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-443)

  Источник: [utf8proc.h:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-729) · [Адаптер LMX: db.lm2:13267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13267) · [utf8proc.h:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-733) · [Адаптер LMX: db.lm2:13267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13267)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_47e9acee088f5550).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_charwidth`](../../docs/core_catalog/bindings/db.lm2#L13235)

  Учитывая кодовую точку, верните ширину символа, аналогичную `wcwidth(codepoint)`, за исключением того, что для непечатаемых кодовых точек возвращается ширина 0 вместо -1, как в `wcwidth`.

  **Форма вызова [`utf8proc_charwidth`](../../docs/core_catalog/bindings/db.lm2#L13235):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_charwidth(input_codepoint)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  возвращать ширину символа, аналогичную wcwidth (за исключением переносимой и, надеюсь, менее ошибочной, чем большинство системных function wcwidth).

  примечание:
  Если вы хотите проверить определенные type непечатаемых символов (аналог `isprint` или `iscntrl`), используйте utf8proc_category().

  </details>

  **Реализация C:** [utf8proc.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-431)

  Источник: [utf8proc.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-429) · [utf8proc.h:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-705) · [Адаптер LMX: db.lm2:13228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13228)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_24562ebef5ccc4c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_charwidth_ambiguous`](../../docs/core_catalog/bindings/db.lm2#L13245)

  Учитывая кодовую точку, выведите информацию о том, имеет ли она class ширины A в Восточной Азии (неоднозначно).

  **Форма вызова [`utf8proc_charwidth_ambiguous`](../../docs/core_catalog/bindings/db.lm2#L13245):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_charwidth_ambiguous(input_codepoint)
  ```

  <a id="worked-capi_5ba8a95f36fa0c7f"></a>
  **Пример на LMX · `utf8proc_charwidth_ambiguous`**

  Соберём входные данные для `utf8proc_charwidth_ambiguous` в одном описании метода.

  ```lm2
  ReadUtf8procCharwidthAmbiguous:
      db\document\mongo_c_driver\utf8proc_int32_t: codepoint
      return: db\document\mongo_c_driver\UTF8PROC_DLLEXPORT_utf8proc_bool
      run:
          return: db\document\mongo_c_driver\utf8proc_charwidth_ambiguous(codepoint)
  ```

  При вызове `run` получим значение типа `UTF8PROC_DLLEXPORT_utf8proc_bool`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Считается, что кодовые точки с этим свойством имеют ширину 1 (если они пригодны для печати), но некоторые восточноазиатские шрифты отображают их как ширину double.

  </details>

  **Реализация C:** [utf8proc.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-435)

  Источник: [utf8proc.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-715) · [Адаптер LMX: db.lm2:13239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13239) · [utf8proc.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-721) · [Адаптер LMX: db.lm2:13239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13239)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5ba8a95f36fa0c7f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_codepoint_valid`](../../docs/core_catalog/bindings/db.lm2#L13253)

  Проверьте, действителен ли код (независимо от того, присвоено ли ему значение текущим стандартом Unicode).

  **Результат:** 1, если заданный `codepoint` действителен, в противном случае верните 0.

  **Форма вызова [`utf8proc_codepoint_valid`](../../docs/core_catalog/bindings/db.lm2#L13253):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_codepoint_valid(input_codepoint)
  ```

  **Реализация C:** [utf8proc.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-173)

  Источник: [utf8proc.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-483) · [Адаптер LMX: db.lm2:13239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13239) · [utf8proc.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-489) · [Адаптер LMX: db.lm2:13239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13239)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b9f1ff32f311b790).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_decompose`](../../docs/core_catalog/bindings/db.lm2#L2308)

  То же, что utf8proc_decompose_char(), но действует на всю string UTF-8  и правильно упорядочивает разложенные последовательности.

  **Форма вызова [`utf8proc_decompose`](../../docs/core_catalog/bindings/db.lm2#L2308):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_decompose(input_str input_strlen input_buffer input_bufsize input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если в `options` установлен flag `UTF8PROC_NULLTERM`, обработка будет остановлена при обнаружении byte NULL, в противном случае обрабатываются byte `strlen`.  Результат (в виде 32-битных кодовых точек Юникода) записывается в buffer, на который указывает `buffer` (который должен содержать как минимум записи `bufsize`).  В случае успеха возвращается количество записанных кодовых точек; в случае ошибки возвращается отрицательный error code (utf8proc_errmsg()).
  См. utf8proc_decompose_custom() для предоставления дополнительных преобразований.

  Если количество записанных кодовых точек будет больше `bufsize`, возвращается требуемый размер buffer, при этом buffer будет перезаписан неопределенными данными.

  </details>

  **Реализация C:** [utf8proc.c:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-540)

  Источник: [utf8proc.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-555) · [Адаптер LMX: db.lm2:2291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2291) · [utf8proc.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-572) · [Адаптер LMX: db.lm2:2291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2291)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3ec442a5f22dfbbe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_decompose_char`](../../docs/core_catalog/bindings/db.lm2#L8094)

  Разложить кодовую точку на array кодовых точек.

  **Результат:** В случае успеха возвращается количество записанных кодовых точек; в случае ошибки возвращается отрицательный error code (utf8proc_errmsg()).

  **Форма вызова [`utf8proc_decompose_char`](../../docs/core_catalog/bindings/db.lm2#L8094):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_decompose_char(input_codepoint input_dst input_bufsize input_options input_last_boundclass)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если количество записанных кодовых точек будет больше `bufsize`, возвращается требуемый размер buffer, при этом buffer будет перезаписан неопределенными данными.

  </details>

  **Реализация C:** [utf8proc.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-452)

  Источник: [utf8proc.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-516) · [Адаптер LMX: db.lm2:8067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8067) · [utf8proc.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-550) · [Адаптер LMX: db.lm2:8067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8067)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a47074aea67ce536).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_decompose_custom`](../../docs/core_catalog/bindings/db.lm2#L2336)

  То же, что и utf8proc_decompose(), но также использует function сопоставления `custom_func`, которая вызывается для каждой кодовой точки в `str` перед любыми другими преобразованиями (вместе с pointer `custom_data`, который передается в `custom_func`). argument `custom_func` игнорируется, если это `NULL`. См. также utf8proc_map_custom().

  **Форма вызова [`utf8proc_decompose_custom`](../../docs/core_catalog/bindings/db.lm2#L2336):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_decompose_custom(input_str input_strlen input_buffer input_bufsize input_options input_custom_func input_custom_data)
  ```

  **Реализация C:** [utf8proc.c:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-547)

  Источник: [utf8proc.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-577) · [Адаптер LMX: db.lm2:2313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2313) · [utf8proc.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-583) · [Адаптер LMX: db.lm2:2313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2313)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2112c6517444a5da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_encode_char`](../../docs/core_catalog/bindings/db.lm2#L8108)

  Кодирует кодовую точку как string UTF-8  в array byte, на который указывает `dst`. Длина этого array должна быть не менее 4 byte.

  **Форма вызова [`utf8proc_encode_char`](../../docs/core_catalog/bindings/db.lm2#L8108):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_encode_char(input_codepoint input_dst)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В случае успеха возвращается количество записанных byte, в противном случае возвращается 0.

  Эта function не проверяет, является ли `codepoint` действительным Unicode.

  </details>

  **Реализация C:** [utf8proc.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-177)

  Источник: [utf8proc.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-491) · [Адаптер LMX: db.lm2:8099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8099) · [utf8proc.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-500) · [Адаптер LMX: db.lm2:8099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8099)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a5b5766b590ec912).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_errmsg`](../../docs/core_catalog/bindings/db.lm2#L13320)

  Возвращает информативную string ошибки для данного error code utf8proc (например, error code, возвращаемые utf8proc_map()).

  **Форма вызова [`utf8proc_errmsg`](../../docs/core_catalog/bindings/db.lm2#L13320):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_errmsg(input_errcode)
  ```

  **Реализация C:** [utf8proc.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-107)

  Источник: [utf8proc.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-465) · [Адаптер LMX: db.lm2:13313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13313) · [utf8proc.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-469) · [Адаптер LMX: db.lm2:13313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13313)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5b0a2f11be4ecc20).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_get_property`](../../docs/core_catalog/bindings/db.lm2#L13284)

  Найдите свойства для данного кода.

  **Результат:** pointer на (постоянную) структуру, содержащую информацию о кодовой точке.

  **Форма вызова [`utf8proc_get_property`](../../docs/core_catalog/bindings/db.lm2#L13284):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_get_property(input_codepoint)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если кодовая точка не назначена или недействительна, возвращается pointer на специальную структуру, в которой `category` — 0 (`UTF8PROC_CATEGORY_CN`)..

  </details>

  **Реализация C:** [utf8proc.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-242)

  Источник: [utf8proc.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-502) · [Адаптер LMX: db.lm2:13277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13277) · [utf8proc.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-514) · [Адаптер LMX: db.lm2:13277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13277)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_187f01fc52e41d80).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_grapheme_break`](../../docs/core_catalog/bindings/db.lm2#L13224)

  То же, что utf8proc_grapheme_break_stateful(), за исключением того, что без поддержки дополнений Unicode 9 к алгоритму. Поддерживается по причинам наследия.

  **Форма вызова [`utf8proc_grapheme_break`](../../docs/core_catalog/bindings/db.lm2#L13224):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_grapheme_break(input_codepoint1 input_codepoint2)
  ```

  **Реализация C:** [utf8proc.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-358)

  Источник: [utf8proc.h:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-664) · [Адаптер LMX: db.lm2:13214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13214) · [utf8proc.h:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-668) · [Адаптер LMX: db.lm2:13214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13214)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_29ed428e05813d8c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_grapheme_break_stateful`](../../docs/core_catalog/bindings/db.lm2#L8126)

  Учитывая пару последовательных кодовых точек, сообщите, разрешен ли между ними разрыв графемы (как определено расширенными кластерами графем в UAX#29).

  **Форма вызова [`utf8proc_grapheme_break_stateful`](../../docs/core_catalog/bindings/db.lm2#L8126):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_grapheme_break_stateful(input_codepoint1 input_codepoint2 input_state)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: если используется parameter состояния, `utf8proc_grapheme_break_stateful` должен называться IN ORDER on ALL, возможны разрывы string.  Однако безопасно сбросить состояние до нуля после разрыва графемы.

  </details>

  **Реализация C:** [utf8proc.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-345)

  Источник: [utf8proc.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-644) · [Адаптер LMX: db.lm2:8113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8113) · [utf8proc.h:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-661) · [Адаптер LMX: db.lm2:8113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8113)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d8773e77c0554808).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_islower`](../../docs/core_catalog/bindings/db.lm2#L13179)

  Учитывая кодовую точку `c`, верните `1`, если кодовая точка соответствует символу нижнего регистра, и `0` в противном случае.

  **Форма вызова [`utf8proc_islower`](../../docs/core_catalog/bindings/db.lm2#L13179):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_islower(input_c)
  ```

  **Реализация C:** [utf8proc.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-417)

  Источник: [utf8proc.h:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-693) · [Адаптер LMX: db.lm2:13173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13173) · [utf8proc.h:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-697) · [Адаптер LMX: db.lm2:13173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13173)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b1f4d3728d6f9ef8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_isupper`](../../docs/core_catalog/bindings/db.lm2#L13185)

  Учитывая кодовую точку `c`, верните `1`, если кодовая точка соответствует символу верхнего регистра, и `0` в противном случае.

  **Форма вызова [`utf8proc_isupper`](../../docs/core_catalog/bindings/db.lm2#L13185):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_isupper(input_c)
  ```

  **Реализация C:** [utf8proc.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-423)

  Источник: [utf8proc.h:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-699) · [Адаптер LMX: db.lm2:13173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13173) · [utf8proc.h:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-703) · [Адаптер LMX: db.lm2:13173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13173)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_abee0fd94a657bd3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_iterate`](../../docs/core_catalog/bindings/db.lm2#L2353)

  Считывает один код из последовательности UTF-8 , на которую указывает `str`. Максимальное количество читаемых byte равно `strlen`, если `strlen` не является отрицательным (в этом случае считывается до 4 byte).

  **Форма вызова [`utf8proc_iterate`](../../docs/core_catalog/bindings/db.lm2#L2353):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_iterate(input_str input_strlen input_codepoint_ref)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если допустимый код можно прочитать, он сохраняется в переменной, на которую указывает `codepoint_ref`, в противном случае этой переменной будет присвоено значение -1.
  В случае успеха возвращается количество прочитанных byte; в противном случае возвращается отрицательный error code.

  </details>

  **Реализация C:** [utf8proc.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-125)

  Источник: [utf8proc.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-471) · [Адаптер LMX: db.lm2:2341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2341) · [utf8proc.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-481) · [Адаптер LMX: db.lm2:2341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2341)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a828f1829fc736ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_map`](../../docs/core_catalog/bindings/db.lm2#L2286)

  Сопоставляет заданную string UTF-8 , на которую указывает `str`, с новой string UTF-8 , динамически выделяемой `malloc` и возвращаемой через `dstptr`.

  **Форма вызова [`utf8proc_map`](../../docs/core_catalog/bindings/db.lm2#L2286):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_map(input_str input_strlen input_dstptr input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если flag `UTF8PROC_NULLTERM` в field `options` установлен, длина определяется терминатором NULL, в противном случае для определения длины string оценивается parameter `strlen`, но в любом случае результатом будет завершенный NULL (хотя он может содержать символы NULL со string, если `str` содержал символы NULL). Другие flag в field `options` передаются function, определенным выше, и рассматриваются как описано.  См. также utf8proc_map_custom(), чтобы предоставить собственное преобразование кодовой точки.

  В случае успеха возвращается длина новой string, в противном случае возвращается отрицательный error code.

  Примечание. memory новой string UTF-8  будет выделена с помощью `malloc` и, следовательно, должна быть освобождена с помощью `free`.

  примечание: `utf8proc_map` просто вызывает `utf8proc_decompose`, за которым следует `utf8proc_reencode`, и приложения, требующие большего контроля над распределением memory, должны вместо этого вызывать эти две function напрямую.

  </details>

  **Реализация C:** [utf8proc.c:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-769)

  Источник: [utf8proc.h:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-735) · [Адаптер LMX: db.lm2:2271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2271) · [utf8proc.h:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-758) · [Адаптер LMX: db.lm2:2271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2271)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_155562dce25c9461).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_map_custom`](../../docs/core_catalog/bindings/db.lm2#L2266)

  Подобно utf8proc_map(), но также принимает function сопоставления `custom_func`, которая вызывается для каждой кодовой точки в `str` перед любыми другими преобразованиями (вместе с pointer `custom_data`, который передается в `custom_func`). argument `custom_func` игнорируется, если это `NULL`.

  **Форма вызова [`utf8proc_map_custom`](../../docs/core_catalog/bindings/db.lm2#L2266):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_map_custom(input_str input_strlen input_dstptr input_options input_custom_func input_custom_data)
  ```

  **Реализация C:** [utf8proc.c:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-775)

  Источник: [utf8proc.h:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-762) · [Адаптер LMX: db.lm2:2245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2245) · [utf8proc.h:768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-768) · [Адаптер LMX: db.lm2:2245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2245)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_274a03dab3fd4ce4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_normalize_utf32`](../../docs/core_catalog/bindings/db.lm2#L8046)

  Нормализует последовательность кодовых точек `length`, на которые указывает `buffer`, на месте (т. е. результат также сохраняется в `buffer`).

  **Результат:** В случае успеха возвращается длина (в кодовых точках) нормализованной string UTF-32 ; в противном случае возвращается отрицательный error code (utf8proc_errmsg()).

  **Форма вызова [`utf8proc_normalize_utf32`](../../docs/core_catalog/bindings/db.lm2#L8046):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_normalize_utf32(input_buffer input_length input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: элементы array, на которые указывает `str`, должны находиться в диапазоне от `0x0000` до `0x10FFFF`. В противном случае программа может выйти из строя!

  </details>

  **Реализация C:** [utf8proc.c:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-624)

  Источник: [utf8proc.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-589) · [Адаптер LMX: db.lm2:8028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8028) · [utf8proc.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-612) · [Адаптер LMX: db.lm2:8028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8028)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_04e23a11d7a45f9e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_reencode`](../../docs/core_catalog/bindings/db.lm2#L8062)

  Перекодирует последовательность кодовых точек `length`, на которые указывают данные `buffer` UTF-8 , на месте (т. е. результат также сохраняется в `buffer`). При необходимости можно нормализовать последовательность UTF-32  перед преобразованием UTF-8 .

  **Результат:** В случае успеха возвращается длина (в byte) результирующей string UTF-8 , завершающейся нулем; в противном случае возвращается отрицательный error code (utf8proc_errmsg()).

  **Форма вызова [`utf8proc_reencode`](../../docs/core_catalog/bindings/db.lm2#L8062):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_reencode(input_buffer input_length input_options)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: объем свободного пространства, на который указывает `buffer`, должен превышать объем входных данных на один byte, а записи array, на который указывает `str`, должны находиться в диапазоне от `0x0000` до `0x10FFFF`. В противном случае программа может выйти из строя!

  </details>

  **Реализация C:** [utf8proc.c:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-745)

  Источник: [utf8proc.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-614) · [Адаптер LMX: db.lm2:8028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8028) · [utf8proc.h:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-642) · [Адаптер LMX: db.lm2:8028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-8028)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d12adc8ee9c004cc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_tolower`](../../docs/core_catalog/bindings/db.lm2#L13196)

  Учитывая кодовую точку `c`, верните кодовую точку соответствующего символа нижнего регистра, если таковой имеется; в противном случае (если вариант в нижнем регистре отсутствует или `c` не является допустимым кодом) верните `c`.

  **Форма вызова [`utf8proc_tolower`](../../docs/core_catalog/bindings/db.lm2#L13196):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_tolower(input_c)
  ```

  **Реализация C:** [utf8proc.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-399)

  Источник: [utf8proc.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-672) · [Адаптер LMX: db.lm2:13189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13189) · [utf8proc.h:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-677) · [Адаптер LMX: db.lm2:13189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13189)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b78ca6b49158731e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_totitle`](../../docs/core_catalog/bindings/db.lm2#L13203)

  Учитывая кодовую точку `c`, верните кодовую точку соответствующего символа регистра заголовка, если таковой имеется; в противном случае (если вариант регистра заголовка отсутствует или если `c` не является допустимым кодом) верните `c`.

  **Форма вызова [`utf8proc_totitle`](../../docs/core_catalog/bindings/db.lm2#L13203):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_totitle(input_c)
  ```

  **Реализация C:** [utf8proc.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-411)

  Источник: [utf8proc.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-686) · [Адаптер LMX: db.lm2:13189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13189) · [utf8proc.h:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-691) · [Адаптер LMX: db.lm2:13189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13189)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5fcf02370ae7a758).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_toupper`](../../docs/core_catalog/bindings/db.lm2#L13210)

  Учитывая кодовую точку `c`, верните кодовую точку соответствующего символа верхнего регистра, если таковой имеется; в противном случае (если нет варианта в верхнем регистре или если `c` не является допустимым кодом) верните `c`.

  **Форма вызова [`utf8proc_toupper`](../../docs/core_catalog/bindings/db.lm2#L13210):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_toupper(input_c)
  ```

  **Реализация C:** [utf8proc.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-405)

  Источник: [utf8proc.h:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-679) · [Адаптер LMX: db.lm2:13189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13189) · [utf8proc.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-684) · [Адаптер LMX: db.lm2:13189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-13189)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4579a07f100be6cc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_unicode_version`](../../docs/core_catalog/bindings/db.lm2#L9577)

  Возвращает поддерживаемую utf8proc версию Юникода в виде string MAJOR.MINOR.PATCH..

  **Форма вызова [`utf8proc_unicode_version`](../../docs/core_catalog/bindings/db.lm2#L9577):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_unicode_version()
  ```

  **Реализация C:** [utf8proc.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-103)

  Источник: [utf8proc.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-460) · [Адаптер LMX: db.lm2:9571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9571) · [utf8proc.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-463) · [Адаптер LMX: db.lm2:9571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9571)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_175b8d0f76fb30b3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\utf8proc_version`](../../docs/core_catalog/bindings/db.lm2#L9584)

  Возвращает версию utf8proc API в виде string format MAJOR.MINOR.PATCH (http://semver.org ), возможно, с суффиксом "-dev" для версий разработки.

  **Форма вызова [`utf8proc_version`](../../docs/core_catalog/bindings/db.lm2#L9584):**

  ```lm2
  db\document\mongo_c_driver\utf8proc_version()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Должен следовать правилам семантического управления версиями (semver.org), основанным на совместимости с API.  (Обратите внимание, что номер версии общей библиотеки будет другим, поскольку он основан на совместимости ABI.):

  </details>

  **Реализация C:** [utf8proc.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-99)

  Источник: [utf8proc.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.c&lang=ru#line-94) · [utf8proc.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Futf8proc-2.11.3%2Futf8proc.h&lang=ru#line-453) · [Адаптер LMX: db.lm2:9571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9571)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0b24fe675a5187b0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

<a id="purpose-runtime"></a>
## Инициализация и ресурсы

Инициализация и завершение относятся к драйверу целиком. Запросы версии читают его сведения, а вспомогательные объекты optional хранят отдельно значение и признак его присутствия.

| Аргументы | Назначение и использование |
| --- | --- |
| `opt`, `buf`, `num`, `source`, `copy`, `required_major`, `required_minor`, `required_micro` | Optional-объект и копируемое значение, буфер случайных данных либо проверяемая тройка версии. usec задаёт интервал в микросекундах. |

- [`db\document\mongoc_check_version`](../../docs/core_catalog/bindings/db.lm2#L1387)

  mongoc_check_version:

  **Форма вызова [`mongoc_check_version`](../../docs/core_catalog/bindings/db.lm2#L1387):**

  ```lm2
  db\document\mongo_c_driver\mongoc_check_version(input_required_major input_required_minor input_required_micro)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Истинно, если версия libmongoc больше или равна требуемой версии.

  </details>

  **Реализация C:** [mongoc-version-functions.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.c&lang=ru#line-74)

  Источник: [mongoc-version-functions.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.c&lang=ru#line-67) · [mongoc-version-functions.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.h&lang=ru#line-38) · [Адаптер LMX: db.lm2:1379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1379)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_28011e0e1cccaf35).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_cleanup`](../../docs/core_catalog/bindings/db.lm2#L9828)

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

  **Форма вызова [`mongoc_cleanup`](../../docs/core_catalog/bindings/db.lm2#L9828):**

  ```lm2
  db\document\mongo_c_driver\mongoc_cleanup()
  ```

  **Реализация C:** [mongoc-init.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-init.c&lang=ru#line-205)

  Источник: [mongoc-init.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-init.h&lang=ru#line-32) · [Адаптер LMX: db.lm2:9824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9824) · [example-client.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fexample-client.c&lang=ru#line-73)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_85aafcdd359a0f5b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_get_major_version`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_708b6ea3ca496f2e)

  mongoc_get_major_version:

  **Форма вызова `mongoc_get_major_version`:** Не удалось разрешить извлечённое исходное объявление

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вспомогательная function для возврата основной версии библиотеки во время выполнения.

  </details>

  **Реализация C:** [mongoc-version-functions.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.c&lang=ru#line-28)

  Источник: [mongoc-version-functions.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.c&lang=ru#line-22) · [mongoc-version-functions.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.h&lang=ru#line-30) · [Описание LMX: databases_mongo_c_driver.lmx:2121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-2121)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_708b6ea3ca496f2e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_get_micro_version`](../../docs/core_catalog/bindings/db.lm2#L9557)

  mongoc_get_micro_version:

  **Форма вызова [`mongoc_get_micro_version`](../../docs/core_catalog/bindings/db.lm2#L9557):**

  ```lm2
  db\document\mongo_c_driver\mongoc_get_micro_version()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вспомогательная function для возврата микроверсии библиотеки во время выполнения.

  </details>

  **Реализация C:** [mongoc-version-functions.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.c&lang=ru#line-51)

  Источник: [mongoc-version-functions.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.c&lang=ru#line-45) · [mongoc-version-functions.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.h&lang=ru#line-34) · [Адаптер LMX: db.lm2:9551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9551)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d8f7acbed96bcb13).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_get_minor_version`](../../docs/core_catalog/bindings/db.lm2#L9563)

  mongoc_get_minor_version:

  **Форма вызова [`mongoc_get_minor_version`](../../docs/core_catalog/bindings/db.lm2#L9563):**

  ```lm2
  db\document\mongo_c_driver\mongoc_get_minor_version()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вспомогательная function для возврата дополнительной версии библиотеки во время выполнения.

  </details>

  **Реализация C:** [mongoc-version-functions.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.c&lang=ru#line-40)

  Источник: [mongoc-version-functions.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.c&lang=ru#line-34) · [mongoc-version-functions.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.h&lang=ru#line-32) · [Адаптер LMX: db.lm2:9551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9551)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2d2a1fdcf00c9800).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_get_version`](../../docs/core_catalog/bindings/db.lm2#L9548)

  mongoc_get_version:

  **Форма вызова [`mongoc_get_version`](../../docs/core_catalog/bindings/db.lm2#L9548):**

  ```lm2
  db\document\mongo_c_driver\mongoc_get_version()
  ```

  <a id="worked-capi_3413b52c6eb58a36"></a>
  **Пример на LMX · `mongoc_get_version`**

  Сохраним адрес, возвращённый `mongoc_get_version`, и проверим его перед обращением к данным.

  ```lm2
  const: @char: address := db\document\mongo_c_driver\mongoc_get_version()
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вспомогательная function для возврата строковой версии библиотеки во время выполнения.

  </details>

  **Реализация C:** [mongoc-version-functions.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.c&lang=ru#line-62)

  Источник: [mongoc-version-functions.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.c&lang=ru#line-56) · [mongoc-version-functions.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-version-functions.h&lang=ru#line-36) · [Адаптер LMX: db.lm2:9542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-9542)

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

  Используйте отдельную базу MongoDB без обязательных TLS и SCRAM. Адрес подключения задаётся в командной строке. Лицензия примера — Apache-2.0 plus bundled third-party notices.

  **Реализация C:** [mongoc-init.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-init.c&lang=ru#line-159)

  Источник: [mongoc-init.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-init.h&lang=ru#line-30) · [Описание LMX: databases_mongo_c_driver.lmx:2176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-2176) · [example-client.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fexample-client.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5efa5b1f4dc30017).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_optional_copy`](../../docs/core_catalog/bindings/db.lm2#L2062)

  **Форма вызова [`mongoc_optional_copy`](../../docs/core_catalog/bindings/db.lm2#L2062):**

  ```lm2
  db\document\mongo_c_driver\mongoc_optional_copy(input_source input_copy)
  ```

  **Реализация C:** [mongoc-optional.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-optional.c&lang=ru#line-49)

  Источник: [mongoc-optional.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-optional.h&lang=ru#line-46) · [Адаптер LMX: db.lm2:2056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-2056)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7d9424b1dbbccffc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_optional_init`](../../docs/core_catalog/bindings/db.lm2#L12733)

  **Форма вызова [`mongoc_optional_init`](../../docs/core_catalog/bindings/db.lm2#L12733):**

  ```lm2
  db\document\mongo_c_driver\mongoc_optional_init(input_opt)
  ```

  **Реализация C:** [mongoc-optional.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-optional.c&lang=ru#line-20)

  Источник: [mongoc-optional.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-optional.h&lang=ru#line-34) · [Адаптер LMX: db.lm2:12729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-12729)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f4481a14ed02bda4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_optional_is_set`](../../docs/core_catalog/bindings/db.lm2#L11330)

  **Форма вызова [`mongoc_optional_is_set`](../../docs/core_catalog/bindings/db.lm2#L11330):**

  ```lm2
  db\document\mongo_c_driver\mongoc_optional_is_set(input_opt)
  ```

  **Реализация C:** [mongoc-optional.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-optional.c&lang=ru#line-27)

  Источник: [mongoc-optional.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-optional.h&lang=ru#line-37) · [Адаптер LMX: db.lm2:11324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-11324)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c5d664604fe9cb2e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_rand_add`](../../docs/core_catalog/bindings/db.lm2#L1556)

  **Форма вызова [`mongoc_rand_add`](../../docs/core_catalog/bindings/db.lm2#L1556):**

  ```lm2
  db\document\mongo_c_driver\mongoc_rand_add(input_buf input_num input_entropy)
  ```

  **Реализация C — варианты исходников:** [mongoc-rand-cng.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand-cng.c&lang=ru#line-67) · [mongoc-rand-common-crypto.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand-common-crypto.c&lang=ru#line-43) · [mongoc-rand-openssl.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand-openssl.c&lang=ru#line-54)

  Источник: [mongoc-rand.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand.h&lang=ru#line-33) · [Адаптер LMX: db.lm2:1548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1548)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2b9a0052b6cb0da8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_rand_seed`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_cc410caa12d965e2)

  **Форма вызова `mongoc_rand_seed`:** Не удалось разрешить извлечённое исходное объявление

  **Реализация C — варианты исходников:** [mongoc-rand-cng.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand-cng.c&lang=ru#line-59) · [mongoc-rand-common-crypto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand-common-crypto.c&lang=ru#line-37) · [mongoc-rand-openssl.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand-openssl.c&lang=ru#line-48)

  Источник: [mongoc-rand.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-rand.h&lang=ru#line-31) · [Описание LMX: databases_mongo_c_driver.lmx:2252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-2252)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cc410caa12d965e2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`db\document\mongoc_usleep_default_impl`](../../docs/core_catalog/bindings/db.lm2#L1583)

  **Форма вызова [`mongoc_usleep_default_impl`](../../docs/core_catalog/bindings/db.lm2#L1583):**

  ```lm2
  db\document\mongo_c_driver\mongoc_usleep_default_impl(input_usec input_user_data)
  ```

  **Реализация C:** [mongoc-util.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-util.c&lang=ru#line-120)

  Источник: [mongoc-sleep.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fsrc%2Fmongoc%2Fmongoc-sleep.h&lang=ru#line-35) · [Адаптер LMX: db.lm2:1577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-1577)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_295994f10c1fc334).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

[Все группы операторов](../operators.ru.md)
