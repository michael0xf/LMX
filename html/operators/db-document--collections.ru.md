# Коллекции, запросы и индексы

Коллекции, запросы и индексы — библиотека MongoDB C Driver.

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\document`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| MongoDB C Driver | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3) | Построение BSON-документов и клиентский API MongoDB. |

<a id="purpose-collections"></a>
## Коллекции, запросы и индексы

Коллекцию получают из клиента или базы. Запросы выбирают документы, операции изменения обновляют содержимое, а индексы задают пути поиска. Описания имён в протоколе обслуживают отправку этих команд.

### Создание и поиск коллекции

| Аргументы | Назначение и использование |
| --- | --- |
| `collection`, `database`, `db` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error`, `reply` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `name` | Имя базы/коллекции либо адрес и параметры подключения. URI-методы читают или меняют отдельную option; fallback возвращается при отсутствии значения. |
| `pipeline` | BSON-описание команды, pipeline, условия выбора или новых данных. Для нескольких документов n_documents задаёт число элементов массива. |
| `opts`, `options`, `read_prefs` | Опции выполнения и правила чтения/подтверждения записи. Передают готовый документ опций или подготовленный объект read/write concern нужной операции. |
| `index_name`, `new_db`, `new_name`, `drop_target_before_rename`, `models`, `n_models` | Имя индекса, новые база/имя коллекции или массив моделей индексов с их числом. Флаг rename задаёт обработку существующей целевой коллекции. |

