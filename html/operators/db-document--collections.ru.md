# Коллекции, запросы и индексы

Коллекции, запросы и индексы — библиотека MongoDB C Driver.

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)

Группа: `db\document`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| MongoDB C Driver | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3) | Построение BSON-документов и клиентский API MongoDB. |

<a id="purpose-collections"></a>
## Коллекции, запросы и индексы

Коллекцию получают из клиента или базы. Запросы выбирают документы, операции изменения обновляют содержимое, а индексы задают пути поиска. Описания имён в протоколе обслуживают отправку этих команд.

### Создание и поиск коллекции

- `db\document\mongoc_collection_copy`
- `db\document\mongoc_collection_create_indexes_with_opts`
- `db\document\mongoc_collection_destroy`
- `db\document\mongoc_collection_drop`
- `db\document\mongoc_collection_drop_index`
- `db\document\mongoc_collection_drop_index_with_opts`
- `db\document\mongoc_collection_drop_with_opts`
- `db\document\mongoc_collection_find_indexes_with_opts`
- `db\document\mongoc_collection_get_name`
- `db\document\mongoc_collection_get_read_concern`
- `db\document\mongoc_collection_get_read_prefs`
- `db\document\mongoc_collection_get_write_concern`
- `db\document\mongoc_collection_rename`
- `db\document\mongoc_collection_rename_with_opts`
- `db\document\mongoc_database_aggregate`
- `db\document\mongoc_database_create_collection`
- `db\document\mongoc_database_find_collections_with_opts`
- `db\document\mongoc_database_get_collection`
- `db\document\mongoc_database_get_collection_names_with_opts`
- `db\document\mongoc_database_has_collection`

### Поиск, подсчёт и агрегация

- `db\document\mongoc_collection_aggregate`
- `db\document\mongoc_collection_count_documents`
- `db\document\mongoc_collection_find_with_opts`
- `db\document\mongoc_collection_read_command_with_opts`
- `db\document\mongoc_collection_watch`

### Изменение документов и команды

- `db\document\mongoc_collection_command_simple`
- `db\document\mongoc_collection_command_with_opts`
- `db\document\mongoc_collection_delete_many`
- `db\document\mongoc_collection_delete_one`
- `db\document\mongoc_collection_estimated_document_count`
- `db\document\mongoc_collection_insert`
- `db\document\mongoc_collection_insert_many`
- `db\document\mongoc_collection_insert_one`
- `db\document\mongoc_collection_keys_to_index_string`
- `db\document\mongoc_collection_read_write_command_with_opts`
- `db\document\mongoc_collection_remove`
- `db\document\mongoc_collection_replace_one`
- `db\document\mongoc_collection_set_read_concern`
- `db\document\mongoc_collection_set_read_prefs`
- `db\document\mongoc_collection_set_write_concern`
- `db\document\mongoc_collection_update`
- `db\document\mongoc_collection_update_many`
- `db\document\mongoc_collection_update_one`
- `db\document\mongoc_collection_write_command_with_opts`

### Имена коллекций в протоколе

- `db\document\mcd_nsinfo_append`
- `db\document\mcd_nsinfo_as_document_sequence`
- `db\document\mcd_nsinfo_destroy`
- `db\document\mcd_nsinfo_find`
- `db\document\mcd_nsinfo_get_bson_size`
- `db\document\mcd_nsinfo_new`
- `db\document\mcd_rpc_op_delete_get_full_collection_name`
- `db\document\mcd_rpc_op_delete_set_full_collection_name`
- `db\document\mcd_rpc_op_get_more_get_full_collection_name`
- `db\document\mcd_rpc_op_get_more_set_full_collection_name`
- `db\document\mcd_rpc_op_insert_get_full_collection_name`
- `db\document\mcd_rpc_op_insert_set_full_collection_name`
- `db\document\mcd_rpc_op_query_get_flags`
- `db\document\mcd_rpc_op_query_get_full_collection_name`
- `db\document\mcd_rpc_op_query_get_number_to_return`
- `db\document\mcd_rpc_op_query_get_number_to_skip`
- `db\document\mcd_rpc_op_query_get_query`
- `db\document\mcd_rpc_op_query_get_return_fields_selector`
- `db\document\mcd_rpc_op_query_set_flags`
- `db\document\mcd_rpc_op_query_set_full_collection_name`
- `db\document\mcd_rpc_op_query_set_number_to_return`
- `db\document\mcd_rpc_op_query_set_number_to_skip`
- `db\document\mcd_rpc_op_query_set_query`
- `db\document\mcd_rpc_op_query_set_return_fields_selector`
- `db\document\mcd_rpc_op_update_get_full_collection_name`
- `db\document\mcd_rpc_op_update_set_full_collection_name`
- `db\document\mongoc_client_get_collection`
- `db\document\mongoc_index_model_destroy`
- `db\document\mongoc_index_model_new`

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)
