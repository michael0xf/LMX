# Результаты, строки и столбцы

Результаты, строки и столбцы — библиотеки Apache APR-util, libpq и SQLite.

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и использование |
| --- | --- |
| `driver`, `pool` | Driver выбирает реализацию SQL-доступа APR; pool задаёт время жизни создаваемых объектов APR. |
| `arg1`, `iCol`, `arg2`, `row`, `N`, `pStmt`, `res`, `rownum` | В sqlite3_column_* arg1/pStmt — запрос на текущей строке, arg2/iCol — индекс столбца от 0. APR отдельно получает row по rownum, затем читает col. |

- [`db\sql\apr_dbd_get_entry`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4174)
- [`db\sql\apr_dbd_get_row`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4202)
- [`db\sql\sqlite3_column_blob`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3885)
- [`db\sql\sqlite3_column_bytes`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3898)
- [`db\sql\sqlite3_column_bytes16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3911)
- [`db\sql\sqlite3_column_count`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3924) — Получить число столбцов результата запроса.
- [`db\sql\sqlite3_column_database_name`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3936) — Получить источник данных результата запроса.
- [`db\sql\sqlite3_column_database_name16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3949)
- [`db\sql\sqlite3_column_decltype`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3962) — Получить объявленный тип данных результата запроса.
- [`db\sql\sqlite3_column_decltype16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3975)
- [`db\sql\sqlite3_column_double`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3988)
- [`db\sql\sqlite3_column_int`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4001)
- [`db\sql\sqlite3_column_int64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4014)
- [`db\sql\sqlite3_column_name`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4027) — Получить имена столбцов результата запроса.
- [`db\sql\sqlite3_column_name16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4040)
- [`db\sql\sqlite3_column_origin_name`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4053)
- [`db\sql\sqlite3_column_origin_name16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4066)
- [`db\sql\sqlite3_column_table_name`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4079)
- [`db\sql\sqlite3_column_table_name16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4092)
- [`db\sql\sqlite3_column_text`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4105)
- [`db\sql\sqlite3_column_text16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4118)
- [`db\sql\sqlite3_column_type`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4131)
- [`db\sql\sqlite3_column_value`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4144)

### Значения аргументов

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | arg1 — значение sqlite3_value, которое читают, копируют или освобождают. У sqlite3_value_pointer arg2 задаёт имя типа для проверки хранимого указателя. |

- [`db\sql\sqlite3_value_blob`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6708) — Получить значения SQL.
- [`db\sql\sqlite3_value_bytes`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6720)
- [`db\sql\sqlite3_value_bytes16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6732)
- [`db\sql\sqlite3_value_double`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6744)
- [`db\sql\sqlite3_value_dup`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6756) — Копировать и освобождать значения SQL.
- [`db\sql\sqlite3_value_encoding`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6768) — Получить внутреннюю кодировку текста объекта `sqlite3_value`.
- [`db\sql\sqlite3_value_free`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6780)
- [`db\sql\sqlite3_value_int`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6804)
- [`db\sql\sqlite3_value_int64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6816)
- [`db\sql\sqlite3_value_nochange`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6828)
- [`db\sql\sqlite3_value_numeric_type`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6840)
- [`db\sql\sqlite3_value_pointer`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6852)
- [`db\sql\sqlite3_value_subtype`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6865) — Получить подтип значения SQL.
- [`db\sql\sqlite3_value_text`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6877)
- [`db\sql\sqlite3_value_text16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6889)
- [`db\sql\sqlite3_value_text16be`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6901)
- [`db\sql\sqlite3_value_text16le`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6913)
- [`db\sql\sqlite3_value_type`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6925)

### Результат пользовательской функции

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `n`, `z`, `encoding` | arg1 — контекст пользовательской функции. Следующий аргумент задаёт результат; text/blob принимают данные, длину и правило освобождения. В text64 z/n — текст и число байтов, encoding — кодировка. |

- [`db\sql\sqlite3_result_blob`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5558)
- [`db\sql\sqlite3_result_blob64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5573)
- [`db\sql\sqlite3_result_double`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5588)
- [`db\sql\sqlite3_result_error`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5601)
- [`db\sql\sqlite3_result_error16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5615)
- [`db\sql\sqlite3_result_error_code`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5629)
- [`db\sql\sqlite3_result_error_nomem`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5642)
- [`db\sql\sqlite3_result_error_toobig`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5654)
- [`db\sql\sqlite3_result_int`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5666)
- [`db\sql\sqlite3_result_int64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5679)
- [`db\sql\sqlite3_result_null`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5692)
- [`db\sql\sqlite3_result_pointer`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5704)
- [`db\sql\sqlite3_result_str`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5719) — Вернуть динамическую строку из SQL-функции.
- [`db\sql\sqlite3_result_subtype`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5733)
- [`db\sql\sqlite3_result_text`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5746)
- [`db\sql\sqlite3_result_text16`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5761)
- [`db\sql\sqlite3_result_text16be`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5776)
- [`db\sql\sqlite3_result_text16le`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5791)
- [`db\sql\sqlite3_result_text64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5806)
- [`db\sql\sqlite3_result_value`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5822)
- [`db\sql\sqlite3_result_zeroblob`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5835)
- [`db\sql\sqlite3_result_zeroblob64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5848)

