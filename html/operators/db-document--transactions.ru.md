# Сессии, транзакции и гарантии

Сессии, транзакции и гарантии — библиотека MongoDB C Driver.

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\document`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| MongoDB C Driver | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3) | Построение BSON-документов и клиентский API MongoDB. |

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

- [`db\document\mongoc_client_session_abort_transaction`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21692)
- [`db\document\mongoc_client_session_advance_cluster_time`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21705)
- [`db\document\mongoc_client_session_advance_operation_time`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21718)
- [`db\document\mongoc_client_session_append`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21732)
- [`db\document\mongoc_client_session_commit_transaction`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21746)
- [`db\document\mongoc_client_session_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21760)
- [`db\document\mongoc_client_session_get_client`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21772)
- [`db\document\mongoc_client_session_get_cluster_time`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21784)
- [`db\document\mongoc_client_session_get_dirty`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21796)
- [`db\document\mongoc_client_session_get_lsid`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21808)
- [`db\document\mongoc_client_session_get_operation_time`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21820)
- [`db\document\mongoc_client_session_get_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21834)
- [`db\document\mongoc_client_session_get_server_id`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21846)
- [`db\document\mongoc_client_session_get_snapshot_time`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21858)
- [`db\document\mongoc_client_session_in_transaction`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21885)
- [`db\document\mongoc_client_session_start_transaction`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21897)
- [`db\document\mongoc_client_session_with_transaction`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21911)
- [`db\document\mongoc_client_start_session`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22101)

### Параметры сессии и транзакции

| Аргументы | Назначение и использование |
| --- | --- |
| `session` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `opts`, `txn_opts`, `read_concern`, `read_prefs`, `write_concern` | Объект настроек сессии/транзакции или требований к чтению и записи. Его заполняют перед запуском транзакции либо подключают к клиенту/базе. |
| `timestamp`, `increment`, `causal_consistency`, `snapshot`, `max_commit_time_ms` | Логическое время, режим причинной согласованности или snapshot и предел commit в миллисекундах. cb получает callback-контекст ctx при выполнении транзакции. |

- [`db\document\mongoc_session_opts_clone`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25189)
- [`db\document\mongoc_session_opts_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25201)
- [`db\document\mongoc_session_opts_get_causal_consistency`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25213)
- [`db\document\mongoc_session_opts_get_default_transaction_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25225)
- [`db\document\mongoc_session_opts_get_snapshot`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25237)
- [`db\document\mongoc_session_opts_get_snapshot_time`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25249)
- [`db\document\mongoc_session_opts_get_transaction_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25263)
- [`db\document\mongoc_session_opts_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25275)
- [`db\document\mongoc_session_opts_set_causal_consistency`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25286)
- [`db\document\mongoc_session_opts_set_default_transaction_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25299)
- [`db\document\mongoc_session_opts_set_snapshot`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25312)
- [`db\document\mongoc_session_opts_set_snapshot_time`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L25325)
- [`db\document\mongoc_transaction_opts_clone`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26259)
- [`db\document\mongoc_transaction_opts_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26271)
- [`db\document\mongoc_transaction_opts_get_max_commit_time_ms`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26283)
- [`db\document\mongoc_transaction_opts_get_read_concern`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26295)
- [`db\document\mongoc_transaction_opts_get_read_prefs`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26307)
- [`db\document\mongoc_transaction_opts_get_write_concern`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26319)
- [`db\document\mongoc_transaction_opts_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26331)
- [`db\document\mongoc_transaction_opts_set_max_commit_time_ms`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26342)
- [`db\document\mongoc_transaction_opts_set_read_concern`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26355)
- [`db\document\mongoc_transaction_opts_set_read_prefs`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26368)
- [`db\document\mongoc_transaction_opts_set_write_concern`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26381)

### Требования к читаемым данным

| Аргументы | Назначение и использование |
| --- | --- |
| `client`, `database` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `read_concern`, `rc` | Объект настроек сессии/транзакции или требований к чтению и записи. Его заполняют перед запуском транзакции либо подключают к клиенту/базе. |
| `level`, `doc` | Уровень чтения, требуемое подтверждение записи или выбор реплики. Таймаут записи измеряется в миллисекундах, допустимое отставание — в секундах; doc получает BSON-представление настроек. |