- [`db\document\mongoc_collection_copy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22195)
- [`db\document\mongoc_collection_create_indexes_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22237)
- [`db\document\mongoc_collection_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22286)
- [`db\document\mongoc_collection_drop`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22298)
- [`db\document\mongoc_collection_drop_index`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22311)
- [`db\document\mongoc_collection_drop_index_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22325)
- [`db\document\mongoc_collection_drop_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22340)
- [`db\document\mongoc_collection_find_indexes_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22407)
- [`db\document\mongoc_collection_get_name`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22435)
- [`db\document\mongoc_collection_get_read_concern`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22447)
- [`db\document\mongoc_collection_get_read_prefs`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22459)
- [`db\document\mongoc_collection_get_write_concern`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22471)
- [`db\document\mongoc_collection_rename`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22594)
- [`db\document\mongoc_collection_rename_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22610)
- [`db\document\mongoc_database_aggregate`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23033)
- [`db\document\mongoc_database_create_collection`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23093)
- [`db\document\mongoc_database_find_collections_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23147)
- [`db\document\mongoc_database_get_collection`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23160)
- [`db\document\mongoc_database_get_collection_names_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23173)
- [`db\document\mongoc_database_has_collection`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L23235)

### Поиск, подсчёт и агрегация

| Аргументы | Назначение и использование |
| --- | --- |
| `collection`, `coll` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error`, `reply` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `pipeline`, `filter`, `command` | BSON-описание команды, pipeline, условия выбора или новых данных. Для нескольких документов n_documents задаёт число элементов массива. |
| `opts`, `read_prefs`, `flags` | Опции выполнения и правила чтения/подтверждения записи. Передают готовый документ опций или подготовленный объект read/write concern нужной операции. |

- [`db\document\mongoc_collection_aggregate`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22146)
- [`db\document\mongoc_collection_count_documents`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22207)
- [`db\document\mongoc_collection_find_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22420)
- [`db\document\mongoc_collection_read_command_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22544)
- [`db\document\mongoc_collection_watch`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22734)

### Изменение документов и команды

| Аргументы | Назначение и использование |
| --- | --- |
| `collection`, `coll` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error`, `reply` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `selector`, `command`, `update`, `document`, `documents`, `n_documents`, `replacement`, `keys` | BSON-описание команды, pipeline, условия выбора или новых данных. Для нескольких документов n_documents задаёт число элементов массива. |
| `opts`, `read_prefs`, `write_concern`, `flags`, `read_concern` | Опции выполнения и правила чтения/подтверждения записи. Передают готовый документ опций или подготовленный объект read/write concern нужной операции. |

- [`db\document\mongoc_collection_command_simple`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22162)
- [`db\document\mongoc_collection_command_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22178)
- [`db\document\mongoc_collection_delete_many`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22254)
- [`db\document\mongoc_collection_delete_one`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22270)
- [`db\document\mongoc_collection_estimated_document_count`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22354)
- [`db\document\mongoc_collection_insert`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22483)
- [`db\document\mongoc_collection_insert_many`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22499)
- [`db\document\mongoc_collection_insert_one`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22516)
- [`db\document\mongoc_collection_keys_to_index_string`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22532)
- [`db\document\mongoc_collection_read_write_command_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22561)
- [`db\document\mongoc_collection_remove`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22578)
- [`db\document\mongoc_collection_replace_one`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22627)
- [`db\document\mongoc_collection_set_read_concern`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22644)
- [`db\document\mongoc_collection_set_read_prefs`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22657)
- [`db\document\mongoc_collection_set_write_concern`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22670)
- [`db\document\mongoc_collection_update`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22683)
- [`db\document\mongoc_collection_update_many`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22700)
- [`db\document\mongoc_collection_update_one`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22717)
- [`db\document\mongoc_collection_write_command_with_opts`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L22748)

### Имена коллекций в протоколе

| Аргументы | Назначение и использование |
| --- | --- |
| `rpc`, `self`, `client`, `collection`, `db` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `query`, `return_fields_selector`, `keys` | BSON-описание команды, pipeline, условия выбора или новых данных. Для нескольких документов n_documents задаёт число элементов массива. |
| `opts`, `flags` | Опции выполнения и правила чтения/подтверждения записи. Передают готовый документ опций или подготовленный объект read/write concern нужной операции. |
| `full_collection_name`, `ns`, `model`, `number_to_return`, `number_to_skip` | Полное имя коллекции в протоколе и модель команды; number_to_skip/return задают смещение и размер запрошенной порции. |

- [`db\document\mcd_nsinfo_append`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16171)
- [`db\document\mcd_nsinfo_as_document_sequence`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16185)
- [`db\document\mcd_nsinfo_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16197)
- [`db\document\mcd_nsinfo_find`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16209)
- [`db\document\mcd_nsinfo_get_bson_size`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16222)
- [`db\document\mcd_nsinfo_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16234)
- [`db\document\mcd_rpc_op_delete_get_full_collection_name`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16560)
- [`db\document\mcd_rpc_op_delete_set_full_collection_name`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16597)
- [`db\document\mcd_rpc_op_get_more_get_full_collection_name`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16635)
- [`db\document\mcd_rpc_op_get_more_set_full_collection_name`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16672)
- [`db\document\mcd_rpc_op_insert_get_full_collection_name`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16734)
- [`db\document\mcd_rpc_op_insert_set_full_collection_name`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L16773)
- [`db\document\mcd_rpc_op_query_get_flags`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17048)
- [`db\document\mcd_rpc_op_query_get_full_collection_name`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17060)
- [`db\document\mcd_rpc_op_query_get_number_to_return`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17072)
- [`db\document\mcd_rpc_op_query_get_number_to_skip`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17084)
- [`db\document\mcd_rpc_op_query_get_query`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17096)
- [`db\document\mcd_rpc_op_query_get_return_fields_selector`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17108)
- [`db\document\mcd_rpc_op_query_set_flags`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17120)
- [`db\document\mcd_rpc_op_query_set_full_collection_name`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17133)
- [`db\document\mcd_rpc_op_query_set_number_to_return`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17146)
- [`db\document\mcd_rpc_op_query_set_number_to_skip`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17159)
- [`db\document\mcd_rpc_op_query_set_query`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17172)
- [`db\document\mcd_rpc_op_query_set_return_fields_selector`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17185)
- [`db\document\mcd_rpc_op_update_get_full_collection_name`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17348)
- [`db\document\mcd_rpc_op_update_set_full_collection_name`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L17397)
- [`db\document\mongoc_client_get_collection`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L21201)
- [`db\document\mongoc_index_model_destroy`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24291)
- [`db\document\mongoc_index_model_new`](../../docs/core_catalog/bindings/databases_mongo_c_driver.lm3#L24303)

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)
