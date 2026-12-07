# Сессии, транзакции и гарантии

Сессии, транзакции и гарантии — библиотека MongoDB C Driver.

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\document`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| MongoDB C Driver | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L769) | Построение BSON-документов и клиентский API MongoDB. |

<a id="purpose-transactions"></a>
## Сессии, транзакции и гарантии

Сессия связывает команды и транзакции. Read concern определяет требования к читаемым данным, write concern — к подтверждению записи, read preference — выбор узла для чтения.

### Сессии и ход транзакции

| Аргументы | Назначение и использование |
| --- | --- |
| `session`, `client`, `client_session` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error`, `reply` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `opts` | Объект настроек сессии/транзакции или требований к чтению и записи. Его заполняют перед запуском транзакции либо подключают к клиенту/базе. |
| `timestamp`, `increment`, `cluster_time`, `cb`, `ctx` | Логическое время, режим причинной согласованности или snapshot и предел commit в миллисекундах. cb получает callback-контекст ctx при выполнении транзакции. |

- [`db\document\mongoc_client_session_abort_transaction`](../../docs/core_catalog/bindings/db.lm2#L6492)

  **Форма вызова [`mongoc_client_session_abort_transaction`](../../docs/core_catalog/bindings/db.lm2#L6492):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_abort_transaction(input_session input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:170](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L170)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b1968cdfa796bc0c).

- [`db\document\mongoc_client_session_advance_cluster_time`](../../docs/core_catalog/bindings/db.lm2#L6433)

  **Форма вызова [`mongoc_client_session_advance_cluster_time`](../../docs/core_catalog/bindings/db.lm2#L6433):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_advance_cluster_time(input_session input_cluster_time)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:128](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2188314b631db7ba).

- [`db\document\mongoc_client_session_advance_operation_time`](../../docs/core_catalog/bindings/db.lm2#L6480)

  **Форма вызова [`mongoc_client_session_advance_operation_time`](../../docs/core_catalog/bindings/db.lm2#L6480):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_advance_operation_time(input_session input_timestamp input_increment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:145](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_eca3d66704460014).

- [`db\document\mongoc_client_session_append`](../../docs/core_catalog/bindings/db.lm2#L3537)

  **Форма вызова [`mongoc_client_session_append`](../../docs/core_catalog/bindings/db.lm2#L3537):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_append(input_client_session input_opts input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:173](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L173)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b9eff5b503de5f0e).

- [`db\document\mongoc_client_session_commit_transaction`](../../docs/core_catalog/bindings/db.lm2#L6506)

  **Форма вызова [`mongoc_client_session_commit_transaction`](../../docs/core_catalog/bindings/db.lm2#L6506):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_commit_transaction(input_session input_reply input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:167](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L167)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_55808d8d51544a8e).

- [`db\document\mongoc_client_session_destroy`](../../docs/core_catalog/bindings/db.lm2#L9963)

  **Форма вызова [`mongoc_client_session_destroy`](../../docs/core_catalog/bindings/db.lm2#L9963):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_destroy(input_session)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:182](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L182)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5354b988410e5a97).

- [`db\document\mongoc_client_session_get_client`](../../docs/core_catalog/bindings/db.lm2#L1968)

  **Форма вызова [`mongoc_client_session_get_client`](../../docs/core_catalog/bindings/db.lm2#L1968):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_get_client(input_session)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:116](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b23552013be4b0fe).

- [`db\document\mongoc_client_session_get_cluster_time`](../../docs/core_catalog/bindings/db.lm2#L1927)

  **Форма вызова [`mongoc_client_session_get_cluster_time`](../../docs/core_catalog/bindings/db.lm2#L1927):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_get_cluster_time(input_session)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:125](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L125)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_63cc8ad046424c50).

- [`db\document\mongoc_client_session_get_dirty`](../../docs/core_catalog/bindings/db.lm2#L9955)

  **Форма вызова [`mongoc_client_session_get_dirty`](../../docs/core_catalog/bindings/db.lm2#L9955):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_get_dirty(input_session)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:185](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L185)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_27f3286ddb63bf91).

- [`db\document\mongoc_client_session_get_lsid`](../../docs/core_catalog/bindings/db.lm2#L1932)

  **Форма вызова [`mongoc_client_session_get_lsid`](../../docs/core_catalog/bindings/db.lm2#L1932):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_get_lsid(input_session)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:122](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a82adc46dfda5f3c).

- [`db\document\mongoc_client_session_get_operation_time`](../../docs/core_catalog/bindings/db.lm2#L3566)

  **Форма вызова [`mongoc_client_session_get_operation_time`](../../docs/core_catalog/bindings/db.lm2#L3566):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_get_operation_time(input_session input_timestamp input_increment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:131](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7199bacefd2517dc).

- [`db\document\mongoc_client_session_get_opts`](../../docs/core_catalog/bindings/db.lm2#L1941)

  **Форма вызова [`mongoc_client_session_get_opts`](../../docs/core_catalog/bindings/db.lm2#L1941):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_get_opts(input_session)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:119](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f8023833b3af5a1f).

- [`db\document\mongoc_client_session_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L1959)

  **Форма вызова [`mongoc_client_session_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L1959):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_get_server_id(input_session)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:142](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L142)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_770ccad23d94fe0f).

- [`db\document\mongoc_client_session_get_snapshot_time`](../../docs/core_catalog/bindings/db.lm2#L3553)

  **Форма вызова [`mongoc_client_session_get_snapshot_time`](../../docs/core_catalog/bindings/db.lm2#L3553):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_get_snapshot_time(input_session input_timestamp input_increment input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:136](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0d809d0dcbf3edc5).

- [`db\document\mongoc_client_session_in_transaction`](../../docs/core_catalog/bindings/db.lm2#L1918)

  **Форма вызова [`mongoc_client_session_in_transaction`](../../docs/core_catalog/bindings/db.lm2#L1918):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_in_transaction(input_session)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:161](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3e50b925a7ab0e3a).

- [`db\document\mongoc_client_session_start_transaction`](../../docs/core_catalog/bindings/db.lm2#L6447)

  **Форма вызова [`mongoc_client_session_start_transaction`](../../docs/core_catalog/bindings/db.lm2#L6447):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_start_transaction(input_session input_opts input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:156](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fae81350b8cc960c).

- [`db\document\mongoc_client_session_with_transaction`](../../docs/core_catalog/bindings/db.lm2#L6467)

  **Форма вызова [`mongoc_client_session_with_transaction`](../../docs/core_catalog/bindings/db.lm2#L6467):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_session_with_transaction(input_session input_cb input_opts input_ctx input_reply input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:148](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f5bfbd039c9d5efe).

- [`db\document\mongoc_client_start_session`](../../docs/core_catalog/bindings/db.lm2#L6825)

  --------------------------------------------------------------------------

  **Результат:** Недавно выделенный mongoc_client_session_t.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_client_start_session`](../../docs/core_catalog/bindings/db.lm2#L6825):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_start_session(input_client input_opts input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client.c:1261](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.c#L1261) · [mongoc-client.h:179](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L179)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_adfef45c9dc3446b).

### Параметры сессии и транзакции

| Аргументы | Назначение и использование |
| --- | --- |
| `session` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `opts`, `txn_opts`, `read_concern`, `read_prefs`, `write_concern` | Объект настроек сессии/транзакции или требований к чтению и записи. Его заполняют перед запуском транзакции либо подключают к клиенту/базе. |
| `timestamp`, `increment`, `causal_consistency`, `snapshot`, `max_commit_time_ms` | Логическое время, режим причинной согласованности или snapshot и предел commit в миллисекундах. cb получает callback-контекст ctx при выполнении транзакции. |

- [`db\document\mongoc_session_opts_clone`](../../docs/core_catalog/bindings/db.lm2#L2503)

  **Форма вызова [`mongoc_session_opts_clone`](../../docs/core_catalog/bindings/db.lm2#L2503):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_clone(input_opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:110](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_30ef49d36847939f).

- [`db\document\mongoc_session_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10323)

  **Форма вызова [`mongoc_session_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10323):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_destroy(input_opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:113](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f0025c40aa2abc4d).

- [`db\document\mongoc_session_opts_get_causal_consistency`](../../docs/core_catalog/bindings/db.lm2#L2480)

  **Форма вызова [`mongoc_session_opts_get_causal_consistency`](../../docs/core_catalog/bindings/db.lm2#L2480):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_get_causal_consistency(input_opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:86](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e841d426c228b1a7).

- [`db\document\mongoc_session_opts_get_default_transaction_opts`](../../docs/core_catalog/bindings/db.lm2#L2494)

  **Форма вызова [`mongoc_session_opts_get_default_transaction_opts`](../../docs/core_catalog/bindings/db.lm2#L2494):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_get_default_transaction_opts(input_opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:104](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1733bcd4872a71de).

- [`db\document\mongoc_session_opts_get_snapshot`](../../docs/core_catalog/bindings/db.lm2#L2485)

  **Форма вызова [`mongoc_session_opts_get_snapshot`](../../docs/core_catalog/bindings/db.lm2#L2485):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_get_snapshot(input_opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:92](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9f3326b44fc5f719).

- [`db\document\mongoc_session_opts_get_snapshot_time`](../../docs/core_catalog/bindings/db.lm2#L3672)

  **Форма вызова [`mongoc_session_opts_get_snapshot_time`](../../docs/core_catalog/bindings/db.lm2#L3672):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_get_snapshot_time(input_opts input_timestamp input_increment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:98](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_092b8b6c6fe5af8d).

- [`db\document\mongoc_session_opts_get_transaction_opts`](../../docs/core_catalog/bindings/db.lm2#L1977)

  **Форма вызова [`mongoc_session_opts_get_transaction_opts`](../../docs/core_catalog/bindings/db.lm2#L1977):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_get_transaction_opts(input_session)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:107](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f5863d54332a10b8).

- [`db\document\mongoc_session_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9502)

  **Форма вызова [`mongoc_session_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9502):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_new()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [mongoc-client-session.h:80](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1356b091817fcee0).

- [`db\document\mongoc_session_opts_set_causal_consistency`](../../docs/core_catalog/bindings/db.lm2#L8474)

  **Форма вызова [`mongoc_session_opts_set_causal_consistency`](../../docs/core_catalog/bindings/db.lm2#L8474):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_set_causal_consistency(input_opts input_causal_consistency)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:83](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ab10b9f234e6a2ac).

- [`db\document\mongoc_session_opts_set_default_transaction_opts`](../../docs/core_catalog/bindings/db.lm2#L8495)

  **Форма вызова [`mongoc_session_opts_set_default_transaction_opts`](../../docs/core_catalog/bindings/db.lm2#L8495):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_set_default_transaction_opts(input_opts input_txn_opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:101](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d151fae7db23f3e9).

- [`db\document\mongoc_session_opts_set_snapshot`](../../docs/core_catalog/bindings/db.lm2#L8484)

  **Форма вызова [`mongoc_session_opts_set_snapshot`](../../docs/core_catalog/bindings/db.lm2#L8484):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_set_snapshot(input_opts input_snapshot)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:89](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0ed96e91b1dca508).

- [`db\document\mongoc_session_opts_set_snapshot_time`](../../docs/core_catalog/bindings/db.lm2#L8508)

  **Форма вызова [`mongoc_session_opts_set_snapshot_time`](../../docs/core_catalog/bindings/db.lm2#L8508):**

  ```lm2
  db\document\mongo_c_driver\mongoc_session_opts_set_snapshot_time(input_opts input_timestamp input_increment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:95](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_dbc64c4fc3b616a4).

- [`db\document\mongoc_transaction_opts_clone`](../../docs/core_catalog/bindings/db.lm2#L2622)

  **Форма вызова [`mongoc_transaction_opts_clone`](../../docs/core_catalog/bindings/db.lm2#L2622):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_clone(input_opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:50](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_75579f6d65d8c300).

- [`db\document\mongoc_transaction_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10524)

  **Форма вызова [`mongoc_transaction_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L10524):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_destroy(input_opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:53](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c35b8dc9321e2d0d).

- [`db\document\mongoc_transaction_opts_get_max_commit_time_ms`](../../docs/core_catalog/bindings/db.lm2#L10516)

  **Форма вызова [`mongoc_transaction_opts_get_max_commit_time_ms`](../../docs/core_catalog/bindings/db.lm2#L10516):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_get_max_commit_time_ms(input_opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:59](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2e1efca8e23761bf).

- [`db\document\mongoc_transaction_opts_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L2595)

  **Форма вызова [`mongoc_transaction_opts_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L2595):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_get_read_concern(input_opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:65](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_76aada975d9827c0).

- [`db\document\mongoc_transaction_opts_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L2604)

  **Форма вызова [`mongoc_transaction_opts_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L2604):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_get_read_prefs(input_opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:77](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b20035cf762650c9).

- [`db\document\mongoc_transaction_opts_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L2613)

  **Форма вызова [`mongoc_transaction_opts_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L2613):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_get_write_concern(input_opts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:71](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c99962f80a7fb3fa).

- [`db\document\mongoc_transaction_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9518)

  **Форма вызова [`mongoc_transaction_opts_new`](../../docs/core_catalog/bindings/db.lm2#L9518):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_new()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [mongoc-client-session.h:47](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_07cf12cb7c6412a3).

- [`db\document\mongoc_transaction_opts_set_max_commit_time_ms`](../../docs/core_catalog/bindings/db.lm2#L8897)

  **Форма вызова [`mongoc_transaction_opts_set_max_commit_time_ms`](../../docs/core_catalog/bindings/db.lm2#L8897):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_set_max_commit_time_ms(input_opts input_max_commit_time_ms)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:56](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5b7a60cd5c657f1b).

- [`db\document\mongoc_transaction_opts_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L8919)

  **Форма вызова [`mongoc_transaction_opts_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L8919):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_set_read_concern(input_opts input_read_concern)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:62](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_38b31a926127d7d0).

- [`db\document\mongoc_transaction_opts_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L8930)

  **Форма вызова [`mongoc_transaction_opts_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L8930):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_set_read_prefs(input_opts input_read_prefs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:74](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3d281155cc52648c).

- [`db\document\mongoc_transaction_opts_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L8908)

  **Форма вызова [`mongoc_transaction_opts_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L8908):**

  ```lm2
  db\document\mongo_c_driver\mongoc_transaction_opts_set_write_concern(input_opts input_write_concern)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client-session.h:68](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client-session.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fafe8280cd0933a8).

### Требования к читаемым данным

| Аргументы | Назначение и использование |
| --- | --- |
| `client`, `database` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `read_concern`, `rc` | Объект настроек сессии/транзакции или требований к чтению и записи. Его заполняют перед запуском транзакции либо подключают к клиенту/базе. |
| `level`, `doc` | Уровень чтения, требуемое подтверждение записи или выбор реплики. Таймаут записи измеряется в миллисекундах, допустимое отставание — в секундах; doc получает BSON-представление настроек. |

- [`db\document\mongoc_client_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L1999)

  --------------------------------------------------------------------------

  **Результат:** mongoc_read_concern_t, который не следует изменять или освобождать.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_client_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L1999):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_read_concern(input_client)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client.c:1537](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.c#L1537) · [mongoc-client.h:218](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L218)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fa7d55900f7860d6).

- [`db\document\mongoc_client_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L6557)

  --------------------------------------------------------------------------

  **Результат:** Нет.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_client_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L6557):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_read_concern(input_client input_read_concern)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client.c:1562](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.c#L1562) · [mongoc-client.h:221](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L221)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e482365e3defa3a5).

- [`db\document\mongoc_database_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L2136)

  --------------------------------------------------------------------------

  **Результат:** mongoc_read_concern_t, который не следует изменять или освобождать.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_database_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L2136):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_get_read_concern(input_database)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-database.c:503](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.c#L503) · [mongoc-database.h:131](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_58cab381b953d989).

- [`db\document\mongoc_database_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L7767)

  --------------------------------------------------------------------------

  **Результат:** Нет.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_database_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L7767):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_set_read_concern(input_database input_read_concern)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-database.c:528](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.c#L528) · [mongoc-database.h:134](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c227faaa14fe912d).

- [`db\document\mongoc_read_concern_append`](../../docs/core_catalog/bindings/db.lm2#L8399)

  mongoc_read_concern_append:

  **Форма вызова [`mongoc_read_concern_append`](../../docs/core_catalog/bindings/db.lm2#L8399):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_concern_append(input_read_concern input_doc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-read-concern.c:117](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-concern.c#L117) · [mongoc-read-concern.h:49](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-concern.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_acaf6a5cb682181a).

- [`db\document\mongoc_read_concern_copy`](../../docs/core_catalog/bindings/db.lm2#L2305)

  **Форма вызова [`mongoc_read_concern_copy`](../../docs/core_catalog/bindings/db.lm2#L2305):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_concern_copy(input_read_concern)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-read-concern.h:41](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-concern.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_aa9946a20aeb456b).

- [`db\document\mongoc_read_concern_destroy`](../../docs/core_catalog/bindings/db.lm2#L10285)

  mongoc_read_concern_destroy:

  **Форма вызова [`mongoc_read_concern_destroy`](../../docs/core_catalog/bindings/db.lm2#L10285):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_concern_destroy(input_read_concern)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-read-concern.c:65](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-concern.c#L65) · [mongoc-read-concern.h:43](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-concern.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_632f04f51e4b4889).

- [`db\document\mongoc_read_concern_get_level`](../../docs/core_catalog/bindings/db.lm2#L2296)

  **Форма вызова [`mongoc_read_concern_get_level`](../../docs/core_catalog/bindings/db.lm2#L2296):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_concern_get_level(input_read_concern)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-read-concern.h:45](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-concern.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c5f74ea630cd8b2f).

- [`db\document\mongoc_read_concern_is_default`](../../docs/core_catalog/bindings/db.lm2#L2287)

  mongoc_read_concern_is_default:

  **Форма вызова [`mongoc_read_concern_is_default`](../../docs/core_catalog/bindings/db.lm2#L2287):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_concern_is_default(input_read_concern)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-read-concern.c:146](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-concern.c#L146) · [mongoc-read-concern.h:51](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-concern.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f105d281b8fd6478).

- [`db\document\mongoc_read_concern_new`](../../docs/core_catalog/bindings/db.lm2#L9494)

  mongoc_read_concern_new:

  **Результат:** Недавно выделенный mongoc_read_concern_t. Его следует освободить с помощью mongoc_read_concern_destroy().

  **Форма вызова [`mongoc_read_concern_new`](../../docs/core_catalog/bindings/db.lm2#L9494):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_concern_new()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [mongoc-read-concern.c:30](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-concern.c#L30) · [mongoc-read-concern.h:39](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-concern.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0545975fead978a5).

- [`db\document\mongoc_read_concern_set_level`](../../docs/core_catalog/bindings/db.lm2#L8386)

  mongoc_read_concern_set_level:

  **Форма вызова [`mongoc_read_concern_set_level`](../../docs/core_catalog/bindings/db.lm2#L8386):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_concern_set_level(input_read_concern input_level)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-read-concern.c:91](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-concern.c#L91) · [mongoc-read-concern.h:47](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-concern.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6143f8da6f1b45e0).

- [`db\document\mongoc_uri_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L2728)

  **Форма вызова [`mongoc_uri_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L2728):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_read_concern(input_uri)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-uri.h:237](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L237)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9d6f2bfaea3f0498).

- [`db\document\mongoc_uri_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L9112)

  **Форма вызова [`mongoc_uri_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L9112):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_read_concern(input_uri input_rc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-uri.h:240](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L240)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a2a0ffd2b7f707e3).

### Подтверждение записи

| Аргументы | Назначение и использование |
| --- | --- |
| `client`, `database` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `write_concern`, `wc` | Объект настроек сессии/транзакции или требований к чтению и записи. Его заполняют перед запуском транзакции либо подключают к клиенту/базе. |
| `wtimeout_msec`, `journal`, `w`, `tag`, `doc` | Уровень чтения, требуемое подтверждение записи или выбор реплики. Таймаут записи измеряется в миллисекундах, допустимое отставание — в секундах; doc получает BSON-представление настроек. |

- [`db\document\mongoc_client_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L2034)

  --------------------------------------------------------------------------

  **Результат:** mongoc_write_concern_t, который не следует изменять или освобождать.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_client_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L2034):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_write_concern(input_client)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client.c:1482](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.c#L1482) · [mongoc-client.h:212](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L212)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_14b10aff38184498).

- [`db\document\mongoc_client_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L6582)

  --------------------------------------------------------------------------

  **Результат:** Нет.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_client_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L6582):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_write_concern(input_client input_write_concern)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client.c:1507](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.c#L1507) · [mongoc-client.h:215](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L215)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_477c593101e8f9c9).

- [`db\document\mongoc_database_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L2157)

  --------------------------------------------------------------------------

  **Результат:** mongoc_write_concern_t, который не следует изменять или освобождать.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_database_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L2157):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_get_write_concern(input_database)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-database.c:560](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.c#L560) · [mongoc-database.h:125](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L125)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ae9a5d81f703d5bf).

- [`db\document\mongoc_database_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L7618)

  --------------------------------------------------------------------------

  **Результат:** Нет.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_database_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L7618):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_set_write_concern(input_database input_write_concern)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-database.c:585](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.c#L585) · [mongoc-database.h:128](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e68d6d039cafa679).

- [`db\document\mongoc_uri_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L2746)

  **Форма вызова [`mongoc_uri_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L2746):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_write_concern(input_uri)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-uri.h:231](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L231)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a1e5cccf5122c83a).

- [`db\document\mongoc_uri_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L9101)

  **Форма вызова [`mongoc_uri_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L9101):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_write_concern(input_uri input_wc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-uri.h:234](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fff201e7df797ce8).

- [`db\document\mongoc_write_concern_append`](../../docs/core_catalog/bindings/db.lm2#L9195)

  mongoc_write_concern_append:

  **Форма вызова [`mongoc_write_concern_append`](../../docs/core_catalog/bindings/db.lm2#L9195):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_append(input_write_concern input_doc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-write-concern.c:405](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.c#L405) · [mongoc-write-concern.h:93](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8de3ae7862fa214e).

- [`db\document\mongoc_write_concern_copy`](../../docs/core_catalog/bindings/db.lm2#L2856)

  **Форма вызова [`mongoc_write_concern_copy`](../../docs/core_catalog/bindings/db.lm2#L2856):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_copy(input_write_concern)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-write-concern.h:42](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_023b1d8e096a3385).

- [`db\document\mongoc_write_concern_destroy`](../../docs/core_catalog/bindings/db.lm2#L10544)

  mongoc_write_concern_destroy:

  **Форма вызова [`mongoc_write_concern_destroy`](../../docs/core_catalog/bindings/db.lm2#L10544):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_destroy(input_write_concern)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-write-concern.c:72](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.c#L72) · [mongoc-write-concern.h:45](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2b80a53814a73201).

- [`db\document\mongoc_write_concern_get_journal`](../../docs/core_catalog/bindings/db.lm2#L2783)

  **Форма вызова [`mongoc_write_concern_get_journal`](../../docs/core_catalog/bindings/db.lm2#L2783):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_get_journal(input_write_concern)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-write-concern.h:48](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_71e1fb4cf0485a7f).

- [`db\document\mongoc_write_concern_get_w`](../../docs/core_catalog/bindings/db.lm2#L2824)

  **Форма вызова [`mongoc_write_concern_get_w`](../../docs/core_catalog/bindings/db.lm2#L2824):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_get_w(input_write_concern)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-write-concern.h:57](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bfdb5bbac5890857).

- [`db\document\mongoc_write_concern_get_wmajority`](../../docs/core_catalog/bindings/db.lm2#L2788)

  **Форма вызова [`mongoc_write_concern_get_wmajority`](../../docs/core_catalog/bindings/db.lm2#L2788):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_get_wmajority(input_write_concern)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-write-concern.h:81](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f4cf6eb395b1536b).

- [`db\document\mongoc_write_concern_get_wtag`](../../docs/core_catalog/bindings/db.lm2#L2847)

  **Форма вызова [`mongoc_write_concern_get_wtag`](../../docs/core_catalog/bindings/db.lm2#L2847):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_get_wtag(input_write_concern)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-write-concern.h:63](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a36859ef4e51b646).

- [`db\document\mongoc_write_concern_get_wtimeout`](../../docs/core_catalog/bindings/db.lm2#L2829)

  **Форма вызова [`mongoc_write_concern_get_wtimeout`](../../docs/core_catalog/bindings/db.lm2#L2829):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_get_wtimeout(input_write_concern)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-write-concern.h:69](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ec757b3567286e6a).

- [`db\document\mongoc_write_concern_get_wtimeout_int64`](../../docs/core_catalog/bindings/db.lm2#L2838)

  **Форма вызова [`mongoc_write_concern_get_wtimeout_int64`](../../docs/core_catalog/bindings/db.lm2#L2838):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_get_wtimeout_int64(input_write_concern)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-write-concern.h:72](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_35945b59f4dc5025).

- [`db\document\mongoc_write_concern_is_acknowledged`](../../docs/core_catalog/bindings/db.lm2#L2795)

  mongoc_write_concern_is_acknowledged:

  **Результат:** true, если должна быть отправлена команда getlasterror.

  **Форма вызова [`mongoc_write_concern_is_acknowledged`](../../docs/core_catalog/bindings/db.lm2#L2795):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_is_acknowledged(input_write_concern)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-write-concern.c:315](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.c#L315) · [mongoc-write-concern.h:87](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5396c662d2f7cc2c).

- [`db\document\mongoc_write_concern_is_default`](../../docs/core_catalog/bindings/db.lm2#L2802)

  mongoc_write_concern_is_default:

  **Форма вызова [`mongoc_write_concern_is_default`](../../docs/core_catalog/bindings/db.lm2#L2802):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_is_default(input_write_concern)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-write-concern.c:260](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.c#L260) · [mongoc-write-concern.h:96](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b09e4a1f54800ae3).

- [`db\document\mongoc_write_concern_is_valid`](../../docs/core_catalog/bindings/db.lm2#L2810)

  mongoc_write_concern_is_valid:

  **Результат:** true, если проблема записи действительна; в противном случае ложь.

  **Форма вызова [`mongoc_write_concern_is_valid`](../../docs/core_catalog/bindings/db.lm2#L2810):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_is_valid(input_write_concern)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-write-concern.c:334](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.c#L334) · [mongoc-write-concern.h:90](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f7ded853716b9051).

- [`db\document\mongoc_write_concern_journal_is_set`](../../docs/core_catalog/bindings/db.lm2#L2815)

  **Форма вызова [`mongoc_write_concern_journal_is_set`](../../docs/core_catalog/bindings/db.lm2#L2815):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_journal_is_set(input_write_concern)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-write-concern.h:51](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_06dbeddba5e1901a).

- [`db\document\mongoc_write_concern_new`](../../docs/core_catalog/bindings/db.lm2#L9528)

  mongoc_write_concern_new:

  **Результат:** Недавно выделенный mongoc_write_concern_t. Его следует освободить с помощью mongoc_write_concern_destroy().

  **Форма вызова [`mongoc_write_concern_new`](../../docs/core_catalog/bindings/db.lm2#L9528):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_new()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [mongoc-write-concern.c:31](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.c#L31) · [mongoc-write-concern.h:39](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_93a77fb3c20d950d).

- [`db\document\mongoc_write_concern_set_journal`](../../docs/core_catalog/bindings/db.lm2#L9125)

  mongoc_write_concern_set_journal:

  **Форма вызова [`mongoc_write_concern_set_journal`](../../docs/core_catalog/bindings/db.lm2#L9125):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_set_journal(input_write_concern input_journal)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-write-concern.c:102](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.c#L102) · [mongoc-write-concern.h:54](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_46e917ab3cfcf621).

- [`db\document\mongoc_write_concern_set_w`](../../docs/core_catalog/bindings/db.lm2#L9139)

  mongoc_write_concern_set_w:

  **Форма вызова [`mongoc_write_concern_set_w`](../../docs/core_catalog/bindings/db.lm2#L9139):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_set_w(input_write_concern input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-write-concern.c:127](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.c#L127) · [mongoc-write-concern.h:60](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_83cc99c721b0b730).

- [`db\document\mongoc_write_concern_set_wmajority`](../../docs/core_catalog/bindings/db.lm2#L9153)

  mongoc_write_concern_set_wmajority:

  **Форма вызова [`mongoc_write_concern_set_wmajority`](../../docs/core_catalog/bindings/db.lm2#L9153):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_set_wmajority(input_write_concern input_wtimeout_msec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-write-concern.c:191](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.c#L191) · [mongoc-write-concern.h:84](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4ae115f38a2c08e3).

- [`db\document\mongoc_write_concern_set_wtag`](../../docs/core_catalog/bindings/db.lm2#L9181)

  **Форма вызова [`mongoc_write_concern_set_wtag`](../../docs/core_catalog/bindings/db.lm2#L9181):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_set_wtag(input_write_concern input_tag)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-write-concern.h:66](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0b05e69e796cc4d1).

- [`db\document\mongoc_write_concern_set_wtimeout`](../../docs/core_catalog/bindings/db.lm2#L9159)

  **Форма вызова [`mongoc_write_concern_set_wtimeout`](../../docs/core_catalog/bindings/db.lm2#L9159):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_set_wtimeout(input_write_concern input_wtimeout_msec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-write-concern.h:75](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f74de6134c2b7900).

- [`db\document\mongoc_write_concern_set_wtimeout_int64`](../../docs/core_catalog/bindings/db.lm2#L9170)

  **Форма вызова [`mongoc_write_concern_set_wtimeout_int64`](../../docs/core_catalog/bindings/db.lm2#L9170):**

  ```lm2
  db\document\mongo_c_driver\mongoc_write_concern_set_wtimeout_int64(input_write_concern input_wtimeout_msec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-write-concern.h:78](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-write-concern.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a6412d94e08fcdc4).

### Выбор узла для чтения

| Аргументы | Назначение и использование |
| --- | --- |
| `client`, `database` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `read_prefs`, `prefs` | Объект настроек сессии/транзакции или требований к чтению и записи. Его заполняют перед запуском транзакции либо подключают к клиенту/базе. |
| `tag`, `tags`, `read_mode`, `mode`, `hedge`, `max_staleness_seconds` | Уровень чтения, требуемое подтверждение записи или выбор реплики. Таймаут записи измеряется в миллисекундах, допустимое отставание — в секундах; doc получает BSON-представление настроек. |

- [`db\document\mongoc_client_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L2010)

  --------------------------------------------------------------------------

  **Результат:** Нет.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_client_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L2010):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_get_read_prefs(input_client)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client.c:1592](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.c#L1592) · [mongoc-client.h:224](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L224)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9faa6924f608c15a).

- [`db\document\mongoc_client_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L6742)

  --------------------------------------------------------------------------

  **Результат:** Нет.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_client_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L6742):**

  ```lm2
  db\document\mongo_c_driver\mongoc_client_set_read_prefs(input_client input_read_prefs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-client.c:1617](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.c#L1617) · [mongoc-client.h:227](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-client.h#L227)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6db669001f321e49).

- [`db\document\mongoc_database_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L2145)

  **Форма вызова [`mongoc_database_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L2145):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_get_read_prefs(input_database)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-database.h:119](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d3bdc7ba1a153b15).

- [`db\document\mongoc_database_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L7713)

  --------------------------------------------------------------------------

  **Результат:** Нет.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`mongoc_database_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L7713):**

  ```lm2
  db\document\mongo_c_driver\mongoc_database_set_read_prefs(input_database input_read_prefs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-database.c:471](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.c#L471) · [mongoc-database.h:122](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-database.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1e3e7c19417fcc2a).

- [`db\document\mongoc_read_prefs_add_tag`](../../docs/core_catalog/bindings/db.lm2#L8421)

  **Форма вызова [`mongoc_read_prefs_add_tag`](../../docs/core_catalog/bindings/db.lm2#L8421):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_add_tag(input_read_prefs input_tag)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-read-prefs.h:72](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8c5db5362de5938d).

- [`db\document\mongoc_read_prefs_copy`](../../docs/core_catalog/bindings/db.lm2#L2351)

  **Форма вызова [`mongoc_read_prefs_copy`](../../docs/core_catalog/bindings/db.lm2#L2351):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_copy(input_read_prefs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-read-prefs.h:54](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8538c81542f84ac6).

- [`db\document\mongoc_read_prefs_destroy`](../../docs/core_catalog/bindings/db.lm2#L10294)

  **Форма вызова [`mongoc_read_prefs_destroy`](../../docs/core_catalog/bindings/db.lm2#L10294):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_destroy(input_read_prefs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-read-prefs.h:57](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_12d80036c2c92723).

- [`db\document\mongoc_read_prefs_get_hedge`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_3cabf8d54f87447c)

  **Форма вызова `mongoc_read_prefs_get_hedge`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  Источник: [mongoc-read-prefs.h:81](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3cabf8d54f87447c).

- [`db\document\mongoc_read_prefs_get_max_staleness_seconds`](../../docs/core_catalog/bindings/db.lm2#L2324)

  **Форма вызова [`mongoc_read_prefs_get_max_staleness_seconds`](../../docs/core_catalog/bindings/db.lm2#L2324):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_get_max_staleness_seconds(input_read_prefs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-read-prefs.h:75](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7b1dbfe57c52e1a9).

- [`db\document\mongoc_read_prefs_get_mode`](../../docs/core_catalog/bindings/db.lm2#L2342)

  **Форма вызова [`mongoc_read_prefs_get_mode`](../../docs/core_catalog/bindings/db.lm2#L2342):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_get_mode(input_read_prefs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-read-prefs.h:60](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bd1895c9af548ca1).

- [`db\document\mongoc_read_prefs_get_tags`](../../docs/core_catalog/bindings/db.lm2#L2333)

  **Форма вызова [`mongoc_read_prefs_get_tags`](../../docs/core_catalog/bindings/db.lm2#L2333):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_get_tags(input_read_prefs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-read-prefs.h:66](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_701c57a7c51c3208).

- [`db\document\mongoc_read_prefs_is_valid`](../../docs/core_catalog/bindings/db.lm2#L2315)

  **Форма вызова [`mongoc_read_prefs_is_valid`](../../docs/core_catalog/bindings/db.lm2#L2315):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_is_valid(input_read_prefs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-read-prefs.h:87](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3c162ebeb3f361db).

- [`db\document\mongoc_read_prefs_new`](../../docs/core_catalog/bindings/db.lm2#L2942)

  **Форма вызова [`mongoc_read_prefs_new`](../../docs/core_catalog/bindings/db.lm2#L2942):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_new(input_read_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-read-prefs.h:51](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ceefae859e567c97).

- [`db\document\mongoc_read_prefs_set_hedge`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_8529bcffcb548468)

  **Форма вызова `mongoc_read_prefs_set_hedge`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  Источник: [mongoc-read-prefs.h:84](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8529bcffcb548468).

- [`db\document\mongoc_read_prefs_set_max_staleness_seconds`](../../docs/core_catalog/bindings/db.lm2#L8410)

  **Форма вызова [`mongoc_read_prefs_set_max_staleness_seconds`](../../docs/core_catalog/bindings/db.lm2#L8410):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_set_max_staleness_seconds(input_read_prefs input_max_staleness_seconds)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-read-prefs.h:78](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_06b590f9cce35f35).

- [`db\document\mongoc_read_prefs_set_mode`](../../docs/core_catalog/bindings/db.lm2#L8442)

  **Форма вызова [`mongoc_read_prefs_set_mode`](../../docs/core_catalog/bindings/db.lm2#L8442):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_set_mode(input_read_prefs input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-read-prefs.h:63](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f08c8abe86df083d).

- [`db\document\mongoc_read_prefs_set_tags`](../../docs/core_catalog/bindings/db.lm2#L8431)

  **Форма вызова [`mongoc_read_prefs_set_tags`](../../docs/core_catalog/bindings/db.lm2#L8431):**

  ```lm2
  db\document\mongo_c_driver\mongoc_read_prefs_set_tags(input_read_prefs input_tags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-read-prefs.h:69](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-read-prefs.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d63ab2fd82bb48ab).

- [`db\document\mongoc_uri_get_read_prefs_t`](../../docs/core_catalog/bindings/db.lm2#L2737)

  **Форма вызова [`mongoc_uri_get_read_prefs_t`](../../docs/core_catalog/bindings/db.lm2#L2737):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_get_read_prefs_t(input_uri)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-uri.h:225](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L225)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_11eb7244c817011b).

- [`db\document\mongoc_uri_set_read_prefs_t`](../../docs/core_catalog/bindings/db.lm2#L9090)

  **Форма вызова [`mongoc_uri_set_read_prefs_t`](../../docs/core_catalog/bindings/db.lm2#L9090):**

  ```lm2
  db\document\mongo_c_driver\mongoc_uri_set_read_prefs_t(input_uri input_prefs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mongoc-uri.h:228](https://github.com/mongodb/mongo-c-driver/blob/78e3c959caab2d4e5c86b4a18ec7951ba216d946/src/libmongoc/src/mongoc/mongoc-uri.h#L228)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9cce440b5e8a2198).

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)