### Объект результата запроса

| Аргументы | Назначение и использование |
| --- | --- |
| `conn` | Открытое соединение с базой данных, в котором выполняется операция. |
| `driver` | Driver выбирает реализацию SQL-доступа APR; pool задаёт время жизни создаваемых объектов APR. |
| `res`, `field_num`, `tup_num`, `result`, `row`, `col`, `field_name`, `fieldcode` | Объект результата и координаты ячейки; индексы строк и столбцов libpq начинаются с 0. Имя выбирает столбец, value/len задают значение при построении результата. |
| `proc`, `data`, `status`, `flags`, `src`, `nBytes`, `verbosity`, `show_context` | Статус/флаги результата, источник копирования и параметры диагностики. Proc/data задают обработчик сообщений сервера и его состояние. |

- [`db\sql\PQbinaryTuples`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1748)
- [`db\sql\PQclear`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1896)
- [`db\sql\PQcmdStatus`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1946)
- [`db\sql\PQcmdTuples`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L1958)
- [`db\sql\PQcopyResult`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2130)
- [`db\sql\PQfformat`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2452)
- [`db\sql\PQfireResultCreateEvents`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2477)
- [`db\sql\PQfmod`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2502)
- [`db\sql\PQfname`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2533)
- [`db\sql\PQfnumber`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2546)
- [`db\sql\PQfsize`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2583)
- [`db\sql\PQftype`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2622)
- [`db\sql\PQgetisnull`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2730)
- [`db\sql\PQgetlength`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2744)
- [`db\sql\PQgetvalue`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2798)
- [`db\sql\PQmakeEmptyPGresult`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2885)
- [`db\sql\PQnfields`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2924)
- [`db\sql\PQntuples`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2960)
- [`db\sql\PQresultAlloc`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3307)
- [`db\sql\PQresultErrorField`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3320)
- [`db\sql\PQresultErrorMessage`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3333)
- [`db\sql\PQresultInstanceData`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3345)
- [`db\sql\PQresultMemorySize`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3358)
- [`db\sql\PQresultSetInstanceData`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3370)
- [`db\sql\PQresultStatus`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3384)
- [`db\sql\PQresultVerboseErrorMessage`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3396)
- [`db\sql\PQsetvalue`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3752)
- [`db\sql\apr_dbd_datum_get`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4115)
- [`db\sql\apr_dbd_num_cols`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4255)
- [`db\sql\apr_dbd_num_tuples`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4268)

### Получение и доставка результатов

| Аргументы | Назначение и использование |
| --- | --- |
| `conn`, `db` | Открытое соединение с базой данных, в котором выполняется операция. |
| `pIter`, `pIn`, `xInput`, `xFilter`, `xConflict`, `pCtx`, `pChangeset`, `nChangeset` | Итератор, сессия или changeset для переноса изменений. В потоковых вариантах xInput/xOutput читают и пишут порции через свои контексты; xFilter/xConflict обрабатывают таблицы и конфликты. |
| `buffer`, `ppValue`, `iOffset`, `pnCol`, `zDb`, `zTable`, `zColumn`, `iRow` | База, таблица, столбец и rowid выбирают blob; ppBlob получает дескриптор. Buffer/length и iOffset задают участок передачи; ppValue возвращает значение changeset. |
| `pnRebase`, `ppRebase`, `pnOut`, `ppOut`, `pnChangeset`, `ppChangeset` | При формировании changeset, patchset или rebase пары pp*/pn* возвращают буфер и его размер в байтах. Буфер освобождают через sqlite3_free. В sqlite3changeset_fk_conflicts pnOut получает число нарушений внешнего ключа. |
| `pp` | В sqlite3changeset_start* pp получает итератор набора изменений; после обхода его передают sqlite3changeset_finalize. |

