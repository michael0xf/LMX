# Сессии, транзакции и гарантии

Сессии, транзакции и гарантии — библиотека MongoDB C Driver.

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)

Группа: `db\document`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| MongoDB C Driver | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3) | Построение BSON-документов и клиентский API MongoDB. |

<a id="purpose-transactions"></a>
## Сессии, транзакции и гарантии

Сессия связывает команды и транзакции. Read concern определяет требования к читаемым данным, write concern — к подтверждению записи, read preference — выбор узла для чтения.

### Сессии и ход транзакции

- `db\document\mongoc_client_session_abort_transaction`
- `db\document\mongoc_client_session_advance_cluster_time`
- `db\document\mongoc_client_session_advance_operation_time`
- `db\document\mongoc_client_session_append`
- `db\document\mongoc_client_session_commit_transaction`
- `db\document\mongoc_client_session_destroy`
- `db\document\mongoc_client_session_get_client`
- `db\document\mongoc_client_session_get_cluster_time`
- `db\document\mongoc_client_session_get_dirty`
- `db\document\mongoc_client_session_get_lsid`
- `db\document\mongoc_client_session_get_operation_time`
- `db\document\mongoc_client_session_get_opts`
- `db\document\mongoc_client_session_get_server_id`
- `db\document\mongoc_client_session_get_snapshot_time`
- `db\document\mongoc_client_session_in_transaction`
- `db\document\mongoc_client_session_start_transaction`
- `db\document\mongoc_client_session_with_transaction`
- `db\document\mongoc_client_start_session`

### Параметры сессии и транзакции

- `db\document\mongoc_session_opts_clone`
- `db\document\mongoc_session_opts_destroy`
- `db\document\mongoc_session_opts_get_causal_consistency`
- `db\document\mongoc_session_opts_get_default_transaction_opts`
- `db\document\mongoc_session_opts_get_snapshot`
- `db\document\mongoc_session_opts_get_snapshot_time`
- `db\document\mongoc_session_opts_get_transaction_opts`
- `db\document\mongoc_session_opts_new`
- `db\document\mongoc_session_opts_set_causal_consistency`
- `db\document\mongoc_session_opts_set_default_transaction_opts`
- `db\document\mongoc_session_opts_set_snapshot`
- `db\document\mongoc_session_opts_set_snapshot_time`
- `db\document\mongoc_transaction_opts_clone`
- `db\document\mongoc_transaction_opts_destroy`
- `db\document\mongoc_transaction_opts_get_max_commit_time_ms`
- `db\document\mongoc_transaction_opts_get_read_concern`
- `db\document\mongoc_transaction_opts_get_read_prefs`
- `db\document\mongoc_transaction_opts_get_write_concern`
- `db\document\mongoc_transaction_opts_new`
- `db\document\mongoc_transaction_opts_set_max_commit_time_ms`
- `db\document\mongoc_transaction_opts_set_read_concern`
- `db\document\mongoc_transaction_opts_set_read_prefs`
- `db\document\mongoc_transaction_opts_set_write_concern`

### Требования к читаемым данным

- `db\document\mongoc_client_get_read_concern`
- `db\document\mongoc_client_set_read_concern`
- `db\document\mongoc_database_get_read_concern`
- `db\document\mongoc_database_set_read_concern`
- `db\document\mongoc_read_concern_append`
- `db\document\mongoc_read_concern_copy`
- `db\document\mongoc_read_concern_destroy`
- `db\document\mongoc_read_concern_get_level`
- `db\document\mongoc_read_concern_is_default`
- `db\document\mongoc_read_concern_new`
- `db\document\mongoc_read_concern_set_level`
- `db\document\mongoc_uri_get_read_concern`
- `db\document\mongoc_uri_set_read_concern`

### Подтверждение записи

- `db\document\mongoc_client_get_write_concern`
- `db\document\mongoc_client_set_write_concern`
- `db\document\mongoc_database_get_write_concern`
- `db\document\mongoc_database_set_write_concern`
- `db\document\mongoc_uri_get_write_concern`
- `db\document\mongoc_uri_set_write_concern`
- `db\document\mongoc_write_concern_append`
- `db\document\mongoc_write_concern_copy`
- `db\document\mongoc_write_concern_destroy`
- `db\document\mongoc_write_concern_get_journal`
- `db\document\mongoc_write_concern_get_w`
- `db\document\mongoc_write_concern_get_wmajority`
- `db\document\mongoc_write_concern_get_wtag`
- `db\document\mongoc_write_concern_get_wtimeout`
- `db\document\mongoc_write_concern_get_wtimeout_int64`
- `db\document\mongoc_write_concern_is_acknowledged`
- `db\document\mongoc_write_concern_is_default`
- `db\document\mongoc_write_concern_is_valid`
- `db\document\mongoc_write_concern_journal_is_set`
- `db\document\mongoc_write_concern_new`
- `db\document\mongoc_write_concern_set_journal`
- `db\document\mongoc_write_concern_set_w`
- `db\document\mongoc_write_concern_set_wmajority`
- `db\document\mongoc_write_concern_set_wtag`
- `db\document\mongoc_write_concern_set_wtimeout`
- `db\document\mongoc_write_concern_set_wtimeout_int64`

### Выбор узла для чтения

- `db\document\mongoc_client_get_read_prefs`
- `db\document\mongoc_client_set_read_prefs`
- `db\document\mongoc_database_get_read_prefs`
- `db\document\mongoc_database_set_read_prefs`
- `db\document\mongoc_read_prefs_add_tag`
- `db\document\mongoc_read_prefs_copy`
- `db\document\mongoc_read_prefs_destroy`
- `db\document\mongoc_read_prefs_get_hedge`
- `db\document\mongoc_read_prefs_get_max_staleness_seconds`
- `db\document\mongoc_read_prefs_get_mode`
- `db\document\mongoc_read_prefs_get_tags`
- `db\document\mongoc_read_prefs_is_valid`
- `db\document\mongoc_read_prefs_new`
- `db\document\mongoc_read_prefs_set_hedge`
- `db\document\mongoc_read_prefs_set_max_staleness_seconds`
- `db\document\mongoc_read_prefs_set_mode`
- `db\document\mongoc_read_prefs_set_tags`
- `db\document\mongoc_uri_get_read_prefs_t`
- `db\document\mongoc_uri_set_read_prefs_t`

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)
