# Результаты, строки и столбцы

Результаты, строки и столбцы — библиотеки Apache APR-util, libpq и SQLite.

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\sql`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SQLite | [Справка](../../docs/core_catalog/bindings/base_sqlite3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L30562) | Встраиваемые SQL-базы, подготовленные запросы, транзакции и расширения. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L26258) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libpq | [Справка](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L27009) | Подключение к PostgreSQL, выполнение SQL-запросов и чтение результатов. |

<a id="purpose-results"></a>
## Результаты, строки и столбцы

Результат содержит строки и столбцы, их типы, длины и признаки NULL. Значения читают, пока жив владеющий ими результат или запрос; текстовое и двоичное представления различаются явно.

### Столбцы текущей строки

| Аргументы | Назначение и использование |
| --- | --- |
| `driver`, `pool` | Driver выбирает реализацию SQL-доступа APR; pool задаёт время жизни создаваемых объектов APR. |
| `arg1`, `iCol`, `arg2`, `row`, `N`, `pStmt`, `res`, `rownum` | В sqlite3_column_* arg1/pStmt — запрос на текущей строке, arg2/iCol — индекс столбца от 0. APR отдельно получает row по rownum, затем читает col. |

- [`db\sql\dbd_get_entry`](../../docs/core_catalog/bindings/db.lm2#L37841)
- [`db\sql\dbd_get_row`](../../docs/core_catalog/bindings/db.lm2#L37843)
- [`db\sql\column_blob`](../../docs/core_catalog/bindings/db.lm2#L37785)
- [`db\sql\column_bytes`](../../docs/core_catalog/bindings/db.lm2#L37786)
- [`db\sql\column_bytes16`](../../docs/core_catalog/bindings/db.lm2#L37787)
- [`db\sql\column_count`](../../docs/core_catalog/bindings/db.lm2#L37788) — Получить число столбцов результата запроса.
- [`db\sql\column_database_name`](../../docs/core_catalog/bindings/db.lm2#L37789) — Получить источник данных результата запроса.
- [`db\sql\column_database_name16`](../../docs/core_catalog/bindings/db.lm2#L37790)
- [`db\sql\column_decltype`](../../docs/core_catalog/bindings/db.lm2#L37791) — Получить объявленный тип данных результата запроса.
- [`db\sql\column_decltype16`](../../docs/core_catalog/bindings/db.lm2#L37792)
- [`db\sql\column_double`](../../docs/core_catalog/bindings/db.lm2#L37793)
- [`db\sql\column_int`](../../docs/core_catalog/bindings/db.lm2#L37794)
- [`db\sql\column_int64`](../../docs/core_catalog/bindings/db.lm2#L37795)
- [`db\sql\column_name`](../../docs/core_catalog/bindings/db.lm2#L37796) — Получить имена столбцов результата запроса.
- [`db\sql\column_name16`](../../docs/core_catalog/bindings/db.lm2#L37797)
- [`db\sql\column_origin_name`](../../docs/core_catalog/bindings/db.lm2#L37798)
- [`db\sql\column_origin_name16`](../../docs/core_catalog/bindings/db.lm2#L37799)
- [`db\sql\column_table_name`](../../docs/core_catalog/bindings/db.lm2#L37800)
- [`db\sql\column_table_name16`](../../docs/core_catalog/bindings/db.lm2#L37801)
- [`db\sql\column_text`](../../docs/core_catalog/bindings/db.lm2#L37802)
- [`db\sql\column_text16`](../../docs/core_catalog/bindings/db.lm2#L37803)
- [`db\sql\column_type`](../../docs/core_catalog/bindings/db.lm2#L37804)
- [`db\sql\column_value`](../../docs/core_catalog/bindings/db.lm2#L37805)

### Значения аргументов

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | arg1 — значение sqlite3_value, которое читают, копируют или освобождают. У sqlite3_value_pointer arg2 задаёт имя типа для проверки хранимого указателя. |

- [`db\sql\value_blob`](../../docs/core_catalog/bindings/db.lm2#L38119) — Получить значения SQL.
- [`db\sql\value_bytes`](../../docs/core_catalog/bindings/db.lm2#L38120)
- [`db\sql\value_bytes16`](../../docs/core_catalog/bindings/db.lm2#L38121)
- [`db\sql\value_double`](../../docs/core_catalog/bindings/db.lm2#L38122)
- [`db\sql\value_dup`](../../docs/core_catalog/bindings/db.lm2#L38123) — Копировать и освобождать значения SQL.
- [`db\sql\value_encoding`](../../docs/core_catalog/bindings/db.lm2#L38124) — Получить внутреннюю кодировку текста объекта `sqlite3_value`.
- [`db\sql\value_free`](../../docs/core_catalog/bindings/db.lm2#L38125)
- [`db\sql\value_int`](../../docs/core_catalog/bindings/db.lm2#L38127)
- [`db\sql\value_int64`](../../docs/core_catalog/bindings/db.lm2#L38128)
- [`db\sql\value_nochange`](../../docs/core_catalog/bindings/db.lm2#L38129)
- [`db\sql\value_numeric_type`](../../docs/core_catalog/bindings/db.lm2#L38130)
- [`db\sql\value_pointer`](../../docs/core_catalog/bindings/db.lm2#L38131)
- [`db\sql\value_subtype`](../../docs/core_catalog/bindings/db.lm2#L38132) — Получить подтип значения SQL.
- [`db\sql\value_text`](../../docs/core_catalog/bindings/db.lm2#L38133)
- [`db\sql\value_text16`](../../docs/core_catalog/bindings/db.lm2#L38134)
- [`db\sql\value_text16be`](../../docs/core_catalog/bindings/db.lm2#L38135)
- [`db\sql\value_text16le`](../../docs/core_catalog/bindings/db.lm2#L38136)
- [`db\sql\value_type`](../../docs/core_catalog/bindings/db.lm2#L38137)

### Результат пользовательской функции

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `n`, `z`, `encoding` | arg1 — контекст пользовательской функции. Следующий аргумент задаёт результат; text/blob принимают данные, длину и правило освобождения. В text64 z/n — текст и число байтов, encoding — кодировка. |

- [`db\sql\result_blob`](../../docs/core_catalog/bindings/db.lm2#L37970)
- [`db\sql\result_blob64`](../../docs/core_catalog/bindings/db.lm2#L37971)
- [`db\sql\result_double`](../../docs/core_catalog/bindings/db.lm2#L37972)
- [`db\sql\result_error`](../../docs/core_catalog/bindings/db.lm2#L37973)
- [`db\sql\result_error16`](../../docs/core_catalog/bindings/db.lm2#L37974)
- [`db\sql\result_error_code`](../../docs/core_catalog/bindings/db.lm2#L37975)
- [`db\sql\result_error_nomem`](../../docs/core_catalog/bindings/db.lm2#L37976)
- [`db\sql\result_error_toobig`](../../docs/core_catalog/bindings/db.lm2#L37977)
- [`db\sql\result_int`](../../docs/core_catalog/bindings/db.lm2#L37978)
- [`db\sql\result_int64`](../../docs/core_catalog/bindings/db.lm2#L37979)
- [`db\sql\result_null`](../../docs/core_catalog/bindings/db.lm2#L37980)
- [`db\sql\result_pointer`](../../docs/core_catalog/bindings/db.lm2#L37981)
- [`db\sql\result_str`](../../docs/core_catalog/bindings/db.lm2#L37982) — Вернуть динамическую строку из SQL-функции.
- [`db\sql\result_subtype`](../../docs/core_catalog/bindings/db.lm2#L37983)
- [`db\sql\result_text`](../../docs/core_catalog/bindings/db.lm2#L37984)
- [`db\sql\result_text16`](../../docs/core_catalog/bindings/db.lm2#L37985)
- [`db\sql\result_text16be`](../../docs/core_catalog/bindings/db.lm2#L37986)
- [`db\sql\result_text16le`](../../docs/core_catalog/bindings/db.lm2#L37987)
- [`db\sql\result_text64`](../../docs/core_catalog/bindings/db.lm2#L37988)
- [`db\sql\result_value`](../../docs/core_catalog/bindings/db.lm2#L37989)
- [`db\sql\result_zeroblob`](../../docs/core_catalog/bindings/db.lm2#L37990)
- [`db\sql\result_zeroblob64`](../../docs/core_catalog/bindings/db.lm2#L37991)

### Объект результата запроса

| Аргументы | Назначение и использование |
| --- | --- |
| `conn` | Открытое соединение с базой данных, в котором выполняется операция. |
| `driver` | Driver выбирает реализацию SQL-доступа APR; pool задаёт время жизни создаваемых объектов APR. |
| `res`, `field_num`, `tup_num`, `result`, `row`, `col`, `field_name`, `fieldcode` | Объект результата и координаты ячейки; индексы строк и столбцов libpq начинаются с 0. Имя выбирает столбец, value/len задают значение при построении результата. |
| `proc`, `data`, `status`, `flags`, `src`, `nBytes`, `verbosity`, `show_context` | Статус/флаги результата, источник копирования и параметры диагностики. Proc/data задают обработчик сообщений сервера и его состояние. |

- [`db\sql\PQbinaryTuples`](../../docs/core_catalog/bindings/db.lm2#L37568)
- [`db\sql\PQclear`](../../docs/core_catalog/bindings/db.lm2#L37580)
- [`db\sql\PQcmdStatus`](../../docs/core_catalog/bindings/db.lm2#L37584)
- [`db\sql\PQcmdTuples`](../../docs/core_catalog/bindings/db.lm2#L37585)
- [`db\sql\PQcopyResult`](../../docs/core_catalog/bindings/db.lm2#L37599)
- [`db\sql\PQfformat`](../../docs/core_catalog/bindings/db.lm2#L37623)
- [`db\sql\PQfireResultCreateEvents`](../../docs/core_catalog/bindings/db.lm2#L37625)
- [`db\sql\PQfmod`](../../docs/core_catalog/bindings/db.lm2#L37627)
- [`db\sql\PQfname`](../../docs/core_catalog/bindings/db.lm2#L37629)
- [`db\sql\PQfnumber`](../../docs/core_catalog/bindings/db.lm2#L37630)
- [`db\sql\PQfsize`](../../docs/core_catalog/bindings/db.lm2#L37633)
- [`db\sql\PQftype`](../../docs/core_catalog/bindings/db.lm2#L37636)
- [`db\sql\PQgetisnull`](../../docs/core_catalog/bindings/db.lm2#L37645)
- [`db\sql\PQgetlength`](../../docs/core_catalog/bindings/db.lm2#L37646)
- [`db\sql\PQgetvalue`](../../docs/core_catalog/bindings/db.lm2#L37650)
- [`db\sql\PQmakeEmptyPGresult`](../../docs/core_catalog/bindings/db.lm2#L37661)
- [`db\sql\PQnfields`](../../docs/core_catalog/bindings/db.lm2#L37664)
- [`db\sql\PQntuples`](../../docs/core_catalog/bindings/db.lm2#L37667)
- [`db\sql\PQresultAlloc`](../../docs/core_catalog/bindings/db.lm2#L37694)
- [`db\sql\PQresultErrorField`](../../docs/core_catalog/bindings/db.lm2#L37695)
- [`db\sql\PQresultErrorMessage`](../../docs/core_catalog/bindings/db.lm2#L37696)
- [`db\sql\PQresultInstanceData`](../../docs/core_catalog/bindings/db.lm2#L37697)
- [`db\sql\PQresultMemorySize`](../../docs/core_catalog/bindings/db.lm2#L37698)
- [`db\sql\PQresultSetInstanceData`](../../docs/core_catalog/bindings/db.lm2#L37699)
- [`db\sql\PQresultStatus`](../../docs/core_catalog/bindings/db.lm2#L37700)
- [`db\sql\PQresultVerboseErrorMessage`](../../docs/core_catalog/bindings/db.lm2#L37701)
- [`db\sql\PQsetvalue`](../../docs/core_catalog/bindings/db.lm2#L37727)
- [`db\sql\dbd_datum_get`](../../docs/core_catalog/bindings/db.lm2#L37837)
- [`db\sql\dbd_num_cols`](../../docs/core_catalog/bindings/db.lm2#L37847)
- [`db\sql\dbd_num_tuples`](../../docs/core_catalog/bindings/db.lm2#L37848)

### Получение и доставка результатов

| Аргументы | Назначение и использование |
| --- | --- |
| `conn`, `db` | Открытое соединение с базой данных, в котором выполняется операция. |
| `pIter`, `pIn`, `xInput`, `xFilter`, `xConflict`, `pCtx`, `pChangeset`, `nChangeset` | Итератор, сессия или changeset для переноса изменений. В потоковых вариантах xInput/xOutput читают и пишут порции через свои контексты; xFilter/xConflict обрабатывают таблицы и конфликты. |
| `buffer`, `ppValue`, `iOffset`, `pnCol`, `zDb`, `zTable`, `zColumn`, `iRow` | База, таблица, столбец и rowid выбирают blob; ppBlob получает дескриптор. Buffer/length и iOffset задают участок передачи; ppValue возвращает значение changeset. |
| `pnRebase`, `ppRebase`, `pnOut`, `ppOut`, `pnChangeset`, `ppChangeset` | При формировании changeset, patchset или rebase пары pp*/pn* возвращают буфер и его размер в байтах. Буфер освобождают через sqlite3_free. В sqlite3changeset_fk_conflicts pnOut получает число нарушений внешнего ключа. |
| `pp` | В sqlite3changeset_start* pp получает итератор набора изменений; после обхода его передают sqlite3changeset_finalize. |

- [`db\sql\PQgetAuthDataHook`](../../docs/core_catalog/bindings/db.lm2#L37638)
- [`db\sql\PQgetCancel`](../../docs/core_catalog/bindings/db.lm2#L37639)
- [`db\sql\PQgetCopyData`](../../docs/core_catalog/bindings/db.lm2#L37640)
- [`db\sql\PQgetCurrentTimeUSec`](../../docs/core_catalog/bindings/db.lm2#L37641)
- [`db\sql\PQgetResult`](../../docs/core_catalog/bindings/db.lm2#L37642)
- [`db\sql\PQgetSSLKeyPassHook_OpenSSL`](../../docs/core_catalog/bindings/db.lm2#L37643)
- [`db\sql\PQgetgssctx`](../../docs/core_catalog/bindings/db.lm2#L37644)
- [`db\sql\PQgetline`](../../docs/core_catalog/bindings/db.lm2#L37647)
- [`db\sql\PQgetlineAsync`](../../docs/core_catalog/bindings/db.lm2#L37648)
- [`db\sql\PQgetssl`](../../docs/core_catalog/bindings/db.lm2#L37649)
- [`db\sql\PQoidStatus`](../../docs/core_catalog/bindings/db.lm2#L37668)
- [`db\sql\PQoidValue`](../../docs/core_catalog/bindings/db.lm2#L37669)
- [`db\sql\PQsetChunkedRowsMode`](../../docs/core_catalog/bindings/db.lm2#L37714)
- [`db\sql\PQsetResultAttrs`](../../docs/core_catalog/bindings/db.lm2#L37721)
- [`db\sql\PQsetSingleRowMode`](../../docs/core_catalog/bindings/db.lm2#L37723)
- [`db\sql\blob_bytes`](../../docs/core_catalog/bindings/db.lm2#L37767) — Получить размер открытого BLOB.
- [`db\sql\blob_close`](../../docs/core_catalog/bindings/db.lm2#L37768) — Закрыть дескриптор BLOB.
- [`db\sql\blob_open`](../../docs/core_catalog/bindings/db.lm2#L37769) — Открыть BLOB для поэтапного ввода-вывода.
- [`db\sql\blob_read`](../../docs/core_catalog/bindings/db.lm2#L37770) — Читать данные BLOB по частям.
- [`db\sql\blob_reopen`](../../docs/core_catalog/bindings/db.lm2#L37771) — Переназначить дескриптор BLOB на новую строку.
- [`db\sql\blob_write`](../../docs/core_catalog/bindings/db.lm2#L37772) — Записывать данные в BLOB по частям.
- [`db\sql\changes`](../../docs/core_catalog/bindings/db.lm2#L37778) — Подсчитать изменённые строки.
- [`db\sql\changes64`](../../docs/core_catalog/bindings/db.lm2#L37779)
- [`db\sql\data_count`](../../docs/core_catalog/bindings/db.lm2#L37823) — Получить число столбцов результата запроса.
- [`db\sql\extended_result_codes`](../../docs/core_catalog/bindings/db.lm2#L37881) — Включить или выключить расширенные коды результата.
- [`db\sql\last_insert_rowid`](../../docs/core_catalog/bindings/db.lm2#L37903) — Получить `rowid` последней вставленной строки.
- [`db\sql\preupdate_blobwrite`](../../docs/core_catalog/bindings/db.lm2#L37956)
- [`db\sql\set_last_insert_rowid`](../../docs/core_catalog/bindings/db.lm2#L38000) — Задать `rowid` последней вставленной строки.
- [`db\sql\str_value`](../../docs/core_catalog/bindings/db.lm2#L38095)
- [`db\sql\table_column_metadata`](../../docs/core_catalog/bindings/db.lm2#L38102) — Получить метаданные столбца таблицы.
- [`db\sql\total_changes`](../../docs/core_catalog/bindings/db.lm2#L38106) — Получить общее число изменённых строк.
- [`db\sql\total_changes64`](../../docs/core_catalog/bindings/db.lm2#L38107)
- [`db\sql\vtab_rhs_value`](../../docs/core_catalog/bindings/db.lm2#L38151) — Получить значения ограничений в `xBestIndex()`.
- [`db\sql\sqlite3changegroup_change_blob`](../../docs/core_catalog/bindings/db.lm2#L38018) — Добавить двоичный блок в группу изменений.
- [`db\sql\sqlite3changeset_apply`](../../docs/core_catalog/bindings/db.lm2#L38030)
- [`db\sql\sqlite3changeset_apply_strm`](../../docs/core_catalog/bindings/db.lm2#L38031) — Потоковые варианты функций API.
- [`db\sql\sqlite3changeset_apply_v2`](../../docs/core_catalog/bindings/db.lm2#L38032)
- [`db\sql\sqlite3changeset_apply_v2_strm`](../../docs/core_catalog/bindings/db.lm2#L38033)
- [`db\sql\sqlite3changeset_apply_v3`](../../docs/core_catalog/bindings/db.lm2#L38034)
- [`db\sql\sqlite3changeset_apply_v3_strm`](../../docs/core_catalog/bindings/db.lm2#L38035)
- [`db\sql\sqlite3changeset_concat`](../../docs/core_catalog/bindings/db.lm2#L38036) — Объединить два набора изменений.
- [`db\sql\sqlite3changeset_concat_strm`](../../docs/core_catalog/bindings/db.lm2#L38037)
- [`db\sql\sqlite3changeset_conflict`](../../docs/core_catalog/bindings/db.lm2#L38038) — Получить значения конфликтующей строки из итератора набора изменений.
- [`db\sql\sqlite3changeset_finalize`](../../docs/core_catalog/bindings/db.lm2#L38039) — Завершить работу итератора набора изменений.
- [`db\sql\sqlite3changeset_fk_conflicts`](../../docs/core_catalog/bindings/db.lm2#L38040) — Получить число нарушений ограничений внешнего ключа.
- [`db\sql\sqlite3changeset_invert`](../../docs/core_catalog/bindings/db.lm2#L38041) — Обратить набор изменений.
- [`db\sql\sqlite3changeset_invert_strm`](../../docs/core_catalog/bindings/db.lm2#L38042)
- [`db\sql\sqlite3changeset_new`](../../docs/core_catalog/bindings/db.lm2#L38043) — Получить значения `new.*` из итератора набора изменений.
- [`db\sql\sqlite3changeset_next`](../../docs/core_catalog/bindings/db.lm2#L38044) — Перейти к следующему элементу итератора набора изменений.
- [`db\sql\sqlite3changeset_old`](../../docs/core_catalog/bindings/db.lm2#L38045) — Получить значения `old.*` из итератора набора изменений.
- [`db\sql\sqlite3changeset_op`](../../docs/core_catalog/bindings/db.lm2#L38046) — Получить текущую операцию из итератора набора изменений.
- [`db\sql\sqlite3changeset_pk`](../../docs/core_catalog/bindings/db.lm2#L38047) — Получить определение первичного ключа таблицы.
- [`db\sql\sqlite3changeset_start`](../../docs/core_catalog/bindings/db.lm2#L38048) — Создать итератор обхода набора изменений.
- [`db\sql\sqlite3changeset_start_strm`](../../docs/core_catalog/bindings/db.lm2#L38049)
- [`db\sql\sqlite3changeset_start_v2`](../../docs/core_catalog/bindings/db.lm2#L38050)
- [`db\sql\sqlite3changeset_start_v2_strm`](../../docs/core_catalog/bindings/db.lm2#L38051)
- [`db\sql\sqlite3session_changeset`](../../docs/core_catalog/bindings/db.lm2#L38058) — Получить набор изменений из объекта сеанса.
- [`db\sql\sqlite3session_changeset_size`](../../docs/core_catalog/bindings/db.lm2#L38059) — Получить верхнюю границу размера набора изменений.
- [`db\sql\sqlite3session_changeset_strm`](../../docs/core_catalog/bindings/db.lm2#L38060)

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)
