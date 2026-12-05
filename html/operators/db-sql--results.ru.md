# Результаты, строки и столбцы

Результаты, строки и столбцы — библиотеки Apache APR-util, libpq и SQLite.

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)

Группа: `db\sql`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| SQLite | [Справка](../../docs/core_catalog/bindings/base_sqlite3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_sqlite3.lm3) | [Каталог](../../docs/core_catalog/catalog/base_sqlite3.lmx) |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |
| libpq | [Справка](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3) | [Каталог](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx) |

<a id="purpose-results"></a>
## Результаты, строки и столбцы

- [`db\sql\PQbinaryTuples`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L57)
- [`db\sql\PQclear`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L69)
- [`db\sql\PQcmdStatus`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L73)
- [`db\sql\PQcmdTuples`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L74)
- [`db\sql\PQcopyResult`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L88)
- [`db\sql\PQfformat`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L112)
- [`db\sql\PQfireResultCreateEvents`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L114)
- [`db\sql\PQfmod`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L116)
- [`db\sql\PQfname`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L118)
- [`db\sql\PQfnumber`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L119)
- [`db\sql\PQfsize`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L123)
- [`db\sql\PQftype`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L126)
- [`db\sql\PQgetAuthDataHook`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L128)
- [`db\sql\PQgetCancel`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L129)
- [`db\sql\PQgetCopyData`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L130)
- [`db\sql\PQgetCurrentTimeUSec`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L131)
- [`db\sql\PQgetResult`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L132)
- [`db\sql\PQgetSSLKeyPassHook_OpenSSL`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L133)
- [`db\sql\PQgetgssctx`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L134)
- [`db\sql\PQgetisnull`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L135)
- [`db\sql\PQgetlength`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L136)
- [`db\sql\PQgetline`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L137)
- [`db\sql\PQgetlineAsync`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L138)
- [`db\sql\PQgetssl`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L139)
- [`db\sql\PQgetvalue`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L140)
- [`db\sql\PQmakeEmptyPGresult`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L151)
- [`db\sql\PQnfields`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L154)
- [`db\sql\PQntuples`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L159)
- [`db\sql\PQoidStatus`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L160)
- [`db\sql\PQoidValue`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L161)
- [`db\sql\PQresultAlloc`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L186)
- [`db\sql\PQresultErrorField`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L187)
- [`db\sql\PQresultErrorMessage`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L188)
- [`db\sql\PQresultInstanceData`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L189)
- [`db\sql\PQresultMemorySize`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L190)
- [`db\sql\PQresultSetInstanceData`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L191)
- [`db\sql\PQresultStatus`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L192)
- [`db\sql\PQresultVerboseErrorMessage`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L193)
- [`db\sql\PQsetChunkedRowsMode`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L206)
- [`db\sql\PQsetResultAttrs`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L213)
- [`db\sql\PQsetSingleRowMode`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L215)
- [`db\sql\PQsetvalue`](../../docs/core_catalog/catalog/postgresql_postgresql_libpq.lmx#L220)
- [`db\sql\apr_dbd_datum_get`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L244)
- [`db\sql\apr_dbd_get_entry`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L248)
- [`db\sql\apr_dbd_get_row`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L250)
- [`db\sql\apr_dbd_num_cols`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L254)
- [`db\sql\apr_dbd_num_tuples`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L255)
- [`db\sql\sqlite3_blob_bytes`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L100) — Получить размер открытого BLOB.
- [`db\sql\sqlite3_blob_close`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L101) — Закрыть дескриптор BLOB.
- [`db\sql\sqlite3_blob_open`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L102) — Открыть BLOB для поэтапного ввода-вывода.
- [`db\sql\sqlite3_blob_read`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L103) — Читать данные BLOB по частям.
- [`db\sql\sqlite3_blob_reopen`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L104) — Переназначить дескриптор BLOB на новую строку.
- [`db\sql\sqlite3_blob_write`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L105) — Записывать данные в BLOB по частям.
- [`db\sql\sqlite3_changes`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L112) — Подсчитать изменённые строки.
- [`db\sql\sqlite3_changes64`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L113)
- [`db\sql\sqlite3_column_blob`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L119)
- [`db\sql\sqlite3_column_bytes`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L120)
- [`db\sql\sqlite3_column_bytes16`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L121)
- [`db\sql\sqlite3_column_count`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L122) — Получить число столбцов результата запроса.
- [`db\sql\sqlite3_column_database_name`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L123) — Получить источник данных результата запроса.
- [`db\sql\sqlite3_column_database_name16`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L124)
- [`db\sql\sqlite3_column_decltype`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L125) — Получить объявленный тип данных результата запроса.
- [`db\sql\sqlite3_column_decltype16`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L126)
- [`db\sql\sqlite3_column_double`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L127)
- [`db\sql\sqlite3_column_int`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L128)
- [`db\sql\sqlite3_column_int64`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L129)
- [`db\sql\sqlite3_column_name`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L130) — Получить имена столбцов результата запроса.
- [`db\sql\sqlite3_column_name16`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L131)
- [`db\sql\sqlite3_column_origin_name`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L132)
- [`db\sql\sqlite3_column_origin_name16`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L133)
- [`db\sql\sqlite3_column_table_name`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L134)
- [`db\sql\sqlite3_column_table_name16`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L135)
- [`db\sql\sqlite3_column_text`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L136)
- [`db\sql\sqlite3_column_text16`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L137)
- [`db\sql\sqlite3_column_type`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L138)
- [`db\sql\sqlite3_column_value`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L139)
- [`db\sql\sqlite3_data_count`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L159) — Получить число столбцов результата запроса.
- [`db\sql\sqlite3_extended_result_codes`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L186) — Включить или выключить расширенные коды результата.
- [`db\sql\sqlite3_last_insert_rowid`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L208) — Получить `rowid` последней вставленной строки.
- [`db\sql\sqlite3_preupdate_blobwrite`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L242)
- [`db\sql\sqlite3_result_blob`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L256)
- [`db\sql\sqlite3_result_blob64`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L257)
- [`db\sql\sqlite3_result_double`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L258)
- [`db\sql\sqlite3_result_error`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L259)
- [`db\sql\sqlite3_result_error16`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L260)
- [`db\sql\sqlite3_result_error_code`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L261)
- [`db\sql\sqlite3_result_error_nomem`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L262)
- [`db\sql\sqlite3_result_error_toobig`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L263)
- [`db\sql\sqlite3_result_int`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L264)
- [`db\sql\sqlite3_result_int64`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L265)
- [`db\sql\sqlite3_result_null`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L266)
- [`db\sql\sqlite3_result_pointer`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L267)
- [`db\sql\sqlite3_result_str`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L268) — Вернуть динамическую строку из SQL-функции.
- [`db\sql\sqlite3_result_subtype`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L269)
- [`db\sql\sqlite3_result_text`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L270)
- [`db\sql\sqlite3_result_text16`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L271)
- [`db\sql\sqlite3_result_text16be`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L272)
- [`db\sql\sqlite3_result_text16le`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L273)
- [`db\sql\sqlite3_result_text64`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L274)
- [`db\sql\sqlite3_result_value`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L275)
- [`db\sql\sqlite3_result_zeroblob`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L276)
- [`db\sql\sqlite3_result_zeroblob64`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L277)
- [`db\sql\sqlite3_set_last_insert_rowid`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L286) — Задать `rowid` последней вставленной строки.
- [`db\sql\sqlite3_str_value`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L322)
- [`db\sql\sqlite3_table_column_metadata`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L330) — Получить метаданные столбца таблицы.
- [`db\sql\sqlite3_total_changes`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L334) — Получить общее число изменённых строк.
- [`db\sql\sqlite3_total_changes64`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L335)
- [`db\sql\sqlite3_value_blob`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L347) — Получить значения SQL.
- [`db\sql\sqlite3_value_bytes`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L348)
- [`db\sql\sqlite3_value_bytes16`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L349)
- [`db\sql\sqlite3_value_double`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L350)
- [`db\sql\sqlite3_value_dup`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L351) — Копировать и освобождать значения SQL.
- [`db\sql\sqlite3_value_encoding`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L352) — Получить внутреннюю кодировку текста объекта `sqlite3_value`.
- [`db\sql\sqlite3_value_free`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L353)
- [`db\sql\sqlite3_value_int`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L355)
- [`db\sql\sqlite3_value_int64`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L356)
- [`db\sql\sqlite3_value_nochange`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L357)
- [`db\sql\sqlite3_value_numeric_type`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L358)
- [`db\sql\sqlite3_value_pointer`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L359)
- [`db\sql\sqlite3_value_subtype`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L360) — Получить подтип значения SQL.
- [`db\sql\sqlite3_value_text`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L361)
- [`db\sql\sqlite3_value_text16`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L362)
- [`db\sql\sqlite3_value_text16be`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L363)
- [`db\sql\sqlite3_value_text16le`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L364)
- [`db\sql\sqlite3_value_type`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L365)
- [`db\sql\sqlite3_vtab_rhs_value`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L379) — Получить значения ограничений в `xBestIndex()`.
- [`db\sql\sqlite3changegroup_change_blob`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L391) — Добавить двоичный блок в группу изменений.
- [`db\sql\sqlite3changeset_apply`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L403)
- [`db\sql\sqlite3changeset_apply_strm`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L404) — Потоковые варианты функций API.
- [`db\sql\sqlite3changeset_apply_v2`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L405)
- [`db\sql\sqlite3changeset_apply_v2_strm`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L406)
- [`db\sql\sqlite3changeset_apply_v3`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L407)
- [`db\sql\sqlite3changeset_apply_v3_strm`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L408)
- [`db\sql\sqlite3changeset_concat`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L409) — Объединить два набора изменений.
- [`db\sql\sqlite3changeset_concat_strm`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L410)
- [`db\sql\sqlite3changeset_conflict`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L411) — Получить значения конфликтующей строки из итератора набора изменений.
- [`db\sql\sqlite3changeset_finalize`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L412) — Завершить работу итератора набора изменений.
- [`db\sql\sqlite3changeset_fk_conflicts`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L413) — Получить число нарушений ограничений внешнего ключа.
- [`db\sql\sqlite3changeset_invert`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L414) — Обратить набор изменений.
- [`db\sql\sqlite3changeset_invert_strm`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L415)
- [`db\sql\sqlite3changeset_new`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L416) — Получить значения `new.*` из итератора набора изменений.
- [`db\sql\sqlite3changeset_next`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L417) — Перейти к следующему элементу итератора набора изменений.
- [`db\sql\sqlite3changeset_old`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L418) — Получить значения `old.*` из итератора набора изменений.
- [`db\sql\sqlite3changeset_op`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L419) — Получить текущую операцию из итератора набора изменений.
- [`db\sql\sqlite3changeset_pk`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L420) — Получить определение первичного ключа таблицы.
- [`db\sql\sqlite3changeset_start`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L421) — Создать итератор обхода набора изменений.
- [`db\sql\sqlite3changeset_start_strm`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L422)
- [`db\sql\sqlite3changeset_start_v2`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L423)
- [`db\sql\sqlite3changeset_start_v2_strm`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L424)
- [`db\sql\sqlite3session_changeset`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L431) — Получить набор изменений из объекта сеанса.
- [`db\sql\sqlite3session_changeset_size`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L432) — Получить верхнюю границу размера набора изменений.
- [`db\sql\sqlite3session_changeset_strm`](../../docs/core_catalog/catalog/base_sqlite3.lmx#L433)

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)
