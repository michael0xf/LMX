# Пакетные изменения

Пакетные изменения — библиотека MongoDB C Driver.

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\document`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| MongoDB C Driver | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L1008) | Построение BSON-документов и клиентский API MongoDB. |

<a id="purpose-bulk"></a>
## Пакетные изменения

Пакет сначала наполняют моделями вставки, обновления или удаления, затем выполняют. Параметры пакета задают порядок обработки, а результат хранит счётчики и ошибки отдельных действий.

### Модели вставки

| Аргументы | Назначение и использование |
| --- | --- |
| `self`, `bulk` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `opts` | Опции выполнения и правила чтения/подтверждения записи. Передают готовый документ опций или подготовленный объект read/write concern нужной операции. |
| `document`, `ns` | Коллекция и BSON-описание действия: вставляемый документ, условие выбора, изменение или замена. sort, hint и collation уточняют выбор и сравнение. |

- [`db\document\mongoc_bulk_operation_insert`](../../docs/core_catalog/bindings/db.lm2#L18723)
- [`db\document\mongoc_bulk_operation_insert_with_opts`](../../docs/core_catalog/bindings/db.lm2#L18724)
- [`db\document\mongoc_bulkwrite_append_insertone`](../../docs/core_catalog/bindings/db.lm2#L18747)
- [`db\document\mongoc_bulkwrite_insertoneopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L18762)
- [`db\document\mongoc_bulkwrite_insertoneopts_new`](../../docs/core_catalog/bindings/db.lm2#L18763)
- [`db\document\mongoc_bulkwriteresult_insertedcount`](../../docs/core_catalog/bindings/db.lm2#L18805)
- [`db\document\mongoc_bulkwriteresult_insertresults`](../../docs/core_catalog/bindings/db.lm2#L18806)

### Модели обновления и замены

| Аргументы | Назначение и использование |
| --- | --- |
| `self`, `bulk`, `collection` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error`, `reply` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `opts`, `flags` | Опции выполнения и правила чтения/подтверждения записи. Передают готовый документ опций или подготовленный объект read/write concern нужной операции. |
| `document`, `selector`, `update`, `sort`, `ns`, `filter`, `collation`, `hint` | Коллекция и BSON-описание действия: вставляемый документ, условие выбора, изменение или замена. sort, hint и collation уточняют выбор и сравнение. |
| `upsert`, `_remove`, `_new`, `bypass`, `max_time_ms` | Режим обработки пакета и отдельного действия: порядок, upsert, удаление, выбор возвращаемого документа, обход валидации и подробность результата. |

- [`db\document\mongoc_bulk_operation_replace_one`](../../docs/core_catalog/bindings/db.lm2#L18730)
- [`db\document\mongoc_bulk_operation_replace_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L18731)
- [`db\document\mongoc_bulk_operation_update`](../../docs/core_catalog/bindings/db.lm2#L18741)
- [`db\document\mongoc_bulk_operation_update_many_with_opts`](../../docs/core_catalog/bindings/db.lm2#L18742)
- [`db\document\mongoc_bulk_operation_update_one`](../../docs/core_catalog/bindings/db.lm2#L18743)
- [`db\document\mongoc_bulk_operation_update_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L18744)
- [`db\document\mongoc_bulkwrite_append_replaceone`](../../docs/core_catalog/bindings/db.lm2#L18748)
- [`db\document\mongoc_bulkwrite_append_updatemany`](../../docs/core_catalog/bindings/db.lm2#L18749)
- [`db\document\mongoc_bulkwrite_append_updateone`](../../docs/core_catalog/bindings/db.lm2#L18750)
- [`db\document\mongoc_bulkwrite_replaceoneopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L18765)
- [`db\document\mongoc_bulkwrite_replaceoneopts_new`](../../docs/core_catalog/bindings/db.lm2#L18766)
- [`db\document\mongoc_bulkwrite_replaceoneopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L18767)
- [`db\document\mongoc_bulkwrite_replaceoneopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L18768)
- [`db\document\mongoc_bulkwrite_replaceoneopts_set_sort`](../../docs/core_catalog/bindings/db.lm2#L18769)
- [`db\document\mongoc_bulkwrite_replaceoneopts_set_upsert`](../../docs/core_catalog/bindings/db.lm2#L18770)
- [`db\document\mongoc_bulkwrite_updatemanyopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L18774)
- [`db\document\mongoc_bulkwrite_updatemanyopts_new`](../../docs/core_catalog/bindings/db.lm2#L18775)
- [`db\document\mongoc_bulkwrite_updatemanyopts_set_arrayfilters`](../../docs/core_catalog/bindings/db.lm2#L18776)
- [`db\document\mongoc_bulkwrite_updatemanyopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L18777)
- [`db\document\mongoc_bulkwrite_updatemanyopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L18778)
- [`db\document\mongoc_bulkwrite_updatemanyopts_set_upsert`](../../docs/core_catalog/bindings/db.lm2#L18779)
- [`db\document\mongoc_bulkwrite_updateoneopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L18780)
- [`db\document\mongoc_bulkwrite_updateoneopts_new`](../../docs/core_catalog/bindings/db.lm2#L18781)
- [`db\document\mongoc_bulkwrite_updateoneopts_set_arrayfilters`](../../docs/core_catalog/bindings/db.lm2#L18782)
- [`db\document\mongoc_bulkwrite_updateoneopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L18783)
- [`db\document\mongoc_bulkwrite_updateoneopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L18784)
- [`db\document\mongoc_bulkwrite_updateoneopts_set_sort`](../../docs/core_catalog/bindings/db.lm2#L18785)
- [`db\document\mongoc_bulkwrite_updateoneopts_set_upsert`](../../docs/core_catalog/bindings/db.lm2#L18786)
- [`db\document\mongoc_bulkwriteresult_updateresults`](../../docs/core_catalog/bindings/db.lm2#L18810)
- [`db\document\mongoc_collection_find_and_modify`](../../docs/core_catalog/bindings/db.lm2#L19001)
- [`db\document\mongoc_collection_find_and_modify_with_opts`](../../docs/core_catalog/bindings/db.lm2#L19002)
- [`db\document\mongoc_find_and_modify_opts_append`](../../docs/core_catalog/bindings/db.lm2#L19074)
- [`db\document\mongoc_find_and_modify_opts_destroy`](../../docs/core_catalog/bindings/db.lm2#L19075)
- [`db\document\mongoc_find_and_modify_opts_get_bypass_document_validation`](../../docs/core_catalog/bindings/db.lm2#L19076)
- [`db\document\mongoc_find_and_modify_opts_get_extra`](../../docs/core_catalog/bindings/db.lm2#L19077)
- [`db\document\mongoc_find_and_modify_opts_get_fields`](../../docs/core_catalog/bindings/db.lm2#L19078)
- [`db\document\mongoc_find_and_modify_opts_get_flags`](../../docs/core_catalog/bindings/db.lm2#L19079)
- [`db\document\mongoc_find_and_modify_opts_get_max_time_ms`](../../docs/core_catalog/bindings/db.lm2#L19080)
- [`db\document\mongoc_find_and_modify_opts_get_sort`](../../docs/core_catalog/bindings/db.lm2#L19081)
- [`db\document\mongoc_find_and_modify_opts_get_update`](../../docs/core_catalog/bindings/db.lm2#L19082)
- [`db\document\mongoc_find_and_modify_opts_new`](../../docs/core_catalog/bindings/db.lm2#L19083)
- [`db\document\mongoc_find_and_modify_opts_set_bypass_document_validation`](../../docs/core_catalog/bindings/db.lm2#L19084)
- [`db\document\mongoc_find_and_modify_opts_set_fields`](../../docs/core_catalog/bindings/db.lm2#L19085)
- [`db\document\mongoc_find_and_modify_opts_set_flags`](../../docs/core_catalog/bindings/db.lm2#L19086)
- [`db\document\mongoc_find_and_modify_opts_set_max_time_ms`](../../docs/core_catalog/bindings/db.lm2#L19087)
- [`db\document\mongoc_find_and_modify_opts_set_sort`](../../docs/core_catalog/bindings/db.lm2#L19088)
- [`db\document\mongoc_find_and_modify_opts_set_update`](../../docs/core_catalog/bindings/db.lm2#L19089)

### Модели удаления

| Аргументы | Назначение и использование |
| --- | --- |
| `self`, `bulk` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `opts` | Опции выполнения и правила чтения/подтверждения записи. Передают готовый документ опций или подготовленный объект read/write concern нужной операции. |
| `selector`, `ns`, `filter`, `collation`, `hint` | Коллекция и BSON-описание действия: вставляемый документ, условие выбора, изменение или замена. sort, hint и collation уточняют выбор и сравнение. |

- [`db\document\mongoc_bulk_operation_remove`](../../docs/core_catalog/bindings/db.lm2#L18726)
- [`db\document\mongoc_bulk_operation_remove_many_with_opts`](../../docs/core_catalog/bindings/db.lm2#L18727)
- [`db\document\mongoc_bulk_operation_remove_one`](../../docs/core_catalog/bindings/db.lm2#L18728)
- [`db\document\mongoc_bulk_operation_remove_one_with_opts`](../../docs/core_catalog/bindings/db.lm2#L18729)
- [`db\document\mongoc_bulkwrite_append_deletemany`](../../docs/core_catalog/bindings/db.lm2#L18745)
- [`db\document\mongoc_bulkwrite_append_deleteone`](../../docs/core_catalog/bindings/db.lm2#L18746)
- [`db\document\mongoc_bulkwrite_deletemanyopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L18752)
- [`db\document\mongoc_bulkwrite_deletemanyopts_new`](../../docs/core_catalog/bindings/db.lm2#L18753)
- [`db\document\mongoc_bulkwrite_deletemanyopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L18754)
- [`db\document\mongoc_bulkwrite_deletemanyopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L18755)
- [`db\document\mongoc_bulkwrite_deleteoneopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L18756)
- [`db\document\mongoc_bulkwrite_deleteoneopts_new`](../../docs/core_catalog/bindings/db.lm2#L18757)
- [`db\document\mongoc_bulkwrite_deleteoneopts_set_collation`](../../docs/core_catalog/bindings/db.lm2#L18758)
- [`db\document\mongoc_bulkwrite_deleteoneopts_set_hint`](../../docs/core_catalog/bindings/db.lm2#L18759)
- [`db\document\mongoc_bulkwriteresult_deletedcount`](../../docs/core_catalog/bindings/db.lm2#L18802)
- [`db\document\mongoc_bulkwriteresult_deleteresults`](../../docs/core_catalog/bindings/db.lm2#L18803)

### Выполнение и результат пакета

| Аргументы | Назначение и использование |
| --- | --- |
| `self`, `bulk` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error`, `reply` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `opts` | Опции выполнения и правила чтения/подтверждения записи. Передают готовый документ опций или подготовленный объект read/write concern нужной операции. |
| `verboseresults` | Режим обработки пакета и отдельного действия: порядок, upsert, удаление, выбор возвращаемого документа, обход валидации и подробность результата. |

- [`db\document\mongoc_bulk_operation_execute`](../../docs/core_catalog/bindings/db.lm2#L18715)
- [`db\document\mongoc_bulkwrite_execute`](../../docs/core_catalog/bindings/db.lm2#L18761)
- [`db\document\mongoc_bulkwriteexception_destroy`](../../docs/core_catalog/bindings/db.lm2#L18787)
- [`db\document\mongoc_bulkwriteopts_set_verboseresults`](../../docs/core_catalog/bindings/db.lm2#L18800)
- [`db\document\mongoc_bulkwriteresult_destroy`](../../docs/core_catalog/bindings/db.lm2#L18804)
- [`db\document\mongoc_bulkwriteresult_matchedcount`](../../docs/core_catalog/bindings/db.lm2#L18807)
- [`db\document\mongoc_bulkwriteresult_modifiedcount`](../../docs/core_catalog/bindings/db.lm2#L18808)
- [`db\document\mongoc_bulkwriteresult_serverid`](../../docs/core_catalog/bindings/db.lm2#L18809)
- [`db\document\mongoc_bulkwriteresult_upsertedcount`](../../docs/core_catalog/bindings/db.lm2#L18811)

### Настройки и время жизни пакета

| Аргументы | Назначение и использование |
| --- | --- |
| `bulk`, `self`, `client`, `collection`, `database`, `session`, `client_session` | Объект соответствующей операции: клиент, база, коллекция, сессия, курсор или builder. Команды используют подготовленный объект; destroy освобождает этот клиентский объект. |
| `error` | Место для диагностической ошибки, ответа команды или результата. Ответы BSON читают после успешного вызова и освобождают по правилам владельца документа. |
| `opts`, `write_concern` | Опции выполнения и правила чтения/подтверждения записи. Передают готовый документ опций или подготовленный объект read/write concern нужной операции. |
| `ordered`, `bypass`, `bypassdocumentvalidation` | Режим обработки пакета и отдельного действия: порядок, upsert, удаление, выбор возвращаемого документа, обход валидации и подробность результата. |
| `comment`, `let`, `server_id`, `serverid`, `writeconcern`, `session`, `client_session`, `extra` | Дополнительные параметры команды: комментарий, переменные let, целевой сервер, сессия и подтверждение записи. |

- [`db\document\mongoc_bulk_operation_destroy`](../../docs/core_catalog/bindings/db.lm2#L18714)
- [`db\document\mongoc_bulk_operation_get_bypass_document_validation`](../../docs/core_catalog/bindings/db.lm2#L18716)
- [`db\document\mongoc_bulk_operation_get_collection`](../../docs/core_catalog/bindings/db.lm2#L18717)
- [`db\document\mongoc_bulk_operation_get_comment`](../../docs/core_catalog/bindings/db.lm2#L18718)
- [`db\document\mongoc_bulk_operation_get_database`](../../docs/core_catalog/bindings/db.lm2#L18719)
- [`db\document\mongoc_bulk_operation_get_let`](../../docs/core_catalog/bindings/db.lm2#L18720)
- [`db\document\mongoc_bulk_operation_get_server_id`](../../docs/core_catalog/bindings/db.lm2#L18721)
- [`db\document\mongoc_bulk_operation_get_write_concern`](../../docs/core_catalog/bindings/db.lm2#L18722)
- [`db\document\mongoc_bulk_operation_new`](../../docs/core_catalog/bindings/db.lm2#L18725)
- [`db\document\mongoc_bulk_operation_set_bypass_document_validation`](../../docs/core_catalog/bindings/db.lm2#L18732)
- [`db\document\mongoc_bulk_operation_set_client`](../../docs/core_catalog/bindings/db.lm2#L18733)
- [`db\document\mongoc_bulk_operation_set_client_session`](../../docs/core_catalog/bindings/db.lm2#L18734)
- [`db\document\mongoc_bulk_operation_set_collection`](../../docs/core_catalog/bindings/db.lm2#L18735)
- [`db\document\mongoc_bulk_operation_set_comment`](../../docs/core_catalog/bindings/db.lm2#L18736)
- [`db\document\mongoc_bulk_operation_set_database`](../../docs/core_catalog/bindings/db.lm2#L18737)
- [`db\document\mongoc_bulk_operation_set_let`](../../docs/core_catalog/bindings/db.lm2#L18738)
- [`db\document\mongoc_bulk_operation_set_server_id`](../../docs/core_catalog/bindings/db.lm2#L18739)
- [`db\document\mongoc_bulk_operation_set_write_concern`](../../docs/core_catalog/bindings/db.lm2#L18740)
- [`db\document\mongoc_bulkwrite_check_acknowledged`](../../docs/core_catalog/bindings/db.lm2#L18751)
- [`db\document\mongoc_bulkwrite_destroy`](../../docs/core_catalog/bindings/db.lm2#L18760)
- [`db\document\mongoc_bulkwrite_new`](../../docs/core_catalog/bindings/db.lm2#L18764)
- [`db\document\mongoc_bulkwrite_serverid`](../../docs/core_catalog/bindings/db.lm2#L18771)
- [`db\document\mongoc_bulkwrite_set_client`](../../docs/core_catalog/bindings/db.lm2#L18772)
- [`db\document\mongoc_bulkwrite_set_session`](../../docs/core_catalog/bindings/db.lm2#L18773)
- [`db\document\mongoc_bulkwriteopts_destroy`](../../docs/core_catalog/bindings/db.lm2#L18792)
- [`db\document\mongoc_bulkwriteopts_new`](../../docs/core_catalog/bindings/db.lm2#L18793)
- [`db\document\mongoc_bulkwriteopts_set_bypassdocumentvalidation`](../../docs/core_catalog/bindings/db.lm2#L18794)
- [`db\document\mongoc_bulkwriteopts_set_comment`](../../docs/core_catalog/bindings/db.lm2#L18795)
- [`db\document\mongoc_bulkwriteopts_set_extra`](../../docs/core_catalog/bindings/db.lm2#L18796)
- [`db\document\mongoc_bulkwriteopts_set_let`](../../docs/core_catalog/bindings/db.lm2#L18797)
- [`db\document\mongoc_bulkwriteopts_set_ordered`](../../docs/core_catalog/bindings/db.lm2#L18798)
- [`db\document\mongoc_bulkwriteopts_set_serverid`](../../docs/core_catalog/bindings/db.lm2#L18799)
- [`db\document\mongoc_bulkwriteopts_set_writeconcern`](../../docs/core_catalog/bindings/db.lm2#L18801)
- [`db\document\mongoc_client_bulkwrite_new`](../../docs/core_catalog/bindings/db.lm2#L18819)
- [`db\document\mongoc_collection_create_bulk_operation_with_opts`](../../docs/core_catalog/bindings/db.lm2#L18991)

[Все группы операторов](../operators.ru.md) · [Документные базы данных](db-document.ru.md)
