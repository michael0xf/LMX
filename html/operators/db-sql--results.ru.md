# Результаты, строки и столбцы

Результаты, строки и столбцы — библиотеки Apache APR-util, libpq и SQLite.

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\sql`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SQLite | [Справка](../../docs/core_catalog/bindings/base_sqlite3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L27482) | Встраиваемые SQL-базы, подготовленные запросы, транзакции и расширения. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L23622) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libpq | [Справка](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L24309) | Подключение к PostgreSQL, выполнение SQL-запросов и чтение результатов. |

<a id="purpose-results"></a>
## Результаты, строки и столбцы

Результат содержит строки и столбцы, их типы, длины и признаки NULL. Значения читают, пока жив владеющий ими результат или запрос; текстовое и двоичное представления различаются явно.

### Столбцы текущей строки

| Аргументы | Назначение и использование |
| --- | --- |
| `driver`, `pool` | Driver выбирает реализацию SQL-доступа APR; pool задаёт время жизни создаваемых объектов APR. |
| `arg1`, `iCol`, `arg2`, `row`, `N`, `pStmt`, `res`, `rownum` | В sqlite3_column_* arg1/pStmt — запрос на текущей строке, arg2/iCol — индекс столбца от 0. APR отдельно получает row по rownum, затем читает col. |

- [`db\sql\dbd_get_entry`](../../docs/core_catalog/bindings/db.lm2#L23654)
- [`db\sql\dbd_get_row`](../../docs/core_catalog/bindings/db.lm2#L23714)
- [`db\sql\column_blob`](../../docs/core_catalog/bindings/db.lm2#L27903)
- [`db\sql\column_bytes`](../../docs/core_catalog/bindings/db.lm2#L27908)
- [`db\sql\column_bytes16`](../../docs/core_catalog/bindings/db.lm2#L27913)
- [`db\sql\column_count`](../../docs/core_catalog/bindings/db.lm2#L30485) — Получить число столбцов результата запроса.
- [`db\sql\column_database_name`](../../docs/core_catalog/bindings/db.lm2#L27832) — Получить источник данных результата запроса.
- [`db\sql\column_database_name16`](../../docs/core_catalog/bindings/db.lm2#L27837)
- [`db\sql\column_decltype`](../../docs/core_catalog/bindings/db.lm2#L27842) — Получить объявленный тип данных результата запроса.
- [`db\sql\column_decltype16`](../../docs/core_catalog/bindings/db.lm2#L27847)
- [`db\sql\column_double`](../../docs/core_catalog/bindings/db.lm2#L27918)
- [`db\sql\column_int`](../../docs/core_catalog/bindings/db.lm2#L27923)
- [`db\sql\column_int64`](../../docs/core_catalog/bindings/db.lm2#L27928)
- [`db\sql\column_name`](../../docs/core_catalog/bindings/db.lm2#L27796) — Получить имена столбцов результата запроса.
- [`db\sql\column_name16`](../../docs/core_catalog/bindings/db.lm2#L27801)
- [`db\sql\column_origin_name`](../../docs/core_catalog/bindings/db.lm2#L27852)
- [`db\sql\column_origin_name16`](../../docs/core_catalog/bindings/db.lm2#L27857)
- [`db\sql\column_table_name`](../../docs/core_catalog/bindings/db.lm2#L27862)
- [`db\sql\column_table_name16`](../../docs/core_catalog/bindings/db.lm2#L27867)
- [`db\sql\column_text`](../../docs/core_catalog/bindings/db.lm2#L27933)
- [`db\sql\column_text16`](../../docs/core_catalog/bindings/db.lm2#L27938)
- [`db\sql\column_type`](../../docs/core_catalog/bindings/db.lm2#L27943)
- [`db\sql\column_value`](../../docs/core_catalog/bindings/db.lm2#L27948)

### Значения аргументов

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | arg1 — значение sqlite3_value, которое читают, копируют или освобождают. У sqlite3_value_pointer arg2 задаёт имя типа для проверки хранимого указателя. |

- [`db\sql\value_blob`](../../docs/core_catalog/bindings/db.lm2#L29907) — Получить значения SQL.
- [`db\sql\value_bytes`](../../docs/core_catalog/bindings/db.lm2#L29912)
- [`db\sql\value_bytes16`](../../docs/core_catalog/bindings/db.lm2#L29917)
- [`db\sql\value_double`](../../docs/core_catalog/bindings/db.lm2#L29922)
- [`db\sql\value_dup`](../../docs/core_catalog/bindings/db.lm2#L29927) — Копировать и освобождать значения SQL.
- [`db\sql\value_encoding`](../../docs/core_catalog/bindings/db.lm2#L29932) — Получить внутреннюю кодировку текста объекта `sqlite3_value`.
- [`db\sql\value_free`](../../docs/core_catalog/bindings/db.lm2#L29937)
- [`db\sql\value_int`](../../docs/core_catalog/bindings/db.lm2#L29947)
- [`db\sql\value_int64`](../../docs/core_catalog/bindings/db.lm2#L29952)
- [`db\sql\value_nochange`](../../docs/core_catalog/bindings/db.lm2#L29957)
- [`db\sql\value_numeric_type`](../../docs/core_catalog/bindings/db.lm2#L29962)
- [`db\sql\value_pointer`](../../docs/core_catalog/bindings/db.lm2#L30048)
- [`db\sql\value_subtype`](../../docs/core_catalog/bindings/db.lm2#L29967) — Получить подтип значения SQL.
- [`db\sql\value_text`](../../docs/core_catalog/bindings/db.lm2#L29972)
- [`db\sql\value_text16`](../../docs/core_catalog/bindings/db.lm2#L29977)
- [`db\sql\value_text16be`](../../docs/core_catalog/bindings/db.lm2#L29982)
- [`db\sql\value_text16le`](../../docs/core_catalog/bindings/db.lm2#L29987)
- [`db\sql\value_type`](../../docs/core_catalog/bindings/db.lm2#L29992)

### Результат пользовательской функции

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `n`, `z`, `encoding` | arg1 — контекст пользовательской функции. Следующий аргумент задаёт результат; text/blob принимают данные, длину и правило освобождения. В text64 z/n — текст и число байтов, encoding — кодировка. |

- [`db\sql\result_blob`](../../docs/core_catalog/bindings/db.lm2#L29213)
- [`db\sql\result_blob64`](../../docs/core_catalog/bindings/db.lm2#L29385)
- [`db\sql\result_double`](../../docs/core_catalog/bindings/db.lm2#L27784)
- [`db\sql\result_error`](../../docs/core_catalog/bindings/db.lm2#L28991)
- [`db\sql\result_error16`](../../docs/core_catalog/bindings/db.lm2#L28996)
- [`db\sql\result_error_code`](../../docs/core_catalog/bindings/db.lm2#L27882)
- [`db\sql\result_error_nomem`](../../docs/core_catalog/bindings/db.lm2#L29812)
- [`db\sql\result_error_toobig`](../../docs/core_catalog/bindings/db.lm2#L29817)
- [`db\sql\result_int`](../../docs/core_catalog/bindings/db.lm2#L27887)
- [`db\sql\result_int64`](../../docs/core_catalog/bindings/db.lm2#L28949)
- [`db\sql\result_null`](../../docs/core_catalog/bindings/db.lm2#L29822)
- [`db\sql\result_pointer`](../../docs/core_catalog/bindings/db.lm2#L29431)
- [`db\sql\result_str`](../../docs/core_catalog/bindings/db.lm2#L29001) — Вернуть динамическую строку из SQL-функции.
- [`db\sql\result_subtype`](../../docs/core_catalog/bindings/db.lm2#L29518)
- [`db\sql\result_text`](../../docs/core_catalog/bindings/db.lm2#L29218)
- [`db\sql\result_text16`](../../docs/core_catalog/bindings/db.lm2#L29223)
- [`db\sql\result_text16be`](../../docs/core_catalog/bindings/db.lm2#L29228)
- [`db\sql\result_text16le`](../../docs/core_catalog/bindings/db.lm2#L29233)
- [`db\sql\result_text64`](../../docs/core_catalog/bindings/db.lm2#L29356)
- [`db\sql\result_value`](../../docs/core_catalog/bindings/db.lm2#L30028)
- [`db\sql\result_zeroblob`](../../docs/core_catalog/bindings/db.lm2#L27981)
- [`db\sql\result_zeroblob64`](../../docs/core_catalog/bindings/db.lm2#L28965)

### Объект результата запроса

| Аргументы | Назначение и использование |
| --- | --- |
| `conn` | Открытое соединение с базой данных, в котором выполняется операция. |
| `driver` | Driver выбирает реализацию SQL-доступа APR; pool задаёт время жизни создаваемых объектов APR. |
| `res`, `field_num`, `tup_num`, `result`, `row`, `col`, `field_name`, `fieldcode` | Объект результата и координаты ячейки; индексы строк и столбцов libpq начинаются с 0. Имя выбирает столбец, value/len задают значение при построении результата. |
| `proc`, `data`, `status`, `flags`, `src`, `nBytes`, `verbosity`, `show_context` | Статус/флаги результата, источник копирования и параметры диагностики. Proc/data задают обработчик сообщений сервера и его состояние. |

- [`db\sql\PQbinaryTuples`](../../docs/core_catalog/bindings/db.lm2#L25775)
- [`db\sql\PQclear`](../../docs/core_catalog/bindings/db.lm2#L25780)
- [`db\sql\PQcmdStatus`](../../docs/core_catalog/bindings/db.lm2#L25785)
- [`db\sql\PQcmdTuples`](../../docs/core_catalog/bindings/db.lm2#L25790)
- [`db\sql\PQcopyResult`](../../docs/core_catalog/bindings/db.lm2#L24503)
- [`db\sql\PQfformat`](../../docs/core_catalog/bindings/db.lm2#L24419)
- [`db\sql\PQfireResultCreateEvents`](../../docs/core_catalog/bindings/db.lm2#L25615)
- [`db\sql\PQfmod`](../../docs/core_catalog/bindings/db.lm2#L24424)
- [`db\sql\PQfname`](../../docs/core_catalog/bindings/db.lm2#L24429)
- [`db\sql\PQfnumber`](../../docs/core_catalog/bindings/db.lm2#L25841)
- [`db\sql\PQfsize`](../../docs/core_catalog/bindings/db.lm2#L24434)
- [`db\sql\PQftype`](../../docs/core_catalog/bindings/db.lm2#L24449)
- [`db\sql\PQgetisnull`](../../docs/core_catalog/bindings/db.lm2#L24543)
- [`db\sql\PQgetlength`](../../docs/core_catalog/bindings/db.lm2#L24548)
- [`db\sql\PQgetvalue`](../../docs/core_catalog/bindings/db.lm2#L24553)
- [`db\sql\PQmakeEmptyPGresult`](../../docs/core_catalog/bindings/db.lm2#L24774)
- [`db\sql\PQnfields`](../../docs/core_catalog/bindings/db.lm2#L25795)
- [`db\sql\PQntuples`](../../docs/core_catalog/bindings/db.lm2#L25805)
- [`db\sql\PQresultAlloc`](../../docs/core_catalog/bindings/db.lm2#L25092)
- [`db\sql\PQresultErrorField`](../../docs/core_catalog/bindings/db.lm2#L24460)
- [`db\sql\PQresultErrorMessage`](../../docs/core_catalog/bindings/db.lm2#L25820)
- [`db\sql\PQresultInstanceData`](../../docs/core_catalog/bindings/db.lm2#L24679)
- [`db\sql\PQresultMemorySize`](../../docs/core_catalog/bindings/db.lm2#L25825)
- [`db\sql\PQresultSetInstanceData`](../../docs/core_catalog/bindings/db.lm2#L24735)
- [`db\sql\PQresultStatus`](../../docs/core_catalog/bindings/db.lm2#L25830)
- [`db\sql\PQresultVerboseErrorMessage`](../../docs/core_catalog/bindings/db.lm2#L24811)
- [`db\sql\PQsetvalue`](../../docs/core_catalog/bindings/db.lm2#L24582)
- [`db\sql\dbd_datum_get`](../../docs/core_catalog/bindings/db.lm2#L23681)
- [`db\sql\dbd_num_cols`](../../docs/core_catalog/bindings/db.lm2#L23977)
- [`db\sql\dbd_num_tuples`](../../docs/core_catalog/bindings/db.lm2#L23982)

### Получение и доставка результатов

| Аргументы | Назначение и использование |
| --- | --- |
| `conn`, `db` | Открытое соединение с базой данных, в котором выполняется операция. |
| `pIter`, `pIn`, `xInput`, `xFilter`, `xConflict`, `pCtx`, `pChangeset`, `nChangeset` | Итератор, сессия или changeset для переноса изменений. В потоковых вариантах xInput/xOutput читают и пишут порции через свои контексты; xFilter/xConflict обрабатывают таблицы и конфликты. |
| `buffer`, `ppValue`, `iOffset`, `pnCol`, `zDb`, `zTable`, `zColumn`, `iRow` | База, таблица, столбец и rowid выбирают blob; ppBlob получает дескриптор. Buffer/length и iOffset задают участок передачи; ppValue возвращает значение changeset. |
| `pnRebase`, `ppRebase`, `pnOut`, `ppOut`, `pnChangeset`, `ppChangeset` | При формировании changeset, patchset или rebase пары pp*/pn* возвращают буфер и его размер в байтах. Буфер освобождают через sqlite3_free. В sqlite3changeset_fk_conflicts pnOut получает число нарушений внешнего ключа. |
| `pp` | В sqlite3changeset_start* pp получает итератор набора изменений; после обхода его передают sqlite3changeset_finalize. |

- [`db\sql\PQgetAuthDataHook`](../../docs/core_catalog/bindings/db.lm2#L25120)
- [`db\sql\PQgetCancel`](../../docs/core_catalog/bindings/db.lm2#L25318)
- [`db\sql\PQgetCopyData`](../../docs/core_catalog/bindings/db.lm2#L24849)
- [`db\sql\PQgetCurrentTimeUSec`](../../docs/core_catalog/bindings/db.lm2#L25125)
- [`db\sql\PQgetResult`](../../docs/core_catalog/bindings/db.lm2#L25323)
- [`db\sql\PQgetSSLKeyPassHook_OpenSSL`](../../docs/core_catalog/bindings/db.lm2#L25130)
- [`db\sql\PQgetgssctx`](../../docs/core_catalog/bindings/db.lm2#L25328)
- [`db\sql\PQgetline`](../../docs/core_catalog/bindings/db.lm2#L24873)
- [`db\sql\PQgetlineAsync`](../../docs/core_catalog/bindings/db.lm2#L24861)
- [`db\sql\PQgetssl`](../../docs/core_catalog/bindings/db.lm2#L25333)
- [`db\sql\PQoidStatus`](../../docs/core_catalog/bindings/db.lm2#L25810)
- [`db\sql\PQoidValue`](../../docs/core_catalog/bindings/db.lm2#L25815)
- [`db\sql\PQsetChunkedRowsMode`](../../docs/core_catalog/bindings/db.lm2#L24365)
- [`db\sql\PQsetResultAttrs`](../../docs/core_catalog/bindings/db.lm2#L24607)
- [`db\sql\PQsetSingleRowMode`](../../docs/core_catalog/bindings/db.lm2#L25433)
- [`db\sql\blob_bytes`](../../docs/core_catalog/bindings/db.lm2#L29657) — Получить размер открытого BLOB.
- [`db\sql\blob_close`](../../docs/core_catalog/bindings/db.lm2#L29662) — Закрыть дескриптор BLOB.
- [`db\sql\blob_open`](../../docs/core_catalog/bindings/db.lm2#L29402) — Открыть BLOB для поэтапного ввода-вывода.
- [`db\sql\blob_read`](../../docs/core_catalog/bindings/db.lm2#L29044) — Читать данные BLOB по частям.
- [`db\sql\blob_reopen`](../../docs/core_catalog/bindings/db.lm2#L28939) — Переназначить дескриптор BLOB на новую строку.
- [`db\sql\blob_write`](../../docs/core_catalog/bindings/db.lm2#L29057) — Записывать данные в BLOB по частям.
- [`db\sql\changes`](../../docs/core_catalog/bindings/db.lm2#L29667) — Подсчитать изменённые строки.
- [`db\sql\changes64`](../../docs/core_catalog/bindings/db.lm2#L29672)
- [`db\sql\data_count`](../../docs/core_catalog/bindings/db.lm2#L30490) — Получить число столбцов результата запроса.
- [`db\sql\extended_result_codes`](../../docs/core_catalog/bindings/db.lm2#L28003) — Включить или выключить расширенные коды результата.
- [`db\sql\last_insert_rowid`](../../docs/core_catalog/bindings/db.lm2#L29757) — Получить `rowid` последней вставленной строки.
- [`db\sql\preupdate_blobwrite`](../../docs/core_catalog/bindings/db.lm2#L29797)
- [`db\sql\set_last_insert_rowid`](../../docs/core_catalog/bindings/db.lm2#L28954) — Задать `rowid` последней вставленной строки.
- [`db\sql\str_value`](../../docs/core_catalog/bindings/db.lm2#L29882)
- [`db\sql\table_column_metadata`](../../docs/core_catalog/bindings/db.lm2#L30197) — Получить метаданные столбца таблицы.
- [`db\sql\total_changes`](../../docs/core_catalog/bindings/db.lm2#L29892) — Получить общее число изменённых строк.
- [`db\sql\total_changes64`](../../docs/core_catalog/bindings/db.lm2#L29897)
- [`db\sql\vtab_rhs_value`](../../docs/core_catalog/bindings/db.lm2#L28352) — Получить значения ограничений в `xBestIndex()`.
- [`db\sql\sqlite3changegroup_change_blob`](../../docs/core_catalog/bindings/db.lm2#L28268) — Добавить двоичный блок в группу изменений.
- [`db\sql\sqlite3changeset_apply`](../../docs/core_catalog/bindings/db.lm2#L28589)
- [`db\sql\sqlite3changeset_apply_strm`](../../docs/core_catalog/bindings/db.lm2#L28716) — Потоковые варианты функций API.
- [`db\sql\sqlite3changeset_apply_v2`](../../docs/core_catalog/bindings/db.lm2#L28638)
- [`db\sql\sqlite3changeset_apply_v2_strm`](../../docs/core_catalog/bindings/db.lm2#L28735)
- [`db\sql\sqlite3changeset_apply_v3`](../../docs/core_catalog/bindings/db.lm2#L28643)
- [`db\sql\sqlite3changeset_apply_v3_strm`](../../docs/core_catalog/bindings/db.lm2#L28740)
- [`db\sql\sqlite3changeset_concat`](../../docs/core_catalog/bindings/db.lm2#L27593) — Объединить два набора изменений.
- [`db\sql\sqlite3changeset_concat_strm`](../../docs/core_catalog/bindings/db.lm2#L27683)
- [`db\sql\sqlite3changeset_conflict`](../../docs/core_catalog/bindings/db.lm2#L28424) — Получить значения конфликтующей строки из итератора набора изменений.
- [`db\sql\sqlite3changeset_finalize`](../../docs/core_catalog/bindings/db.lm2#L30360) — Завершить работу итератора набора изменений.
- [`db\sql\sqlite3changeset_fk_conflicts`](../../docs/core_catalog/bindings/db.lm2#L30388) — Получить число нарушений ограничений внешнего ключа.
- [`db\sql\sqlite3changeset_invert`](../../docs/core_catalog/bindings/db.lm2#L27653) — Обратить набор изменений.
- [`db\sql\sqlite3changeset_invert_strm`](../../docs/core_catalog/bindings/db.lm2#L27697)
- [`db\sql\sqlite3changeset_new`](../../docs/core_catalog/bindings/db.lm2#L28429) — Получить значения `new.*` из итератора набора изменений.
- [`db\sql\sqlite3changeset_next`](../../docs/core_catalog/bindings/db.lm2#L30365) — Перейти к следующему элементу итератора набора изменений.
- [`db\sql\sqlite3changeset_old`](../../docs/core_catalog/bindings/db.lm2#L28434) — Получить значения `old.*` из итератора набора изменений.
- [`db\sql\sqlite3changeset_op`](../../docs/core_catalog/bindings/db.lm2#L30402) — Получить текущую операцию из итератора набора изменений.
- [`db\sql\sqlite3changeset_pk`](../../docs/core_catalog/bindings/db.lm2#L30377) — Получить определение первичного ключа таблицы.
- [`db\sql\sqlite3changeset_start`](../../docs/core_catalog/bindings/db.lm2#L28446) — Создать итератор обхода набора изменений.
- [`db\sql\sqlite3changeset_start_strm`](../../docs/core_catalog/bindings/db.lm2#L28913)
- [`db\sql\sqlite3changeset_start_v2`](../../docs/core_catalog/bindings/db.lm2#L28460)
- [`db\sql\sqlite3changeset_start_v2_strm`](../../docs/core_catalog/bindings/db.lm2#L28927)
- [`db\sql\sqlite3session_changeset`](../../docs/core_catalog/bindings/db.lm2#L30439) — Получить набор изменений из объекта сеанса.
- [`db\sql\sqlite3session_changeset_size`](../../docs/core_catalog/bindings/db.lm2#L30412) — Получить верхнюю границу размера набора изменений.
- [`db\sql\sqlite3session_changeset_strm`](../../docs/core_catalog/bindings/db.lm2#L28896)

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)
