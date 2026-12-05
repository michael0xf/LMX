# Пакетные изменения

Пакетные изменения — библиотека MongoDB C Driver.

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)

Группа: `db\document`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| MongoDB C Driver | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3) | Построение BSON-документов и клиентский API MongoDB. |

<a id="purpose-bulk"></a>
## Пакетные изменения

Пакет сначала наполняют моделями вставки, обновления или удаления, затем выполняют. Параметры пакета задают порядок обработки, а результат хранит счётчики и ошибки отдельных действий.

### Модели вставки

- `db\document\mongoc_bulk_operation_insert`
- `db\document\mongoc_bulk_operation_insert_with_opts`
- `db\document\mongoc_bulkwrite_append_insertone`
- `db\document\mongoc_bulkwrite_insertoneopts_destroy`
- `db\document\mongoc_bulkwrite_insertoneopts_new`
- `db\document\mongoc_bulkwriteresult_insertedcount`
- `db\document\mongoc_bulkwriteresult_insertresults`

### Модели обновления и замены

- `db\document\mongoc_bulk_operation_replace_one`
- `db\document\mongoc_bulk_operation_replace_one_with_opts`
- `db\document\mongoc_bulk_operation_update`
- `db\document\mongoc_bulk_operation_update_many_with_opts`
- `db\document\mongoc_bulk_operation_update_one`
- `db\document\mongoc_bulk_operation_update_one_with_opts`
- `db\document\mongoc_bulkwrite_append_replaceone`
- `db\document\mongoc_bulkwrite_append_updatemany`
- `db\document\mongoc_bulkwrite_append_updateone`
- `db\document\mongoc_bulkwrite_replaceoneopts_destroy`
- `db\document\mongoc_bulkwrite_replaceoneopts_new`
- `db\document\mongoc_bulkwrite_replaceoneopts_set_collation`
- `db\document\mongoc_bulkwrite_replaceoneopts_set_hint`
- `db\document\mongoc_bulkwrite_replaceoneopts_set_sort`
- `db\document\mongoc_bulkwrite_replaceoneopts_set_upsert`
- `db\document\mongoc_bulkwrite_updatemanyopts_destroy`
- `db\document\mongoc_bulkwrite_updatemanyopts_new`
- `db\document\mongoc_bulkwrite_updatemanyopts_set_arrayfilters`
- `db\document\mongoc_bulkwrite_updatemanyopts_set_collation`
- `db\document\mongoc_bulkwrite_updatemanyopts_set_hint`
- `db\document\mongoc_bulkwrite_updatemanyopts_set_upsert`
- `db\document\mongoc_bulkwrite_updateoneopts_destroy`
- `db\document\mongoc_bulkwrite_updateoneopts_new`
- `db\document\mongoc_bulkwrite_updateoneopts_set_arrayfilters`
- `db\document\mongoc_bulkwrite_updateoneopts_set_collation`
- `db\document\mongoc_bulkwrite_updateoneopts_set_hint`
- `db\document\mongoc_bulkwrite_updateoneopts_set_sort`
- `db\document\mongoc_bulkwrite_updateoneopts_set_upsert`
- `db\document\mongoc_bulkwriteresult_updateresults`
- `db\document\mongoc_collection_find_and_modify`
- `db\document\mongoc_collection_find_and_modify_with_opts`
- `db\document\mongoc_find_and_modify_opts_append`
- `db\document\mongoc_find_and_modify_opts_destroy`
- `db\document\mongoc_find_and_modify_opts_get_bypass_document_validation`
- `db\document\mongoc_find_and_modify_opts_get_extra`
- `db\document\mongoc_find_and_modify_opts_get_fields`
- `db\document\mongoc_find_and_modify_opts_get_flags`
- `db\document\mongoc_find_and_modify_opts_get_max_time_ms`
- `db\document\mongoc_find_and_modify_opts_get_sort`
- `db\document\mongoc_find_and_modify_opts_get_update`
- `db\document\mongoc_find_and_modify_opts_new`
- `db\document\mongoc_find_and_modify_opts_set_bypass_document_validation`
- `db\document\mongoc_find_and_modify_opts_set_fields`
- `db\document\mongoc_find_and_modify_opts_set_flags`
- `db\document\mongoc_find_and_modify_opts_set_max_time_ms`
- `db\document\mongoc_find_and_modify_opts_set_sort`
- `db\document\mongoc_find_and_modify_opts_set_update`