- [`db\document\mongoc_client_get_read_concern`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21309)
- [`db\document\mongoc_client_set_read_concern`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21981)
- [`db\document\mongoc_database_get_read_concern`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23199)
- [`db\document\mongoc_database_set_read_concern`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23310)
- [`db\document\mongoc_read_concern_append`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24699)
- [`db\document\mongoc_read_concern_copy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24712)
- [`db\document\mongoc_read_concern_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24724)
- [`db\document\mongoc_read_concern_get_level`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24736)
- [`db\document\mongoc_read_concern_is_default`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24748)
- [`db\document\mongoc_read_concern_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24760)
- [`db\document\mongoc_read_concern_set_level`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24771)
- [`db\document\mongoc_uri_get_read_concern`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26595)
- [`db\document\mongoc_uri_set_read_concern`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26961)

### Подтверждение записи

| Аргументы | Назначение и использование |
| --- | --- |
| `client`, `database` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `write_concern`, `wc` | Объект настроек сессии/транзакции или требований к чтению и записи. Его заполняют перед запуском транзакции либо подключают к клиенту/базе. |
| `wtimeout_msec`, `journal`, `w`, `tag`, `doc` | Уровень чтения, требуемое подтверждение записи или выбор реплики. Таймаут записи измеряется в миллисекундах, допустимое отставание — в секундах; doc получает BSON-представление настроек. |

- [`db\document\mongoc_client_get_write_concern`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21371)
- [`db\document\mongoc_client_set_write_concern`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22088)
- [`db\document\mongoc_database_get_write_concern`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23223)
- [`db\document\mongoc_database_set_write_concern`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23336)
- [`db\document\mongoc_uri_get_write_concern`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26703)
- [`db\document\mongoc_uri_set_write_concern`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27013)
- [`db\document\mongoc_write_concern_append`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27051)
- [`db\document\mongoc_write_concern_copy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27064)
- [`db\document\mongoc_write_concern_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27076)
- [`db\document\mongoc_write_concern_get_journal`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27088)
- [`db\document\mongoc_write_concern_get_w`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27100)
- [`db\document\mongoc_write_concern_get_wmajority`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27112)
- [`db\document\mongoc_write_concern_get_wtag`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27124)
- [`db\document\mongoc_write_concern_get_wtimeout`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27136)
- [`db\document\mongoc_write_concern_get_wtimeout_int64`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27148)
- [`db\document\mongoc_write_concern_is_acknowledged`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27160)
- [`db\document\mongoc_write_concern_is_default`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27172)
- [`db\document\mongoc_write_concern_is_valid`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27184)
- [`db\document\mongoc_write_concern_journal_is_set`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27196)
- [`db\document\mongoc_write_concern_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27208)
- [`db\document\mongoc_write_concern_set_journal`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27219)
- [`db\document\mongoc_write_concern_set_w`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27232)
- [`db\document\mongoc_write_concern_set_wmajority`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27245)
- [`db\document\mongoc_write_concern_set_wtag`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27258)
- [`db\document\mongoc_write_concern_set_wtimeout`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27271)
- [`db\document\mongoc_write_concern_set_wtimeout_int64`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L27284)

### Выбор узла для чтения

| Аргументы | Назначение и использование |
| --- | --- |
| `client`, `database` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `read_prefs`, `prefs` | Объект настроек сессии/транзакции или требований к чтению и записи. Его заполняют перед запуском транзакции либо подключают к клиенту/базе. |
| `tag`, `tags`, `read_mode`, `mode`, `hedge`, `max_staleness_seconds` | Уровень чтения, требуемое подтверждение записи или выбор реплики. Таймаут записи измеряется в миллисекундах, допустимое отставание — в секундах; doc получает BSON-представление настроек. |

- [`db\document\mongoc_client_get_read_prefs`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21321)
- [`db\document\mongoc_client_set_read_prefs`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21994)
- [`db\document\mongoc_database_get_read_prefs`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23211)
- [`db\document\mongoc_database_set_read_prefs`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23323)
- [`db\document\mongoc_read_prefs_add_tag`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24784)
- [`db\document\mongoc_read_prefs_copy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24797)
- [`db\document\mongoc_read_prefs_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24809)
- [`db\document\mongoc_read_prefs_get_hedge`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24821)
- [`db\document\mongoc_read_prefs_get_max_staleness_seconds`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24833)
- [`db\document\mongoc_read_prefs_get_mode`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24845)
- [`db\document\mongoc_read_prefs_get_tags`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24857)
- [`db\document\mongoc_read_prefs_is_valid`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24869)
- [`db\document\mongoc_read_prefs_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24881)
- [`db\document\mongoc_read_prefs_set_hedge`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24893)
- [`db\document\mongoc_read_prefs_set_max_staleness_seconds`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24906)
- [`db\document\mongoc_read_prefs_set_mode`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24919)
- [`db\document\mongoc_read_prefs_set_tags`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24932)
- [`db\document\mongoc_uri_get_read_prefs_t`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26607)
- [`db\document\mongoc_uri_set_read_prefs_t`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L26974)

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)
