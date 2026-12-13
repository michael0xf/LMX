# Базы данных SQL

Базы данных SQL — библиотеки Apache APR-util, libpq и SQLite.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\sql`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SQLite | [Справка](../../docs/core_catalog/bindings/base_sqlite3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L24937) | Встраиваемые SQL-базы, подготовленные запросы, транзакции и расширения. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L21527) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libpq | [Справка](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L22182) | Подключение к PostgreSQL, выполнение SQL-запросов и чтение результатов. |

<a id="adapter-examples"></a>
## Примеры адаптеров на LMX

- [Сохранение графа в каталоге SQLite](../../docs/core_catalog/sqlite_catalog/examples/catalogue_adapters.lm2#L4)
- [Сохранение графа из текста LMX в каталоге SQLite](../../docs/core_catalog/sqlite_catalog/examples/catalogue_adapters.lm2#L16)

## Связанные группы

- [Векторный поиск в SQL](db-sql-vector.ru.md) — `db\sql\vector`.

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Соединения и параметры](db-sql--connection.ru.md) | 82 |
| [Результаты, строки и столбцы](db-sql--results.ru.md) | 152 |
| [Транзакции и сохранение](db-sql--transactions.ru.md) | 55 |
| [Диагностика и ресурсы](db-sql--diagnostics.ru.md) | 178 |

## Содержание

- [Подготовка и выполнение запросов](#purpose-statements)
- [Параметры и привязка значений](#purpose-binding)
- [Большие объекты и потоковые данные](#purpose-large-objects)
- [Пользовательские функции и расширения](#purpose-extensions)

<a id="purpose-statements"></a>
## Подготовка и выполнение запросов

Подготовленный запрос отделяет SQL от значений параметров. SQLite выполняет его шагами и завершает через finalize; libpq возвращает объект результата либо позволяет получать его после асинхронной отправки.

| Аргументы | Назначение и использование |
| --- | --- |
| `conn`, `db`, `handle`, `pDb` | Открытое соединение с базой данных, в котором выполняется операция. |
| `driver`, `pool` | Driver выбирает реализацию SQL-доступа APR; pool задаёт время жизни создаваемых объектов APR. |
| `pStmt`, `zSql`, `nByte`, `ppStmt`, `pzTail`, `query`, `statement`, `stmt` | Текст SQL и подготовленный запрос. SQLite prepare получает nByte байтов, возвращает запрос через ppStmt, а pzTail указывает на оставшийся текст. |
| `stmtName`, `nParams`, `paramTypes`, `paramValues`, `paramLengths`, `paramFormats`, `resultFormat` | Имя подготовленного запроса и массивы параметров libpq. Индекс связывает тип, значение, длину и текстовый/двоичный формат; resultFormat выбирает представление ответа. |
| `nargs`, `args`, `nrows`, `res` | Аргументы запроса и места для результата: число изменённых строк, объект результата или плоская таблица SQLite с размерами. |
| `prepFlags`, `callback`, `errmsg`, `pContext`, `xDestructor`, `label`, `random` | Флаги подготовки, обработчик строк и его состояние; errmsg получает текст ошибки. Label именует подготовленный запрос APR, random выбирает способ доступа к строкам. |

- [`db\sql\PQcancelReset`](../../docs/core_catalog/bindings/db.lm2#L24116)

  PQcancelReset

  **Форма вызова [`PQcancelReset`](../../docs/core_catalog/bindings/db.lm2#L24116):**

  ```lm2
  db\sql\postgresql_libpq\PQcancelReset(input_cancelConn)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сбрасывает соединение отмены, чтобы его можно было повторно использовать для отправки нового запроса на отмену.

  </details>

  **Реализация C:** [fe-cancel.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-337)

  Источник: [fe-cancel.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-330) · [libpq-fe.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-382) · [Адаптер LMX: db.lm2:24105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24105)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_607ebb38b6676160).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancelReset](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQclosePrepared`](../../docs/core_catalog/bindings/db.lm2#L23069)

  Закрыть подготовленные заявления и порталы

  **Форма вызова [`PQclosePrepared`](../../docs/core_catalog/bindings/db.lm2#L23069):**

  ```lm2
  db\sql\postgresql_libpq\PQclosePrepared(input_conn input_stmt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PQclosePrepared Закрыть ранее подготовленный оператор.

  Если запрос даже не был отправлен, верните NULL; conn->errorMessage установлено на соответствующее сообщение.
  Если запрос был отправлен, возвращается новый PGresult (который может указывать либо на успех, либо на неудачу).  В случае успеха PGresult содержит статус PGRES_COMMAND_OK. Пользователь несет ответственность за освобождение PGresult с помощью PQclear() после завершения работы с ним.

  </details>

  **Реализация C:** [fe-exec.c:2538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2538)

  Источник: [fe-exec.c:2526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2526) · [libpq-fe.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-616) · [Адаптер LMX: db.lm2:23061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23061)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_7fb238ddd3fa4ec1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQclosePrepared](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQdescribePrepared`](../../docs/core_catalog/bindings/db.lm2#L23076)

  Описать подготовленные заявления и порталы

  **Форма вызова [`PQdescribePrepared`](../../docs/core_catalog/bindings/db.lm2#L23076):**

  ```lm2
  db\sql\postgresql_libpq\PQdescribePrepared(input_conn input_stmt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PQdescribePrepared Получить информацию о ранее подготовленном операторе.

  Если запрос даже не был отправлен, верните NULL; conn->errorMessage установлено на соответствующее сообщение.
  Если запрос был отправлен, возвращается новый PGresult (который может указывать либо на успех, либо на неудачу).  В случае успеха PGresult содержит статус PGRES_COMMAND_OK, а его field parameter и заголовка столбца описывают входные и выходные данные оператора соответственно.
  Пользователь несет ответственность за освобождение PGresult с помощью PQclear() после завершения работы с ним.

  </details>

  **Реализация C:** [fe-exec.c:2472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2472)

  Источник: [fe-exec.c:2458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2458) · [libpq-fe.h:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-610) · [Адаптер LMX: db.lm2:23061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23061)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_3017c31eab3c2758).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQdescribePrepared](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQexec`](../../docs/core_catalog/bindings/db.lm2#L23036)

  Простой синхронный запрос

  **Фрагмент исходного примера:**

  ```c
          fprintf(stderr, "%s", PQerrorMessage(conn));
          exit_nicely(conn);
  }

  /* Set always-secure search path, so malicious users can't take control. */
  res = PQexec(conn,
                           "SELECT pg_catalog.set_config('search_path', '', false)");
  if (PQresultStatus(res) != PGRES_TUPLES_OK)
  {
          fprintf(stderr, "SET failed: %s", PQerrorMessage(conn));
          PQclear(res);
          exit_nicely(conn);
  }
  ```

  Передайте строку подключения к PostgreSQL в аргументах или переменных окружения PG*. По умолчанию выбрана база postgres. Лицензия примера — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

  **Форма вызова [`PQexec`](../../docs/core_catalog/bindings/db.lm2#L23036):**

  ```lm2
  db\sql\postgresql_libpq\PQexec(input_conn input_query)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PQexec отправляет запрос на серверную часть и упаковывает результат в PGresult.

  Если запрос даже не был отправлен, верните NULL; conn->errorMessage установлено на соответствующее сообщение.
  Если запрос был отправлен, возвращается новый PGresult (который может указывать либо на успех, либо на неудачу).
  Пользователь несет ответственность за освобождение PGresult с помощью PQclear() после завершения работы с ним.

  </details>

  **Реализация C:** [fe-exec.c:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2279)

  Источник: [fe-exec.c:2267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2267) · [libpq-fe.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-485) · [Адаптер LMX: db.lm2:23028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23028)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_d8646e2ff435cf8c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQexec](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQexecPrepared`](../../docs/core_catalog/bindings/db.lm2#L23253)

  PQexecPrepared Как и PQexec, но выполняет заранее подготовленный оператор, используя расширенный протокол запросов, чтобы мы могли передавать parameter.

  **Форма вызова [`PQexecPrepared`](../../docs/core_catalog/bindings/db.lm2#L23253):**

  ```lm2
  db\sql\postgresql_libpq\PQexecPrepared(input_conn input_stmtName input_nParams input_paramValues input_paramLengths input_paramFormats input_resultFormat)
  ```

  **Реализация C:** [fe-exec.c:2340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2340)

  Источник: [fe-exec.c:2334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2334) · [libpq-fe.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-498) · [Адаптер LMX: db.lm2:23233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23233)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_bb1789318fb9f97d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQexecPrepared](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQprepare`](../../docs/core_catalog/bindings/db.lm2#L23181)

  PQprepare Создает подготовленный оператор, отправляя сообщение синтаксического анализа.

  **Форма вызова [`PQprepare`](../../docs/core_catalog/bindings/db.lm2#L23181):**

  ```lm2
  db\sql\postgresql_libpq\PQprepare(input_conn input_stmtName input_query input_nParams input_paramTypes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если запрос даже не был отправлен, верните NULL; conn->errorMessage установлено на соответствующее сообщение.
  Если запрос был отправлен, возвращается новый PGresult (который может указывать либо на успех, либо на неудачу).
  Пользователь несет ответственность за освобождение PGresult с помощью PQclear() после завершения работы с ним.

  </details>

  **Реализация C:** [fe-exec.c:2323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2323)

  Источник: [fe-exec.c:2311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2311) · [libpq-fe.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-495) · [Адаптер LMX: db.lm2:23167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23167)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_bc7928d0325a346f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQprepare](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsendClosePrepared`](../../docs/core_catalog/bindings/db.lm2#L23049)

  PQsendClosePrepared Отправьте команду Close Statement, но не ждите ее завершения.

  **Результат:** 1 в случае успешной отправки 0 в случае ошибки (установлен conn->errorMessage)

  **Форма вызова [`PQsendClosePrepared`](../../docs/core_catalog/bindings/db.lm2#L23049):**

  ```lm2
  db\sql\postgresql_libpq\PQsendClosePrepared(input_conn input_stmt)
  ```

  **Реализация C:** [fe-exec.c:2573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2573)

  Источник: [fe-exec.c:2565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2565) · [libpq-fe.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-619) · [Адаптер LMX: db.lm2:23040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23040)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_18d98ab5b962c8d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendClosePrepared](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsendDescribePrepared`](../../docs/core_catalog/bindings/db.lm2#L23057)

  PQsendDescribePrepared Отправьте команду описания оператора, но не ждите ее завершения.

  **Результат:** 1 в случае успешной отправки 0 в случае ошибки (установлен conn->errorMessage)

  **Форма вызова [`PQsendDescribePrepared`](../../docs/core_catalog/bindings/db.lm2#L23057):**

  ```lm2
  db\sql\postgresql_libpq\PQsendDescribePrepared(input_conn input_stmt)
  ```

  **Реализация C:** [fe-exec.c:2508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2508)

  Источник: [fe-exec.c:2500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2500) · [libpq-fe.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-613) · [Адаптер LMX: db.lm2:23040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23040)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_45aaef07403f834e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendDescribePrepared](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsendPrepare`](../../docs/core_catalog/bindings/db.lm2#L23163)

  PQsendPrepare Отправьте сообщение синтаксического анализа, но не ждите его завершения.

  **Результат:** 1 в случае успешной отправки 0 в случае ошибки (установлен conn->errorMessage)

  **Форма вызова [`PQsendPrepare`](../../docs/core_catalog/bindings/db.lm2#L23163):**

  ```lm2
  db\sql\postgresql_libpq\PQsendPrepare(input_conn input_stmtName input_query input_nParams input_paramTypes)
  ```

  **Реализация C:** [fe-exec.c:1553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1553)

  Источник: [fe-exec.c:1545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1545) · [libpq-fe.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-518) · [Адаптер LMX: db.lm2:23148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23148)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_f7b62e287666405b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendPrepare](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsendQuery`](../../docs/core_catalog/bindings/db.lm2#L23024)

  Интерфейс для множественных результатов или асинхронных запросов

  **Результат:** 1 в случае успешной отправки 0 в случае ошибки (установлен conn->errorMessage)

  PQsendQueryContinue — это неэкспортируемая версия, которая ведет себя идентично, за исключением того, что она не сбрасывает conn->errorMessage.

  **Форма вызова [`PQsendQuery`](../../docs/core_catalog/bindings/db.lm2#L23024):**

  ```lm2
  db\sql\postgresql_libpq\PQsendQuery(input_conn input_query)
  ```

  <a id="worked-capi_21d3c3e6b8fb80da"></a>
  **Пример на LMX · `PQsendQuery`**

  Сверим ответ `PQsendQuery` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := db\sql\postgresql_libpq\PQsendQuery(conn query)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PQsendQuery Отправьте запрос, но не ждите его завершения.

  </details>

  **Реализация C:** [fe-exec.c:1433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1433)

  Источник: [fe-exec.c:1422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1422) · [libpq-fe.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-506) · [Адаптер LMX: db.lm2:23014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23014)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_21d3c3e6b8fb80da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendQuery](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsendQueryPrepared`](../../docs/core_catalog/bindings/db.lm2#L23229)

  PQsendQueryPrepared Как и PQsendQuery, но выполняет заранее подготовленный оператор, используя расширенный протокол запроса, чтобы мы могли передавать parameter.

  **Форма вызова [`PQsendQueryPrepared`](../../docs/core_catalog/bindings/db.lm2#L23229):**

  ```lm2
  db\sql\postgresql_libpq\PQsendQueryPrepared(input_conn input_stmtName input_nParams input_paramValues input_paramLengths input_paramFormats input_resultFormat)
  ```

  **Реализация C:** [fe-exec.c:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1650)

  Источник: [fe-exec.c:1644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1644) · [libpq-fe.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-521) · [Адаптер LMX: db.lm2:23209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23209)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_58f09a7b71f4a2ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendQueryPrepared](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\dbd_pquery`](../../docs/core_catalog/bindings/db.lm2#L21972)

  apr_dbd_pquery: запрос с использованием подготовленного оператора + аргументы

  **Результат:** 0 для кода успеха или ошибки.

  **Форма вызова [`apr_dbd_pquery`](../../docs/core_catalog/bindings/db.lm2#L21972):**

  ```lm2
  db\sql\apr_util\dbd_pquery(input_driver input_pool input_handle input_nrows input_statement input_nargs input_args)
  ```

  **Реализация C:** [apr_dbd.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-478)

  Источник: [apr_dbd.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-401) · [Адаптер LMX: db.lm2:21953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21953) · [apr_dbd.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-412) · [Адаптер LMX: db.lm2:21953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21953)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_4306b2ba5257e0f7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_prepare`](../../docs/core_catalog/bindings/db.lm2#L21948)

  apr_dbd_prepare: подготовить заявление

  **Результат:** 0 для кода успеха или ошибки.

  **Форма вызова [`apr_dbd_prepare`](../../docs/core_catalog/bindings/db.lm2#L21948):**

  ```lm2
  db\sql\apr_util\dbd_prepare(input_driver input_pool input_handle input_query input_label input_statement)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для указания parameter подготовленного запроса используйте \%s, \%d и т.д.
  (полный список см. ниже) вместо синтаксиса parameter, специфичных для базы данных (например, для PostgreSQL это будет $1, $2, , для SQLite3 это будет ?
  и т. д.). Например: "SELECT name FROM customers WHERE name=%s" будет запросом, который понимает эта function.

  Вот полный список спецификаторов format, которые понимает эта function, и чему они соответствуют в SQL: \%hhd (TINY INT), \%hhu (UNSIGNED
  TINY INT), \%hd (SHORT), \%hu (UNSIGNED SHORT), \%d (INT), \%u (UNSIGNED
  INT), \%ld (LONG), \%lu (UNSIGNED LONG), \%lld (LONG LONG), \%llu (UNSIGNED LONG LONG), \%f (FLOAT, REAL), \%lf (DOUBLE PRECISION), \%s) (VARCHAR), \%pDt (TEXT), \%pDi (TIME), \%pDd (DATE), \%pDa (DATETIME),
  \%pDs (TIMESTAMP), \%pDz (TIMESTAMP WITH TIME ZONE), \%pDb (BLOB), \%pDc
  (CLOB) and \%pDn (NULL).

  Не все базы данных поддерживают все эти type, поэтому базовый драйвер будет пытаться использовать "best match", где это возможно. Символ \%, за которым следует любая буква, не указанная в приведенном выше списке, будет интерпретироваться как VARCHAR (т. е. \%s).

  </details>

  **Реализация C:** [apr_dbd.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-367)

  Источник: [apr_dbd.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-367) · [Адаптер LMX: db.lm2:21931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21931) · [apr_dbd.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-395) · [Адаптер LMX: db.lm2:21931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21931)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_ca87bd9112208903).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_pselect`](../../docs/core_catalog/bindings/db.lm2#L22084)

  apr_dbd_pselect: выберите с помощью подготовленного оператора + аргументы

  **Результат:** 0 для кода успеха или ошибки.

  **Форма вызова [`apr_dbd_pselect`](../../docs/core_catalog/bindings/db.lm2#L22084):**

  ```lm2
  db\sql\apr_util\dbd_pselect(input_driver input_pool input_handle input_res input_statement input_random input_nargs input_args)
  ```

  **Реализация C:** [apr_dbd.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-487)

  Источник: [apr_dbd.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-417) · [Адаптер LMX: db.lm2:22064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22064) · [apr_dbd.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-429) · [Адаптер LMX: db.lm2:22064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22064)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_301b14438ea34b9d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_query`](../../docs/core_catalog/bindings/db.lm2#L21786)

  apr_dbd_query: выполнить запрос SQL, который не возвращает набор результатов.

  **Результат:** 0 для кода успеха или ошибки.

  **Форма вызова [`apr_dbd_query`](../../docs/core_catalog/bindings/db.lm2#L21786):**

  ```lm2
  db\sql\apr_util\dbd_query(input_driver input_handle input_nrows input_statement)
  ```

  **Реализация C:** [apr_dbd.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-307)

  Источник: [apr_dbd.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-263) · [Адаптер LMX: db.lm2:21773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21773) · [apr_dbd.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-271) · [Адаптер LMX: db.lm2:21773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21773)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_2dfcaea9b96b059f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\exec`](../../docs/core_catalog/bindings/db.lm2#L26571)

  интерфейс одноэтапного выполнения запроса

  **Форма вызова [`sqlite3_exec`](../../docs/core_catalog/bindings/db.lm2#L26571):**

  ```lm2
  db\sql\sqlite3\exec(input_arg1 input_sql input_callback input_arg4 input_errmsg)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  One-Step Query Execution Interface

  The sqlite3_exec() interface is a convenience wrapper around `sqlite3_prepare_v2()`, `sqlite3_step()`, and `sqlite3_finalize()`, that allows an application to run multiple statements of SQL without having to use a lot of C code.

  The sqlite3_exec() interface runs zero or more UTF-8 encoded, semicolon-separated SQL statements passed into its 2nd argument, in the context of the database connection passed in as its 1st argument. If the callback function of the 3rd argument to sqlite3_exec() is not NULL, then it is invoked for each result row coming out of the evaluated SQL statements. The 4th argument to sqlite3_exec() is relayed through to the 1st argument of each callback invocation. If the callback pointer to sqlite3_exec() is NULL, then no callback is ever invoked and result rows are ignored.

  If an error occurs while evaluating the SQL statements passed into sqlite3_exec(), then execution of the current statement stops and subsequent statements are skipped. If the 5th parameter to sqlite3_exec() is not NULL then any error message is written into memory obtained from `sqlite3_malloc()` and passed back through the 5th parameter. To avoid memory leaks, the application should invoke `sqlite3_free()` on error message strings returned through the 5th parameter of sqlite3_exec() after the error message string is no longer needed. If the 5th parameter to sqlite3_exec() is not NULL and no errors occur, then sqlite3_exec() sets the pointer in its 5th parameter to NULL before returning.

  If an sqlite3_exec() callback returns non-zero, the sqlite3_exec() routine returns SQLITE_ABORT without invoking the callback again and without running any subsequent SQL statements.

  The 2nd argument to the sqlite3_exec() callback function is the number of columns in the result. The 3rd argument to the sqlite3_exec() callback is an array of pointers to strings obtained as if from `sqlite3_column_text()`, one for each column. If an element of a result row is NULL then the corresponding string pointer for the sqlite3_exec() callback is a NULL pointer. The 4th argument to the sqlite3_exec() callback is an array of pointers to strings where each entry represents the name of a corresponding result column as obtained from `sqlite3_column_name()`.

  If the 2nd parameter to sqlite3_exec() is a NULL pointer, a pointer to an empty string, or a pointer that contains only whitespace and/or SQL comments, then no SQL statements are evaluated and the database is not changed.

  Restrictions:

  -  The application must ensure that the 1st parameter to sqlite3_exec() is a valid and open database connection.
  -  The application must not close the database connection specified by the 1st parameter to sqlite3_exec() while sqlite3_exec() is running.
  -  The application must not modify the SQL statement text passed into the 2nd parameter of sqlite3_exec() while sqlite3_exec() is running.
  -  The application must not dereference the arrays or string pointers passed as the 3rd and 4th callback parameters after it returns.

  </details>

  **Реализация C:** [sqlite3.c:142838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-142838)

  Источник: [sqlite3.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-366) · [Адаптер LMX: db.lm2:26554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26554) · [sqlite3.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-430) · [Адаптер LMX: db.lm2:26554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26554)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_d4598a6a337d4a98).

  **По теме:** [DevDocs: sqlite3_exec](https://devdocs.io/sqlite/c3ref/exec) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_exec](https://www.sqlite.org/c3ref/exec.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\finalize`](../../docs/core_catalog/bindings/db.lm2#L29738)

  Уничтожить object подготовленного оператора

  **Форма вызова [`sqlite3_finalize`](../../docs/core_catalog/bindings/db.lm2#L29738):**

  ```lm2
  db\sql\sqlite3\finalize(input_pStmt)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Destroy A Prepared Statement Object

  The sqlite3_finalize() function is called to delete a prepared statement. If the most recent evaluation of the statement encountered no errors or if the statement has never been evaluated, then sqlite3_finalize() returns SQLITE_OK. If the most recent evaluation of statement S failed, then sqlite3_finalize(S) returns the appropriate error code or extended error code.

  The sqlite3_finalize(S) routine can be called at any point during the life cycle of prepared statement S: before statement S is ever evaluated, after one or more calls to `sqlite3_reset()`, or after any call to `sqlite3_step()` regardless of whether or not the statement has completed execution.

  Invoking sqlite3_finalize() on a NULL pointer is a harmless no-op.

  The application must finalize every prepared statement in order to avoid resource leaks. It is a grievous error for the application to try to use a prepared statement after it has been finalized. Any use of a prepared statement after it has been finalized can result in undefined and undesirable behavior such as segfaults and heap corruption.

  The following routine destroys a virtual machine that is created by
  * the sqlite3_compile() routine. The integer returned is an SQLITE_
  * success/failure code that describes the result of executing the virtual
  * machine.
  *
  * This routine sets the error code and string returned by
  * sqlite3_errcode(), sqlite3_errmsg() and sqlite3_errmsg16().

  </details>

  **Реализация C:** [sqlite3.c:93349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93349)

  Источник: [sqlite3.c:93340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93340) · [sqlite3.h:5640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5640) · [Адаптер LMX: db.lm2:29709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29709)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_8067b64f25a36e2b).

  **По теме:** [DevDocs: sqlite3_finalize](https://devdocs.io/sqlite/c3ref/finalize) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_finalize](https://www.sqlite.org/c3ref/finalize.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\next_stmt`](../../docs/core_catalog/bindings/db.lm2#L27527)

  найти следующий подготовленный оператор

  **Форма вызова [`sqlite3_next_stmt`](../../docs/core_catalog/bindings/db.lm2#L27527):**

  ```lm2
  db\sql\sqlite3\next_stmt(input_pDb input_pStmt)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Find the next prepared statement

  This interface returns a pointer to the next prepared statement after pStmt associated with the database connection pDb. If pStmt is NULL then this interface returns a pointer to the first prepared statement associated with the database connection pDb. If no prepared statement satisfies the conditions of this routine, it returns NULL.

  The database connection pointer D in a call to sqlite3_next_stmt(D,S) must refer to an open database connection and in particular must not be a NULL pointer.

  Return a pointer to the next prepared statement after pStmt associated
  * with database connection pDb.  If pStmt is NULL, return the first
  * prepared statement for the database connection.  Return NULL if there
  * are no more.

  </details>

  **Реализация C:** [sqlite3.c:95438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95438)

  Источник: [sqlite3.c:95432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95432) · [sqlite3.h:7148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-7148) · [Адаптер LMX: db.lm2:27514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27514)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_c7cbab6993113a77).

  **По теме:** [DevDocs: sqlite3_next_stmt](https://devdocs.io/sqlite/c3ref/next_stmt) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_next_stmt](https://www.sqlite.org/c3ref/next_stmt.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\prepare`](../../docs/core_catalog/bindings/db.lm2#L26311)

  Компиляция operator SQL

  **Форма вызова [`sqlite3_prepare`](../../docs/core_catalog/bindings/db.lm2#L26311):**

  ```lm2
  db\sql\sqlite3\prepare(input_db input_zSql input_nByte input_ppStmt input_pzTail)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Compiling An SQL Statement

  To execute an SQL statement, it must first be compiled into a byte-code program using one of these routines. Or, in other words, these routines are constructors for the prepared statement object.

  The preferred routine to use is `sqlite3_prepare_v2()`. The `sqlite3_prepare()` interface is legacy and should be avoided. `sqlite3_prepare_v3()` has an extra "prepFlags" option (`SQLITE_PREPARE_FROM_DDL`) that is sometimes needed for special purpose or to pass along security restrictions.

  The use of the UTF-8 interfaces is preferred, as SQLite currently does all parsing using UTF-8. The UTF-16 interfaces are provided as a convenience. The UTF-16 interfaces work by converting the input text into UTF-8, then invoking the corresponding UTF-8 interface.

  The first argument, "db", is a database connection obtained from a prior successful call to `sqlite3_open()`, `sqlite3_open_v2()` or `sqlite3_open16()`. The database connection must not have been closed.

  The second argument, "zSql", is the statement to be compiled, encoded as either UTF-8 or UTF-16. The sqlite3_prepare(), sqlite3_prepare_v2(), and sqlite3_prepare_v3() interfaces use UTF-8, and sqlite3_prepare16(), sqlite3_prepare16_v2(), and sqlite3_prepare16_v3() use UTF-16.

  If the nByte argument is negative, then zSql is read up to the first zero terminator. If nByte is positive, then it is the maximum number of bytes read from zSql. When nByte is positive, zSql is read up to the first zero terminator or until the nByte bytes have been read, whichever comes first.

  If nByte is zero, then no prepared statement is generated. If the caller knows that the supplied string is nul-terminated, then there is a small performance advantage to passing an nByte parameter that is the number of bytes in the input string <i>including</i> the nul-terminator. Note that nByte measures the length of the input in bytes, not characters, even for the UTF-16 interfaces.

  For the sqlite3_prepare16() and sqlite3_prepare16_v2() interfaces, the nByte value must be even or undefined behavior can result.

  If pzTail is not NULL then *pzTail is made to point to the first byte past the end of the first SQL statement in zSql. These routines only compile the first statement in zSql, so *pzTail is left pointing to what remains uncompiled.

  *ppStmt is left pointing to a compiled prepared statement that can be executed using `sqlite3_step()`. If there is an error, *ppStmt is set to NULL. If the input text contains no SQL (if the input is an empty string or a comment) then *ppStmt is set to NULL. The calling procedure is responsible for deleting the compiled SQL statement using `sqlite3_finalize()` after it has finished with it. ppStmt may not be NULL.

  On success, the sqlite3_prepare() family of routines return `SQLITE_OK`; otherwise an error code is returned.

  The sqlite3_prepare_v2(), sqlite3_prepare_v3(), sqlite3_prepare16_v2(), and sqlite3_prepare16_v3() interfaces are recommended for all new programs. The older interfaces (sqlite3_prepare() and sqlite3_prepare16()) are retained for backwards compatibility, but their use is discouraged. In the "vX" interfaces, the prepared statement that is returned (the `sqlite3_stmt` object) contains a copy of the original SQL text. This causes the `sqlite3_step()` interface to behave differently in three ways:

  -  If the database schema changes, instead of returning `SQLITE_SCHEMA` as it always used to do, `sqlite3_step()` will automatically recompile the SQL statement and try to run it again. As many as `SQLITE_MAX_SCHEMA_RETRY` retries will occur before sqlite3_step() gives up and returns an error.

  -  When an error occurs, `sqlite3_step()` will return one of the detailed error codes or extended error codes. The legacy behavior was that `sqlite3_step()` would only return a generic `SQLITE_ERROR` result code and the application would have to make a second call to `sqlite3_reset()` in order to find the underlying cause of the problem. With the "v2" prepare interfaces, the underlying reason for the error is returned immediately.

  -  If the specific value bound to a host parameter (`parameter`) in the WHERE clause might influence the choice of query plan for a statement, then the statement will be automatically recompiled, as if there had been a schema change, on the first `sqlite3_step()` call following any change to the bindings (`sqlite3_bind_text`) of that parameter. The specific value of a WHERE-clause parameter might influence the choice of query plan if the parameter is the left-hand side of a LIKE or GLOB operator or if the parameter is compared to an indexed column and the `SQLITE_ENABLE_STAT4` compile-time option is enabled.

  sqlite3_prepare_v3() differs from sqlite3_prepare_v2() only in having the extra prepFlags parameter, which is a bit array consisting of zero or more of the SQLITE_PREPARE_* (`SQLITE_PREPARE_PERSISTENT`) flags. The sqlite3_prepare_v2() interface works exactly the same as sqlite3_prepare_v3() with a zero prepFlags parameter.

  </details>

  **Реализация C:** [sqlite3.c:149376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-149376)

  Источник: [sqlite3.h:4537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4537) · [Адаптер LMX: db.lm2:26294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26294) · [sqlite3.h:4644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4644) · [Адаптер LMX: db.lm2:26294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26294)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_c53574f474aa4a74).

  **По теме:** [DevDocs: sqlite3_prepare](https://devdocs.io/sqlite/c3ref/prepare) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_prepare](https://www.sqlite.org/c3ref/prepare.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\prepare16`](../../docs/core_catalog/bindings/db.lm2#L26678)

  **Форма вызова [`sqlite3_prepare16`](../../docs/core_catalog/bindings/db.lm2#L26678):**

  ```lm2
  db\sql\sqlite3\prepare16(input_db input_zSql input_nByte input_ppStmt input_pzTail)
  ```

  **Реализация C:** [sqlite3.c:149504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-149504)

  Источник: [sqlite3.h:4666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4666) · [Адаптер LMX: db.lm2:26665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26665) · [sqlite3.c:4988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-4988)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_82c2148ebd0bdb9f).

  **По теме:** [DevDocs: sqlite3_prepare16](https://devdocs.io/sqlite/c3ref/prepare) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_prepare16](https://www.sqlite.org/c3ref/prepare.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\prepare16_v2`](../../docs/core_catalog/bindings/db.lm2#L26687)

  **Форма вызова [`sqlite3_prepare16_v2`](../../docs/core_catalog/bindings/db.lm2#L26687):**

  ```lm2
  db\sql\sqlite3\prepare16_v2(input_db input_zSql input_nByte input_ppStmt input_pzTail)
  ```

  **Реализация C:** [sqlite3.c:149516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-149516)

  Источник: [sqlite3.h:4673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4673) · [Адаптер LMX: db.lm2:26665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26665) · [sqlite3.c:4995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-4995)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a0f38d1799dc3709).

  **По теме:** [DevDocs: sqlite3_prepare16_v2](https://devdocs.io/sqlite/c3ref/prepare) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_prepare16_v2](https://www.sqlite.org/c3ref/prepare.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\prepare16_v3`](../../docs/core_catalog/bindings/db.lm2#L26707)

  **Форма вызова [`sqlite3_prepare16_v3`](../../docs/core_catalog/bindings/db.lm2#L26707):**

  ```lm2
  db\sql\sqlite3\prepare16_v3(input_db input_zSql input_nByte input_prepFlags input_ppStmt input_pzTail)
  ```

  **Реализация C:** [sqlite3.c:149528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-149528)

  Источник: [sqlite3.h:4680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4680) · [Адаптер LMX: db.lm2:26692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26692) · [sqlite3.c:5002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-5002)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_504403d036672ca8).

  **По теме:** [DevDocs: sqlite3_prepare16_v3](https://devdocs.io/sqlite/c3ref/prepare) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_prepare16_v3](https://www.sqlite.org/c3ref/prepare.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\prepare_v2`](../../docs/core_catalog/bindings/db.lm2#L26320)

  **Форма вызова [`sqlite3_prepare_v2`](../../docs/core_catalog/bindings/db.lm2#L26320):**

  ```lm2
  db\sql\sqlite3\prepare_v2(input_db input_zSql input_nByte input_ppStmt input_pzTail)
  ```

  **Реализация C:** [sqlite3.c:149388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-149388)

  Источник: [sqlite3.h:4651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4651) · [Адаптер LMX: db.lm2:26294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26294) · [sqlite3.c:4973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-4973)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_21c8419b9f214b37).

  **По теме:** [DevDocs: sqlite3_prepare_v2](https://devdocs.io/sqlite/c3ref/prepare) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_prepare_v2](https://www.sqlite.org/c3ref/prepare.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\prepare_v3`](../../docs/core_catalog/bindings/db.lm2#L26340)

  **Форма вызова [`sqlite3_prepare_v3`](../../docs/core_catalog/bindings/db.lm2#L26340):**

  ```lm2
  db\sql\sqlite3\prepare_v3(input_db input_zSql input_nByte input_prepFlags input_ppStmt input_pzTail)
  ```

  **Реализация C:** [sqlite3.c:149406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-149406)

  Источник: [sqlite3.h:4658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4658) · [Адаптер LMX: db.lm2:26325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26325) · [sqlite3.c:4980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-4980)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_807b9b2c6ae18481).

  **По теме:** [DevDocs: sqlite3_prepare_v3](https://devdocs.io/sqlite/c3ref/prepare) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_prepare_v3](https://www.sqlite.org/c3ref/prepare.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\reset`](../../docs/core_catalog/bindings/db.lm2#L29748)

  Сброс object подготовленного оператора

  **Форма вызова [`sqlite3_reset`](../../docs/core_catalog/bindings/db.lm2#L29748):**

  ```lm2
  db\sql\sqlite3\reset(input_pStmt)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Reset A Prepared Statement Object

  The sqlite3_reset() function is called to reset a prepared statement object back to its initial state, ready to be re-executed. Any SQL statement variables that had values bound to them using the sqlite3_bind_*() API (`sqlite3_bind_blob`) retain their values. Use `sqlite3_clear_bindings()` to reset the bindings.

  The sqlite3_reset(S) interface resets the prepared statement S back to the beginning of its program.

  The return code from sqlite3_reset(S) indicates whether or not the previous evaluation of prepared statement S completed successfully. If sqlite3_step(S) has never before been called on S or if sqlite3_step(S) has not been called since the previous call to sqlite3_reset(S), then sqlite3_reset(S) will return `SQLITE_OK`.

  If the most recent call to sqlite3_step(S) for the prepared statement S indicated an error, then sqlite3_reset(S) returns an appropriate error code. The sqlite3_reset(S) interface might also return an error code if there were no prior errors but the process of resetting the prepared statement caused a new error.

  For example, if an INSERT statement with a RETURNING clause is only stepped one time, that one call to sqlite3_step(S) might return SQLITE_ROW but the overall statement might still fail and the sqlite3_reset(S) call might return SQLITE_BUSY if locking constraints prevent the database change from committing. Therefore, it is important that applications check the return code from sqlite3_reset(S) even if no prior call to sqlite3_step(S) indicated a problem.

  The sqlite3_reset(S) interface does not change the values of any bindings (`sqlite3_bind_blob`) on the prepared statement S.

  Terminate the current execution of an SQL statement and reset it
  * back to its starting state so that it can be reused. A success code from
  * the prior execution is returned.
  *
  * This routine sets the error code and string returned by
  * sqlite3_errcode(), sqlite3_errmsg() and sqlite3_errmsg16().

  </details>

  **Реализация C:** [sqlite3.c:93378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93378)

  Источник: [sqlite3.c:93370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93370) · [sqlite3.h:5668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5668) · [Адаптер LMX: db.lm2:29709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29709)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_6a126a5f3df0195c).

  **По теме:** [DevDocs: sqlite3_reset](https://devdocs.io/sqlite/c3ref/reset) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_reset](https://www.sqlite.org/c3ref/reset.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\rtree_query_callback`](../../docs/core_catalog/bindings/db.lm2#L26611)

  * Зарегистрируйте callback геометрии 2-го поколения с именем zScore, который можно * использовать как часть запроса геометрии R-Tree следующим образом: * * SELECT ... FROM <rtree> WHERE <rtree col> MATCH $zQueryFunc(... params ...)

  **Форма вызова [`sqlite3_rtree_query_callback`](../../docs/core_catalog/bindings/db.lm2#L26611):**

  ```lm2
  db\sql\sqlite3\rtree_query_callback(input_db input_zQueryFunc input_xQueryFunc input_pContext input_xDestructor)
  ```

  **Реализация C:** [sqlite3.c:226051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-226051)

  Источник: [sqlite3.h:11529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-11529) · [Адаптер LMX: db.lm2:26596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26596) · [sqlite3.h:11535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-11535) · [Адаптер LMX: db.lm2:26596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26596)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_89cd9c108036fa3e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\step`](../../docs/core_catalog/bindings/db.lm2#L29648)

  Оценка оператора SQL

  **Форма вызова [`sqlite3_step`](../../docs/core_catalog/bindings/db.lm2#L29648):**

  ```lm2
  db\sql\sqlite3\step(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Evaluate An SQL Statement

  After a prepared statement has been prepared using any of `sqlite3_prepare_v2()`, `sqlite3_prepare_v3()`, `sqlite3_prepare16_v2()`, or `sqlite3_prepare16_v3()` or one of the legacy interfaces `sqlite3_prepare()` or `sqlite3_prepare16()`, this function must be called one or more times to evaluate the statement.

  The details of the behavior of the sqlite3_step() interface depend on whether the statement was prepared using the newer "vX" interfaces `sqlite3_prepare_v3()`, `sqlite3_prepare_v2()`, `sqlite3_prepare16_v3()`, `sqlite3_prepare16_v2()` or the older legacy interfaces `sqlite3_prepare()` and `sqlite3_prepare16()`. The use of the new "vX" interface is recommended for new applications but the legacy interface will continue to be supported.

  In the legacy interface, the return value will be either `SQLITE_BUSY`, `SQLITE_DONE`, `SQLITE_ROW`, `SQLITE_ERROR`, or `SQLITE_MISUSE`. With the "v2" interface, any of the other result codes or extended result codes might be returned as well.

  `SQLITE_BUSY` means that the database engine was unable to acquire the database locks it needs to do its job. If the statement is a COMMIT or occurs outside of an explicit transaction, then you can retry the statement. If the statement is not a COMMIT and occurs within an explicit transaction then you should rollback the transaction before continuing.

  `SQLITE_DONE` means that the statement has finished executing successfully. sqlite3_step() should not be called again on this virtual machine without first calling `sqlite3_reset()` to reset the virtual machine back to its initial state.

  If the SQL statement being executed returns any data, then `SQLITE_ROW` is returned each time a new row of data is ready for processing by the caller. The values may be accessed using the column access functions. sqlite3_step() is called again to retrieve the next row of data.

  `SQLITE_ERROR` means that a run-time error (such as a constraint violation) has occurred. sqlite3_step() should not be called again on the VM. More information may be found by calling `sqlite3_errmsg()`. With the legacy interface, a more specific error code (for example, `SQLITE_INTERRUPT`, `SQLITE_SCHEMA`, `SQLITE_CORRUPT`, and so forth) can be obtained by calling `sqlite3_reset()` on the prepared statement. In the "v2" interface, the more specific error code is returned directly by sqlite3_step().

  `SQLITE_MISUSE` means that this routine was called inappropriately. Perhaps it was called on a prepared statement that has already been finalized (`sqlite3_finalize`) or on one that had previously returned `SQLITE_ERROR` or `SQLITE_DONE`. Or it could be the case that the same database connection is being used by two or more threads at the same moment in time.

  For all versions of SQLite up to and including 3.6.23.1, a call to `sqlite3_reset()` was required after sqlite3_step() returned anything other than `SQLITE_ROW` before any subsequent invocation of sqlite3_step(). Failure to reset the prepared statement using `sqlite3_reset()` would result in an `SQLITE_MISUSE` return from sqlite3_step(). But after version 3.6.23.1 (dateof:3.6.23.1), sqlite3_step() began calling `sqlite3_reset()` automatically in this circumstance rather than returning `SQLITE_MISUSE`.

  This is not considered a compatibility break because any application that ever receives an SQLITE_MISUSE error is broken by definition. The `SQLITE_OMIT_AUTORESET` compile-time option can be used to restore the legacy behavior.

  Goofy Interface Alert: In the legacy interface, the sqlite3_step() API always returns a generic error code, `SQLITE_ERROR`, following any error other than `SQLITE_BUSY` and `SQLITE_MISUSE`. You must call `sqlite3_reset()` or `sqlite3_finalize()` in order to find one of the specific error codes that better describes the error. We admit that this is a goofy design.

  The problem has been fixed with the "v2" interface. If you prepare all of your SQL statements using `sqlite3_prepare_v3()` or `sqlite3_prepare_v2()` or `sqlite3_prepare16_v2()` or `sqlite3_prepare16_v3()` instead of the legacy `sqlite3_prepare()` and `sqlite3_prepare16()` interfaces, then the more specific error codes are returned directly by sqlite3_step(). The use of the "vX" interfaces is recommended.

  This is the top-level implementation of sqlite3_step().  Call
  * sqlite3Step() to do most of the work.  If a schema error occurs,
  * call sqlite3Reprepare() and try again.

  </details>

  **Реализация C:** [sqlite3.c:94224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94224)

  Источник: [sqlite3.c:94219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94219) · [sqlite3.h:5279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5279) · [Адаптер LMX: db.lm2:29609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29609)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a529e58f3c6fcc32).

  **По теме:** [DevDocs: sqlite3_step](https://devdocs.io/sqlite/c3ref/step) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_step](https://www.sqlite.org/c3ref/step.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\stmt_busy`](../../docs/core_catalog/bindings/db.lm2#L29658)

  определить, был ли сброшен подготовленный оператор

  **Форма вызова [`sqlite3_stmt_busy`](../../docs/core_catalog/bindings/db.lm2#L29658):**

  ```lm2
  db\sql\sqlite3\stmt_busy(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Determine If A Prepared Statement Has Been Reset

  The sqlite3_stmt_busy(S) interface returns true (non-zero) if the prepared statement S has been stepped at least once using sqlite3_step(S) but has neither run to completion (returned `SQLITE_DONE` from sqlite3_step(S)) nor been reset using sqlite3_reset(S). The sqlite3_stmt_busy(S) interface returns false if S is a NULL pointer. If S is not a NULL pointer and is not a pointer to a valid prepared statement object, then the behavior is undefined and probably undesirable.

  This interface can be used in combination `sqlite3_next_stmt()` to locate all prepared statements associated with a database connection that are in need of being reset. This can be used, for example, in diagnostic routines to search for prepared statements that are holding a transaction open.

  Return true if the prepared statement is in need of being reset.

  </details>

  **Реализация C:** [sqlite3.c:95427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95427)

  Источник: [sqlite3.c:95424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95424) · [sqlite3.h:4832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4832) · [Адаптер LMX: db.lm2:29609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29609)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_5dff6ca0edcdafbe).

  **По теме:** [DevDocs: sqlite3_stmt_busy](https://devdocs.io/sqlite/c3ref/stmt_busy) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_stmt_busy](https://www.sqlite.org/c3ref/stmt_busy.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\stmt_explain`](../../docs/core_catalog/bindings/db.lm2#L28260)

  изменение настройки EXPLAIN для подготовленного оператора

  **Форма вызова [`sqlite3_stmt_explain`](../../docs/core_catalog/bindings/db.lm2#L28260):**

  ```lm2
  db\sql\sqlite3\stmt_explain(input_pStmt input_eMode)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Change The EXPLAIN Setting For A Prepared Statement

  The sqlite3_stmt_explain(S,E) interface changes the EXPLAIN setting for prepared statement S. If E is zero, then S becomes a normal prepared statement. If E is 1, then S behaves as if its SQL text began with "EXPLAIN". If E is 2, then S behaves as if its SQL text began with "EXPLAIN QUERY PLAN".

  Calling sqlite3_stmt_explain(S,E) might cause S to be reprepared. SQLite tries to avoid a reprepare, but a reprepare might be necessary on the first transition into EXPLAIN or EXPLAIN QUERY PLAN mode.

  Because of the potential need to reprepare, a call to sqlite3_stmt_explain(S,E) will fail with SQLITE_ERROR if S cannot be reprepared because it was created using `sqlite3_prepare()` instead of the newer `sqlite3_prepare_v2()` or `sqlite3_prepare_v3()` interfaces and hence has no saved SQL text with which to reprepare.

  Changing the explain setting for a prepared statement does not change the original SQL text for the statement. Hence, if the SQL text originally began with EXPLAIN or EXPLAIN QUERY PLAN, but sqlite3_stmt_explain(S,0) is called to convert the statement into an ordinary statement, the EXPLAIN or EXPLAIN QUERY PLAN keywords will still appear in the sqlite3_sql(S) output, even though the statement now acts like a normal SQL statement.

  This routine returns SQLITE_OK if the explain mode is successfully changed, or an error code if the explain mode could not be changed. The explain mode cannot be changed while a statement is active. Hence, it is good practice to call sqlite3_reset(S) immediately prior to calling sqlite3_stmt_explain(S,E).

  Set the explain mode for a statement.

  </details>

  **Реализация C:** [sqlite3.c:95391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95391)

  Источник: [sqlite3.c:95388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95388) · [sqlite3.h:4797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4797) · [Адаптер LMX: db.lm2:28248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28248)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_51056f5c6cb36146).

  **По теме:** [DevDocs: sqlite3_stmt_explain](https://devdocs.io/sqlite/c3ref/stmt_explain) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_stmt_explain](https://www.sqlite.org/c3ref/stmt_explain.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\stmt_isexplain`](../../docs/core_catalog/bindings/db.lm2#L29758)

  Запрос настройки EXPLAIN для подготовленного оператора

  **Форма вызова [`sqlite3_stmt_isexplain`](../../docs/core_catalog/bindings/db.lm2#L29758):**

  ```lm2
  db\sql\sqlite3\stmt_isexplain(input_pStmt)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Query The EXPLAIN Setting For A Prepared Statement

  The sqlite3_stmt_isexplain(S) interface returns 1 if the prepared statement S is an EXPLAIN statement, or 2 if the statement S is an EXPLAIN QUERY PLAN. The sqlite3_stmt_isexplain(S) interface returns 0 if S is an ordinary statement or a NULL pointer.

  Return 1 if the statement is an EXPLAIN and return 2 if the
  * statement is an EXPLAIN QUERY PLAN

  </details>

  **Реализация C:** [sqlite3.c:95384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95384)

  Источник: [sqlite3.c:95380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95380) · [sqlite3.h:4785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4785) · [Адаптер LMX: db.lm2:29709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29709)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_e478cab2baf1cc8c).

  **По теме:** [DevDocs: sqlite3_stmt_isexplain](https://devdocs.io/sqlite/c3ref/stmt_isexplain) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_stmt_isexplain](https://www.sqlite.org/c3ref/stmt_isexplain.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\stmt_readonly`](../../docs/core_catalog/bindings/db.lm2#L29768)

  Определить, записывает ли оператор SQL базу данных.

  **Форма вызова [`sqlite3_stmt_readonly`](../../docs/core_catalog/bindings/db.lm2#L29768):**

  ```lm2
  db\sql\sqlite3\stmt_readonly(input_pStmt)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Determine If An SQL Statement Writes The Database

  The sqlite3_stmt_readonly(X) interface returns true (non-zero) if and only if the prepared statement X makes no direct changes to the content of the database file.

  Note that application-defined SQL functions or virtual tables might change the database indirectly as a side effect. For example, if an application defines a function "eval()" that calls `sqlite3_exec()`, then the following SQL statement would change the database file through side-effects:

  SELECT eval('DELETE FROM t1') FROM t2;

  But because the SELECT statement does not change the database file directly, sqlite3_stmt_readonly() would still return true.

  Transaction control statements such as BEGIN, COMMIT, ROLLBACK, SAVEPOINT, and RELEASE cause sqlite3_stmt_readonly() to return true, since the statements themselves do not actually modify the database but rather they control the timing of when other statements modify the database. The ATTACH and DETACH statements also cause sqlite3_stmt_readonly() to return true since, while those statements change the configuration of a database connection, they do not make changes to the content of the database files on disk.

  The sqlite3_stmt_readonly() interface returns true for BEGIN since BEGIN merely sets internal flags, but the BEGIN IMMEDIATE (`BEGIN`) and BEGIN EXCLUSIVE (`BEGIN`) commands do touch the database and so sqlite3_stmt_readonly() returns false for those commands.

  This routine returns false if there is any possibility that the statement might change the database file. A false return does not guarantee that the statement will change the database file. For example, an UPDATE statement might have a WHERE clause that makes it a no-op, but the sqlite3_stmt_readonly() result would still be false. Similarly, a CREATE TABLE IF NOT EXISTS statement is a read-only no-op if the table already exists, but sqlite3_stmt_readonly() still returns false for such a statement.

  If prepared statement X is an EXPLAIN or EXPLAIN QUERY PLAN statement, then sqlite3_stmt_readonly(X) returns the same value as if the EXPLAIN or EXPLAIN QUERY PLAN prefix were omitted.

  Return true if the prepared statement is guaranteed to not modify the
  * database.

  </details>

  **Реализация C:** [sqlite3.c:95376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95376)

  Источник: [sqlite3.c:95372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95372) · [sqlite3.h:4736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4736) · [Адаптер LMX: db.lm2:29709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29709)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_c1ea8e4fa8c2fa9e).

  **По теме:** [DevDocs: sqlite3_stmt_readonly](https://devdocs.io/sqlite/c3ref/stmt_readonly) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_stmt_readonly](https://www.sqlite.org/c3ref/stmt_readonly.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\stmt_scanstatus`](../../docs/core_catalog/bindings/db.lm2#L28460)

  Статус сканирования подготовленных операторов

  **Форма вызова [`sqlite3_stmt_scanstatus`](../../docs/core_catalog/bindings/db.lm2#L28460):**

  ```lm2
  db\sql\sqlite3\stmt_scanstatus(input_pStmt input_idx input_iScanStatusOp input_pOut)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Prepared Statement Scan Status

  These interfaces return information about the predicted and measured performance for pStmt. Advanced applications can use this interface to compare the predicted and the measured performance and issue warnings and/or rerun ANALYZE if discrepancies are found.

  Since this interface is expected to be rarely used, it is only available if SQLite is compiled using the `SQLITE_ENABLE_STMT_SCANSTATUS` compile-time option.

  The "iScanStatusOp" parameter determines which status information to return. The "iScanStatusOp" must be one of the scanstatus options or the behavior of this interface is undefined. The requested measurement is written into a variable pointed to by the "pOut" parameter.

  The "flags" parameter must be passed a mask of flags. At present only one flag is defined - `SQLITE_SCANSTAT_COMPLEX`. If SQLITE_SCANSTAT_COMPLEX is specified, then status information is available for all elements of a query plan that are reported by "EXPLAIN QUERY PLAN" output. If SQLITE_SCANSTAT_COMPLEX is not specified, then only query plan elements that correspond to query loops (the "SCAN..." and "SEARCH..." elements of the EXPLAIN QUERY PLAN output) are available. Invoking API sqlite3_stmt_scanstatus() is equivalent to calling sqlite3_stmt_scanstatus_v2() with a zeroed flags parameter.

  Parameter "idx" identifies the specific query element to retrieve statistics for. Query elements are numbered starting from zero. A value of -1 may retrieve statistics for the entire query. If idx is out of range - less than -1 or greater than or equal to the total number of query elements used to implement the statement - a non-zero value is returned and the variable that pOut points to is unchanged.

  See also: `sqlite3_stmt_scanstatus_reset()` and the nexec and ncycle columns of the bytecode virtual table.

  </details>

  **Реализация C:** [sqlite3.c:95969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95969)

  Источник: [sqlite3.h:10788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-10788) · [Адаптер LMX: db.lm2:28446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28446) · [sqlite3.h:10826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-10826) · [Адаптер LMX: db.lm2:28446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28446)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_c112a505449d3779).

  **По теме:** [DevDocs: sqlite3_stmt_scanstatus](https://devdocs.io/sqlite/c3ref/stmt_scanstatus) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_stmt_scanstatus](https://www.sqlite.org/c3ref/stmt_scanstatus.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\stmt_scanstatus_reset`](../../docs/core_catalog/bindings/db.lm2#L29684)

  нулевые счетчики состояния сканирования.

  **Форма вызова [`sqlite3_stmt_scanstatus_reset`](../../docs/core_catalog/bindings/db.lm2#L29684):**

  ```lm2
  db\sql\sqlite3\stmt_scanstatus_reset(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Zero Scan-Status Counters

  Zero all `sqlite3_stmt_scanstatus()` related event counters.

  This API is only available if the library is built with pre-processor symbol `SQLITE_ENABLE_STMT_SCANSTATUS` defined.

  Zero all counters associated with the sqlite3_stmt_scanstatus() data.

  </details>

  **Реализация C:** [sqlite3.c:95981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95981)

  Источник: [sqlite3.c:95978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95978) · [sqlite3.h:10846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-10846) · [Адаптер LMX: db.lm2:29676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29676)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_be9efe1182b5deca).

  **По теме:** [DevDocs: sqlite3_stmt_scanstatus_reset](https://devdocs.io/sqlite/c3ref/stmt_scanstatus_reset) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_stmt_scanstatus_reset](https://www.sqlite.org/c3ref/stmt_scanstatus_reset.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\stmt_scanstatus_v2`](../../docs/core_catalog/bindings/db.lm2#L28441)

  **Форма вызова [`sqlite3_stmt_scanstatus_v2`](../../docs/core_catalog/bindings/db.lm2#L28441):**

  ```lm2
  db\sql\sqlite3\stmt_scanstatus_v2(input_pStmt input_idx input_iScanStatusOp input_flags input_pOut)
  ```

  **Реализация C:** [sqlite3.c:95815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95815)

  Источник: [sqlite3.h:10832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-10832) · [Адаптер LMX: db.lm2:28430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28430) · [sqlite3.c:11157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-11157)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_13d40be35b8d9e79).

  **По теме:** [DevDocs: sqlite3_stmt_scanstatus_v2](https://devdocs.io/sqlite/c3ref/stmt_scanstatus) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_stmt_scanstatus_v2](https://www.sqlite.org/c3ref/stmt_scanstatus.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\stmt_status`](../../docs/core_catalog/bindings/db.lm2#L28425)

  Статус подготовленного оператора

  **Форма вызова [`sqlite3_stmt_status`](../../docs/core_catalog/bindings/db.lm2#L28425):**

  ```lm2
  db\sql\sqlite3\stmt_status(input_arg1 input_op input_resetFlg)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Prepared Statement Status

  Each prepared statement maintains various SQLITE_STMTSTATUS counters that measure the number of times it has performed specific operations. These counters can be used to monitor the performance characteristics of the prepared statements. For example, if the number of table steps greatly exceeds the number of table searches or result rows, that would tend to indicate that the prepared statement is using a full table scan rather than an index.

  This interface is used to retrieve and reset counter values from a prepared statement. The first argument is the prepared statement object to be interrogated. The second argument is an integer code for a specific SQLITE_STMTSTATUS counter to be interrogated. The current value of the requested counter is returned. If the resetFlg is true, then the counter is reset to zero after this interface call returns.

  See also: `sqlite3_status()` and `sqlite3_db_status()`.

  Return the value of a status counter for a prepared statement

  </details>

  **Реализация C:** [sqlite3.c:95459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95459)

  Источник: [sqlite3.c:95456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95456) · [sqlite3.h:9300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-9300) · [Адаптер LMX: db.lm2:28412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28412)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_07fee3bab546c83b).

  **По теме:** [DevDocs: sqlite3_stmt_status](https://devdocs.io/sqlite/c3ref/stmt_status) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_stmt_status](https://www.sqlite.org/c3ref/stmt_status.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\str_reset`](../../docs/core_catalog/bindings/db.lm2#L29834)

  **Форма вызова [`sqlite3_str_reset`](../../docs/core_catalog/bindings/db.lm2#L29834):**

  ```lm2
  db\sql\sqlite3\str_reset(input_arg1)
  ```

  **Реализация C:** [sqlite3.c:34134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34134)

  Источник: [sqlite3.h:8971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8971) · [Адаптер LMX: db.lm2:29824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29824)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_cde1da168cb4febf).

  **По теме:** [DevDocs: sqlite3_str_reset](https://devdocs.io/sqlite/c3ref/str_append) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_str_reset](https://www.sqlite.org/c3ref/str_append.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

<a id="purpose-binding"></a>
## Параметры и привязка значений

Параметры передаются отдельно от текста SQL. Функции экранирования нужны для построения текста, а bind и execParams задают значения параметров; длина, формат и время жизни буфера сохраняют значение.

| Аргументы | Назначение и использование |
| --- | --- |
| `conn`, `handle` | Открытое соединение с базой данных, в котором выполняется операция. |
| `driver`, `pool` | Driver выбирает реализацию SQL-доступа APR; pool задаёт время жизни создаваемых объектов APR. |
| `nParams`, `paramTypes`, `paramValues`, `paramLengths`, `paramFormats`, `resultFormat` | Имя подготовленного запроса и массивы параметров libpq. Индекс связывает тип, значение, длину и текстовый/двоичный формат; resultFormat выбирает представление ответа. |
| `arg1`, `arg2`, `arg3`, `arg5`, `arg4` | В sqlite3_bind_* arg1 — подготовленный запрос, arg2 — индекс параметра от 1, далее идёт значение. У text/blob arg4 задаёт длину, arg5 — правило освобождения; у bind_null достаточно первых двух. |
| `pStmt`, `i`, `aData`, `nData`, `mFlags`, `xDel`, `paramName`, `param_num` | Имя или индекс выбирает привязываемый параметр; aData/nData задают данные и размер, а callback освобождения определяет время жизни переданной памяти. |
| `from`, `from_length`, `to`, `to_length`, `str`, `len`, `string`, `retbuflen` | Исходная строка и её длина для экранирования, выходной буфер или полученная строка с длиной. Error сообщает ошибку экранирования. |

- [`db\sql\PQconnectStartParams`](../../docs/core_catalog/bindings/db.lm2#L22644)

  PQconnectStartParams

  **Форма вызова [`PQconnectStartParams`](../../docs/core_catalog/bindings/db.lm2#L22644):**

  ```lm2
  db\sql\postgresql_libpq\PQconnectStartParams(input_keywords input_values input_expand_dbname)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Начинает установление соединения с серверной частью postgres через postmaster, используя информацию о соединении в structure.

  См. комментарий к PQconnectdbParams для определения format string.

  Возвращает PGconn*.  Если возвращается NULL, произошла ошибка malloc, и вам не следует пытаться продолжить это соединение.  Если field состояния возвращаемого соединения — CONNECTION_BAD, произошла ошибка. В этом случае вам следует вызвать PQfinish для получения результата (возможно, сначала проверив сообщение об ошибке).  В этом случае другие field structure могут оказаться недействительными.  Если field статуса отличается от CONNECTION_BAD, то этот этап пройден успешно — вызовите PQconnectPoll, используя select(2), чтобы узнать, когда это необходимо.

  См. PQconnectPoll для получения дополнительной информации.

  </details>

  **Реализация C:** [fe-connect.c:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-867)

  Источник: [fe-connect.c:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-847) · [libpq-fe.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-326) · [Адаптер LMX: db.lm2:22635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22635)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_4b1e62b8ab47b6d0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconnectStartParams](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQconnectdbParams`](../../docs/core_catalog/bindings/db.lm2#L22652)

  PQconnectdbParams

  **Форма вызова [`PQconnectdbParams`](../../docs/core_catalog/bindings/db.lm2#L22652):**

  ```lm2
  db\sql\postgresql_libpq\PQconnectdbParams(input_keywords input_values input_expand_dbname)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устанавливает соединение с серверной частью postgres через постмастера, используя информацию о соединении в двух array.

  array ключевых слов определяется как

  const char *params[] = {"option1", "option2", NULL}

  array значений определяется как

  const char *values[] = {"value1", "value2", NULL}

  Возвращает PGconn*, который необходим для всех последующих вызовов libpq, или NULL, если memory allocation не удалось.
  Если field состояния возвращаемого соединения — CONNECTION_BAD, то некоторые field могут быть обнулены вместо допустимых значений.

  Вам следует вызвать PQfinish (если conn не NULL) независимо от того, был ли этот вызов успешным.

  </details>

  **Реализация C:** [fe-connect.c:765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-765)

  Источник: [fe-connect.c:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-742) · [libpq-fe.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-332) · [Адаптер LMX: db.lm2:22635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22635)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_c898e74dc9435a92).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconnectdbParams](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQescapeBytea`](../../docs/core_catalog/bindings/db.lm2#L22722)

  **Форма вызова [`PQescapeBytea`](../../docs/core_catalog/bindings/db.lm2#L22722):**

  ```lm2
  db\sql\postgresql_libpq\PQescapeBytea(input_from input_from_length input_to_length)
  ```

  **Реализация C:** [fe-exec.c:4606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4606)

  Источник: [libpq-fe.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-657) · [Адаптер LMX: db.lm2:22713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22713)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_4801a5bb6dee5f76).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQescapeBytea](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQescapeByteaConn`](../../docs/core_catalog/bindings/db.lm2#L23343)

  **Форма вызова [`PQescapeByteaConn`](../../docs/core_catalog/bindings/db.lm2#L23343):**

  ```lm2
  db\sql\postgresql_libpq\PQescapeByteaConn(input_conn input_from input_from_length input_to_length)
  ```

  **Реализация C:** [fe-exec.c:4590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4590)

  Источник: [libpq-fe.h:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-649) · [Адаптер LMX: db.lm2:23332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23332)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_2dcf6f0593c42d6d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQescapeByteaConn](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQescapeIdentifier`](../../docs/core_catalog/bindings/db.lm2#L23320)

  **Форма вызова [`PQescapeIdentifier`](../../docs/core_catalog/bindings/db.lm2#L23320):**

  ```lm2
  db\sql\postgresql_libpq\PQescapeIdentifier(input_conn input_str input_len)
  ```

  **Реализация C:** [fe-exec.c:4419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4419)

  Источник: [libpq-fe.h:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-648) · [Адаптер LMX: db.lm2:23311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23311)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_fb072368b8ed0801).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQescapeIdentifier](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQescapeLiteral`](../../docs/core_catalog/bindings/db.lm2#L23327)

  **Форма вызова [`PQescapeLiteral`](../../docs/core_catalog/bindings/db.lm2#L23327):**

  ```lm2
  db\sql\postgresql_libpq\PQescapeLiteral(input_conn input_str input_len)
  ```

  **Реализация C:** [fe-exec.c:4413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4413)

  Источник: [libpq-fe.h:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-647) · [Адаптер LMX: db.lm2:23311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23311)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_755f7e79098d9688).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQescapeLiteral](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQescapeString`](../../docs/core_catalog/bindings/db.lm2#L23717)

  Эти формы устарели!

  **Форма вызова [`PQescapeString`](../../docs/core_catalog/bindings/db.lm2#L23717):**

  ```lm2
  db\sql\postgresql_libpq\PQescapeString(input_to input_from input_length)
  ```

  **Реализация C:** [fe-exec.c:4230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4230)

  Источник: [libpq-fe.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-655) · [Адаптер LMX: db.lm2:23707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23707) · [libpq-fe.h:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-656) · [Адаптер LMX: db.lm2:23707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23707)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_cb809d9831100d05).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQescapeString](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQescapeStringConn`](../../docs/core_catalog/bindings/db.lm2#L23586)

  Заключение string в кавычки перед включением в запросы.

  **Форма вызова [`PQescapeStringConn`](../../docs/core_catalog/bindings/db.lm2#L23586):**

  ```lm2
  db\sql\postgresql_libpq\PQescapeStringConn(input_conn input_to input_from input_length input_error)
  ```

  **Реализация C:** [fe-exec.c:4208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4208)

  Источник: [libpq-fe.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-643) · [Адаптер LMX: db.lm2:23572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23572) · [libpq-fe.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-644) · [Адаптер LMX: db.lm2:23572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23572)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_7a104d6b4d9c65ba).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQescapeStringConn](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQexecParams`](../../docs/core_catalog/bindings/db.lm2#L23306)

  PQexecParams Как и PQexec, но использует расширенный протокол запросов, чтобы мы могли передавать parameter.

  **Фрагмент исходного примера:**

  ```c
   */

  /* Here is our out-of-line parameter value */
  paramValues[0] = "joe's place";

  res = PQexecParams(conn,
                                     "SELECT * FROM test1 WHERE t = $1",
                                     1,		/* one param */
                                     NULL,	/* let the backend deduce param type */
                                     paramValues,
                                     NULL,	/* don't need param lengths since text */
                                     NULL,	/* default to all text params */
                                     1);		/* ask for binary results */
  ```

  Сначала выполните `testlibpq3.sql` в отдельной базе PostgreSQL для примеров. Лицензия примера — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

  **Форма вызова [`PQexecParams`](../../docs/core_catalog/bindings/db.lm2#L23306):**

  ```lm2
  db\sql\postgresql_libpq\PQexecParams(input_conn input_command input_nParams input_paramTypes input_paramValues input_paramLengths input_paramFormats input_resultFormat)
  ```

  **Реализация C:** [fe-exec.c:2293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2293)

  Источник: [fe-exec.c:2288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2288) · [libpq-fe.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-487) · [Адаптер LMX: db.lm2:23284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23284)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_7cca44c86807a073).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQexecParams](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQnparams`](../../docs/core_catalog/bindings/db.lm2#L24567)

  PQnparams: возвращает количество входных parameter подготовленного оператора.

  **Форма вызова [`PQnparams`](../../docs/core_catalog/bindings/db.lm2#L24567):**

  ```lm2
  db\sql\postgresql_libpq\PQnparams(input_res)
  ```

  **Реализация C:** [fe-exec.c:3946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3946)

  Источник: [fe-exec.c:3942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3942) · [libpq-fe.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-607) · [Адаптер LMX: db.lm2:24551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24551)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_a14ba45879f8d0ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQnparams](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQparameterStatus`](../../docs/core_catalog/bindings/db.lm2#L23758)

  **Форма вызова [`PQparameterStatus`](../../docs/core_catalog/bindings/db.lm2#L23758):**

  ```lm2
  db\sql\postgresql_libpq\PQparameterStatus(input_conn input_paramName)
  ```

  **Реализация C:** [fe-connect.c:7599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7599)

  Источник: [libpq-fe.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-409) · [Адаптер LMX: db.lm2:23751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23751)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_6a20c39eea6ac8ad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQparameterStatus](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQparamtype`](../../docs/core_catalog/bindings/db.lm2#L23880)

  PQparamtype: возвращает type Oid указанного parameter оператора.

  **Форма вызова [`PQparamtype`](../../docs/core_catalog/bindings/db.lm2#L23880):**

  ```lm2
  db\sql\postgresql_libpq\PQparamtype(input_res input_param_num)
  ```

  **Реализация C:** [fe-exec.c:3957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3957)

  Источник: [fe-exec.c:3953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3953) · [libpq-fe.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-608) · [Адаптер LMX: db.lm2:23872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23872)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_8b8b260757aca338).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQparamtype](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQpingParams`](../../docs/core_catalog/bindings/db.lm2#L22631)

  PQpingParams

  **Форма вызова [`PQpingParams`](../../docs/core_catalog/bindings/db.lm2#L22631):**

  ```lm2
  db\sql\postgresql_libpq\PQpingParams(input_keywords input_values input_expand_dbname)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  проверить статус сервера, принимая parameter, идентичные PQconnectdbParams

  </details>

  **Реализация C:** [fe-connect.c:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-783)

  Источник: [fe-connect.c:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-777) · [libpq-fe.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-563) · [Адаптер LMX: db.lm2:22622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22622)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_f7efc3a945203fa4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQpingParams](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsendQueryParams`](../../docs/core_catalog/bindings/db.lm2#L23280)

  PQsendQueryParams Как и PQsendQuery, но использует расширенный протокол запросов, чтобы можно было передавать parameter.

  **Форма вызова [`PQsendQueryParams`](../../docs/core_catalog/bindings/db.lm2#L23280):**

  ```lm2
  db\sql\postgresql_libpq\PQsendQueryParams(input_conn input_command input_nParams input_paramTypes input_paramValues input_paramLengths input_paramFormats input_resultFormat)
  ```

  **Реализация C:** [fe-exec.c:1509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1509)

  Источник: [fe-exec.c:1504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1504) · [libpq-fe.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-510) · [Адаптер LMX: db.lm2:23258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23258)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_f666e02076d960fb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendQueryParams](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQunescapeBytea`](../../docs/core_catalog/bindings/db.lm2#L22708)

  PQunescapeBytea — преобразует строковое представление байта с нулевым завершением, strtext, в двоичное, заполняя buffer. Он возвращает pointer на buffer (или NULL в случае ошибки) и размер buffer в retbuflen. pointer впоследствии может быть использован в качестве argument function PQfreemem.

  **Форма вызова [`PQunescapeBytea`](../../docs/core_catalog/bindings/db.lm2#L22708):**

  ```lm2
  db\sql\postgresql_libpq\PQunescapeBytea(input_strtext input_retbuflen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Производятся следующие преобразования:
  \\ == ASCII 92 == \ == byte, значение которого = ooo (ooo — восьмеричное число) == x (x — любой символ, не соответствующий указанным выше преобразованиям)

  </details>

  **Реализация C:** [fe-exec.c:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4631)

  Источник: [fe-exec.c:4618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4618) · [libpq-fe.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-652) · [Адаптер LMX: db.lm2:22698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22698)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_6336daac7f012c89).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQunescapeBytea](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\dbd_escape`](../../docs/core_catalog/bindings/db.lm2#L21834)

  apr_dbd_escape: экранируйте string, чтобы ее можно было безопасно использовать в запросе/выборе.

  **Результат:** сбежавшая, безопасная string

  **Форма вызова [`apr_dbd_escape`](../../docs/core_catalog/bindings/db.lm2#L21834):**

  ```lm2
  db\sql\apr_util\dbd_escape(input_driver input_pool input_string input_handle)
  ```

  **Реализация C:** [apr_dbd.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-360)

  Источник: [apr_dbd.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-355) · [Адаптер LMX: db.lm2:21821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21821) · [apr_dbd.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-363) · [Адаптер LMX: db.lm2:21821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21821)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_accc3489094b6d87).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\bind_blob`](../../docs/core_catalog/bindings/db.lm2#L28325)

  binding значений к подготовленным операторам

  **Форма вызова [`sqlite3_bind_blob`](../../docs/core_catalog/bindings/db.lm2#L28325):**

  ```lm2
  db\sql\sqlite3\bind_blob(input_arg1 input_arg2 input_arg3 input_n input_arg5)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Binding Values To Prepared Statements

  In the SQL statement text input to `sqlite3_prepare_v2()` and its variants, literals may be replaced by a parameter that matches one of the following templates:

  -  ?
  -  ?NNN
  -  :VVV
  -  @VVV
  -  $VVV

  In the templates above, NNN represents an integer literal, and VVV represents an alphanumeric identifier. The values of these parameters (also called "host parameter names" or "SQL parameters") can be set using the sqlite3_bind_*() routines defined here.

  The first argument to the sqlite3_bind_*() routines is always a pointer to the `sqlite3_stmt` object returned from `sqlite3_prepare_v2()` or its variants.

  The second argument is the index of the SQL parameter to be set. The leftmost SQL parameter has an index of 1. When the same named SQL parameter is used more than once, second and subsequent occurrences have the same index as the first occurrence. The index for named parameters can be looked up using the `sqlite3_bind_parameter_index()` API if desired. The index for "?NNN" parameters is the value of NNN. The NNN value must be between 1 and the `sqlite3_limit()` parameter `SQLITE_LIMIT_VARIABLE_NUMBER` (default value: 32766).

  The third argument is the value to bind to the parameter. If the third parameter to sqlite3_bind_text() or sqlite3_bind_text16() or sqlite3_bind_blob() is a NULL pointer then the fourth parameter is ignored and the end result is the same as sqlite3_bind_null(). If the third parameter to sqlite3_bind_text() is not NULL, then it should be a pointer to well-formed UTF8 text.

  If the third parameter to sqlite3_bind_text16() is not NULL, then it should be a pointer to well-formed UTF16 text. If the third parameter to sqlite3_bind_text64() is not NULL, then it should be a pointer to a well-formed unicode string that is either UTF8 if the sixth parameter is SQLITE_UTF8 or SQLITE_UTF8_ZT, or UTF16 otherwise.

  The byte-order of UTF16 input text is determined by the byte-order mark (BOM, U+FEFF) found in the first character, which is removed, or in the absence of a BOM the byte order is the native byte order of the host machine for sqlite3_bind_text16() or the byte order specified in the 6th parameter for sqlite3_bind_text64(). If UTF16 input text contains invalid unicode characters, then SQLite might change those invalid characters into the unicode replacement character: U+FFFD.

  In those routines that have a fourth argument, its value is the number of bytes in the parameter. To be clear: the value is the number of <u>bytes</u> in the value, not the number of characters. If the fourth parameter to sqlite3_bind_text() or sqlite3_bind_text16() is negative, then the length of the string is the number of bytes up to the first zero terminator.

  If the fourth parameter to sqlite3_bind_blob() is negative, then the behavior is undefined. If a non-negative fourth parameter is provided to sqlite3_bind_text() or sqlite3_bind_text16() or sqlite3_bind_text64() then that parameter must be the byte offset where the NUL terminator would occur assuming the string were NUL terminated. If any NUL characters occur at byte offsets less than the value of the fourth parameter then the resulting string value will contain embedded NULs.

  The result of expressions involving strings with embedded NULs is undefined.

  The fifth argument to the BLOB and string binding interfaces controls or indicates the lifetime of the object referenced by the third parameter. These three options exist: ^ (1) A destructor to dispose of the BLOB or string after SQLite has finished with it may be passed.

  It is called to dispose of the BLOB or string even if the call to the bind API fails, except the destructor is not called if the third parameter is a NULL pointer or the fourth parameter is negative. ^ (2) The special constant, `SQLITE_STATIC`, may be passed to indicate that the application remains responsible for disposing of the object.

  In this case, the object and the provided pointer to it must remain valid until either the prepared statement is finalized or the same SQL parameter is bound to something else, whichever occurs sooner. ^ (3) The constant, `SQLITE_TRANSIENT`, may be passed to indicate that the object is to be copied prior to the return from sqlite3_bind_*(). The object and pointer to it must remain valid until then. SQLite will then manage the lifetime of its private copy.

  The sixth argument (the E argument) to sqlite3_bind_text64(S,K,Z,N,D,E) must be one of `SQLITE_UTF8`, `SQLITE_UTF8_ZT`, `SQLITE_UTF16`, `SQLITE_UTF16BE`, or `SQLITE_UTF16LE` to specify the encoding of the text in the third parameter, Z. The special value `SQLITE_UTF8_ZT` means that the string argument is both UTF-8 encoded and is zero-terminated. In other words, SQLITE_UTF8_ZT means that the Z array is allocated to hold at least N+1 bytes and that the Z[N] byte is zero. If the E argument to sqlite3_bind_text64(S,K,Z,N,D,E) is not one of the allowed values shown above, or if the text encoding is different from the encoding specified by the sixth parameter, then the behavior is undefined.

  The sqlite3_bind_zeroblob() routine binds a BLOB of length N that is filled with zeroes. A zeroblob uses a fixed amount of memory (just an integer to hold its size) while it is being processed. Zeroblobs are intended to serve as placeholders for BLOBs whose content is later written using incremental BLOB I/O (`sqlite3_blob_open`) routines. A negative value for the zeroblob results in a zero-length BLOB.

  The sqlite3_bind_pointer(S,I,P,T,D) routine causes the I-th parameter in prepared statement S to have an SQL value of NULL, but to also be associated with the pointer P of type T. D is either a NULL pointer or a pointer to a destructor function for P. SQLite will invoke the destructor D with a single argument of P when it is finished using P, even if the call to sqlite3_bind_pointer() fails. Due to a historical design quirk, results are undefined if D is SQLITE_TRANSIENT. The T parameter should be a static string, preferably a string literal. The sqlite3_bind_pointer() routine is part of the pointer passing interface added for SQLite 3.20.0.

  If any of the sqlite3_bind_*() routines are called with a NULL pointer for the prepared statement or with a prepared statement for which `sqlite3_step()` has been called more recently than `sqlite3_reset()`, then the call will return `SQLITE_MISUSE`. If any sqlite3_bind_() routine is passed a prepared statement that has been finalized, the result is undefined and probably harmful.

  Bindings are not cleared by the `sqlite3_reset()` routine. Unbound parameters are interpreted as NULL.

  The sqlite3_bind_* routines return `SQLITE_OK` on success or an error code if anything goes wrong. `SQLITE_TOOBIG` might be returned if the size of a string or BLOB exceeds limits imposed by `sqlite3_limit`(`SQLITE_LIMIT_LENGTH`) or `SQLITE_MAX_LENGTH`. `SQLITE_RANGE` is returned if the parameter index is out of range. `SQLITE_NOMEM` is returned if malloc() fails.

  See also: `sqlite3_bind_parameter_count()`, `sqlite3_bind_parameter_name()`, and `sqlite3_bind_parameter_index()`.

  Bind a blob value to an SQL statement variable.

  </details>

  **Реализация C:** [sqlite3.c:95071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95071)

  Источник: [sqlite3.c:95068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95068) · [sqlite3.h:4911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4911) · [Адаптер LMX: db.lm2:28307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28307)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_4b88e6185656bda2).

  **По теме:** [DevDocs: sqlite3_bind_blob](https://devdocs.io/sqlite/c3ref/bind_blob) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_bind_blob](https://www.sqlite.org/c3ref/bind_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_blob64`](../../docs/core_catalog/bindings/db.lm2#L28365)

  **Форма вызова [`sqlite3_bind_blob64`](../../docs/core_catalog/bindings/db.lm2#L28365):**

  ```lm2
  db\sql\sqlite3\bind_blob64(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Реализация C:** [sqlite3.c:95083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95083)

  Источник: [sqlite3.h:5059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5059) · [Адаптер LMX: db.lm2:28350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28350) · [sqlite3.h:4317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4317) · [Адаптер LMX: db.lm2:28350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28350)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_2a6bd9ac6654fef6).

  **По теме:** [DevDocs: sqlite3_bind_blob64](https://devdocs.io/sqlite/c3ref/bind_blob) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_bind_blob64](https://www.sqlite.org/c3ref/bind_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_double`](../../docs/core_catalog/bindings/db.lm2#L28380)

  **Форма вызова [`sqlite3_bind_double`](../../docs/core_catalog/bindings/db.lm2#L28380):**

  ```lm2
  db\sql\sqlite3\bind_double(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [sqlite3.c:95093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95093)

  Источник: [sqlite3.h:5061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5061) · [Адаптер LMX: db.lm2:28370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28370) · [sqlite3.h:4317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4317) · [Адаптер LMX: db.lm2:28370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28370)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_5fceffb6a8c90c8d).

  **По теме:** [DevDocs: sqlite3_bind_double](https://devdocs.io/sqlite/c3ref/bind_blob) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_bind_double](https://www.sqlite.org/c3ref/bind_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_int`](../../docs/core_catalog/bindings/db.lm2#L28394)

  **Форма вызова [`sqlite3_bind_int`](../../docs/core_catalog/bindings/db.lm2#L28394):**

  ```lm2
  db\sql\sqlite3\bind_int(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [sqlite3.c:95104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95104)

  Источник: [sqlite3.h:5062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5062) · [Адаптер LMX: db.lm2:28385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28385) · [sqlite3.h:4317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4317) · [Адаптер LMX: db.lm2:28385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28385)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_de6428445d4f8c48).

  **По теме:** [DevDocs: sqlite3_bind_int](https://devdocs.io/sqlite/c3ref/bind_blob) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_bind_int](https://www.sqlite.org/c3ref/bind_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

  <a id="scenario-data_sqlite_bound_total"></a>
  **Сумма заказа через параметры SQL**

  Создадим базу в памяти и запишем две позиции заказа. Количество и цену передадим параметрами: один подготовленный запрос можно повторно выполнить с новыми значениями.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/db.lm2"
  include: "../bindings/extensions/sqlite3.lm2"

  SqliteBoundTotal:
      return: int
      run:
          []char:
              databasePath := ":memory:\0"
              createItemsSql := "CREATE TABLE item(quantity INT, price INT)\0"
              insertItemSql := "INSERT INTO item VALUES(?1, ?2)\0"
              selectTotalSql := "SELECT sum(quantity * price) FROM item\0"
          @db\sql\sqlite3\sqlite3: connection := 0
          @db\sql\sqlite3\sqlite3_stmt: statement := 0
          Standard\assert(db\sql\open(@databasePath[0], @connection) = SqliteNative\SQLITE_OK())
          Standard\assert(db\sql\exec(connection, @createItemsSql[0], 0, 0, 0) = SqliteNative\SQLITE_OK())
          Standard\assert(db\sql\prepare_v2(connection, @insertItemSql[0], -1, @statement, 0) = SqliteNative\SQLITE_OK())
          Standard\assert(db\sql\bind_int(statement, 1, 3) = SqliteNative\SQLITE_OK())
          Standard\assert(db\sql\bind_int(statement, 2, 8) = SqliteNative\SQLITE_OK())
          Standard\assert(db\sql\step(statement) = SqliteNative\SQLITE_DONE())
          Standard\assert(db\sql\reset(statement) = SqliteNative\SQLITE_OK())
          Standard\assert(db\sql\bind_int(statement, 1, 2) = SqliteNative\SQLITE_OK())
          Standard\assert(db\sql\bind_int(statement, 2, 9) = SqliteNative\SQLITE_OK())
          Standard\assert(db\sql\step(statement) = SqliteNative\SQLITE_DONE())
          Standard\assert(db\sql\finalize(statement) = SqliteNative\SQLITE_OK())
          statement := 0
          Standard\assert(db\sql\prepare_v2(connection, @selectTotalSql[0], -1, @statement, 0) = SqliteNative\SQLITE_OK())
          Standard\assert(db\sql\step(statement) = SqliteNative\SQLITE_ROW())
          int: total := db\sql\column_int(statement, 0)
          Standard\assert(total = 42)
          Standard\assert(db\sql\step(statement) = SqliteNative\SQLITE_DONE())
          Standard\assert(db\sql\finalize(statement) = SqliteNative\SQLITE_OK())
          Standard\assert(db\sql\close(connection) = SqliteNative\SQLITE_OK())
          Standard\assert(total = 42)
          Standard\puts("invoice total: 42")
          return: 0
  ```

  Три товара по 8 и два по 9 дают сумму 42. После чтения результата освобождаем запрос и закрываем базу; программа печатает invoice total: 42.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_sqlite_bound_total.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_sqlite_bound_total.lm3&lang=ru&ref=main#line-1)

- [`db\sql\bind_int64`](../../docs/core_catalog/bindings/db.lm2#L28557)

  **Форма вызова [`sqlite3_bind_int64`](../../docs/core_catalog/bindings/db.lm2#L28557):**

  ```lm2
  db\sql\sqlite3\bind_int64(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [sqlite3.c:95107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95107)

  Источник: [sqlite3.h:5063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5063) · [Адаптер LMX: db.lm2:28547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28547) · [sqlite3.h:4317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4317) · [Адаптер LMX: db.lm2:28547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28547)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3dd3e1520f137066).

  **По теме:** [DevDocs: sqlite3_bind_int64](https://devdocs.io/sqlite/c3ref/bind_blob) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_bind_int64](https://www.sqlite.org/c3ref/bind_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_null`](../../docs/core_catalog/bindings/db.lm2#L28141)

  **Форма вызова [`sqlite3_bind_null`](../../docs/core_catalog/bindings/db.lm2#L28141):**

  ```lm2
  db\sql\sqlite3\bind_null(input_arg1 input_arg2)
  ```

  **Реализация C:** [sqlite3.c:95149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95149)

  Источник: [sqlite3.h:5064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5064) · [Адаптер LMX: db.lm2:28133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28133) · [sqlite3.h:4317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4317) · [Адаптер LMX: db.lm2:28133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28133)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_fa82b371cd451190).

  **По теме:** [DevDocs: sqlite3_bind_null](https://devdocs.io/sqlite/c3ref/bind_blob) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_bind_null](https://www.sqlite.org/c3ref/bind_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_parameter_count`](../../docs/core_catalog/bindings/db.lm2#L29619)

  Количество parameter SQL

  **Форма вызова [`sqlite3_bind_parameter_count`](../../docs/core_catalog/bindings/db.lm2#L29619):**

  ```lm2
  db\sql\sqlite3\bind_parameter_count(input_arg1)
  ```

  <a id="worked-capi_579dfd6c2576c7ba"></a>
  **Пример на LMX · `sqlite3_bind_parameter_count`**

  Сравним результат `bind_parameter_count` с порогом 16, включая саму границу.

  ```lm2
  int:
      measured := db\sql\sqlite3\bind_parameter_count(inputSqlite3Stmt1)
      atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Number Of SQL Parameters

  This routine can be used to find the number of SQL parameters in a prepared statement. SQL parameters are tokens of the form "?", "?NNN", ":AAA", "$AAA", or "@AAA" that serve as placeholders for values that are bound (`sqlite3_bind_blob`) to the parameters at a later time.

  This routine actually returns the index of the largest (rightmost) parameter. For all forms except ?NNN, this will correspond to the number of unique parameters. If parameters of the ?NNN form are used, there may be gaps in the list.

  See also: sqlite3_bind() (`sqlite3_bind_blob`), `sqlite3_bind_parameter_name()`, and `sqlite3_bind_parameter_index()`.

  Return the number of wildcards that can be potentially bound to.
  * This routine is added to support DBD::SQLite.

  </details>

  **Реализация C:** [sqlite3.c:95284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95284)

  Источник: [sqlite3.c:95280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95280) · [sqlite3.h:5074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5074) · [Адаптер LMX: db.lm2:29609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29609)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_579dfd6c2576c7ba).

  **По теме:** [DevDocs: sqlite3_bind_parameter_count](https://devdocs.io/sqlite/c3ref/bind_parameter_count) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_bind_parameter_count](https://www.sqlite.org/c3ref/bind_parameter_count.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_parameter_index`](../../docs/core_catalog/bindings/db.lm2#L28012)

  index parameter с заданным именем

  **Форма вызова [`sqlite3_bind_parameter_index`](../../docs/core_catalog/bindings/db.lm2#L28012):**

  ```lm2
  db\sql\sqlite3\bind_parameter_index(input_arg1 input_zName)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Index Of A Parameter With A Given Name

  Return the index of an SQL parameter given its name. The index value returned is suitable for use as the second parameter to sqlite3_bind() (`sqlite3_bind_blob`). A zero is returned if no matching parameter is found. The parameter name must be given in UTF-8 even if the original statement was prepared from UTF-16 text using `sqlite3_prepare16_v2()` or `sqlite3_prepare16_v3()`.

  See also: sqlite3_bind() (`sqlite3_bind_blob`), `sqlite3_bind_parameter_count()`, and `sqlite3_bind_parameter_name()`.

  </details>

  **Реализация C:** [sqlite3.c:95310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95310)

  Источник: [sqlite3.h:5123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5123) · [Адаптер LMX: db.lm2:28000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28000) · [sqlite3.h:5139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5139) · [Адаптер LMX: db.lm2:28000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28000)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_23a68b4083209536).

  **По теме:** [DevDocs: sqlite3_bind_parameter_index](https://devdocs.io/sqlite/c3ref/bind_parameter_index) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_bind_parameter_index](https://www.sqlite.org/c3ref/bind_parameter_index.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_parameter_name`](../../docs/core_catalog/bindings/db.lm2#L28056)

  Имя parameter хоста

  **Форма вызова [`sqlite3_bind_parameter_name`](../../docs/core_catalog/bindings/db.lm2#L28056):**

  ```lm2
  db\sql\sqlite3\bind_parameter_name(input_arg1 input_arg2)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Name Of A Host Parameter

  The sqlite3_bind_parameter_name(P,N) interface returns the name of the N-th SQL parameter in the prepared statement P. SQL parameters of the form "?NNN" or ":AAA" or "@AAA" or "$AAA" have a name which is the string "?NNN" or ":AAA" or "@AAA" or "$AAA" respectively. In other words, the initial ":" or "$" or "@" or "?" is included as part of the name. Parameters of the form "?" without a following integer have no name and are referred to as "nameless" or "anonymous parameters".

  The first host parameter has an index of 1, not 0.

  If the value N is out of range or if the N-th parameter is nameless, then NULL is returned. The returned string is always in UTF-8 encoding even if the named parameter was originally specified as UTF-16 in `sqlite3_prepare16()`, `sqlite3_prepare16_v2()`, or `sqlite3_prepare16_v3()`.

  See also: sqlite3_bind() (`sqlite3_bind_blob`), `sqlite3_bind_parameter_count()`, and `sqlite3_bind_parameter_index()`.

  Return the name of a wildcard parameter.  Return NULL if the index
  * is out of range or if the wildcard is unnamed.
  *
  * The result is always UTF-8.

  </details>

  **Реализация C:** [sqlite3.c:95295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95295)

  Источник: [sqlite3.c:95289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95289) · [sqlite3.h:5095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5095) · [Адаптер LMX: db.lm2:28045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28045)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_ed30168210232fa0).

  **По теме:** [DevDocs: sqlite3_bind_parameter_name](https://devdocs.io/sqlite/c3ref/bind_parameter_name) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_bind_parameter_name](https://www.sqlite.org/c3ref/bind_parameter_name.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_pointer`](../../docs/core_catalog/bindings/db.lm2#L28480)

  **Форма вызова [`sqlite3_bind_pointer`](../../docs/core_catalog/bindings/db.lm2#L28480):**

  ```lm2
  db\sql\sqlite3\bind_pointer(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Реализация C:** [sqlite3.c:95159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95159)

  Источник: [sqlite3.h:5070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5070) · [Адаптер LMX: db.lm2:28465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28465) · [sqlite3.h:4317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4317) · [Адаптер LMX: db.lm2:28465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28465)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_5ef09556ab33e07e).

  **По теме:** [DevDocs: sqlite3_bind_pointer](https://devdocs.io/sqlite/c3ref/bind_blob) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_bind_pointer](https://www.sqlite.org/c3ref/bind_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_text`](../../docs/core_catalog/bindings/db.lm2#L28280)

  **Форма вызова [`sqlite3_bind_text`](../../docs/core_catalog/bindings/db.lm2#L28280):**

  ```lm2
  db\sql\sqlite3\bind_text(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Реализация C:** [sqlite3.c:95178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95178)

  Источник: [sqlite3.h:5065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5065) · [Адаптер LMX: db.lm2:28265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28265) · [sqlite3.h:4317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4317) · [Адаптер LMX: db.lm2:28265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28265)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_adf86a231048feef).

  **По теме:** [DevDocs: sqlite3_bind_text](https://devdocs.io/sqlite/c3ref/bind_blob) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_bind_text](https://www.sqlite.org/c3ref/bind_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_text16`](../../docs/core_catalog/bindings/db.lm2#L28345)

  **Форма вызова [`sqlite3_bind_text16`](../../docs/core_catalog/bindings/db.lm2#L28345):**

  ```lm2
  db\sql\sqlite3\bind_text16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Реализация C:** [sqlite3.c:95203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95203)

  Источник: [sqlite3.h:5066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5066) · [Адаптер LMX: db.lm2:28330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28330) · [sqlite3.h:4317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4317) · [Адаптер LMX: db.lm2:28330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28330)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_269f6b394356755f).

  **По теме:** [DevDocs: sqlite3_bind_text16](https://devdocs.io/sqlite/c3ref/bind_blob) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_bind_text16](https://www.sqlite.org/c3ref/bind_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_text64`](../../docs/core_catalog/bindings/db.lm2#L28302)

  **Форма вызова [`sqlite3_bind_text64`](../../docs/core_catalog/bindings/db.lm2#L28302):**

  ```lm2
  db\sql\sqlite3\bind_text64(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_encoding)
  ```

  **Реализация C:** [sqlite3.c:95187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95187)

  Источник: [sqlite3.h:5067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5067) · [Адаптер LMX: db.lm2:28285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28285) · [sqlite3.h:4317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4317) · [Адаптер LMX: db.lm2:28285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28285)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_957927c1345f2728).

  **По теме:** [DevDocs: sqlite3_bind_text64](https://devdocs.io/sqlite/c3ref/bind_blob) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_bind_text64](https://www.sqlite.org/c3ref/bind_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_value`](../../docs/core_catalog/bindings/db.lm2#L28542)

  **Форма вызова [`sqlite3_bind_value`](../../docs/core_catalog/bindings/db.lm2#L28542):**

  ```lm2
  db\sql\sqlite3\bind_value(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [sqlite3.c:95213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95213)

  Источник: [sqlite3.h:5069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5069) · [Адаптер LMX: db.lm2:28531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28531) · [sqlite3.h:4317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4317) · [Адаптер LMX: db.lm2:28531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28531)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_959cec1556151451).

  **По теме:** [DevDocs: sqlite3_bind_value](https://devdocs.io/sqlite/c3ref/bind_blob) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_bind_value](https://www.sqlite.org/c3ref/bind_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_zeroblob`](../../docs/core_catalog/bindings/db.lm2#L28408)

  **Форма вызова [`sqlite3_bind_zeroblob`](../../docs/core_catalog/bindings/db.lm2#L28408):**

  ```lm2
  db\sql\sqlite3\bind_zeroblob(input_arg1 input_arg2 input_n)
  ```

  **Реализация C:** [sqlite3.c:95247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95247)

  Источник: [sqlite3.h:5071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5071) · [Адаптер LMX: db.lm2:28398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28398) · [sqlite3.h:4317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4317) · [Адаптер LMX: db.lm2:28398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28398)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_69d4ddcff1e0cbd0).

  **По теме:** [DevDocs: sqlite3_bind_zeroblob](https://devdocs.io/sqlite/c3ref/bind_blob) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_bind_zeroblob](https://www.sqlite.org/c3ref/bind_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_zeroblob64`](../../docs/core_catalog/bindings/db.lm2#L28573)

  **Форма вызова [`sqlite3_bind_zeroblob64`](../../docs/core_catalog/bindings/db.lm2#L28573):**

  ```lm2
  db\sql\sqlite3\bind_zeroblob64(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [sqlite3.c:95262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95262)

  Источник: [sqlite3.h:5072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5072) · [Адаптер LMX: db.lm2:28562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28562) · [sqlite3.h:4317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4317) · [Адаптер LMX: db.lm2:28562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28562)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3efae8bf0a97287c).

  **По теме:** [DevDocs: sqlite3_bind_zeroblob64](https://devdocs.io/sqlite/c3ref/bind_blob) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_bind_zeroblob64](https://www.sqlite.org/c3ref/bind_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\carray_bind`](../../docs/core_catalog/bindings/db.lm2#L28526)

  * Вызовите этот интерфейс для привязки к версии CARRAY() с одним argument. То же, что sqlite3_carray_bind_v2() с parameter * pDestroy, установленным на NULL.

  **Форма вызова [`sqlite3_carray_bind`](../../docs/core_catalog/bindings/db.lm2#L28526):**

  ```lm2
  db\sql\sqlite3\carray_bind(input_pStmt input_i input_aData input_nData input_mFlags input_xDel)
  ```

  **Реализация C:** [sqlite3.c:235033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-235033)

  Источник: [sqlite3.c:235028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-235028) · [sqlite3.h:11413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-11413) · [Адаптер LMX: db.lm2:28510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28510)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_02e74ddf4bf8b466).

  **По теме:** [DevDocs: sqlite3_carray_bind](https://devdocs.io/sqlite/c3ref/carray_bind) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_carray_bind](https://www.sqlite.org/c3ref/carray_bind.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\carray_bind_v2`](../../docs/core_catalog/bindings/db.lm2#L28505)

  привязка значений array к табличной function CARRAY

  **Форма вызова [`sqlite3_carray_bind_v2`](../../docs/core_catalog/bindings/db.lm2#L28505):**

  ```lm2
  db\sql\sqlite3\carray_bind_v2(input_pStmt input_i input_aData input_nData input_mFlags input_xDel input_pDel)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Bind array values to the CARRAY table-valued function

  The sqlite3_carray_bind_v2(S,I,P,N,F,X,D) interface binds an array value to parameter that is the first argument of the carray() table-valued function. The S parameter is a pointer to the prepared statement that uses the carray() functions. I is the parameter index to be bound. I must be the index of the parameter that is the first argument to the carray() table-valued function. P is a pointer to the array to be bound, and N is the number of elements in the array. The F argument is one of constants `SQLITE_CARRAY_INT32`, `SQLITE_CARRAY_INT64`, `SQLITE_CARRAY_DOUBLE`, `SQLITE_CARRAY_TEXT`, or `SQLITE_CARRAY_BLOB` to indicate the datatype of the array P.

  If the X argument is not a NULL pointer or one of the special values `SQLITE_STATIC` or `SQLITE_TRANSIENT`, then SQLite will invoke the function X with argument D when it is finished using the data in P. The call to X(D) is a destructor for the array P. The destructor X(D) is invoked even if the call to sqlite3_carray_bind_v2() fails. If the X parameter is the special-case value `SQLITE_STATIC`, then SQLite assumes that the data static and the destructor is never invoked. If the X parameter is the special-case value `SQLITE_TRANSIENT`, then sqlite3_carray_bind_v2() makes its own private copy of the data prior to returning and never invokes the destructor X.

  The sqlite3_carray_bind() function works the same as sqlite3_carray_bind_v2() with a D parameter set to P. In other words, sqlite3_carray_bind(S,I,P,N,F,X) is same as sqlite3_carray_bind_v2(S,I,P,N,F,X,P).

  Invoke this interface in order to bind to the single-argument
  * version of CARRAY().
  *
  *    pStmt        The prepared statement to which to bind
  *    idx          The index of the parameter of pStmt to which to bind
  *    aData        The data to be bound
  *    nData        The number of elements in aData
  *    mFlags       One of SQLITE_CARRAY_xxxx indicating datatype of aData
  *    xDestroy     Destructor for pDestroy or aData if pDestroy==NULL.
  *    pDestroy     Invoke xDestroy on this pointer if not NULL
  *
  * The destructor is called pDestroy if pDestroy!=NULL, or against
  * aData if pDestroy==NULL.

  </details>

  **Реализация C:** [sqlite3.c:234928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-234928)

  Источник: [sqlite3.c:234913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-234913) · [sqlite3.h:11374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-11374) · [Адаптер LMX: db.lm2:28485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28485)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_2e2b77e247af4594).

  **По теме:** [DevDocs: sqlite3_carray_bind_v2](https://devdocs.io/sqlite/c3ref/carray_bind) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_carray_bind_v2](https://www.sqlite.org/c3ref/carray_bind.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\clear_bindings`](../../docs/core_catalog/bindings/db.lm2#L29628)

  сброс всех привязок для подготовленного оператора

  **Форма вызова [`sqlite3_clear_bindings`](../../docs/core_catalog/bindings/db.lm2#L29628):**

  ```lm2
  db\sql\sqlite3\clear_bindings(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Reset All Bindings On A Prepared Statement

  Contrary to the intuition of many, `sqlite3_reset()` does not reset the bindings (`sqlite3_bind_blob`) on a prepared statement. Use this routine to reset all host parameters to NULL.

  Set all the parameters in the compiled SQL statement to NULL.

  </details>

  **Реализация C:** [sqlite3.c:93399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93399)

  Источник: [sqlite3.c:93396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93396) · [sqlite3.h:5141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5141) · [Адаптер LMX: db.lm2:29609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29609)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_128f9e8b5fcf0c29).

  **По теме:** [DevDocs: sqlite3_clear_bindings](https://devdocs.io/sqlite/c3ref/clear_bindings) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_clear_bindings](https://www.sqlite.org/c3ref/clear_bindings.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\transfer_bindings`](../../docs/core_catalog/bindings/db.lm2#L29605)

  * Устаревший внешний интерфейс. Внутренний/основной код SQLite * должен вызывать sqlite3TransferBindings. * * Неправильно вызывать эту подпрограмму с операторами из * разных подключений к базе данных. Но поскольку это устаревший интерфейс, мы * не будем проверять это условие. * * Если два оператора содержат разное количество привязок, * возвращается SQLITE_ERROR. Ничто другое не может пойти не так, иначе возвращается * SQLITE_OK.

  **Форма вызова [`sqlite3_transfer_bindings`](../../docs/core_catalog/bindings/db.lm2#L29605):**

  ```lm2
  db\sql\sqlite3\transfer_bindings(input_arg1 input_arg2)
  ```

  **Реализация C:** [sqlite3.c:95344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95344)

  Источник: [sqlite3.c:95332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95332) · [sqlite3.h:6054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6054) · [Адаптер LMX: db.lm2:29593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29593)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_424b9c201b1e612b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\uri_parameter`](../../docs/core_catalog/bindings/db.lm2#L28730)

  Получение значений для parameter URI

  **Форма вызова [`sqlite3_uri_parameter`](../../docs/core_catalog/bindings/db.lm2#L28730):**

  ```lm2
  db\sql\sqlite3\uri_parameter(input_z input_zParam)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Obtain Values For URI Parameters

  These are utility routines, useful to custom VFS implementations (`VFS`), that check if a database file was a URI that contained a specific query parameter, and if so obtains the value of that query parameter.

  The first parameter to these interfaces (hereafter referred to as F) must be one of:

  -  A database filename pointer created by the SQLite core and passed into the xOpen() method of a VFS implementation, or
  -  A filename obtained from `sqlite3_db_filename()`, or
  -  A new filename constructed using `sqlite3_create_filename()`.

  If the F parameter is not one of the above, then the behavior is undefined and probably undesirable. Older versions of SQLite were more tolerant of invalid F parameters than newer versions.

  If F is a suitable filename (as described in the previous paragraph) and if P is the name of the query parameter, then sqlite3_uri_parameter(F,P) returns the value of the P parameter if it exists or a NULL pointer if P does not appear as a query parameter on F. If P is a query parameter of F and it has no explicit value, then sqlite3_uri_parameter(F,P) returns a pointer to an empty string.

  The sqlite3_uri_boolean(F,P,B) routine assumes that P is a boolean parameter and returns true (1) or false (0) according to the value of P. The sqlite3_uri_boolean(F,P,B) routine returns true (1) if the value of query parameter P is one of "yes", "true", or "on" in any case or if the value begins with a non-zero number. The sqlite3_uri_boolean(F,P,B) routines returns false (0) if the value of query parameter P is one of "no", "false", or "off" in any case or if the value begins with a numeric zero. If P is not a query parameter on F or if the value of P does not match any of the above, then sqlite3_uri_boolean(F,P,B) returns (B!=0).

  The sqlite3_uri_int64(F,P,D) routine converts the value of P into a 64-bit signed integer and returns that integer, or D if P does not exist or if the value of P is something other than an integer.

  The sqlite3_uri_key(F,N) returns a pointer to the name (not the value) of the N-th query parameter for filename F, or a NULL pointer if N is less than zero or greater than the number of query parameters minus 1. The N value is zero-based so N should be 0 to obtain the name of the first query parameter, 1 for the second parameter, and so forth.

  If F is a NULL pointer, then sqlite3_uri_parameter(F,P) returns NULL and sqlite3_uri_boolean(F,P,B) returns B. If F is not a NULL pointer and is not a database file pathname pointer that the SQLite core passed into the xOpen VFS method, then the behavior of this routine is undefined and probably undesirable.

  Beginning with SQLite version 3.31.0 (dateof:3.31.0) the input F parameter can also be the name of a rollback journal file or WAL file in addition to the main database file. Prior to version 3.31.0, these routines would only work if F was the name of the main database file. When the F parameter is the name of the rollback journal or WAL file, it has access to all the same query parameters as were found on the main database file.

  See the URI filename documentation for additional information.

  </details>

  **Реализация C:** [sqlite3.c:193297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193297)

  Источник: [sqlite3.h:4043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4043) · [Адаптер LMX: db.lm2:28718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28718) · [sqlite3.h:4108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4108) · [Адаптер LMX: db.lm2:28718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28718)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_e821ff11397cf67c).

  **По теме:** [DevDocs: sqlite3_uri_parameter](https://devdocs.io/sqlite/c3ref/uri_boolean) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_uri_parameter](https://www.sqlite.org/c3ref/uri_boolean.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_frombind`](../../docs/core_catalog/bindings/db.lm2#L29920)

  Возвращайте true, если значение parameter получено из sqlite3_bind().

  **Форма вызова [`sqlite3_value_frombind`](../../docs/core_catalog/bindings/db.lm2#L29920):**

  ```lm2
  db\sql\sqlite3\value_frombind(input_arg1)
  ```

  **Реализация C:** [sqlite3.c:93589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93589)

  Источник: [sqlite3.c:93588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93588) · [sqlite3.h:6199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6199) · [Адаптер LMX: db.lm2:29891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29891)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_88f79c8c3ec89077).

  **По теме:** [DevDocs: sqlite3_value_frombind](https://devdocs.io/sqlite/c3ref/value_blob) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_frombind](https://www.sqlite.org/c3ref/value_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

<a id="purpose-large-objects"></a>
## Большие объекты и потоковые данные

Большой объект PostgreSQL открывают и обрабатывают через отдельный дескриптор. COPY передаёт поток строк или блоков и имеет собственные операции завершения.

| Аргументы | Назначение и использование |
| --- | --- |
| `conn` | Открытое соединение с базой данных, в котором выполняется операция. |
| `fd`, `lobjId`, `filename`, `mode` | Идентификатор большого объекта PostgreSQL и дескриптор после lo_open; mode задаёт доступ, filename — файл импорта или экспорта. |
| `len`, `buf`, `offset`, `whence`, `buffer`, `nbytes`, `errormsg` | Данные и размер порции для lo/COPY; offset и whence задают перемещение. При завершении COPY errormsg передаёт серверу причину прекращения передачи. |

- [`db\sql\PQputCopyData`](../../docs/core_catalog/bindings/db.lm2#L23196)

  Подпрограммы для копирования/вывода

  **Форма вызова [`PQputCopyData`](../../docs/core_catalog/bindings/db.lm2#L23196):**

  ```lm2
  db\sql\postgresql_libpq\PQputCopyData(input_conn input_buffer input_nbytes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PQputCopyData — отправка некоторых данных на сервер во время COPY IN  или COPY BOTH

  . Возвращает 1 в случае успеха, 0, если данные не удалось отправить (возможно только в неблокирующем режиме), или -1, если возникает ошибка.

  </details>

  **Реализация C:** [fe-exec.c:2712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2712)

  Источник: [fe-exec.c:2705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2705) · [libpq-fe.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-546) · [Адаптер LMX: db.lm2:23186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23186)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_dc07b41fde6a582f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQputCopyData](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-SEND) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQputCopyEnd`](../../docs/core_catalog/bindings/db.lm2#L22958)

  PQputCopyEnd — отправить индикацию EOF на серверную часть во время COPY IN.

  **Форма вызова [`PQputCopyEnd`](../../docs/core_catalog/bindings/db.lm2#L22958):**

  ```lm2
  db\sql\postgresql_libpq\PQputCopyEnd(input_conn input_errormsg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  После вызова используйте PQgetResult(), чтобы проверить статус завершения команды.

  Возвращает 1 в случае успеха или -1 в случае возникновения ошибки.

  </details>

  **Реализация C:** [fe-exec.c:2766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2766)

  Источник: [fe-exec.c:2758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2758) · [libpq-fe.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-548) · [Адаптер LMX: db.lm2:22950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22950)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_d8bd8e97a94ab97e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQputCopyEnd](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-SEND) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQputline`](../../docs/core_catalog/bindings/db.lm2#L23088)

  PQputline — отправляет string на сервер во время COPY IN. . Возвращает 0, если OK, EOF , если нет.

  **Форма вызова [`PQputline`](../../docs/core_catalog/bindings/db.lm2#L23088):**

  ```lm2
  db\sql\postgresql_libpq\PQputline(input_conn input_string)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это устарело в первую очередь потому, что соглашение о возврате не позволяет вызывающей стороне определить разницу между серьезной ошибкой и сбоем отправки в неблочном режиме.

  </details>

  **Реализация C:** [fe-exec.c:2935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2935)

  Источник: [fe-exec.c:2926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2926) · [libpq-fe.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-553) · [Адаптер LMX: db.lm2:23080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23080)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_8c4e46202d2e9589).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQputline](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-DEPRECATED) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_close`](../../docs/core_catalog/bindings/db.lm2#L23380)

  lo_close закрывает существующий большой object.

  **Форма вызова [`lo_close`](../../docs/core_catalog/bindings/db.lm2#L23380):**

  ```lm2
  db\sql\postgresql_libpq\lo_close(input_conn input_fd)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  возвращает 0 в случае успеха. Возвращает -1 в случае неудачи.

  </details>

  **Реализация C:** [fe-lobj.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-96)

  Источник: [fe-lobj.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-88) · [libpq-fe.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-690) · [Адаптер LMX: db.lm2:23372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23372)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_b73d4797df732f6b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_creat`](../../docs/core_catalog/bindings/db.lm2#L23423)

  lo_creat создать новый большой object, режим игнорируется (когда-то он использовался)

  **Форма вызова [`lo_creat`](../../docs/core_catalog/bindings/db.lm2#L23423):**

  ```lm2
  db\sql\postgresql_libpq\lo_creat(input_conn input_mode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  возвращает oid созданного большого object или InvalidOid в случае сбоя

  </details>

  **Реализация C:** [fe-lobj.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-438)

  Источник: [fe-lobj.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-429) · [libpq-fe.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-695) · [Адаптер LMX: db.lm2:23415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23415)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_5d119dfa6bd9dafe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_create`](../../docs/core_catalog/bindings/db.lm2#L22794)

  lo_create создает новый большой object, если lobjId не InvalidOid, он указывает OID для (попытки) создания

  **Форма вызова [`lo_create`](../../docs/core_catalog/bindings/db.lm2#L22794):**

  ```lm2
  db\sql\postgresql_libpq\lo_create(input_conn input_lobjId)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  возвращает oid созданного большого object или InvalidOid в случае сбоя

  </details>

  **Реализация C:** [fe-lobj.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-474)

  Источник: [fe-lobj.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-465) · [libpq-fe.h:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-696) · [Адаптер LMX: db.lm2:22786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22786)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_be672b335b628e40).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_export`](../../docs/core_catalog/bindings/db.lm2#L22821)

  lo_export — экспортирует (инверсию) большой object. возвращает -1 в случае сбоя, 1, если OK

  **Форма вызова [`lo_export`](../../docs/core_catalog/bindings/db.lm2#L22821):**

  ```lm2
  db\sql\postgresql_libpq\lo_export(input_conn input_lobjId input_filename)
  ```

  **Реализация C:** [fe-lobj.c:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-748)

  Источник: [fe-lobj.c:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-742) · [libpq-fe.h:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-704) · [Адаптер LMX: db.lm2:22811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22811)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_f215e8ad605065c6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_import`](../../docs/core_catalog/bindings/db.lm2#L22970)

  lo_import — импортирует файл как (инверсный) большой object.

  **Форма вызова [`lo_import`](../../docs/core_catalog/bindings/db.lm2#L22970):**

  ```lm2
  db\sql\postgresql_libpq\lo_import(input_conn input_filename)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  возвращает oid этого object в случае успеха, возвращает InvalidOid в случае неудачи

  </details>

  **Реализация C:** [fe-lobj.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-626)

  Источник: [fe-lobj.c:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-617) · [libpq-fe.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-702) · [Адаптер LMX: db.lm2:22962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22962)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_1caf7baff5337260).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_import_with_oid`](../../docs/core_catalog/bindings/db.lm2#L23114)

  lo_import_with_oid — импортирует файл как (инверсный) большой object. можно указать большой идентификатор object.

  **Форма вызова [`lo_import_with_oid`](../../docs/core_catalog/bindings/db.lm2#L23114):**

  ```lm2
  db\sql\postgresql_libpq\lo_import_with_oid(input_conn input_filename input_lobjId)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  возвращает oid этого object в случае успеха, возвращает InvalidOid в случае неудачи

  </details>

  **Реализация C:** [fe-lobj.c:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-641)

  Источник: [fe-lobj.c:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-631) · [libpq-fe.h:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-703) · [Адаптер LMX: db.lm2:23104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23104)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_6890e9f26bc40f9e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_lseek`](../../docs/core_catalog/bindings/db.lm2#L23487)

  lo_lseek изменить текущее местоположение чтения или записи на большом object

  **Форма вызова [`lo_lseek`](../../docs/core_catalog/bindings/db.lm2#L23487):**

  ```lm2
  db\sql\postgresql_libpq\lo_lseek(input_conn input_fd input_offset input_whence)
  ```

  **Реализация C:** [fe-lobj.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-344)

  Источник: [fe-lobj.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-339) · [libpq-fe.h:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-693) · [Адаптер LMX: db.lm2:23477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23477)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_be303b7b603bdd67).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_lseek64`](../../docs/core_catalog/bindings/db.lm2#L23472)

  lo_lseek64 изменить текущее местоположение чтения или записи на большом object

  **Форма вызова [`lo_lseek64`](../../docs/core_catalog/bindings/db.lm2#L23472):**

  ```lm2
  db\sql\postgresql_libpq\lo_lseek64(input_conn input_fd input_offset input_whence)
  ```

  **Реализация C:** [fe-lobj.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-385)

  Источник: [fe-lobj.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-380) · [libpq-fe.h:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-694) · [Адаптер LMX: db.lm2:23460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23460)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_cf15bec7a2e71bb0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_open`](../../docs/core_catalog/bindings/db.lm2#L22836)

  Процедуры доступа к большим object

  **Форма вызова [`lo_open`](../../docs/core_catalog/bindings/db.lm2#L22836):**

  ```lm2
  db\sql\postgresql_libpq\lo_open(input_conn input_lobjId input_mode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  lo_open открывает существующий большой object.

  возвращает file descriptor для использования в последующих вызовах lo_*, в случае неудачи возвращает -1.

  </details>

  **Реализация C:** [fe-lobj.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-57)

  Источник: [fe-lobj.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-49) · [libpq-fe.h:688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-688) · [Адаптер LMX: db.lm2:22826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22826)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_e564f94d327dea04).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_read`](../../docs/core_catalog/bindings/db.lm2#L23504)

  lo_read читает len byte большого object в buf

  **Форма вызова [`lo_read`](../../docs/core_catalog/bindings/db.lm2#L23504):**

  ```lm2
  db\sql\postgresql_libpq\lo_read(input_conn input_fd input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  возвращает количество прочитанных byte или -1 в случае ошибки.
  CALLER должен был выделить достаточно места для хранения возвращаемого результата

  </details>

  **Реализация C:** [fe-lobj.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-245)

  Источник: [fe-lobj.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-236) · [libpq-fe.h:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-691) · [Адаптер LMX: db.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23492)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_20788dcc76eaf198).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_tell`](../../docs/core_catalog/bindings/db.lm2#L23387)

  lo_tell возвращает текущее местоположение поиска большого object.

  **Форма вызова [`lo_tell`](../../docs/core_catalog/bindings/db.lm2#L23387):**

  ```lm2
  db\sql\postgresql_libpq\lo_tell(input_conn input_fd)
  ```

  <a id="worked-capi_41757a893ccf2860"></a>
  **Пример на LMX · `lo_tell`**

  Сверим ответ `lo_tell` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := db\sql\postgresql_libpq\lo_tell(conn fd), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [fe-lobj.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-515)

  Источник: [fe-lobj.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-510) · [libpq-fe.h:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-697) · [Адаптер LMX: db.lm2:23372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23372)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_41757a893ccf2860).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_tell64`](../../docs/core_catalog/bindings/db.lm2#L23399)

  lo_tell64 возвращает текущее местоположение поиска большого object.

  **Форма вызова [`lo_tell64`](../../docs/core_catalog/bindings/db.lm2#L23399):**

  ```lm2
  db\sql\postgresql_libpq\lo_tell64(input_conn input_fd)
  ```

  **Реализация C:** [fe-lobj.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-548)

  Источник: [fe-lobj.c:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-543) · [libpq-fe.h:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-698) · [Адаптер LMX: db.lm2:23391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23391)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_94e9269a9d49e41e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_truncate`](../../docs/core_catalog/bindings/db.lm2#L23542)

  lo_truncate усекает существующий большой object до заданного размера.

  **Форма вызова [`lo_truncate`](../../docs/core_catalog/bindings/db.lm2#L23542):**

  ```lm2
  db\sql\postgresql_libpq\lo_truncate(input_conn input_fd input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  возвращает 0 в случае успеха возвращает -1 в случае неудачи

  </details>

  **Реализация C:** [fe-lobj.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-131)

  Источник: [fe-lobj.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-123) · [libpq-fe.h:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-699) · [Адаптер LMX: db.lm2:23532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23532)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_b63d35d389fbf0a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_truncate64`](../../docs/core_catalog/bindings/db.lm2#L23455)

  lo_truncate64 усекает существующий большой object до заданного размера.

  **Форма вызова [`lo_truncate64`](../../docs/core_catalog/bindings/db.lm2#L23455):**

  ```lm2
  db\sql\postgresql_libpq\lo_truncate64(input_conn input_fd input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  возвращает 0 в случае успеха возвращает -1 в случае неудачи

  </details>

  **Реализация C:** [fe-lobj.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-195)

  Источник: [fe-lobj.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-187) · [libpq-fe.h:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-700) · [Адаптер LMX: db.lm2:23445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23445)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_4e08eab15b69b572).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_unlink`](../../docs/core_catalog/bindings/db.lm2#L22806)

  lo_unlink удалить файл

  **Форма вызова [`lo_unlink`](../../docs/core_catalog/bindings/db.lm2#L22806):**

  ```lm2
  db\sql\postgresql_libpq\lo_unlink(input_conn input_lobjId)
  ```

  **Реализация C:** [fe-lobj.c:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-589)

  Источник: [fe-lobj.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-583) · [libpq-fe.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-701) · [Адаптер LMX: db.lm2:22798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22798)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_a2ba3fefd354c8f1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_write`](../../docs/core_catalog/bindings/db.lm2#L23440)

  lo_write записать len byte buf в большой object fd

  **Форма вызова [`lo_write`](../../docs/core_catalog/bindings/db.lm2#L23440):**

  ```lm2
  db\sql\postgresql_libpq\lo_write(input_conn input_fd input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  возвращает количество записанных byte или -1 в случае ошибки.

  </details>

  **Реализация C:** [fe-lobj.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-295)

  Источник: [fe-lobj.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-288) · [libpq-fe.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-692) · [Адаптер LMX: db.lm2:23428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23428)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_5ee0d41b18ff9158).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

<a id="purpose-extensions"></a>
## Пользовательские функции и расширения

Расширение SQLite регистрирует функции, агрегаты, правила сравнения или виртуальные таблицы. Обработчик получает контекст вызова и аргументы, а результат передаёт через API SQLite.

| Аргументы | Назначение и использование |
| --- | --- |
| `db` | Открытое соединение с базой данных, в котором выполняется операция. |
| `eTextRep`, `zName`, `nArg`, `zFunctionName`, `pApp`, `pArg`, `pClientData`, `zFuncName` | Имя функции/сравнения, число аргументов, кодировка и пользовательское состояние, доступное обработчикам SQLite. |
| `xStep`, `xFinal`, `xDestroy`, `xFunc`, `xCompare`, `xEntryPoint`, `xValue`, `xInverse` | Обработчики scalar/aggregate/window-функции, сравнения и освобождения состояния; xEntryPoint задаёт точку входа расширения. |
| `zFile`, `zProc`, `pzErrMsg`, `zVfsName`, `makeDflt`, `onoff` | Имя библиотеки/точки входа и место для текста ошибки, либо имя VFS и признак выбора его по умолчанию. onoff включает соответствующую возможность. |

- [`db\sql\aggregate_context`](../../docs/core_catalog/bindings/db.lm2#L26934)

  Получение context агрегатной function

  **Форма вызова [`sqlite3_aggregate_context`](../../docs/core_catalog/bindings/db.lm2#L26934):**

  ```lm2
  db\sql\sqlite3\aggregate_context(input_arg1 input_nBytes)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Obtain Aggregate Function Context

  Implementations of aggregate SQL functions use this routine to allocate memory for storing their state.

  The first time the sqlite3_aggregate_context(C,N) routine is called for a particular aggregate function, SQLite allocates N bytes of memory, zeroes out that memory, and returns a pointer to the new memory. On second and subsequent calls to sqlite3_aggregate_context() for the same aggregate function instance, the same buffer is returned. Sqlite3_aggregate_context() is normally called once for each invocation of the xStep callback and then one last time when the xFinal callback is invoked.

  When no rows match an aggregate query, the xStep() callback of the aggregate function implementation is never called and xFinal() is called exactly once. In those cases, sqlite3_aggregate_context() might be called for the first time from within xFinal().

  The sqlite3_aggregate_context(C,N) routine returns a NULL pointer when first called if N is less than or equal to zero or if a memory allocation error occurs.

  The amount of space allocated by sqlite3_aggregate_context(C,N) is determined by the N parameter on the first successful call. Changing the value of N in any subsequent call to sqlite3_aggregate_context() within the same aggregate function instance will not resize the memory allocation. Within the xFinal callback, it is customary to set N=0 in calls to sqlite3_aggregate_context(C,N) so that no pointless memory allocations occur.

  SQLite automatically frees the memory allocated by sqlite3_aggregate_context() when the aggregate query concludes.

  The first parameter must be a copy of the SQL function context (`sqlite3_context`) that is the first parameter to the xStep or xFinal callback routine that implements the aggregate function.

  This routine must be called from the same thread in which the aggregate SQL function is running.

  Allocate or return the aggregate context for a user function.  A new
  * context is allocated on the first call.  Subsequent calls return the
  * same context that was returned on prior calls.

  </details>

  **Реализация C:** [sqlite3.c:94459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94459)

  Источник: [sqlite3.c:94454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94454) · [sqlite3.h:6260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6260) · [Адаптер LMX: db.lm2:26922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26922)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_e1cc24bef5c63f33).

  **По теме:** [DevDocs: sqlite3_aggregate_context](https://devdocs.io/sqlite/c3ref/aggregate_context) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_aggregate_context](https://www.sqlite.org/c3ref/aggregate_context.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\aggregate_count`](../../docs/core_catalog/bindings/db.lm2#L29382)

  Устаревшие function устарели

  **Форма вызова [`sqlite3_aggregate_count`](../../docs/core_catalog/bindings/db.lm2#L29382):**

  ```lm2
  db\sql\sqlite3\aggregate_count(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Deprecated Functions DEPRECATED

  These functions are deprecated. In order to maintain backwards compatibility with older code, these functions continue to be supported. However, new applications should avoid the use of these functions. To encourage programmers to avoid these functions, we will not explain what they do.

  Return the number of times the Step function of an aggregate has been
  * called.
  *
  * This function is deprecated.  Do not use it for new code.  It is
  * provide only to avoid breaking legacy code.  New aggregate function
  * implementations should keep their own counts within their aggregate
  * context.

  </details>

  **Реализация C:** [sqlite3.c:94568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94568)

  Источник: [sqlite3.c:94559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94559) · [sqlite3.h:6041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6041) · [Адаптер LMX: db.lm2:29372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29372)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_56b29468625ce303).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\auto_extension`](../../docs/core_catalog/bindings/db.lm2#L30034)

  автоматическая загрузка статически связанных расширений

  **Форма вызова [`sqlite3_auto_extension`](../../docs/core_catalog/bindings/db.lm2#L30034):**

  ```lm2
  db\sql\sqlite3\auto_extension(input_xEntryPoint)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Automatically Load Statically Linked Extensions

  This interface causes the xEntryPoint() function to be invoked for each new database connection that is created. The idea here is that xEntryPoint() is the entry point for a statically linked SQLite extension that is to be automatically loaded into all new database connections.

  Even though the function prototype shows that xEntryPoint() takes no arguments and returns void, SQLite invokes xEntryPoint() with three arguments and expects an integer result as if the signature of the entry point were as follows:

  int xEntryPoint( sqlite3 *db, char **pzErrMsg, const struct sqlite3_api_routines *pThunk );

  If the xEntryPoint routine encounters an error, it should make *pzErrMsg point to an appropriate error message (obtained from `sqlite3_mprintf()`) and return an appropriate error code. SQLite ensures that *pzErrMsg is NULL before calling the xEntryPoint(). SQLite will invoke `sqlite3_free()` on *pzErrMsg after xEntryPoint() returns. If any xEntryPoint() returns an error, the `sqlite3_open()`, `sqlite3_open16()`, or `sqlite3_open_v2()` call that provoked the xEntryPoint() will fail.

  Calling sqlite3_auto_extension(X) with an entry point X that is already on the list of automatic extensions is a harmless no-op. No entry point will be called more than once for each database connection that is opened.

  See also: `sqlite3_reset_auto_extension()` and `sqlite3_cancel_auto_extension()`

  Register a statically linked extension that is automatically
  * loaded by every new database connection.

  </details>

  **Реализация C:** [sqlite3.c:144512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-144512)

  Источник: [sqlite3.c:144508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-144508) · [sqlite3.h:7657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-7657) · [Адаптер LMX: db.lm2:30024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-30024)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_c30f9febd05f0729).

  **По теме:** [DevDocs: sqlite3_auto_extension](https://devdocs.io/sqlite/c3ref/auto_extension) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_auto_extension](https://www.sqlite.org/c3ref/auto_extension.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\cancel_auto_extension`](../../docs/core_catalog/bindings/db.lm2#L30193)

  Отмена автоматической загрузки расширений

  **Форма вызова [`sqlite3_cancel_auto_extension`](../../docs/core_catalog/bindings/db.lm2#L30193):**

  ```lm2
  db\sql\sqlite3\cancel_auto_extension(input_xEntryPoint)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Cancel Automatic Extension Loading

  The sqlite3_cancel_auto_extension(X) interface unregisters the initialization routine X that was registered using a prior call to sqlite3_auto_extension(X). The sqlite3_cancel_auto_extension(X) routine returns 1 if initialization routine X was successfully unregistered and it returns 0 if X was not on the list of initialization routines.

  Cancel a prior call to sqlite3_auto_extension.  Remove xInit from the
  * set of routines that is invoked for each new database connection, if it
  * is currently on the list.  If xInit is not on the list, then this
  * routine is a no-op.
  *
  * Return 1 if xInit was found on the list and removed.  Return 0 if xInit
  * was not on the list.

  </details>

  **Реализация C:** [sqlite3.c:144562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-144562)

  Источник: [sqlite3.c:144553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-144553) · [sqlite3.h:7695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-7695) · [Адаптер LMX: db.lm2:30183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-30183)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_7fdfdaa979aac69c).

  **По теме:** [DevDocs: sqlite3_cancel_auto_extension](https://devdocs.io/sqlite/c3ref/cancel_auto_extension) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_cancel_auto_extension](https://www.sqlite.org/c3ref/cancel_auto_extension.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\collation_needed`](../../docs/core_catalog/bindings/db.lm2#L27509)

  callback, необходимые для сопоставления

  **Форма вызова [`sqlite3_collation_needed`](../../docs/core_catalog/bindings/db.lm2#L27509):**

  ```lm2
  db\sql\sqlite3\collation_needed(input_arg1 input_arg2 input_arg3)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Collation Needed Callbacks

  To avoid having to register all collation sequences before a database can be used, a single callback function may be registered with the database connection to be invoked whenever an undefined collation sequence is required.

  If the function is registered using the sqlite3_collation_needed() API, then it is passed the names of undefined collation sequences as strings encoded in UTF-8. If sqlite3_collation_needed16() is used, the names are passed as UTF-16 in machine native byte order. A call to either function replaces the existing collation-needed callback.

  When the callback is invoked, the first argument passed is a copy of the second argument to sqlite3_collation_needed() or sqlite3_collation_needed16(). The second argument is the database connection. The third argument is one of `SQLITE_UTF8`, `SQLITE_UTF16BE`, or `SQLITE_UTF16LE`, indicating the most desirable form of the collation sequence function required. The fourth parameter is the name of the required collation sequence.

  The callback function should register the desired collation using `sqlite3_create_collation()`, `sqlite3_create_collation16()`, or `sqlite3_create_collation_v2()`.

  Register a collation sequence factory callback with the database handle
  * db. Replace any previously installed collation sequence factory.

  </details>

  **Реализация C:** [sqlite3.c:192231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192231)

  Источник: [sqlite3.c:192227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192227) · [sqlite3.h:6792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6792) · [Адаптер LMX: db.lm2:27494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27494)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_9424d673e14467f2).

  **По теме:** [DevDocs: sqlite3_collation_needed](https://devdocs.io/sqlite/c3ref/collation_needed) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_collation_needed](https://www.sqlite.org/c3ref/collation_needed.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\collation_needed16`](../../docs/core_catalog/bindings/db.lm2#L27489)

  * Зарегистрируйте callback фабрики последовательности сопоставления с handle базы данных * db. Замените любую ранее установленную фабрику последовательности сортировки.

  **Форма вызова [`sqlite3_collation_needed16`](../../docs/core_catalog/bindings/db.lm2#L27489):**

  ```lm2
  db\sql\sqlite3\collation_needed16(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [sqlite3.c:192252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192252)

  Источник: [sqlite3.c:192248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192248) · [sqlite3.h:6824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6824) · [Адаптер LMX: db.lm2:27476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27476)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_d044925e89887ca6).

  **По теме:** [DevDocs: sqlite3_collation_needed16](https://devdocs.io/sqlite/c3ref/collation_needed) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_collation_needed16](https://www.sqlite.org/c3ref/collation_needed.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\create_collation`](../../docs/core_catalog/bindings/db.lm2#L26268)

  определение новых последовательностей сортировки

  **Форма вызова [`sqlite3_create_collation`](../../docs/core_catalog/bindings/db.lm2#L26268):**

  ```lm2
  db\sql\sqlite3\create_collation(input_arg1 input_zName input_eTextRep input_pArg input_xCompare)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Define New Collating Sequences

  These functions add, remove, or modify a collation associated with the database connection specified as the first argument.

  The name of the collation is a UTF-8 string for sqlite3_create_collation() and sqlite3_create_collation_v2() and a UTF-16 string in native byte order for sqlite3_create_collation16(). Collation names that compare equal according to `sqlite3_strnicmp()` are considered to be the same name.

  The third argument (eTextRep) must be one of the constants:

  -  `SQLITE_UTF8`,
  -  `SQLITE_UTF16LE`,
  -  `SQLITE_UTF16BE`,
  -  `SQLITE_UTF16`, or
  -  `SQLITE_UTF16_ALIGNED`.

  The eTextRep argument determines the encoding of strings passed to the collating function callback, xCompare. The `SQLITE_UTF16` and `SQLITE_UTF16_ALIGNED` values for eTextRep force strings to be UTF16 with native byte order. The `SQLITE_UTF16_ALIGNED` value for eTextRep forces strings to begin on an even byte address.

  The fourth argument, pArg, is an application data pointer that is passed through as the first argument to the collating function callback.

  The fifth argument, xCompare, is a pointer to the collating function. Multiple collating functions can be registered using the same name but with different eTextRep parameters and SQLite will use whichever function requires the least amount of data transformation. If the xCompare argument is NULL then the collating function is deleted. When all collating functions having the same name are deleted, that collation is no longer usable.

  The collating function callback is invoked with a copy of the pArg application data pointer and with two strings in the encoding specified by the eTextRep argument. The two integer parameters to the collating function callback are the length of the two strings, in bytes. The collating function must return an integer that is negative, zero, or positive if the first string is less than, equal to, or greater than the second, respectively.

  A collating function must always return the same answer given the same inputs. If two or more collating functions are registered to the same collation name (using different eTextRep values) then all must give an equivalent answer when invoked with equivalent strings. The collating function must obey the following properties for all strings A, B, and C:

  -  If A==B then B==A.
  -  If A==B and B==C then A==C.
  -  If A<B THEN B>A.
  -  If A<B and B<C then A<C.

  If a collating function fails any of the above constraints and that collating function is registered and used, then the behavior of SQLite is undefined.

  The sqlite3_create_collation_v2() works like sqlite3_create_collation() with the addition that the xDestroy callback is invoked on pArg when the collating function is deleted. Collating functions are deleted when they are overridden by later calls to the collation creation functions or when the database connection is closed using `sqlite3_close()`.

  The xDestroy callback is <u>not</u> called if the sqlite3_create_collation_v2() function fails. Applications that invoke sqlite3_create_collation_v2() with a non-NULL xDestroy argument should check the return code and dispose of the application data pointer themselves rather than expecting SQLite to deal with it for them. This is different from every other SQLite interface. The inconsistency is unfortunate but cannot be changed without breaking backwards compatibility.

  See also: `sqlite3_collation_needed()` and `sqlite3_collation_needed16()`.

  Register a new collation sequence with the database handle db.

  </details>

  **Реализация C:** [sqlite3.c:192163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192163)

  Источник: [sqlite3.c:192160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192160) · [sqlite3.h:6688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6688) · [Адаптер LMX: db.lm2:26249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26249)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_f6c428424784cdee).

  **По теме:** [DevDocs: sqlite3_create_collation](https://devdocs.io/sqlite/c3ref/create_collation) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_create_collation](https://www.sqlite.org/c3ref/create_collation.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\create_collation16`](../../docs/core_catalog/bindings/db.lm2#L26660)

  * Зарегистрируйте новую последовательность сопоставления с handle базы данных db.

  **Форма вызова [`sqlite3_create_collation16`](../../docs/core_catalog/bindings/db.lm2#L26660):**

  ```lm2
  db\sql\sqlite3\create_collation16(input_arg1 input_zName input_eTextRep input_pArg input_xCompare)
  ```

  **Реализация C:** [sqlite3.c:192201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192201)

  Источник: [sqlite3.c:192198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192198) · [sqlite3.h:6784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6784) · [Адаптер LMX: db.lm2:26644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26644)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3a8d729435fd0530).

  **По теме:** [DevDocs: sqlite3_create_collation16](https://devdocs.io/sqlite/c3ref/create_collation) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_create_collation16](https://www.sqlite.org/c3ref/create_collation.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\create_collation_v2`](../../docs/core_catalog/bindings/db.lm2#L26244)

  * Зарегистрируйте новую последовательность сопоставления с handle базы данных db.

  **Форма вызова [`sqlite3_create_collation_v2`](../../docs/core_catalog/bindings/db.lm2#L26244):**

  ```lm2
  db\sql\sqlite3\create_collation_v2(input_arg1 input_zName input_eTextRep input_pArg input_xCompare input_xDestroy)
  ```

  **Реализация C:** [sqlite3.c:192176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192176)

  Источник: [sqlite3.c:192173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192173) · [sqlite3.h:6776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6776) · [Адаптер LMX: db.lm2:26226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26226)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_5682692c21a93532).

  **По теме:** [DevDocs: sqlite3_create_collation_v2](https://devdocs.io/sqlite/c3ref/create_collation) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_create_collation_v2](https://www.sqlite.org/c3ref/create_collation.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\create_function`](../../docs/core_catalog/bindings/db.lm2#L26167)

  Создать или переопределить function SQL

  **Форма вызова [`sqlite3_create_function`](../../docs/core_catalog/bindings/db.lm2#L26167):**

  ```lm2
  db\sql\sqlite3\create_function(input_db input_zFunctionName input_nArg input_eTextRep input_pApp input_xFunc input_xStep input_xFinal)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Create Or Redefine SQL Functions

  These functions (collectively known as "function creation routines") are used to add SQL functions or aggregates or to redefine the behavior of existing SQL functions or aggregates. The only differences between the three "sqlite3_create_function*" routines are the text encoding expected for the second parameter (the name of the function being created) and the presence or absence of a destructor callback for the application data pointer. Function sqlite3_create_window_function() is similar, but allows the user to supply the extra callback functions needed by aggregate window functions.

  The first parameter is the database connection to which the SQL function is to be added. If an application uses more than one database connection then application-defined SQL functions must be added to each database connection separately.

  The second parameter is the name of the SQL function to be created or redefined. The length of the name is limited to 255 bytes in a UTF-8 representation, exclusive of the zero-terminator. Note that the name length limit is in UTF-8 bytes, not characters nor UTF-16 bytes. Any attempt to create a function with a longer name will result in `SQLITE_MISUSE` being returned.

  The third parameter (nArg) is the number of arguments that the SQL function or aggregate takes. If this parameter is -1, then the SQL function or aggregate may take any number of arguments between 0 and the limit set by `sqlite3_limit`(`SQLITE_LIMIT_FUNCTION_ARG`). If the third parameter is less than -1 or greater than 127 then the behavior is undefined.

  The fourth parameter, eTextRep, specifies what text encoding (`SQLITE_UTF8`) this SQL function prefers for its parameters. The application should set this parameter to `SQLITE_UTF16LE` if the function implementation invokes `sqlite3_value_text16le()` on an input, or `SQLITE_UTF16BE` if the implementation invokes `sqlite3_value_text16be()` on an input, or `SQLITE_UTF16` if `sqlite3_value_text16()` is used, or `SQLITE_UTF8` otherwise. The same SQL function may be registered multiple times using different preferred text encodings, with different implementations for each encoding.

  When multiple implementations of the same function are available, SQLite will pick the one that involves the least amount of data conversion.

  The fourth parameter may optionally be ORed with `SQLITE_DETERMINISTIC` to signal that the function will always return the same result given the same inputs within a single SQL statement. Most SQL functions are deterministic. The built-in random() SQL function is an example of a function that is not deterministic. The SQLite query planner is able to perform additional optimizations on deterministic functions, so use of the `SQLITE_DETERMINISTIC` flag is recommended where possible.

  The fourth parameter may also optionally include the `SQLITE_DIRECTONLY` flag, which if present prevents the function from being invoked from within VIEWs, TRIGGERs, CHECK constraints, generated column expressions, index expressions, or the WHERE clause of partial indexes.

  For best security, the `SQLITE_DIRECTONLY` flag is recommended for all application-defined SQL functions that do not need to be used inside of triggers, views, CHECK constraints, or other elements of the database schema. This flag is especially recommended for SQL functions that have side effects or reveal internal application state. Without this flag, an attacker might be able to modify the schema of a database file to include invocations of the function with parameters chosen by the attacker, which the application will then execute when the database file is opened and read.

  The fifth parameter is an arbitrary pointer. The implementation of the function can gain access to this pointer using `sqlite3_user_data()`.

  The sixth, seventh and eighth parameters passed to the three "sqlite3_create_function*" functions, xFunc, xStep and xFinal, are pointers to C-language functions that implement the SQL function or aggregate. A scalar SQL function requires an implementation of the xFunc callback only; NULL pointers must be passed as the xStep and xFinal parameters. An aggregate SQL function requires an implementation of xStep and xFinal and NULL pointer must be passed for xFunc. To delete an existing SQL function or aggregate, pass NULL pointers for all three function callbacks.

  The sixth, seventh, eighth and ninth parameters (xStep, xFinal, xValue and xInverse) passed to sqlite3_create_window_function are pointers to C-language callbacks that implement the new function. xStep and xFinal must both be non-NULL. xValue and xInverse may either both be NULL, in which case a regular aggregate function is created, or must both be non-NULL, in which case the new function may be used as either an aggregate or aggregate window function. More details regarding the implementation of aggregate window functions are available here (`user-defined window functions`).

  If the final parameter to sqlite3_create_function_v2() or sqlite3_create_window_function() is not NULL, then it is the destructor for the application data pointer. The destructor is invoked when the function is deleted, either by being overloaded or when the database connection closes. The destructor is also invoked if the call to sqlite3_create_function_v2() fails. When the destructor callback is invoked, it is passed a single argument which is a copy of the application data pointer which was the fifth parameter to sqlite3_create_function_v2().

  It is permitted to register multiple implementations of the same functions with the same name but with either differing numbers of arguments or differing preferred text encodings. SQLite will use the implementation that most closely matches the way in which the SQL function is used. A function implementation with a non-negative nArg parameter is a better match than a function implementation with a negative nArg.

  A function where the preferred text encoding matches the database encoding is a better match than a function where the encoding is different. A function where the encoding difference is between UTF16le and UTF16be is a closer match than a function where the encoding difference is between UTF8 and UTF16.

  Built-in functions may be overloaded by new application-defined functions.

  An application-defined function is permitted to call other SQLite interfaces. However, such calls must not close the database connection nor finalize or reset the prepared statement in which the function is running.

  Create new user functions.

  </details>

  **Реализация C:** [sqlite3.c:190503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190503)

  Источник: [sqlite3.c:190500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190500) · [sqlite3.h:5708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5708) · [Адаптер LMX: db.lm2:26140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26140)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_d132d1088f54f0e9).

  **По теме:** [DevDocs: sqlite3_create_function](https://devdocs.io/sqlite/c3ref/create_function) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_create_function](https://www.sqlite.org/c3ref/create_function.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\create_function16`](../../docs/core_catalog/bindings/db.lm2#L26639)

  **Форма вызова [`sqlite3_create_function16`](../../docs/core_catalog/bindings/db.lm2#L26639):**

  ```lm2
  db\sql\sqlite3\create_function16(input_db input_zFunctionName input_nArg input_eTextRep input_pApp input_xFunc input_xStep input_xFinal)
  ```

  **Реализация C:** [sqlite3.c:190547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190547)

  Источник: [sqlite3.h:5841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5841) · [Адаптер LMX: db.lm2:26616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26616) · [sqlite3.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-262) · [Адаптер LMX: db.lm2:26616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26616)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_cb1c3cb3c8181415).

  **По теме:** [DevDocs: sqlite3_create_function16](https://devdocs.io/sqlite/c3ref/create_function) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_create_function16](https://www.sqlite.org/c3ref/create_function.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\create_function_v2`](../../docs/core_catalog/bindings/db.lm2#L26135)

  **Форма вызова [`sqlite3_create_function_v2`](../../docs/core_catalog/bindings/db.lm2#L26135):**

  ```lm2
  db\sql\sqlite3\create_function_v2(input_db input_zFunctionName input_nArg input_eTextRep input_pApp input_xFunc input_xStep input_xFinal input_xDestroy)
  ```

  **Реализация C:** [sqlite3.c:190516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190516)

  Источник: [sqlite3.h:5851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5851) · [Адаптер LMX: db.lm2:26110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26110) · [sqlite3.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-262) · [Адаптер LMX: db.lm2:26110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26110)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a454d992d93140a2).

  **По теме:** [DevDocs: sqlite3_create_function_v2](https://devdocs.io/sqlite/c3ref/create_function) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_create_function_v2](https://www.sqlite.org/c3ref/create_function.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\create_module`](../../docs/core_catalog/bindings/db.lm2#L26391)

  Регистрация реализации виртуальной таблицы

  **Форма вызова [`sqlite3_create_module`](../../docs/core_catalog/bindings/db.lm2#L26391):**

  ```lm2
  db\sql\sqlite3\create_module(input_db input_zName input_p input_pClientData)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Register A Virtual Table Implementation

  These routines are used to register a new virtual table module name. Module names must be registered before creating a new virtual table using the module and before using a preexisting virtual table for the module.

  The module name is registered on the database connection specified by the first parameter. The name of the module is given by the second parameter. The third parameter is a pointer to the implementation of the virtual table module. The fourth parameter is an arbitrary client data pointer that is passed through into the xCreate and xConnect methods of the virtual table module when a new virtual table is being created or reinitialized.

  The sqlite3_create_module_v2() interface has a fifth parameter which is a pointer to a destructor for the pClientData. SQLite will invoke the destructor function (if it is not NULL) when SQLite no longer needs the pClientData pointer. The destructor will also be invoked if the call to sqlite3_create_module_v2() fails. The sqlite3_create_module() interface is equivalent to sqlite3_create_module_v2() with a NULL destructor.

  If the third parameter (the pointer to the sqlite3_module object) is NULL then no new module is created and any existing modules with the same name are dropped.

  See also: `sqlite3_drop_modules()`

  </details>

  **Реализация C:** [sqlite3.c:162712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-162712)

  Источник: [sqlite3.h:7984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-7984) · [Адаптер LMX: db.lm2:26377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26377) · [sqlite3.h:8016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8016) · [Адаптер LMX: db.lm2:26377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26377)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_33f58545b6168db9).

  **По теме:** [DevDocs: sqlite3_create_module](https://devdocs.io/sqlite/c3ref/create_module) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_create_module](https://www.sqlite.org/c3ref/create_module.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\create_module_v2`](../../docs/core_catalog/bindings/db.lm2#L26409)

  **Форма вызова [`sqlite3_create_module_v2`](../../docs/core_catalog/bindings/db.lm2#L26409):**

  ```lm2
  db\sql\sqlite3\create_module_v2(input_db input_zName input_p input_pClientData input_xDestroy)
  ```

  **Реализация C:** [sqlite3.c:162727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-162727)

  Источник: [sqlite3.h:8022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8022) · [Адаптер LMX: db.lm2:26396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26396) · [sqlite3.c:8344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-8344)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_9eb114e65b7ef038).

  **По теме:** [DevDocs: sqlite3_create_module_v2](https://devdocs.io/sqlite/c3ref/create_module) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_create_module_v2](https://www.sqlite.org/c3ref/create_module.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\create_window_function`](../../docs/core_catalog/bindings/db.lm2#L26200)

  **Форма вызова [`sqlite3_create_window_function`](../../docs/core_catalog/bindings/db.lm2#L26200):**

  ```lm2
  db\sql\sqlite3\create_window_function(input_db input_zFunctionName input_nArg input_eTextRep input_pApp input_xStep input_xFinal input_xValue input_xInverse input_xDestroy)
  ```

  **Реализация C:** [sqlite3.c:190530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190530)

  Источник: [sqlite3.h:5862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-5862) · [Адаптер LMX: db.lm2:26172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26172) · [sqlite3.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-262) · [Адаптер LMX: db.lm2:26172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26172)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_4b7674e6e82f4ae7).

  **По теме:** [DevDocs: sqlite3_create_window_function](https://devdocs.io/sqlite/c3ref/create_function) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_create_window_function](https://www.sqlite.org/c3ref/create_function.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\declare_vtab`](../../docs/core_catalog/bindings/db.lm2#L25943)

  Объявление схемы виртуальной таблицы

  **Форма вызова [`sqlite3_declare_vtab`](../../docs/core_catalog/bindings/db.lm2#L25943):**

  ```lm2
  db\sql\sqlite3\declare_vtab(input_arg1 input_zSQL)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Declare The Schema Of A Virtual Table

  The xCreate and xConnect methods of a virtual table module call this interface to declare the format (the names and datatypes of the columns) of the virtual tables they implement.

  This function is used to set the schema of a virtual table.  It is only
  * valid to call this function from within the xCreate() or xConnect() of a
  * virtual table module.

  </details>

  **Реализация C:** [sqlite3.c:163419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-163419)

  Источник: [sqlite3.c:163414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-163414) · [sqlite3.h:8094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8094) · [Адаптер LMX: db.lm2:25932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_9bec26b758685e98).

  **По теме:** [DevDocs: sqlite3_declare_vtab](https://devdocs.io/sqlite/c3ref/declare_vtab) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_declare_vtab](https://www.sqlite.org/c3ref/declare_vtab.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\drop_modules`](../../docs/core_catalog/bindings/db.lm2#L26356)

  удаление ненужных реализаций виртуальных таблиц

  **Форма вызова [`sqlite3_drop_modules`](../../docs/core_catalog/bindings/db.lm2#L26356):**

  ```lm2
  db\sql\sqlite3\drop_modules(input_db input_azKeep)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Remove Unnecessary Virtual Table Implementations

  The sqlite3_drop_modules(D,L) interface removes all virtual table modules from database connection D except those named on list L. The L parameter must be either NULL or a pointer to an array of pointers to strings where the array is terminated by a single NULL pointer. If the L parameter is NULL, then all virtual table modules are removed.

  See also: `sqlite3_create_module()`

  External API to drop all virtual-table modules, except those named
  * on the azNames list.

  </details>

  **Реализация C:** [sqlite3.c:162744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-162744)

  Источник: [sqlite3.c:162740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-162740) · [sqlite3.h:8030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8030) · [Адаптер LMX: db.lm2:26345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26345)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_72642a09848bf6db).

  **По теме:** [DevDocs: sqlite3_drop_modules](https://devdocs.io/sqlite/c3ref/drop_modules) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_drop_modules](https://www.sqlite.org/c3ref/drop_modules.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\enable_load_extension`](../../docs/core_catalog/bindings/db.lm2#L27187)

  включить или отключить загрузку расширений

  **Форма вызова [`sqlite3_enable_load_extension`](../../docs/core_catalog/bindings/db.lm2#L27187):**

  ```lm2
  db\sql\sqlite3\enable_load_extension(input_db input_onoff)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Enable Or Disable Extension Loading

  So as not to open security holes in older applications that are unprepared to deal with extension loading, and as a means of disabling extension loading while evaluating user-entered SQL, the following API is provided to turn the `sqlite3_load_extension()` mechanism on and off.

  Extension loading is off by default. Call the sqlite3_enable_load_extension() routine with onoff==1 to turn extension loading on and call it with onoff==0 to turn it back off again.

  This interface enables or disables both the C-API `sqlite3_load_extension()` and the SQL function load_extension(). Use `sqlite3_db_config`(db,`SQLITE_DBCONFIG_ENABLE_LOAD_EXTENSION`,..) to enable or disable only the C-API.

  Security warning: It is recommended that extension loading be enabled using the `SQLITE_DBCONFIG_ENABLE_LOAD_EXTENSION` method rather than this interface, so the load_extension() SQL function remains disabled. This will prevent SQL injections from giving attackers access to extension loading capabilities.

  Enable or disable extension loading.  Extension loading is disabled by
  * default so as not to open security holes in older applications.

  </details>

  **Реализация C:** [sqlite3.c:144463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-144463)

  Источник: [sqlite3.c:144459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-144459) · [sqlite3.h:7630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-7630) · [Адаптер LMX: db.lm2:27175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27175)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_765210a3574f3ad4).

  **По теме:** [DevDocs: sqlite3_enable_load_extension](https://devdocs.io/sqlite/c3ref/enable_load_extension) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_enable_load_extension](https://www.sqlite.org/c3ref/enable_load_extension.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\load_extension`](../../docs/core_catalog/bindings/db.lm2#L26086)

  загрузить расширение

  **Форма вызова [`sqlite3_load_extension`](../../docs/core_catalog/bindings/db.lm2#L26086):**

  ```lm2
  db\sql\sqlite3\load_extension(input_db input_zFile input_zProc input_pzErrMsg)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Load An Extension

  This interface loads an SQLite extension library from the named file.

  The sqlite3_load_extension() interface attempts to load an SQLite extension library contained in the file zFile. If the file cannot be loaded directly, attempts are made to load with various operating-system specific filename extensions added. So for example, if "samplelib" cannot be loaded, then names like "samplelib.so" or "samplelib.dylib" or "samplelib.dll" might be tried also.

  The entry point is zProc. zProc may be 0, in which case SQLite will try to come up with an entry point name on its own. It first tries "sqlite3_extension_init". If that does not work, it tries names of the form "sqlite3_X_init" where X consists of the lower-case equivalent of all ASCII alphabetic characters or all ASCII alphanumeric characters in the filename from the last "/" to the first following "." and omitting any initial "lib".

  The sqlite3_load_extension() interface returns `SQLITE_OK` on success and `SQLITE_ERROR` if something goes wrong. If an error occurs and pzErrMsg is not 0, then the `sqlite3_load_extension()` interface shall attempt to fill *pzErrMsg with error message text stored in memory obtained from `sqlite3_malloc()`. The calling function should free this memory by calling `sqlite3_free()`.

  Extension loading must be enabled using `sqlite3_enable_load_extension()` or `sqlite3_db_config`(db,`SQLITE_DBCONFIG_ENABLE_LOAD_EXTENSION`,1,NULL) prior to calling this API, otherwise an error will be returned.

  Security warning: It is recommended that the `SQLITE_DBCONFIG_ENABLE_LOAD_EXTENSION` method be used to enable only this interface. The use of the `sqlite3_enable_load_extension()` interface should be avoided. This will keep the SQL function load_extension() disabled and prevent SQL injections from giving attackers access to extension loading capabilities.

  See also the load_extension() SQL function.

  </details>

  **Реализация C:** [sqlite3.c:144432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-144432)

  Источник: [sqlite3.h:7579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-7579) · [Адаптер LMX: db.lm2:26072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26072) · [sqlite3.h:7623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-7623) · [Адаптер LMX: db.lm2:26072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26072)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_1b542938561bb8be).

  **По теме:** [DevDocs: sqlite3_load_extension](https://devdocs.io/sqlite/c3ref/load_extension) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_load_extension](https://www.sqlite.org/c3ref/load_extension.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\overload_function`](../../docs/core_catalog/bindings/db.lm2#L26105)

  перегрузка function для виртуальной таблицы

  **Форма вызова [`sqlite3_overload_function`](../../docs/core_catalog/bindings/db.lm2#L26105):**

  ```lm2
  db\sql\sqlite3\overload_function(input_arg1 input_zFuncName input_nArg)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Overload A Function For A Virtual Table

  Virtual tables can provide alternative implementations of functions using the xFindFunction method of the virtual table module. But global versions of those functions must exist in order to be overloaded.

  This API makes sure a global version of a function with a particular name and number of parameters exists. If no such function exists before this API is called, a new function is created. The implementation of the new function always causes an exception to be thrown. So the new function is not good for anything by itself. Its only purpose is to be a placeholder function that can be overloaded by a virtual table.

  Declare that a function has been overloaded by a virtual table.
  *
  * If the function already exists as a regular global function, then
  * this routine is a no-op.  If the function does not exist, then create
  * a new one that always throws a run-time error.
  *
  * When virtual tables intend to provide an overloaded function, they
  * should call this routine to make sure the global function exists.
  * A global function must exist in order for name resolution to work
  * properly.

  </details>

  **Реализация C:** [sqlite3.c:190609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190609)

  Источник: [sqlite3.c:190597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190597) · [sqlite3.h:8104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8104) · [Адаптер LMX: db.lm2:26091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26091)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_cc94764d6cfe1520).

  **По теме:** [DevDocs: sqlite3_overload_function](https://devdocs.io/sqlite/c3ref/overload_function) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_overload_function](https://www.sqlite.org/c3ref/overload_function.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\reset_auto_extension`](../../docs/core_catalog/bindings/db.lm2#L28974)

  Сброс автоматической загрузки расширений

  **Форма вызова [`sqlite3_reset_auto_extension`](../../docs/core_catalog/bindings/db.lm2#L28974):**

  ```lm2
  db\sql\sqlite3\reset_auto_extension()
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Reset Automatic Extension Loading

  This interface disables all automatic extensions previously registered using `sqlite3_auto_extension()`.

  Reset the automatic extension loading mechanism.

  </details>

  **Реализация C:** [sqlite3.c:144590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-144590)

  Источник: [sqlite3.c:144587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-144587) · [sqlite3.h:7707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-7707) · [Адаптер LMX: db.lm2:28968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28968)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_ecd28999897e73ab).

  **По теме:** [DevDocs: sqlite3_reset_auto_extension](https://devdocs.io/sqlite/c3ref/reset_auto_extension) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_reset_auto_extension](https://www.sqlite.org/c3ref/reset_auto_extension.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vfs_find`](../../docs/core_catalog/bindings/db.lm2#L25035)

  object виртуальной файловой системы

  **Форма вызова [`sqlite3_vfs_find`](../../docs/core_catalog/bindings/db.lm2#L25035):**

  ```lm2
  db\sql\sqlite3\vfs_find(input_zVfsName)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Virtual File System Objects

  A virtual filesystem (VFS) is an `sqlite3_vfs` object that SQLite uses to interact with the underlying operating system. Most SQLite builds come with a single default VFS that is appropriate for the host computer. New VFSes can be registered and existing VFSes can be unregistered. The following interfaces are provided.

  The sqlite3_vfs_find() interface returns a pointer to a VFS given its name. Names are case sensitive. Names are zero-terminated UTF-8 strings. If there is no match, a NULL pointer is returned. If zVfsName is NULL then the default VFS is returned.

  New VFSes are registered with sqlite3_vfs_register(). Each new VFS becomes the default VFS if the makeDflt flag is set. The same VFS can be registered multiple times without injury. To make an existing VFS into the default VFS, register it again with the makeDflt flag set. If two different VFSes with the same name are registered, the behavior is undefined. If a VFS is registered with a name that is NULL or an empty string, then the behavior is undefined.

  Unregister a VFS with the sqlite3_vfs_unregister() interface. If the default VFS is unregistered, another VFS is chosen as the default. The choice for the new VFS is arbitrary.

  Locate a VFS by name.  If no name is given, simply return the
  * first VFS on the list.

  </details>

  **Реализация C:** [sqlite3.c:28027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-28027)

  Источник: [sqlite3.c:28023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-28023) · [sqlite3.h:8365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8365) · [Адаптер LMX: db.lm2:25026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25026)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_c39c0f5f2346922f).

  **По теме:** [DevDocs: sqlite3_vfs_find](https://devdocs.io/sqlite/c3ref/vfs_find) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_vfs_find](https://www.sqlite.org/c3ref/vfs_find.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vfs_register`](../../docs/core_catalog/bindings/db.lm2#L28713)

  * Зарегистрируйте VFS в системе. Регистрация одного и того же *VFS несколько раз безвредна. Новый VFS становится значением по умолчанию, если makeDflt имеет значение * true.

  **Форма вызова [`sqlite3_vfs_register`](../../docs/core_catalog/bindings/db.lm2#L28713):**

  ```lm2
  db\sql\sqlite3\vfs_register(input_arg1 input_makeDflt)
  ```

  **Реализация C:** [sqlite3.c:28073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-28073)

  Источник: [sqlite3.c:28068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-28068) · [sqlite3.h:8395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8395) · [Адаптер LMX: db.lm2:28704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28704)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_cac70e656999c107).

  **По теме:** [DevDocs: sqlite3_vfs_register](https://devdocs.io/sqlite/c3ref/vfs_find) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_vfs_register](https://www.sqlite.org/c3ref/vfs_find.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vfs_unregister`](../../docs/core_catalog/bindings/db.lm2#L29995)

  * Отмените регистрацию VFS, чтобы он больше не был доступен.

  **Форма вызова [`sqlite3_vfs_unregister`](../../docs/core_catalog/bindings/db.lm2#L29995):**

  ```lm2
  db\sql\sqlite3\vfs_unregister(input_arg1)
  ```

  <a id="worked-capi_8d4407d8b68419b8"></a>
  **Пример на LMX · `sqlite3_vfs_unregister`**

  Сверим ответ `vfs_unregister` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := db\sql\sqlite3\vfs_unregister(inputSqlite3Vfs1)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [sqlite3.c:28101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-28101)

  Источник: [sqlite3.c:28098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-28098) · [sqlite3.h:8396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8396) · [Адаптер LMX: db.lm2:29989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29989)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_8d4407d8b68419b8).

  **По теме:** [DevDocs: sqlite3_vfs_unregister](https://devdocs.io/sqlite/c3ref/vfs_find) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_vfs_unregister](https://www.sqlite.org/c3ref/vfs_find.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vtab_collation`](../../docs/core_catalog/bindings/db.lm2#L27071)

  определение parameter сортировки для ограничения виртуальной таблицы

  **Форма вызова [`sqlite3_vtab_collation`](../../docs/core_catalog/bindings/db.lm2#L27071):**

  ```lm2
  db\sql\sqlite3\vtab_collation(input_arg1 input_arg2)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Determine The Collation For a Virtual Table Constraint

  This function may only be called from within a call to the xBestIndex method of a virtual table. This function returns a pointer to a string that is the name of the appropriate collation sequence to use for text comparisons on the constraint identified by its arguments.

  The first argument must be the pointer to the `sqlite3_index_info` object that is the first parameter to the xBestIndex() method. The second argument must be an index into the aConstraint[] array belonging to the sqlite3_index_info structure passed to xBestIndex.

  Important: The first parameter must be the same pointer that is passed into the xBestMethod() method. The first parameter may not be a pointer to a different `sqlite3_index_info` object, even an exact copy.

  The return value is computed as follows:

  -  If the constraint comes from a WHERE clause expression that contains a COLLATE operator, then the name of the collation specified by that COLLATE operator is returned.
  -  If there is no COLLATE operator, but the column that is the subject of the constraint specifies an alternative collating sequence via a COLLATE clause on the column definition within the CREATE TABLE statement that was passed into `sqlite3_declare_vtab()`, then the name of that alternative collating sequence is returned.
  -  Otherwise, "BINARY" is returned.

  Return the collating sequence for a constraint passed into xBestIndex.
  *
  * pIdxInfo must be an sqlite3_index_info structure passed into xBestIndex.
  * This routine depends on there being a HiddenIndexInfo structure immediately
  * following the sqlite3_index_info structure.
  *
  * Return a pointer to the collation name:
  *
  *    1. If there is an explicit COLLATE operator on the constraint, return it.
  *
  *    2. Else, if the column has an alternative collation, return that.
  *
  *    3. Otherwise, return "BINARY".

  </details>

  **Реализация C:** [sqlite3.c:174263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-174263)

  Источник: [sqlite3.c:174248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-174248) · [sqlite3.h:10405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-10405) · [Адаптер LMX: db.lm2:27059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27059)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_435f75d82979ea37).

  **По теме:** [DevDocs: sqlite3_vtab_collation](https://devdocs.io/sqlite/c3ref/vtab_collation) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_vtab_collation](https://www.sqlite.org/c3ref/vtab_collation.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vtab_config`](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_8004521cee66e694)

  Конфигурация интерфейса виртуальной таблицы

  **Форма вызова `sqlite3_vtab_config`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Virtual Table Interface Configuration

  This function may be called by either the xConnect or xCreate method of a virtual table implementation to configure various facets of the virtual table interface.

  If this interface is invoked outside the context of an xConnect or xCreate virtual table method then the behavior is undefined.

  In the call sqlite3_vtab_config(D,C,...) the D parameter is the database connection in which the virtual table is being created and which is passed in as the first argument to the xConnect or xCreate method that is invoking sqlite3_vtab_config(). The C parameter is one of the virtual table configuration options. The presence and meaning of parameters after C depend on which virtual table configuration option is used.

  </details>

  **Реализация C:** [sqlite3.c:163954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-163954)

  Источник: [sqlite3.h:10271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-10271) · [Описание LMX: base_sqlite3.lmx:372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_sqlite3.lmx&lang=ru#line-372) · [sqlite3.h:10289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-10289) · [Описание LMX: base_sqlite3.lmx:372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_sqlite3.lmx&lang=ru#line-372)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_8004521cee66e694).

  **По теме:** [DevDocs: sqlite3_vtab_config](https://devdocs.io/sqlite/c3ref/vtab_config) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_vtab_config](https://www.sqlite.org/c3ref/vtab_config.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vtab_distinct`](../../docs/core_catalog/bindings/db.lm2#L29456)

  Определите, является ли запрос к виртуальной таблице DISTINCT

  **Форма вызова [`sqlite3_vtab_distinct`](../../docs/core_catalog/bindings/db.lm2#L29456):**

  ```lm2
  db\sql\sqlite3\vtab_distinct(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Determine if a virtual table query is DISTINCT

  This API may only be used from within an xBestIndex method (`xBestIndex`) of a virtual table implementation. The result of calling this interface from outside of xBestIndex() is undefined and probably harmful.

  The sqlite3_vtab_distinct() interface returns an integer between 0 and 3. The integer returned by sqlite3_vtab_distinct() gives the virtual table additional information about how the query planner wants the output to be ordered. As long as the virtual table can meet the ordering requirements of the query planner, it may set the "orderByConsumed" flag.

  -  If the sqlite3_vtab_distinct() interface returns 0, that means that the query planner needs the virtual table to return all rows in the sort order defined by the "nOrderBy" and "aOrderBy" fields of the `sqlite3_index_info` object. This is the default expectation. If the virtual table outputs all rows in sorted order, then it is always safe for the xBestIndex method to set the "orderByConsumed" flag, regardless of the return value from sqlite3_vtab_distinct().
  -  If the sqlite3_vtab_distinct() interface returns 1, that means that the query planner does not need the rows to be returned in sorted order as long as all rows with the same values in all columns identified by the "aOrderBy" field are adjacent. This mode is used when the query planner is doing a GROUP BY.
  -  If the sqlite3_vtab_distinct() interface returns 2, that means that the query planner does not need the rows returned in any particular order, as long as rows with the same values in all columns identified by "aOrderBy" are adjacent. Furthermore, when two or more rows contain the same values for all columns identified by "colUsed", all but one such row may optionally be omitted from the result. The virtual table is not required to omit rows that are duplicates over the "colUsed" columns, but if the virtual table can do that without too much extra effort, it could potentially help the query to run faster. This mode is used for a DISTINCT query.
  -  If the sqlite3_vtab_distinct() interface returns 3, that means the virtual table must return rows in the order defined by "aOrderBy" as if the sqlite3_vtab_distinct() interface had returned 0. However if two or more rows in the result have the same values for all columns identified by "colUsed", then all but one such row may optionally be omitted. Like when the return value is 2, the virtual table is not required to omit rows that are duplicates over the "colUsed" columns, but if the virtual table can do that without too much extra effort, it could potentially help the query to run faster. This mode is used for queries that have both DISTINCT and ORDER BY clauses.

  The following table summarizes the conditions under which the virtual table is allowed to set the "orderByConsumed" flag based on the value returned by sqlite3_vtab_distinct(). This table is a restatement of the previous four paragraphs:

  <table border=1 cellspacing=0 cellpadding=10 width="90%"> <tr> <td valign="top">sqlite3_vtab_distinct() return value <td valign="top">Rows are returned in aOrderBy order <td valign="top">Rows with the same value in all aOrderBy columns are adjacent <td valign="top">Duplicates over all colUsed columns may be omitted <tr><td>0<td>yes<td>yes<td>no <tr><td>1<td>no<td>yes<td>no <tr><td>2<td>no<td>yes<td>yes <tr><td>3<td>yes<td>yes<td>yes </table>

  For the purposes of comparing virtual table output values to see if the values are the same value for sorting purposes, two NULL values are considered to be the same. In other words, the comparison operator is "IS" (or "IS NOT DISTINCT FROM") and not "==".

  If a virtual table implementation is unable to meet the requirements specified above, then it must not set the "orderByConsumed" flag in the `sqlite3_index_info` object or an incorrect answer may result.

  A virtual table implementation is always free to return rows in any order it wants, as long as the "orderByConsumed" flag is not set. When the "orderByConsumed" flag is unset, the query planner will add extra bytecode to ensure that the final results returned by the SQL query are ordered correctly. The use of the "orderByConsumed" flag and the sqlite3_vtab_distinct() interface is merely an optimization.

  Careful use of the sqlite3_vtab_distinct() interface and the "orderByConsumed" flag might help queries against a virtual table to run faster. Being overly aggressive and setting the "orderByConsumed" flag when it is not valid to do so, on the other hand, might cause SQLite to return incorrect results.

  Return true if ORDER BY clause may be handled as DISTINCT.

  </details>

  **Реализация C:** [sqlite3.c:174338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-174338)

  Источник: [sqlite3.c:174335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-174335) · [sqlite3.h:10440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-10440) · [Адаптер LMX: db.lm2:29447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29447)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_71b5daf6e387da22).

  **По теме:** [DevDocs: sqlite3_vtab_distinct](https://devdocs.io/sqlite/c3ref/vtab_distinct) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_vtab_distinct](https://www.sqlite.org/c3ref/vtab_distinct.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vtab_in`](../../docs/core_catalog/bindings/db.lm2#L27089)

  Идентификация и обработка ограничений IN в xBestIndex

  **Форма вызова [`sqlite3_vtab_in`](../../docs/core_catalog/bindings/db.lm2#L27089):**

  ```lm2
  db\sql\sqlite3\vtab_in(input_arg1 input_iCons input_bHandle)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Identify and handle IN constraints in xBestIndex

  This interface may only be used from within an xBestIndex() method (`xBestIndex`) of a virtual table implementation. The result of invoking this interface from any other context is undefined and probably harmful.

  A constraint on a virtual table of the form "column IN (...) (`IN operator`)" is communicated to the xBestIndex method as a `SQLITE_INDEX_CONSTRAINT_EQ` constraint. If xBestIndex wants to use this constraint, it must set the corresponding aConstraintUsage[].argvIndex to a positive integer. Then, under the usual mode of handling IN operators, SQLite generates bytecode that invokes the xFilter() method (`xFilter`) once for each value on the right-hand side of the IN operator. Thus the virtual table only sees a single value from the right-hand side of the IN operator at a time.

  In some cases, however, it would be advantageous for the virtual table to see all values on the right-hand of the IN operator all at once. The sqlite3_vtab_in() interfaces facilitates this in two ways:

  -  A call to sqlite3_vtab_in(P,N,-1) will return true (non-zero) if and only if the P->aConstraint (`sqlite3_index_info`)[N] constraint is an IN operator that can be processed all at once. In other words, sqlite3_vtab_in() with -1 in the third argument is a mechanism by which the virtual table can ask SQLite if all-at-once processing of the IN operator is even possible.

  -  A call to sqlite3_vtab_in(P,N,F) with F==1 or F==0 indicates to SQLite that the virtual table does or does not want to process the IN operator all-at-once, respectively. Thus when the third parameter (F) is non-negative, this interface is the mechanism by which the virtual table tells SQLite how it wants to process the IN operator.

  The sqlite3_vtab_in(P,N,F) interface can be invoked multiple times within the same xBestIndex method call. For any given P,N pair, the return value from sqlite3_vtab_in(P,N,F) will always be the same within the same xBestIndex call. If the interface returns true (non-zero), that means that the constraint is an IN operator that can be processed all-at-once. If the constraint is not an IN operator or cannot be processed all-at-once, then the interface returns false.

  All-at-once processing of the IN operator is selected if both of the following conditions are met:

  -  The P->aConstraintUsage[N].argvIndex value is set to a positive integer. This is how the virtual table tells SQLite that it wants to use the N-th constraint.

  -  The last call to sqlite3_vtab_in(P,N,F) for which F was non-negative had F>=1.

  If either or both of the conditions above are false, then SQLite uses the traditional one-at-a-time processing strategy for the IN constraint. If both conditions are true, then the argvIndex-th parameter to the xFilter method will be an `sqlite3_value` that appears to be NULL, but which can be passed to `sqlite3_vtab_in_first()` and `sqlite3_vtab_in_next()` to find all values on the right-hand side of the IN constraint.

  Return true if constraint iCons is really an IN(...) constraint, or
  * false otherwise. If iCons is an IN(...) constraint, set (if bHandle!=0)
  * or clear (if bHandle==0) the flag to handle it using an iterator.

  </details>

  **Реализация C:** [sqlite3.c:174283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-174283)

  Источник: [sqlite3.c:174278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-174278) · [sqlite3.h:10535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-10535) · [Адаптер LMX: db.lm2:27076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27076)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_f398c596bc8a5f45).

  **По теме:** [DevDocs: sqlite3_vtab_in](https://devdocs.io/sqlite/c3ref/vtab_in) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_vtab_in](https://www.sqlite.org/c3ref/vtab_in.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vtab_in_first`](../../docs/core_catalog/bindings/db.lm2#L28689)

  Найдите все элементы в правой части ограничения IN.

  **Форма вызова [`sqlite3_vtab_in_first`](../../docs/core_catalog/bindings/db.lm2#L28689):**

  ```lm2
  db\sql\sqlite3\vtab_in_first(input_pVal input_ppOut)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Find all elements on the right-hand side of an IN constraint.

  These interfaces are only useful from within the xFilter() method (`xFilter`) of a virtual table implementation. The result of invoking these interfaces from any other context is undefined and probably harmful.

  The X parameter in a call to sqlite3_vtab_in_first(X,P) or sqlite3_vtab_in_next(X,P) should be one of the parameters to the xFilter method which invokes these routines, and specifically a parameter that was previously selected for all-at-once IN constraint processing using the `sqlite3_vtab_in()` interface in the xBestIndex method (`xBestIndex`). If the X parameter is not an xFilter argument that was selected for all-at-once IN constraint processing, then these routines return `SQLITE_ERROR`.

  Use these routines to access all values on the right-hand side of the IN constraint using code like the following:

  for(rc=sqlite3_vtab_in_first(pList, &pVal); rc==SQLITE_OK && pVal; rc=sqlite3_vtab_in_next(pList, &pVal) ){ // do something with pVal } if( rc!=SQLITE_DONE ){ // an error has occurred }

  On success, the sqlite3_vtab_in_first(X,P) and sqlite3_vtab_in_next(X,P) routines return SQLITE_OK and set *P to point to the first or next value on the RHS of the IN constraint. If there are no more values on the right hand side of the IN constraint, then *P is set to NULL and these routines return `SQLITE_DONE`. The return value might be some other value, such as SQLITE_NOMEM, in the event of a malfunction.

  The *ppOut values returned by these routines are only valid until the next call to either of these routines or until the end of the xFilter method from which these routines were called. If the virtual table implementation needs to retain the *ppOut values for longer, it must make copies. The *ppOut values are protected (`protected sqlite3_value`).

  Set the iterator value pVal to point to the first value in the set.
  * Set (*ppOut) to point to this value before returning.

  </details>

  **Реализация C:** [sqlite3.c:94398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94398)

  Источник: [sqlite3.c:94394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94394) · [sqlite3.h:10608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-10608) · [Адаптер LMX: db.lm2:28677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28677)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_2bf073cd39c96c05).

  **По теме:** [DevDocs: sqlite3_vtab_in_first](https://devdocs.io/sqlite/c3ref/vtab_in_first) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_vtab_in_first](https://www.sqlite.org/c3ref/vtab_in_first.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vtab_in_next`](../../docs/core_catalog/bindings/db.lm2#L28699)

  * Установите значение iterator pVal, чтобы оно указывало на следующее значение в наборе. * Установите (*ppOut), чтобы указать на это значение перед возвратом.

  **Форма вызова [`sqlite3_vtab_in_next`](../../docs/core_catalog/bindings/db.lm2#L28699):**

  ```lm2
  db\sql\sqlite3\vtab_in_next(input_pVal input_ppOut)
  ```

  **Реализация C:** [sqlite3.c:94406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94406)

  Источник: [sqlite3.c:94402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94402) · [sqlite3.h:10654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-10654) · [Адаптер LMX: db.lm2:28677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28677)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3246dd7ed98745e9).

  **По теме:** [DevDocs: sqlite3_vtab_in_next](https://devdocs.io/sqlite/c3ref/vtab_in_first) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_vtab_in_next](https://www.sqlite.org/c3ref/vtab_in_first.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vtab_nochange`](../../docs/core_catalog/bindings/db.lm2#L29391)

  определить, предназначен ли доступ к столбцу виртуальной таблицы для UPDATE

  **Форма вызова [`sqlite3_vtab_nochange`](../../docs/core_catalog/bindings/db.lm2#L29391):**

  ```lm2
  db\sql\sqlite3\vtab_nochange(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Determine If Virtual Table Column Access Is For UPDATE

  If the sqlite3_vtab_nochange(X) routine is called within the xColumn method of a virtual table, then it might return true if the column is being fetched as part of an UPDATE operation during which the column value will not change. The virtual table implementation can use this hint as permission to substitute a return value that is less expensive to compute and that the corresponding xUpdate method understands as a "no-change" value.

  If the xColumn method calls sqlite3_vtab_nochange() and finds that the column is not changed by the UPDATE statement, then the xColumn method can optionally return without setting a result, without calling any of the sqlite3_result_xxxxx() interfaces (`sqlite3_result_int`). In that case, sqlite3_value_nochange(X) will return true for the same column in the xUpdate method.

  The sqlite3_vtab_nochange() routine is an optimization. Virtual table implementations should continue to give a correct answer even if the sqlite3_vtab_nochange() interface were to always return false. In the current implementation, the sqlite3_vtab_nochange() interface does always returns false for the enhanced UPDATE FROM statement.

  If this routine is invoked from within an xColumn method of a virtual
  * table, then it returns true if and only if the the call is during an
  * UPDATE operation and the value of the column will not be modified
  * by the UPDATE.
  *
  * If this routine is called from any context other than within the
  * xColumn method of a virtual table, then the return value is meaningless
  * and arbitrary.
  *
  * Virtual table implements might use this routine to optimize their
  * performance by substituting a NULL result, or some other light-weight
  * value, as a signal to the xUpdate routine that the column is unchanged.

  </details>

  **Реализация C:** [sqlite3.c:94319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94319)

  Источник: [sqlite3.c:94305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94305) · [sqlite3.h:10379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-10379) · [Адаптер LMX: db.lm2:29372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29372)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_90b5ffe7716920f9).

  **По теме:** [DevDocs: sqlite3_vtab_nochange](https://devdocs.io/sqlite/c3ref/vtab_nochange) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_vtab_nochange](https://www.sqlite.org/c3ref/vtab_nochange.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vtab_on_conflict`](../../docs/core_catalog/bindings/db.lm2#L29195)

  определение политики конфликта виртуальных таблиц

  **Форма вызова [`sqlite3_vtab_on_conflict`](../../docs/core_catalog/bindings/db.lm2#L29195):**

  ```lm2
  db\sql\sqlite3\vtab_on_conflict(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Determine The Virtual Table Conflict Policy

  This function may only be called from within a call to the xUpdate method of a virtual table implementation for an INSERT or UPDATE operation. The value returned is one of `SQLITE_ROLLBACK`, `SQLITE_IGNORE`, `SQLITE_FAIL`, `SQLITE_ABORT`, or `SQLITE_REPLACE`, according to the ON CONFLICT mode of the SQL statement that triggered the call to the xUpdate method of the virtual table.

  Return the ON CONFLICT resolution mode in effect for the virtual
  * table update operation currently in progress.
  *
  * The results of this routine are undefined unless it is called from
  * within an xUpdate method.

  </details>

  **Реализация C:** [sqlite3.c:163936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-163936)

  Источник: [sqlite3.c:163929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-163929) · [sqlite3.h:10367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-10367) · [Адаптер LMX: db.lm2:29079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29079)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_dcd37d9098dd0fa7).

  **По теме:** [DevDocs: sqlite3_vtab_on_conflict](https://devdocs.io/sqlite/c3ref/vtab_on_conflict) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_vtab_on_conflict](https://www.sqlite.org/c3ref/vtab_on_conflict.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

[Все группы операторов](../operators.ru.md)
