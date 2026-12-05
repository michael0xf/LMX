# Результаты, строки и столбцы

Результаты, строки и столбцы — библиотеки Apache APR-util, libpq и SQLite.

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)

Группа: `db\sql`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SQLite | [Справка](../../docs/core_catalog/bindings/base_sqlite3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_sqlite3.lm3) | Встраиваемые SQL-базы, подготовленные запросы, транзакции и расширения. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libpq | [Справка](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3) | Подключение к PostgreSQL, выполнение SQL-запросов и чтение результатов. |

<a id="purpose-results"></a>
## Результаты, строки и столбцы

Результат содержит строки и столбцы, их типы, длины и признаки NULL. Значения читают, пока жив владеющий ими результат или запрос; текстовое и двоичное представления различаются явно.

### Столбцы текущей строки

- `db\sql\apr_dbd_get_entry`
- `db\sql\apr_dbd_get_row`
- `db\sql\sqlite3_column_blob`
- `db\sql\sqlite3_column_bytes`
- `db\sql\sqlite3_column_bytes16`
- `db\sql\sqlite3_column_count` — Получить число столбцов результата запроса.
- `db\sql\sqlite3_column_database_name` — Получить источник данных результата запроса.
- `db\sql\sqlite3_column_database_name16`
- `db\sql\sqlite3_column_decltype` — Получить объявленный тип данных результата запроса.
- `db\sql\sqlite3_column_decltype16`
- `db\sql\sqlite3_column_double`
- `db\sql\sqlite3_column_int`
- `db\sql\sqlite3_column_int64`
- `db\sql\sqlite3_column_name` — Получить имена столбцов результата запроса.
- `db\sql\sqlite3_column_name16`
- `db\sql\sqlite3_column_origin_name`
- `db\sql\sqlite3_column_origin_name16`
- `db\sql\sqlite3_column_table_name`
- `db\sql\sqlite3_column_table_name16`
- `db\sql\sqlite3_column_text`
- `db\sql\sqlite3_column_text16`
- `db\sql\sqlite3_column_type`
- `db\sql\sqlite3_column_value`

### Значения аргументов

- `db\sql\sqlite3_value_blob` — Получить значения SQL.
- `db\sql\sqlite3_value_bytes`
- `db\sql\sqlite3_value_bytes16`
- `db\sql\sqlite3_value_double`
- `db\sql\sqlite3_value_dup` — Копировать и освобождать значения SQL.
- `db\sql\sqlite3_value_encoding` — Получить внутреннюю кодировку текста объекта `sqlite3_value`.
- `db\sql\sqlite3_value_free`
- `db\sql\sqlite3_value_int`
- `db\sql\sqlite3_value_int64`
- `db\sql\sqlite3_value_nochange`
- `db\sql\sqlite3_value_numeric_type`
- `db\sql\sqlite3_value_pointer`
- `db\sql\sqlite3_value_subtype` — Получить подтип значения SQL.
- `db\sql\sqlite3_value_text`
- `db\sql\sqlite3_value_text16`
- `db\sql\sqlite3_value_text16be`
- `db\sql\sqlite3_value_text16le`
- `db\sql\sqlite3_value_type`

### Результат пользовательской функции

- `db\sql\sqlite3_result_blob`
- `db\sql\sqlite3_result_blob64`
- `db\sql\sqlite3_result_double`
- `db\sql\sqlite3_result_error`
- `db\sql\sqlite3_result_error16`
- `db\sql\sqlite3_result_error_code`
- `db\sql\sqlite3_result_error_nomem`
- `db\sql\sqlite3_result_error_toobig`
- `db\sql\sqlite3_result_int`
- `db\sql\sqlite3_result_int64`
- `db\sql\sqlite3_result_null`
- `db\sql\sqlite3_result_pointer`
- `db\sql\sqlite3_result_str` — Вернуть динамическую строку из SQL-функции.
- `db\sql\sqlite3_result_subtype`
- `db\sql\sqlite3_result_text`
- `db\sql\sqlite3_result_text16`
- `db\sql\sqlite3_result_text16be`
- `db\sql\sqlite3_result_text16le`
- `db\sql\sqlite3_result_text64`
- `db\sql\sqlite3_result_value`
- `db\sql\sqlite3_result_zeroblob`
- `db\sql\sqlite3_result_zeroblob64`

### Объект результата запроса