- [`db\sql\PQgetAuthDataHook`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2647)
- [`db\sql\PQgetCancel`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2658)
- [`db\sql\PQgetCopyData`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2670)
- [`db\sql\PQgetCurrentTimeUSec`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2684)
- [`db\sql\PQgetResult`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2695)
- [`db\sql\PQgetSSLKeyPassHook_OpenSSL`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2707)
- [`db\sql\PQgetgssctx`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2718)
- [`db\sql\PQgetline`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2758)
- [`db\sql\PQgetlineAsync`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2772)
- [`db\sql\PQgetssl`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2786)
- [`db\sql\PQoidStatus`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2972)
- [`db\sql\PQoidValue`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L2984)
- [`db\sql\PQsetChunkedRowsMode`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3576)
- [`db\sql\PQsetResultAttrs`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3670)
- [`db\sql\PQsetSingleRowMode`](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.lm3#L3696)
- [`db\sql\sqlite3_blob_bytes`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3638) — Получить размер открытого BLOB.
- [`db\sql\sqlite3_blob_close`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3650) — Закрыть дескриптор BLOB.
- [`db\sql\sqlite3_blob_open`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3662) — Открыть BLOB для поэтапного ввода-вывода.
- [`db\sql\sqlite3_blob_read`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3680) — Читать данные BLOB по частям.
- [`db\sql\sqlite3_blob_reopen`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3695) — Переназначить дескриптор BLOB на новую строку.
- [`db\sql\sqlite3_blob_write`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3708) — Записывать данные в BLOB по частям.
- [`db\sql\sqlite3_changes`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3797) — Подсчитать изменённые строки.
- [`db\sql\sqlite3_changes64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L3809)
- [`db\sql\sqlite3_data_count`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4419) — Получить число столбцов результата запроса.
- [`db\sql\sqlite3_extended_result_codes`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4744) — Включить или выключить расширенные коды результата.
- [`db\sql\sqlite3_last_insert_rowid`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L4986) — Получить `rowid` последней вставленной строки.
- [`db\sql\sqlite3_preupdate_blobwrite`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5400)
- [`db\sql\sqlite3_set_last_insert_rowid`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L5979) — Задать `rowid` последней вставленной строки.
- [`db\sql\sqlite3_str_value`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6410)
- [`db\sql\sqlite3_table_column_metadata`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6502) — Получить метаданные столбца таблицы.
- [`db\sql\sqlite3_total_changes`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6535) — Получить общее число изменённых строк.
- [`db\sql\sqlite3_total_changes64`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L6547)
- [`db\sql\sqlite3_vtab_rhs_value`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7105) — Получить значения ограничений в `xBestIndex()`.
- [`db\sql\sqlite3changegroup_change_blob`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7271) — Добавить двоичный блок в группу изменений.
- [`db\sql\sqlite3changeset_apply`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7441)
- [`db\sql\sqlite3changeset_apply_strm`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7458) — Потоковые варианты функций API.
- [`db\sql\sqlite3changeset_apply_v2`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7475)
- [`db\sql\sqlite3changeset_apply_v2_strm`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7495)
- [`db\sql\sqlite3changeset_apply_v3`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7515)
- [`db\sql\sqlite3changeset_apply_v3_strm`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7535)
- [`db\sql\sqlite3changeset_concat`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7555) — Объединить два набора изменений.
- [`db\sql\sqlite3changeset_concat_strm`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7572)
- [`db\sql\sqlite3changeset_conflict`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7589) — Получить значения конфликтующей строки из итератора набора изменений.
- [`db\sql\sqlite3changeset_finalize`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7603) — Завершить работу итератора набора изменений.
- [`db\sql\sqlite3changeset_fk_conflicts`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7615) — Получить число нарушений ограничений внешнего ключа.
- [`db\sql\sqlite3changeset_invert`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7628) — Обратить набор изменений.
- [`db\sql\sqlite3changeset_invert_strm`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7643)
- [`db\sql\sqlite3changeset_new`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7658) — Получить значения `new.*` из итератора набора изменений.
- [`db\sql\sqlite3changeset_next`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7672) — Перейти к следующему элементу итератора набора изменений.
- [`db\sql\sqlite3changeset_old`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7684) — Получить значения `old.*` из итератора набора изменений.
- [`db\sql\sqlite3changeset_op`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7698) — Получить текущую операцию из итератора набора изменений.
- [`db\sql\sqlite3changeset_pk`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7714) — Получить определение первичного ключа таблицы.
- [`db\sql\sqlite3changeset_start`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7728) — Создать итератор обхода набора изменений.
- [`db\sql\sqlite3changeset_start_strm`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7742)
- [`db\sql\sqlite3changeset_start_v2`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7756)
- [`db\sql\sqlite3changeset_start_v2_strm`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7771)
- [`db\sql\sqlite3session_changeset`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7869) — Получить набор изменений из объекта сеанса.
- [`db\sql\sqlite3session_changeset_size`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7883) — Получить верхнюю границу размера набора изменений.
- [`db\sql\sqlite3session_changeset_strm`](../../docs/core_catalog/bindings/base_sqlite3.lm3#L7895)

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)
