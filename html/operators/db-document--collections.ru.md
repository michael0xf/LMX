# Коллекции, запросы и индексы

Коллекции, запросы и индексы — библиотека MongoDB C Driver.

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\document`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| MongoDB C Driver | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L915) | Построение BSON-документов и клиентский API MongoDB. |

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

- [`db\document\mongoc_collection_copy`](../../docs/core_catalog/bindings/db.lm2#L4732)
- [`db\document\mongoc_collection_create_indexes_with_opts`](../../docs/core_catalog/bindings/db.lm2#L2848)
- [`db\document\mongoc_collection_destroy`](../../docs/core_catalog/bindings/db.lm2#L4737)
- [`db\document\mongoc_collection_drop`](../../docs/core_catalog/bindings/db.lm2#L4835)
- [`db\document\mongoc_collection_drop_index`](../../docs/core_catalog/bindings/db.lm2#L4860)
- [`db\document\mongoc_collection_drop_index_with_opts`](../../docs/core_catalog/bindings/db.lm2#L4873)
- [`db\document\mongoc_collection_drop_with_opts`](../../docs/core_catalog/bindings/db.lm2#L4901)
- [`db\document\mongoc_collection_find_indexes_with_opts`](../../docs/core_catalog/bindings/db.lm2#L4889)
- [`db\document\mongoc_collection_get_name`](../../docs/core_catalog/bindings/db.lm2#L4742)
- [`db\document\mongoc_collection_get_read_concern`](../../docs/core_catalog/bindings/db.lm2#L4747)
- [`db\document\mongoc_collection_get_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L4752)
- [`db\document\mongoc_collection_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L4757)
- [`db\document\mongoc_collection_rename`](../../docs/core_catalog/bindings/db.lm2#L2770)
- [`db\document\mongoc_collection_rename_with_opts`](../../docs/core_catalog/bindings/db.lm2#L2817)
- [`db\document\mongoc_database_aggregate`](../../docs/core_catalog/bindings/db.lm2#L5403)
- [`db\document\mongoc_database_create_collection`](../../docs/core_catalog/bindings/db.lm2#L5277)
- [`db\document\mongoc_database_find_collections_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5288)
- [`db\document\mongoc_database_get_collection`](../../docs/core_catalog/bindings/db.lm2#L5252)
- [`db\document\mongoc_database_get_collection_names_with_opts`](../../docs/core_catalog/bindings/db.lm2#L5305)
- [`db\document\mongoc_database_has_collection`](../../docs/core_catalog/bindings/db.lm2#L5264)

### Поиск, подсчёт и агрегация

| Аргументы | Назначение и использование |
| --- | --- |
| `collection`, `coll` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error`, `reply` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `pipeline`, `filter`, `command` | BSON-описание команды, pipeline, условия выбора или новых данных. Для нескольких документов n_documents задаёт число элементов массива. |
| `opts`, `read_prefs`, `flags` | Опции выполнения и правила чтения/подтверждения записи. Передают готовый документ опций или подготовленный объект read/write concern нужной операции. |

- [`db\document\mongoc_collection_aggregate`](../../docs/core_catalog/bindings/db.lm2#L2268)
- [`db\document\mongoc_collection_count_documents`](../../docs/core_catalog/bindings/db.lm2#L4696)
- [`db\document\mongoc_collection_find_with_opts`](../../docs/core_catalog/bindings/db.lm2#L4848)
- [`db\document\mongoc_collection_read_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L4791)
- [`db\document\mongoc_collection_watch`](../../docs/core_catalog/bindings/db.lm2#L4722)

### Изменение документов и команды

| Аргументы | Назначение и использование |
| --- | --- |
| `collection`, `coll` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error`, `reply` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `selector`, `command`, `update`, `document`, `documents`, `n_documents`, `replacement`, `keys` | BSON-описание команды, pipeline, условия выбора или новых данных. Для нескольких документов n_documents задаёт число элементов массива. |
| `opts`, `read_prefs`, `write_concern`, `flags`, `read_concern` | Опции выполнения и правила чтения/подтверждения записи. Передают готовый документ опций или подготовленный объект read/write concern нужной операции. |

- [`db\document\mongoc_collection_command_simple`](../../docs/core_catalog/bindings/db.lm2#L4810)
- [`db\document\mongoc_collection_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L4786)
- [`db\document\mongoc_collection_delete_many`](../../docs/core_catalog/bindings/db.lm2#L4951)
- [`db\document\mongoc_collection_delete_one`](../../docs/core_catalog/bindings/db.lm2#L4956)
- [`db\document\mongoc_collection_estimated_document_count`](../../docs/core_catalog/bindings/db.lm2#L4710)
- [`db\document\mongoc_collection_insert`](../../docs/core_catalog/bindings/db.lm2#L2254)
- [`db\document\mongoc_collection_insert_many`](../../docs/core_catalog/bindings/db.lm2#L2833)
- [`db\document\mongoc_collection_insert_one`](../../docs/core_catalog/bindings/db.lm2#L4824)
- [`db\document\mongoc_collection_keys_to_index_string`](../../docs/core_catalog/bindings/db.lm2#L6145)
- [`db\document\mongoc_collection_read_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L4796)
- [`db\document\mongoc_collection_remove`](../../docs/core_catalog/bindings/db.lm2#L2282)
- [`db\document\mongoc_collection_replace_one`](../../docs/core_catalog/bindings/db.lm2#L4971)
- [`db\document\mongoc_collection_set_read_concern`](../../docs/core_catalog/bindings/db.lm2#L4926)
- [`db\document\mongoc_collection_set_read_prefs`](../../docs/core_catalog/bindings/db.lm2#L4937)
- [`db\document\mongoc_collection_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L5002)
- [`db\document\mongoc_collection_update`](../../docs/core_catalog/bindings/db.lm2#L2181)
- [`db\document\mongoc_collection_update_many`](../../docs/core_catalog/bindings/db.lm2#L4986)
- [`db\document\mongoc_collection_update_one`](../../docs/core_catalog/bindings/db.lm2#L4991)
- [`db\document\mongoc_collection_write_command_with_opts`](../../docs/core_catalog/bindings/db.lm2#L4771)

### Имена коллекций в протоколе

| Аргументы | Назначение и использование |
| --- | --- |
| `rpc`, `self`, `client`, `collection`, `db` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `query`, `return_fields_selector`, `keys` | BSON-описание команды, pipeline, условия выбора или новых данных. Для нескольких документов n_documents задаёт число элементов массива. |
| `opts`, `flags` | Опции выполнения и правила чтения/подтверждения записи. Передают готовый документ опций или подготовленный объект read/write concern нужной операции. |
| `full_collection_name`, `ns`, `model`, `number_to_return`, `number_to_skip` | Полное имя коллекции в протоколе и модель команды; number_to_skip/return задают смещение и размер запрошенной порции. |

- [`db\document\mcd_nsinfo_append`](../../docs/core_catalog/bindings/db.lm2#L7691)
- [`db\document\mcd_nsinfo_as_document_sequence`](../../docs/core_catalog/bindings/db.lm2#L7391)
- [`db\document\mcd_nsinfo_destroy`](../../docs/core_catalog/bindings/db.lm2#L7396)
- [`db\document\mcd_nsinfo_find`](../../docs/core_catalog/bindings/db.lm2#L7665)
- [`db\document\mcd_nsinfo_get_bson_size`](../../docs/core_catalog/bindings/db.lm2#L6218)
- [`db\document\mcd_nsinfo_new`](../../docs/core_catalog/bindings/db.lm2#L3219)
- [`db\document\mcd_rpc_op_delete_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L7145)
- [`db\document\mcd_rpc_op_delete_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L7312)
- [`db\document\mcd_rpc_op_get_more_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L7160)
- [`db\document\mcd_rpc_op_get_more_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L7317)
- [`db\document\mcd_rpc_op_insert_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L7185)
- [`db\document\mcd_rpc_op_insert_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L7322)
- [`db\document\mcd_rpc_op_query_get_flags`](../../docs/core_catalog/bindings/db.lm2#L7215)
- [`db\document\mcd_rpc_op_query_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L7220)
- [`db\document\mcd_rpc_op_query_get_number_to_return`](../../docs/core_catalog/bindings/db.lm2#L7225)
- [`db\document\mcd_rpc_op_query_get_number_to_skip`](../../docs/core_catalog/bindings/db.lm2#L7230)
- [`db\document\mcd_rpc_op_query_get_query`](../../docs/core_catalog/bindings/db.lm2#L7235)
- [`db\document\mcd_rpc_op_query_get_return_fields_selector`](../../docs/core_catalog/bindings/db.lm2#L7240)
- [`db\document\mcd_rpc_op_query_set_flags`](../../docs/core_catalog/bindings/db.lm2#L1495)
- [`db\document\mcd_rpc_op_query_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L7327)
- [`db\document\mcd_rpc_op_query_set_number_to_return`](../../docs/core_catalog/bindings/db.lm2#L1538)
- [`db\document\mcd_rpc_op_query_set_number_to_skip`](../../docs/core_catalog/bindings/db.lm2#L1549)
- [`db\document\mcd_rpc_op_query_set_query`](../../docs/core_catalog/bindings/db.lm2#L7343)
- [`db\document\mcd_rpc_op_query_set_return_fields_selector`](../../docs/core_catalog/bindings/db.lm2#L7354)
- [`db\document\mcd_rpc_op_update_get_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L7280)
- [`db\document\mcd_rpc_op_update_set_full_collection_name`](../../docs/core_catalog/bindings/db.lm2#L7332)
- [`db\document\mongoc_client_get_collection`](../../docs/core_catalog/bindings/db.lm2#L4300)
- [`db\document\mongoc_index_model_destroy`](../../docs/core_catalog/bindings/db.lm2#L6192)
- [`db\document\mongoc_index_model_new`](../../docs/core_catalog/bindings/db.lm2#L6156)

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)