- `db\sql\PQbinaryTuples`
- `db\sql\PQclear`
- `db\sql\PQcmdStatus`
- `db\sql\PQcmdTuples`
- `db\sql\PQcopyResult`
- `db\sql\PQfformat`
- `db\sql\PQfireResultCreateEvents`
- `db\sql\PQfmod`
- `db\sql\PQfname`
- `db\sql\PQfnumber`
- `db\sql\PQfsize`
- `db\sql\PQftype`
- `db\sql\PQgetisnull`
- `db\sql\PQgetlength`
- `db\sql\PQgetvalue`
- `db\sql\PQmakeEmptyPGresult`
- `db\sql\PQnfields`
- `db\sql\PQntuples`
- `db\sql\PQresultAlloc`
- `db\sql\PQresultErrorField`
- `db\sql\PQresultErrorMessage`
- `db\sql\PQresultInstanceData`
- `db\sql\PQresultMemorySize`
- `db\sql\PQresultSetInstanceData`
- `db\sql\PQresultStatus`
- `db\sql\PQresultVerboseErrorMessage`
- `db\sql\PQsetvalue`
- `db\sql\apr_dbd_datum_get`
- `db\sql\apr_dbd_num_cols`
- `db\sql\apr_dbd_num_tuples`

### Получение и доставка результатов

- `db\sql\PQgetAuthDataHook`
- `db\sql\PQgetCancel`
- `db\sql\PQgetCopyData`
- `db\sql\PQgetCurrentTimeUSec`
- `db\sql\PQgetResult`
- `db\sql\PQgetSSLKeyPassHook_OpenSSL`
- `db\sql\PQgetgssctx`
- `db\sql\PQgetline`
- `db\sql\PQgetlineAsync`
- `db\sql\PQgetssl`
- `db\sql\PQoidStatus`
- `db\sql\PQoidValue`
- `db\sql\PQsetChunkedRowsMode`
- `db\sql\PQsetResultAttrs`
- `db\sql\PQsetSingleRowMode`
- `db\sql\sqlite3_blob_bytes` — Получить размер открытого BLOB.
- `db\sql\sqlite3_blob_close` — Закрыть дескриптор BLOB.
- `db\sql\sqlite3_blob_open` — Открыть BLOB для поэтапного ввода-вывода.
- `db\sql\sqlite3_blob_read` — Читать данные BLOB по частям.
- `db\sql\sqlite3_blob_reopen` — Переназначить дескриптор BLOB на новую строку.
- `db\sql\sqlite3_blob_write` — Записывать данные в BLOB по частям.
- `db\sql\sqlite3_changes` — Подсчитать изменённые строки.
- `db\sql\sqlite3_changes64`
- `db\sql\sqlite3_data_count` — Получить число столбцов результата запроса.
- `db\sql\sqlite3_extended_result_codes` — Включить или выключить расширенные коды результата.
- `db\sql\sqlite3_last_insert_rowid` — Получить `rowid` последней вставленной строки.
- `db\sql\sqlite3_preupdate_blobwrite`
- `db\sql\sqlite3_set_last_insert_rowid` — Задать `rowid` последней вставленной строки.
- `db\sql\sqlite3_str_value`
- `db\sql\sqlite3_table_column_metadata` — Получить метаданные столбца таблицы.
- `db\sql\sqlite3_total_changes` — Получить общее число изменённых строк.
- `db\sql\sqlite3_total_changes64`
- `db\sql\sqlite3_vtab_rhs_value` — Получить значения ограничений в `xBestIndex()`.
- `db\sql\sqlite3changegroup_change_blob` — Добавить двоичный блок в группу изменений.
- `db\sql\sqlite3changeset_apply`
- `db\sql\sqlite3changeset_apply_strm` — Потоковые варианты функций API.
- `db\sql\sqlite3changeset_apply_v2`
- `db\sql\sqlite3changeset_apply_v2_strm`
- `db\sql\sqlite3changeset_apply_v3`
- `db\sql\sqlite3changeset_apply_v3_strm`
- `db\sql\sqlite3changeset_concat` — Объединить два набора изменений.
- `db\sql\sqlite3changeset_concat_strm`
- `db\sql\sqlite3changeset_conflict` — Получить значения конфликтующей строки из итератора набора изменений.
- `db\sql\sqlite3changeset_finalize` — Завершить работу итератора набора изменений.
- `db\sql\sqlite3changeset_fk_conflicts` — Получить число нарушений ограничений внешнего ключа.
- `db\sql\sqlite3changeset_invert` — Обратить набор изменений.
- `db\sql\sqlite3changeset_invert_strm`
- `db\sql\sqlite3changeset_new` — Получить значения `new.*` из итератора набора изменений.
- `db\sql\sqlite3changeset_next` — Перейти к следующему элементу итератора набора изменений.
- `db\sql\sqlite3changeset_old` — Получить значения `old.*` из итератора набора изменений.
- `db\sql\sqlite3changeset_op` — Получить текущую операцию из итератора набора изменений.
- `db\sql\sqlite3changeset_pk` — Получить определение первичного ключа таблицы.
- `db\sql\sqlite3changeset_start` — Создать итератор обхода набора изменений.
- `db\sql\sqlite3changeset_start_strm`
- `db\sql\sqlite3changeset_start_v2`
- `db\sql\sqlite3changeset_start_v2_strm`
- `db\sql\sqlite3session_changeset` — Получить набор изменений из объекта сеанса.
- `db\sql\sqlite3session_changeset_size` — Получить верхнюю границу размера набора изменений.
- `db\sql\sqlite3session_changeset_strm`

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)