### Модели удаления

- `db\document\mongoc_bulk_operation_remove`
- `db\document\mongoc_bulk_operation_remove_many_with_opts`
- `db\document\mongoc_bulk_operation_remove_one`
- `db\document\mongoc_bulk_operation_remove_one_with_opts`
- `db\document\mongoc_bulkwrite_append_deletemany`
- `db\document\mongoc_bulkwrite_append_deleteone`
- `db\document\mongoc_bulkwrite_deletemanyopts_destroy`
- `db\document\mongoc_bulkwrite_deletemanyopts_new`
- `db\document\mongoc_bulkwrite_deletemanyopts_set_collation`
- `db\document\mongoc_bulkwrite_deletemanyopts_set_hint`
- `db\document\mongoc_bulkwrite_deleteoneopts_destroy`
- `db\document\mongoc_bulkwrite_deleteoneopts_new`
- `db\document\mongoc_bulkwrite_deleteoneopts_set_collation`
- `db\document\mongoc_bulkwrite_deleteoneopts_set_hint`
- `db\document\mongoc_bulkwriteresult_deletedcount`
- `db\document\mongoc_bulkwriteresult_deleteresults`

### Выполнение и результат пакета

- `db\document\mongoc_bulk_operation_execute`
- `db\document\mongoc_bulkwrite_execute`
- `db\document\mongoc_bulkwriteexception_destroy`
- `db\document\mongoc_bulkwriteopts_set_verboseresults`
- `db\document\mongoc_bulkwriteresult_destroy`
- `db\document\mongoc_bulkwriteresult_matchedcount`
- `db\document\mongoc_bulkwriteresult_modifiedcount`
- `db\document\mongoc_bulkwriteresult_serverid`
- `db\document\mongoc_bulkwriteresult_upsertedcount`

### Настройки и время жизни пакета

- `db\document\mongoc_bulk_operation_destroy`
- `db\document\mongoc_bulk_operation_get_bypass_document_validation`
- `db\document\mongoc_bulk_operation_get_collection`
- `db\document\mongoc_bulk_operation_get_comment`
- `db\document\mongoc_bulk_operation_get_database`
- `db\document\mongoc_bulk_operation_get_let`
- `db\document\mongoc_bulk_operation_get_server_id`
- `db\document\mongoc_bulk_operation_get_write_concern`
- `db\document\mongoc_bulk_operation_new`
- `db\document\mongoc_bulk_operation_set_bypass_document_validation`
- `db\document\mongoc_bulk_operation_set_client`
- `db\document\mongoc_bulk_operation_set_client_session`
- `db\document\mongoc_bulk_operation_set_collection`
- `db\document\mongoc_bulk_operation_set_comment`
- `db\document\mongoc_bulk_operation_set_database`
- `db\document\mongoc_bulk_operation_set_let`
- `db\document\mongoc_bulk_operation_set_server_id`
- `db\document\mongoc_bulk_operation_set_write_concern`
- `db\document\mongoc_bulkwrite_check_acknowledged`
- `db\document\mongoc_bulkwrite_destroy`
- `db\document\mongoc_bulkwrite_new`
- `db\document\mongoc_bulkwrite_serverid`
- `db\document\mongoc_bulkwrite_set_client`
- `db\document\mongoc_bulkwrite_set_session`
- `db\document\mongoc_bulkwriteopts_destroy`
- `db\document\mongoc_bulkwriteopts_new`
- `db\document\mongoc_bulkwriteopts_set_bypassdocumentvalidation`
- `db\document\mongoc_bulkwriteopts_set_comment`
- `db\document\mongoc_bulkwriteopts_set_extra`
- `db\document\mongoc_bulkwriteopts_set_let`
- `db\document\mongoc_bulkwriteopts_set_ordered`
- `db\document\mongoc_bulkwriteopts_set_serverid`
- `db\document\mongoc_bulkwriteopts_set_writeconcern`
- `db\document\mongoc_client_bulkwrite_new`
- `db\document\mongoc_collection_create_bulk_operation_with_opts`

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)
