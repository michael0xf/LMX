# Базы данных SQL

Базы данных SQL — библиотеки Apache APR-util, libpq и SQLite.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\sql`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SQLite | [Справка](../../docs/core_catalog/bindings/base_sqlite3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L24690) | Встраиваемые SQL-базы, подготовленные запросы, транзакции и расширения. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L21313) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libpq | [Справка](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L21951) | Подключение к PostgreSQL, выполнение SQL-запросов и чтение результатов. |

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

- [`db\sql\PQcancelReset`](../../docs/core_catalog/bindings/db.lm2#L23879)

  PQcancelReset

  **Форма вызова [`PQcancelReset`](../../docs/core_catalog/bindings/db.lm2#L23879):**

  ```lm2
  db\sql\postgresql_libpq\PQcancelReset(input_cancelConn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-cancel.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-337)

  Источник: [fe-cancel.c:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L330) · [libpq-fe.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L382)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_607ebb38b6676160).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancelReset](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQclosePrepared`](../../docs/core_catalog/bindings/db.lm2#L22834)

  Закрыть подготовленные заявления и порталы

  **Форма вызова [`PQclosePrepared`](../../docs/core_catalog/bindings/db.lm2#L22834):**

  ```lm2
  db\sql\postgresql_libpq\PQclosePrepared(input_conn input_stmt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:2538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2538)

  Источник: [fe-exec.c:2526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2526) · [libpq-fe.h:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L616)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_7fb238ddd3fa4ec1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQclosePrepared](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQdescribePrepared`](../../docs/core_catalog/bindings/db.lm2#L22841)

  Описать подготовленные заявления и порталы

  **Форма вызова [`PQdescribePrepared`](../../docs/core_catalog/bindings/db.lm2#L22841):**

  ```lm2
  db\sql\postgresql_libpq\PQdescribePrepared(input_conn input_stmt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:2472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2472)

  Источник: [fe-exec.c:2458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2458) · [libpq-fe.h:610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L610)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_3017c31eab3c2758).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQdescribePrepared](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQexec`](../../docs/core_catalog/bindings/db.lm2#L22801)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp). Пример не запускался (NOT_RUN). Условия запуска: PostgreSQL и conninfo в argv либо переменных окружения PG*; по умолчанию dbname=postgres.

  **Форма вызова [`PQexec`](../../docs/core_catalog/bindings/db.lm2#L22801):**

  ```lm2
  db\sql\postgresql_libpq\PQexec(input_conn input_query)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2279)

  Источник: [fe-exec.c:2267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2267) · [libpq-fe.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L485)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_d8646e2ff435cf8c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQexec](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQexecPrepared`](../../docs/core_catalog/bindings/db.lm2#L23019)

  PQexecPrepared Как и PQexec, но выполняет заранее подготовленный оператор, используя расширенный протокол запросов, чтобы мы могли передавать parameter.

  **Форма вызова [`PQexecPrepared`](../../docs/core_catalog/bindings/db.lm2#L23019):**

  ```lm2
  db\sql\postgresql_libpq\PQexecPrepared(input_conn input_stmtName input_nParams input_paramValues input_paramLengths input_paramFormats input_resultFormat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:2340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2340)

  Источник: [fe-exec.c:2334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2334) · [libpq-fe.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L498)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_bb1789318fb9f97d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQexecPrepared](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQprepare`](../../docs/core_catalog/bindings/db.lm2#L22949)

  PQprepare Создает подготовленный оператор, отправляя сообщение синтаксического анализа.

  **Форма вызова [`PQprepare`](../../docs/core_catalog/bindings/db.lm2#L22949):**

  ```lm2
  db\sql\postgresql_libpq\PQprepare(input_conn input_stmtName input_query input_nParams input_paramTypes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:2323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2323)

  Источник: [fe-exec.c:2311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2311) · [libpq-fe.h:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L495)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_bc7928d0325a346f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQprepare](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsendClosePrepared`](../../docs/core_catalog/bindings/db.lm2#L22814)

  PQsendClosePrepared Отправьте команду Close Statement, но не ждите ее завершения.

  **Результат:** 1 в случае успешной отправки 0 в случае ошибки (установлен conn->errorMessage)

  **Форма вызова [`PQsendClosePrepared`](../../docs/core_catalog/bindings/db.lm2#L22814):**

  ```lm2
  db\sql\postgresql_libpq\PQsendClosePrepared(input_conn input_stmt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:2573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2573)

  Источник: [fe-exec.c:2565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2565) · [libpq-fe.h:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L619)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_18d98ab5b962c8d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendClosePrepared](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsendDescribePrepared`](../../docs/core_catalog/bindings/db.lm2#L22822)

  PQsendDescribePrepared Отправьте команду описания оператора, но не ждите ее завершения.

  **Результат:** 1 в случае успешной отправки 0 в случае ошибки (установлен conn->errorMessage)

  **Форма вызова [`PQsendDescribePrepared`](../../docs/core_catalog/bindings/db.lm2#L22822):**

  ```lm2
  db\sql\postgresql_libpq\PQsendDescribePrepared(input_conn input_stmt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:2508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2508)

  Источник: [fe-exec.c:2500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2500) · [libpq-fe.h:613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L613)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_45aaef07403f834e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendDescribePrepared](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsendPrepare`](../../docs/core_catalog/bindings/db.lm2#L22931)

  PQsendPrepare Отправьте сообщение синтаксического анализа, но не ждите его завершения.

  **Результат:** 1 в случае успешной отправки 0 в случае ошибки (установлен conn->errorMessage)

  **Форма вызова [`PQsendPrepare`](../../docs/core_catalog/bindings/db.lm2#L22931):**

  ```lm2
  db\sql\postgresql_libpq\PQsendPrepare(input_conn input_stmtName input_query input_nParams input_paramTypes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:1553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1553)

  Источник: [fe-exec.c:1545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L1545) · [libpq-fe.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L518)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_f7b62e287666405b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendPrepare](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsendQuery`](../../docs/core_catalog/bindings/db.lm2#L22789)

  Интерфейс для множественных результатов или асинхронных запросов

  **Результат:** 1 в случае успешной отправки 0 в случае ошибки (установлен conn->errorMessage)

  PQsendQueryContinue — это неэкспортируемая версия, которая ведет себя идентично, за исключением того, что она не сбрасывает conn->errorMessage.

  **Форма вызова [`PQsendQuery`](../../docs/core_catalog/bindings/db.lm2#L22789):**

  ```lm2
  db\sql\postgresql_libpq\PQsendQuery(input_conn input_query)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:1433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1433)

  Источник: [fe-exec.c:1422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L1422) · [libpq-fe.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L506)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_21d3c3e6b8fb80da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendQuery](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsendQueryPrepared`](../../docs/core_catalog/bindings/db.lm2#L22996)

  PQsendQueryPrepared Как и PQsendQuery, но выполняет заранее подготовленный оператор, используя расширенный протокол запроса, чтобы мы могли передавать parameter.

  **Форма вызова [`PQsendQueryPrepared`](../../docs/core_catalog/bindings/db.lm2#L22996):**

  ```lm2
  db\sql\postgresql_libpq\PQsendQueryPrepared(input_conn input_stmtName input_nParams input_paramValues input_paramLengths input_paramFormats input_resultFormat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1650)

  Источник: [fe-exec.c:1644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L1644) · [libpq-fe.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L521)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_58f09a7b71f4a2ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendQueryPrepared](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\dbd_pquery`](../../docs/core_catalog/bindings/db.lm2#L21741)

  apr_dbd_pquery: запрос с использованием подготовленного оператора + аргументы

  **Результат:** 0 для кода успеха или ошибки.

  **Форма вызова [`apr_dbd_pquery`](../../docs/core_catalog/bindings/db.lm2#L21741):**

  ```lm2
  db\sql\apr_util\dbd_pquery(input_driver input_pool input_handle input_nrows input_statement input_nargs input_args)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_dbd.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-478)

  Источник: [apr_dbd.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L401) · [apr_dbd.h:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L412)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_4306b2ba5257e0f7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_prepare`](../../docs/core_catalog/bindings/db.lm2#L21717)

  apr_dbd_prepare: подготовить заявление

  **Результат:** 0 для кода успеха или ошибки.

  **Форма вызова [`apr_dbd_prepare`](../../docs/core_catalog/bindings/db.lm2#L21717):**

  ```lm2
  db\sql\apr_util\dbd_prepare(input_driver input_pool input_handle input_query input_label input_statement)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_dbd.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-367)

  Источник: [apr_dbd.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L367) · [apr_dbd.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L395)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_ca87bd9112208903).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_pselect`](../../docs/core_catalog/bindings/db.lm2#L21854)

  apr_dbd_pselect: выберите с помощью подготовленного оператора + аргументы

  **Результат:** 0 для кода успеха или ошибки.

  **Форма вызова [`apr_dbd_pselect`](../../docs/core_catalog/bindings/db.lm2#L21854):**

  ```lm2
  db\sql\apr_util\dbd_pselect(input_driver input_pool input_handle input_res input_statement input_random input_nargs input_args)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_dbd.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-487)

  Источник: [apr_dbd.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L417) · [apr_dbd.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L429)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_301b14438ea34b9d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_query`](../../docs/core_catalog/bindings/db.lm2#L21554)

  apr_dbd_query: выполнить запрос SQL, который не возвращает набор результатов.

  **Результат:** 0 для кода успеха или ошибки.

  **Форма вызова [`apr_dbd_query`](../../docs/core_catalog/bindings/db.lm2#L21554):**

  ```lm2
  db\sql\apr_util\dbd_query(input_driver input_handle input_nrows input_statement)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_dbd.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-307)

  Источник: [apr_dbd.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L263) · [apr_dbd.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L271)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_2dfcaea9b96b059f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\exec`](../../docs/core_catalog/bindings/db.lm2#L26354)

  * CAPI3REF: интерфейс одноэтапного выполнения запроса * METHOD: sqlite3 * * Интерфейс sqlite3_exec() представляет собой удобную оболочку * [sqlite3_prepare_v2()], [sqlite3_step()], and [sqlite3_finalize()], * которая позволяет приложению запускать несколько операторов SQL * без необходимости использования большого количества Код С. * * ^Интерфейс sqlite3_exec() запускает ноль или более UTF-8 encoded, * операторы SQL, разделенные точкой с запятой, передаваемые во второй argument, * в context [соединения с базой данных], передаваемого в качестве первого * argument. ^Если callback третьего argument * sqlite3_exec() не равна NULL, то она вызывается для каждой строки результата *, выходящей из оцененных операторов SQL. ^Четвертый argument * sqlite3_exec() передается в первый argument каждого * вызова callback. ^Если pointer callback на sqlite3_exec() * равен NULL, то callback никогда не вызывается, а строки результатов * игнорируются. * * ^Если при оценке операторов SQL, переданных в * sqlite3_exec(), возникает ошибка, то выполнение текущего оператора останавливается, а * последующие операторы пропускаются. ^Если 5-й parameter sqlite3_exec() * не равен NULL, то любое сообщение об ошибке записывается в memory, полученную * из [sqlite3_malloc()] и передаваемую обратно через 5-й parameter. * Чтобы избежать утечек memory, приложение должно вызывать [sqlite3_free()] * для строк сообщения об ошибке, возвращаемых через 5-й parameter * sqlite3_exec() после того, как строка сообщения об ошибке больше не нужна. * ^Если 5-й parameter sqlite3_exec() не равен NULL и ошибок * не возникает, то sqlite3_exec() перед возвратом устанавливает pointer в своем 5-м parameter на * NULL. * * ^Если callback sqlite3_exec() возвращает ненулевое значение, подпрограмма sqlite3_exec() * возвращает SQLITE_ABORT без повторного вызова callback и * без выполнения каких-либо последующих операторов SQL. * * ^Второй argument callback sqlite3_exec() — это * количество столбцов в результате. ^Третий argument callback sqlite3_exec() * представляет собой array pointer на строки, полученные как бы из * [sqlite3_column_text()], по одному на каждый столбец. ^Если элементом * строки результата является NULL, то соответствующим строковым pointer для callback * sqlite3_exec() является pointer NULL. ^Четвертый argument callback * sqlite3_exec() представляет собой array pointer на строки, где каждая запись * представляет имя соответствующего столбца результата, полученное * из [sqlite3_column_name()]. * * ^Если второй parameter sqlite3_exec() является pointer NULL, pointer * на пустую строку или pointer, содержащим только пробелы и/или комментарии * SQL, то операторы SQL не оцениваются и база данных * не изменяется. * * Ограничения: * * <ul> * <li> Приложение должно гарантировать, что первый parameter sqlite3_exec() * является действительным и открытым [соединение с базой данных]. * <li> Приложение не должно закрывать [соединение с базой данных], * указанное в первом parameter sqlite3_exec(), во время работы sqlite3_exec(). * <li> Приложение не должно изменять текст оператора SQL, * переданный во второй parameter sqlite3_exec(), во время работы sqlite3_exec(). * <li> Приложение не должно разыменовывать array или pointer на строки, * переданные в качестве третьего и четвертого parameter callback после возврата. * </ul>

  **Форма вызова [`sqlite3_exec`](../../docs/core_catalog/bindings/db.lm2#L26354):**

  ```lm2
  db\sql\sqlite3\exec(input_arg1 input_sql input_callback input_arg4 input_errmsg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:142838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-142838)

  Источник: [sqlite3.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L366) · [sqlite3.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L430)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_d4598a6a337d4a98).

  **По теме:** [DevDocs: sqlite3_exec](https://devdocs.io/sqlite/c3ref/exec) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_exec](https://www.sqlite.org/c3ref/exec.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\finalize`](../../docs/core_catalog/bindings/db.lm2#L29457)

  * CAPI3REF: Уничтожить object подготовленного оператора * DESTRUCTOR: sqlite3_stmt * * ^function sqlite3_finalize() вызывается для удаления [подготовленного оператора]. * ^Если последняя оценка оператора не выявила ошибок * или если оператор никогда не вычислялся, то sqlite3_finalize() возвращает * SQLITE_OK. ^Если последняя оценка оператора S не удалась, то * sqlite3_finalize(S) возвращает соответствующий [error code] или * [расширенный error code]. * * ^Процедуру sqlite3_finalize(S) можно вызвать в любой момент * жизненного цикла [подготовленного оператора] S: * до того, как оператор S когда-либо будет вычислен, после * одного или нескольких вызовов [sqlite3_reset()] или после любого вызова * [sqlite3_step()] независимо от того, * завершилось ли выполнение оператора. * * ^Вызов sqlite3_finalize() для pointer NULL является безобидным бездействием. * * Приложение должно финализировать каждый [подготовленный оператор], чтобы избежать * утечек ресурсов. Серьезной ошибкой является попытка приложения использовать * подготовленный оператор после его завершения. Любое использование подготовленного * оператора после его финализации может привести к неопределенному и * нежелательному поведению, такому как сбои сегментов и повреждение heap.

  **Форма вызова [`sqlite3_finalize`](../../docs/core_catalog/bindings/db.lm2#L29457):**

  ```lm2
  db\sql\sqlite3\finalize(input_pStmt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93349)

  Источник: [sqlite3.c:93340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93340) · [sqlite3.h:5640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5640)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_8067b64f25a36e2b).

  **По теме:** [DevDocs: sqlite3_finalize](https://devdocs.io/sqlite/c3ref/finalize) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_finalize](https://www.sqlite.org/c3ref/finalize.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\next_stmt`](../../docs/core_catalog/bindings/db.lm2#L27272)

  * CAPI3REF: найти следующий подготовленный оператор * METHOD: sqlite3 * * ^Этот интерфейс возвращает pointer на следующий [подготовленный оператор] после * pStmt, связанный с [соединением с базой данных] pDb. ^Если pStmt — это NULL *, то этот интерфейс возвращает pointer на первый подготовленный оператор *, связанный с подключением к базе данных pDb. ^Если ни один подготовленный оператор * не удовлетворяет условиям этой процедуры, она возвращает NULL. * * pointer D [соединение с базой данных] в вызове * [sqlite3_next_stmt(D,S)] должен ссылаться на соединение с открытой * базой данных и, в частности, не должен быть pointer NULL.

  **Форма вызова [`sqlite3_next_stmt`](../../docs/core_catalog/bindings/db.lm2#L27272):**

  ```lm2
  db\sql\sqlite3\next_stmt(input_pDb input_pStmt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:95438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95438)

  Источник: [sqlite3.c:95432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95432) · [sqlite3.h:7148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7148)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_c7cbab6993113a77).

  **По теме:** [DevDocs: sqlite3_next_stmt](https://devdocs.io/sqlite/c3ref/next_stmt) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_next_stmt](https://www.sqlite.org/c3ref/next_stmt.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\prepare`](../../docs/core_catalog/bindings/db.lm2#L26092)

  * CAPI3REF: Компиляция operator SQL * KEYWORDS: {compiler operator SQL} * METHOD: sqlite3 * CONSTRUCTOR: sqlite3_stmt * * Чтобы выполнить operator SQL, его необходимо сначала скомпилировать в * программу с byte-кодом используя одну из этих процедур. Или, другими словами, эти подпрограммы * являются конструкторами object [подготовленный operator]. * * Предпочтительной процедурой является [sqlite3_prepare_v2()]. Интерфейс * [sqlite3_prepare()] является устаревшим, и его следует избегать. * [sqlite3_prepare_v3()] имеет дополнительную * [SQLITE_PREPARE_FROM_DDL|"prepFlags" option], которая иногда * необходима для особых целей или для передачи ограничений безопасности. * * Использование интерфейсов UTF-8  является предпочтительным, поскольку SQLite в настоящее время * выполняет весь анализ с использованием UTF-8. . Интерфейсы UTF-16  предоставляются * для удобства. Интерфейсы UTF-16  работают путем преобразования входного текста * в UTF-8,  с последующим вызовом соответствующего интерфейса UTF-8 . * * Первый argument, "db", представляет собой [соединение с базой данных], * полученное в результате предыдущего успешного вызова [sqlite3_open()], [sqlite3_open_v2()] or * [sqlite3_open16()]. Соединение с базой данных не должно быть закрыто. * * Второй argument, "zSql", представляет собой компилируемый operator, закодированный * либо как UTF-8 , либо как UTF-16. . В интерфейсах sqlite3_prepare(), sqlite3_prepare_v2(), *  и sqlite3_prepare_v3() * используются UTF-8,  и sqlite3_prepare16(), sqlite3_prepare16_v2(), * and. sqlite3_prepare16_v3() использует UTF-16. * * ^Если argument nByte отрицательный, то zSql считывается до * первого нулевого терминатора. ^Если nByte положителен, то это * максимальное количество byte, прочитанных из zSql. Когда nByte положителен, zSql читается * до первого нулевого терминатора или до тех пор, пока не будут прочитаны byte nByte, * в зависимости от того, что наступит раньше. ^Если nByte равен нулю, то подготовленный operator * не генерируется. * Если вызывающая сторона знает, что предоставленная string завершается нулем, то * существует небольшое преимущество в производительности при передаче parameter nByte, который * представляет собой количество byte во входной string <i>, включая </i> * нулевой терминатор. * Обратите внимание, что nByte измеряет длину ввода в byte, а не * в символах, даже для интерфейсов UTF-16 . * Для интерфейсов sqlite3_prepare16() и sqlite3_prepare16_v2() * значение nByte должно быть четным, иначе это может привести к неопределенному поведению. * * ^Если pzTail не NULL, то *pzTail указывает на первый byte * после конца первого operator SQL в zSql. Эти подпрограммы * компилируют только первый operator в zSql, поэтому *pzTail остается, указывающим на * то, что осталось некомпилированным. * * ^*ppStmt слева указывает на скомпилированный [подготовленный operator], который * может быть выполнен с помощью [sqlite3_step()]. ^При возникновении ошибки для *ppStmt устанавливается * значение NULL. ^Если входной текст не содержит SQL (если входные данные представляют собой пустую string * или комментарий), то для *ppStmt устанавливается значение NULL. * Вызывающая процедура отвечает за удаление скомпилированного * operator SQL с помощью [sqlite3_finalize()] после его завершения. * ppStmt не может быть NULL. * * ^В случае успеха семейство подпрограмм sqlite3_prepare() возвращает [SQLITE_OK]; * в противном случае возвращается [error code]. * * Интерфейсы sqlite3_prepare_v2(), sqlite3_prepare_v3(), sqlite3_prepare16_v2(), *  и sqlite3_prepare16_v3() рекомендуются для всех новых программ. * Старые интерфейсы (sqlite3_prepare() и sqlite3_prepare16()) * сохранены для обратной совместимости, но их использование не рекомендуется. * ^В интерфейсах "vX" возвращаемый подготовленный operator * (object [sqlite3_stmt]) содержит копию * исходного текста SQL. Это приводит к тому, что интерфейс [sqlite3_step()] * ведет себя по-разному тремя способами: * * <ol> * <li> * ^Если схема базы данных изменится, вместо возврата [SQLITE_SCHEMA], как это * всегда делалось, [sqlite3_step()] автоматически перекомпилирует operator SQL * и попытается запустить его снова. Произойдет столько же попыток, сколько [SQLITE_MAX_SCHEMA_RETRY] *, прежде чем sqlite3_step() прервется и вернет ошибку. * </li> * * <li> * ^При возникновении ошибки [sqlite3_step()] возвращает один из подробных * [error code] или [расширенных error code]. ^Устаревшее поведение заключалось в том, что * [sqlite3_step()] возвращал только общий результирующий код [SQLITE_ERROR] * и приложению приходилось выполнять второй вызов [sqlite3_reset()] *, чтобы найти основную причину проблемы. При использовании интерфейсов подготовки * "v2" основная причина ошибки возвращается немедленно. * </li> * * <li> * ^Если конкретное значение привязано к [parameter | parameter хоста] в * предложении WHERE может повлиять на выбор плана запроса для operator, * тогда operator будет автоматически перекомпилирован, как если бы произошло * изменение схемы, при первом вызове [sqlite3_step()] после любого изменения * в [sqlite3_bind_text | binding] этого [parameter]. * ^Конкретное значение предложения WHERE [parameter] может влиять * на выбор плана запроса, если parameter является левой частью operator [LIKE] * или [GLOB] или если parameter сравнивается с индексированным столбцом * и включена опция времени компиляции [SQLITE_ENABLE_STAT4]. * </li> * </ol> * * ^sqlite3_prepare_v3() отличается от sqlite3_prepare_v2() только наличием * дополнительного parameter prepFlags, который представляет собой битовый array, состоящий из нуля или * большего количества [SQLITE_PREPARE_PERSISTENT|SQLITE_PREPARE_*] flags. ^Интерфейс * sqlite3_prepare_v2() работает точно так же, как * sqlite3_prepare_v3() с нулевым parameter prepFlags.

  **Форма вызова [`sqlite3_prepare`](../../docs/core_catalog/bindings/db.lm2#L26092):**

  ```lm2
  db\sql\sqlite3\prepare(input_db input_zSql input_nByte input_ppStmt input_pzTail)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:149376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-149376)

  Источник: [sqlite3.h:4537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4537) · [sqlite3.h:4644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4644)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_c53574f474aa4a74).

  **По теме:** [DevDocs: sqlite3_prepare](https://devdocs.io/sqlite/c3ref/prepare) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_prepare](https://www.sqlite.org/c3ref/prepare.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\prepare16`](../../docs/core_catalog/bindings/db.lm2#L26456)

  **Форма вызова [`sqlite3_prepare16`](../../docs/core_catalog/bindings/db.lm2#L26456):**

  ```lm2
  db\sql\sqlite3\prepare16(input_db input_zSql input_nByte input_ppStmt input_pzTail)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:149504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-149504)

  Источник: [sqlite3.h:4666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4666) · [sqlite3.c:4988](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4988)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_82c2148ebd0bdb9f).

  **По теме:** [DevDocs: sqlite3_prepare16](https://devdocs.io/sqlite/c3ref/prepare) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_prepare16](https://www.sqlite.org/c3ref/prepare.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\prepare16_v2`](../../docs/core_catalog/bindings/db.lm2#L26465)

  **Форма вызова [`sqlite3_prepare16_v2`](../../docs/core_catalog/bindings/db.lm2#L26465):**

  ```lm2
  db\sql\sqlite3\prepare16_v2(input_db input_zSql input_nByte input_ppStmt input_pzTail)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:149516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-149516)

  Источник: [sqlite3.h:4673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4673) · [sqlite3.c:4995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4995)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a0f38d1799dc3709).

  **По теме:** [DevDocs: sqlite3_prepare16_v2](https://devdocs.io/sqlite/c3ref/prepare) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_prepare16_v2](https://www.sqlite.org/c3ref/prepare.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\prepare16_v3`](../../docs/core_catalog/bindings/db.lm2#L26485)

  **Форма вызова [`sqlite3_prepare16_v3`](../../docs/core_catalog/bindings/db.lm2#L26485):**

  ```lm2
  db\sql\sqlite3\prepare16_v3(input_db input_zSql input_nByte input_prepFlags input_ppStmt input_pzTail)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:149528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-149528)

  Источник: [sqlite3.h:4680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4680) · [sqlite3.c:5002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L5002)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_504403d036672ca8).

  **По теме:** [DevDocs: sqlite3_prepare16_v3](https://devdocs.io/sqlite/c3ref/prepare) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_prepare16_v3](https://www.sqlite.org/c3ref/prepare.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\prepare_v2`](../../docs/core_catalog/bindings/db.lm2#L26101)

  **Форма вызова [`sqlite3_prepare_v2`](../../docs/core_catalog/bindings/db.lm2#L26101):**

  ```lm2
  db\sql\sqlite3\prepare_v2(input_db input_zSql input_nByte input_ppStmt input_pzTail)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:149388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-149388)

  Источник: [sqlite3.h:4651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4651) · [sqlite3.c:4973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4973)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_21c8419b9f214b37).

  **По теме:** [DevDocs: sqlite3_prepare_v2](https://devdocs.io/sqlite/c3ref/prepare) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_prepare_v2](https://www.sqlite.org/c3ref/prepare.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\prepare_v3`](../../docs/core_catalog/bindings/db.lm2#L26121)

  **Форма вызова [`sqlite3_prepare_v3`](../../docs/core_catalog/bindings/db.lm2#L26121):**

  ```lm2
  db\sql\sqlite3\prepare_v3(input_db input_zSql input_nByte input_prepFlags input_ppStmt input_pzTail)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:149406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-149406)

  Источник: [sqlite3.h:4658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4658) · [sqlite3.c:4980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4980)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_807b9b2c6ae18481).

  **По теме:** [DevDocs: sqlite3_prepare_v3](https://devdocs.io/sqlite/c3ref/prepare) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_prepare_v3](https://www.sqlite.org/c3ref/prepare.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\reset`](../../docs/core_catalog/bindings/db.lm2#L29467)

  * CAPI3REF: Сброс object подготовленного оператора * METHOD: sqlite3_stmt * * function sqlite3_reset() вызывается для сброса object [подготовленный оператор] * обратно в исходное состояние, готовое к повторному выполнению. * ^Любые переменные оператора SQL, значения которых были привязаны к ним с помощью * [sqlite3_bind_blob | sqlite3_bind_*() API] ), сохраняют свои значения. * Используйте [sqlite3_clear_bindings()] для сброса привязок. * * ^Интерфейс [sqlite3_reset(S)] сбрасывает [подготовленный оператор] S * обратно в начало его программы. * * ^Код возврата из [sqlite3_reset(S)] указывает, * успешно ли завершилась предыдущая оценка подготовленного оператора S. * ^Если [sqlite3_step(S)] никогда раньше не вызывался на S или если * [sqlite3_step(S)] не вызывался с момента предыдущего вызова * к [sqlite3_reset(S)], то [sqlite3_reset(S)] вернет * [SQLITE_OK]. * * ^Если последний вызов [sqlite3_step(S)] для * [подготовленного оператора] S указал на ошибку, то * [sqlite3_reset(S)] возвращает соответствующий [error code]. * ^Интерфейс [sqlite3_reset(S)] также может возвращать [error code] * если ранее ошибок не было, но процесс сброса * подготовленный оператор вызвал новую ошибку. ^Например, если * оператор [INSERT] с предложением [RETURNING] выполняется только один раз, * этот один вызов [sqlite3_step(S)] может вернуть SQLITE_ROW, но * общий оператор все равно может завершиться неудачно, и вызов [sqlite3_reset(S)] * может вернуть результат. SQLITE_BUSY, если ограничения блокировки * не позволяют зафиксировать изменение базы данных. Поэтому важно, чтобы * приложения проверяли код возврата из [sqlite3_reset(S)], даже если * никакой предыдущий вызов [sqlite3_step(S)] не указывал на проблему. * * ^Интерфейс [sqlite3_reset(S)] не меняет значения * любых [sqlite3_bind_blob|привязок] в [подготовленном операторе] S.

  **Форма вызова [`sqlite3_reset`](../../docs/core_catalog/bindings/db.lm2#L29467):**

  ```lm2
  db\sql\sqlite3\reset(input_pStmt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93378)

  Источник: [sqlite3.c:93370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93370) · [sqlite3.h:5668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5668)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_6a126a5f3df0195c).

  **По теме:** [DevDocs: sqlite3_reset](https://devdocs.io/sqlite/c3ref/reset) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_reset](https://www.sqlite.org/c3ref/reset.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\rtree_query_callback`](../../docs/core_catalog/bindings/db.lm2#L26393)

  * Зарегистрируйте callback геометрии 2-го поколения с именем zScore, который можно * использовать как часть запроса геометрии R-Tree следующим образом: * * SELECT ... FROM <rtree> WHERE <rtree col> MATCH $zQueryFunc(... params ...)

  **Форма вызова [`sqlite3_rtree_query_callback`](../../docs/core_catalog/bindings/db.lm2#L26393):**

  ```lm2
  db\sql\sqlite3\rtree_query_callback(input_db input_zQueryFunc input_xQueryFunc input_pContext input_xDestructor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:226051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-226051)

  Источник: [sqlite3.h:11529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11529) · [sqlite3.h:11535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11535)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_89cd9c108036fa3e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\step`](../../docs/core_catalog/bindings/db.lm2#L29367)

  * CAPI3REF: Оценка оператора SQL * METHOD: sqlite3_stmt * * После того, как [подготовленный оператор] был подготовлен с использованием любого из * [sqlite3_prepare_v2()], [sqlite3_prepare_v3()], [sqlite3_prepare16_v2()], * or [sqlite3_prepare16_v3()] или одного из устаревших * интерфейсов [sqlite3_prepare()] или [sqlite3_prepare16()], эта function * должна быть вызвана один или несколько раз для оценки оператора. * * Детали поведения интерфейса sqlite3_step() зависят * от того, был ли оператор подготовлен с использованием более новых интерфейсов "vX" * [sqlite3_prepare_v3()], [sqlite3_prepare_v2()], [sqlite3_prepare16_v3()], * [sqlite3_prepare16_v2()]  или старых устаревших * интерфейсов [sqlite3_prepare()] и [sqlite3_prepare16()]. Использование * нового интерфейса "vX" рекомендуется для новых приложений, однако устаревший * интерфейс будет по-прежнему поддерживаться. * * ^В устаревшем интерфейсе return value будет либо [SQLITE_BUSY], * [SQLITE_DONE], [SQLITE_ROW], [SQLITE_ERROR], , либо [SQLITE_MISUSE]. * ^При использовании интерфейса "v2" также могут быть возвращены любые другие [результирующие коды] или * [расширенные результирующие коды]. * * ^[SQLITE_BUSY] означает, что ядру базы данных не удалось получить * lock базы данных, необходимые для выполнения его работы. ^Если оператор является [COMMIT] * или происходит вне явной транзакции, вы можете повторить оператор *. Если оператор не является [COMMIT] и происходит в * явной транзакции, то перед * продолжением транзакции следует выполнить откат. * * ^[SQLITE_DONE] означает, что оператор * успешно завершил выполнение. sqlite3_step() не следует снова вызывать на этой виртуальной * машине без предварительного вызова [sqlite3_reset()] для сброса виртуальной * машины обратно в исходное состояние. * * ^Если выполняемый оператор SQL возвращает какие-либо данные, то [SQLITE_ROW] * возвращается каждый раз, когда новая строка данных готова для обработки * вызывающей стороной. Доступ к значениям можно получить с помощью [function доступа к столбцам]. * sqlite3_step() вызывается снова для получения следующей строки данных. * * ^[SQLITE_ERROR] означает, что произошла ошибка во время выполнения (например, нарушение * ограничения). sqlite3_step() не следует вызывать повторно * для VM. Более подробную информацию можно получить, позвонив по телефону [sqlite3_errmsg()]. * ^При использовании устаревшего интерфейса более конкретный error code (например, * [SQLITE_INTERRUPT], [SQLITE_SCHEMA], [SQLITE_CORRUPT],  и т. д.) * можно получить, вызвав [sqlite3_reset()] в * [подготовленном операторе]. ^ В интерфейсе "v2" * более конкретный error code, возвращаемый непосредственно sqlite3_step(). * * [SQLITE_MISUSE] , означает, что эта подпрограмма была вызвана ненадлежащим образом. * Возможно, он был вызван по [подготовленному заявлению], которое * уже было [sqlite3_finalize | Finalized] или на том, который * ранее возвращал [SQLITE_ERROR] или [SQLITE_DONE]. Или это может быть тот случай, когда одно и то же соединение с базой данных используется двумя или * более thread в один и тот же момент времени. * * Для всех версий SQLite до 3.6.23.1, a включительно вызов * [sqlite3_reset()] требовался после того, как sqlite3_step() возвращал что-либо * кроме [SQLITE_ROW] перед любым последующим вызовом * sqlite3_step(). Невозможность сброса подготовленного оператора с помощью * [sqlite3_reset()] приведет к возврату [SQLITE_MISUSE] из * sqlite3_step(). Но после того, как [версия 3.6.23.1] ([dateof:3.6.23.1]), * sqlite3_step()  начала * автоматически вызывать [sqlite3_reset()] в этом случае * вместо возврата [SQLITE_MISUSE]. Это не считается нарушением совместимости, поскольку любое приложение, которое когда-либо получает ошибку SQLITE_MISUSE,* является неработоспособным по определению. Параметр времени компиляции [SQLITE_OMIT_AUTORESET] * можно использовать для восстановления устаревшего поведения. * * Предупреждение о глупом интерфейсе: в устаревшем интерфейсе sqlite3_step() * API  всегда возвращает общий error code [SQLITE_ERROR] после любой * ошибки, кроме [SQLITE_BUSY] и [SQLITE_MISUSE]. Вы должны вызвать * [sqlite3_reset()] или [sqlite3_finalize()], чтобы найти один из * конкретных [error code], который лучше описывает ошибку. * Мы признаем, что это глупый дизайн. Проблема решена* с интерфейсом "v2". Если вы подготовите все операторы SQL * с использованием [sqlite3_prepare_v3()] или [sqlite3_prepare_v2()] * или [sqlite3_prepare16_v2()] или [sqlite3_prepare16_v3()] вместо * устаревших интерфейсов [sqlite3_prepare()] и [sqlite3_prepare16()], * тогда более конкретные [error code] возвращаются непосредственно * function sqlite3_step(). Рекомендуется использовать интерфейсы "vX".

  **Форма вызова [`sqlite3_step`](../../docs/core_catalog/bindings/db.lm2#L29367):**

  ```lm2
  db\sql\sqlite3\step(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:94224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94224)

  Источник: [sqlite3.c:94219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94219) · [sqlite3.h:5279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5279)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a529e58f3c6fcc32).

  **По теме:** [DevDocs: sqlite3_step](https://devdocs.io/sqlite/c3ref/step) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_step](https://www.sqlite.org/c3ref/step.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\stmt_busy`](../../docs/core_catalog/bindings/db.lm2#L29377)

  * CAPI3REF: определить, был ли сброшен подготовленный оператор * METHOD: sqlite3_stmt * * ^Интерфейс sqlite3_stmt_busy(S) возвращает true (не ноль), если * [подготовленный оператор] S был выполнен хотя бы один раз с использованием * [sqlite3_step(S)], но ни один из них не был выполнен до завершения (возвращен * [SQLITE_DONE] из [sqlite3_step(S)]) и * не были сброшены с помощью [sqlite3_reset(S)]. ^Интерфейс sqlite3_stmt_busy(S) * возвращает false, если S является pointer NULL. Если S не является * pointer NULL и не является pointer на допустимый object [подготовленный оператор] *, то поведение является неопределенным и, вероятно, нежелательным. * * Этот интерфейс можно использовать в сочетании с [sqlite3_next_stmt()] * для поиска всех подготовленных операторов, связанных с соединением с базой данных, * которые необходимо сбросить. Это можно использовать, * например, в диагностических процедурах для поиска подготовленных * операторов, удерживающих транзакцию открытой.

  **Форма вызова [`sqlite3_stmt_busy`](../../docs/core_catalog/bindings/db.lm2#L29377):**

  ```lm2
  db\sql\sqlite3\stmt_busy(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:95427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95427)

  Источник: [sqlite3.c:95424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95424) · [sqlite3.h:4832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4832)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_5dff6ca0edcdafbe).

  **По теме:** [DevDocs: sqlite3_stmt_busy](https://devdocs.io/sqlite/c3ref/stmt_busy) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_stmt_busy](https://www.sqlite.org/c3ref/stmt_busy.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\stmt_explain`](../../docs/core_catalog/bindings/db.lm2#L27990)

  * CAPI3REF: изменение настройки EXPLAIN для подготовленного оператора * METHOD: sqlite3_stmt * * Интерфейс sqlite3_stmt_explain(S,E) изменяет настройку EXPLAIN * для [подготовленного оператора] S. Если E равно нулю, то S становится * обычным подготовленным оператором. Если E — это 1, то S ведет себя так, как если бы * его текст SQL начинался с "[EXPLAIN]". Если E — это 2, то S ведет себя так, как если бы * его текст SQL начинался с "[EXPLAIN QUERY PLAN]". * * Вызов sqlite3_stmt_explain(S,E) может привести к повторной подготовке S. * SQLite пытается избежать повторной подготовки, но повторная подготовка может потребоваться * при первом переходе в режим EXPLAIN или EXPLAIN QUERY PLAN . * * Из-за потенциальной необходимости повторной подготовки вызов * sqlite3_stmt_explain(S,E) завершится неудачно с SQLITE_ERROR, если S невозможно * переподготовить, поскольку он был создан с использованием [sqlite3_prepare()] вместо * более новых интерфейсов [sqlite3_prepare_v2()] или [sqlite3_prepare_v3()] и * поэтому не имеет сохранен текст SQL для повторной подготовки. * * Изменение параметра объяснения для подготовленного оператора * не меняет исходный текст SQL для этого оператора. Следовательно, если текст SQL первоначально * начинался с EXPLAIN или EXPLAIN QUERY PLAN, , но вызывается sqlite3_stmt_explain(S,0) * для преобразования оператора в обычный оператор, ключевые слова EXPLAIN * или EXPLAIN QUERY PLAN  все равно будут появляться в sqlite3_sql(S) * вывод, хотя теперь этот оператор действует как обычный оператор SQL. * * Эта процедура возвращает SQLITE_OK, если режим объяснения * успешно изменен, или error code, если режим объяснения изменить невозможно. * Режим объяснения нельзя изменить, пока оператор активен. * Следовательно, рекомендуется вызывать [sqlite3_reset(S)] * непосредственно перед вызовом sqlite3_stmt_explain(S,E).

  **Форма вызова [`sqlite3_stmt_explain`](../../docs/core_catalog/bindings/db.lm2#L27990):**

  ```lm2
  db\sql\sqlite3\stmt_explain(input_pStmt input_eMode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:95391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95391)

  Источник: [sqlite3.c:95388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95388) · [sqlite3.h:4797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4797)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_51056f5c6cb36146).

  **По теме:** [DevDocs: sqlite3_stmt_explain](https://devdocs.io/sqlite/c3ref/stmt_explain) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_stmt_explain](https://www.sqlite.org/c3ref/stmt_explain.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\stmt_isexplain`](../../docs/core_catalog/bindings/db.lm2#L29477)

  * CAPI3REF: Запрос настройки EXPLAIN для подготовленного оператора * METHOD: sqlite3_stmt * * ^Интерфейс sqlite3_stmt_isexplain(S) возвращает 1, если * подготовленный оператор S является оператором EXPLAIN, или 2, если * оператор S является оператором EXPLAIN QUERY PLAN. * ^Интерфейс sqlite3_stmt_isexplain(S) возвращает 0, если S является * обычным оператором или pointer NULL.

  **Форма вызова [`sqlite3_stmt_isexplain`](../../docs/core_catalog/bindings/db.lm2#L29477):**

  ```lm2
  db\sql\sqlite3\stmt_isexplain(input_pStmt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:95384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95384)

  Источник: [sqlite3.c:95380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95380) · [sqlite3.h:4785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4785)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_e478cab2baf1cc8c).

  **По теме:** [DevDocs: sqlite3_stmt_isexplain](https://devdocs.io/sqlite/c3ref/stmt_isexplain) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_stmt_isexplain](https://www.sqlite.org/c3ref/stmt_isexplain.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\stmt_readonly`](../../docs/core_catalog/bindings/db.lm2#L29487)

  * CAPI3REF: Определить, записывает ли оператор SQL базу данных. * METHOD: sqlite3_stmt * * ^Интерфейс sqlite3_stmt_readonly(X) возвращает true (не ноль), если * и только если [подготовленный оператор] X не вносит * прямых изменений в содержимое файла базы данных. * * Обратите внимание, что [определяемые приложением function SQL] или * [виртуальные таблицы] могут косвенно изменить базу данных в качестве побочного эффекта. * ^(Например, если приложение определяет function "eval()", которая * вызывает [sqlite3_exec()], то следующий оператор SQL * изменит файл базы данных посредством побочных эффектов: * * * SELECT eval('DELETE FROM t1') FROM t2; * * * Но поскольку оператор [SELECT] не изменяет файл базы данных * напрямую, sqlite3_stmt_readonly() все равно будет возвращать значение true.)^ * * ^ Операторы управления транзакциями, такие как [BEGIN], [COMMIT], [ROLLBACK], * [SAVEPOINT],  и [RELEASE], заставляют sqlite3_stmt_readonly() возвращать значение true, * поскольку сами операторы на самом деле не модифицируют базу данных, а скорее контролируют время, когда другие операторы * изменят базу данных. ^ Операторы [ATTACH] и [DETACH] также заставляют * sqlite3_stmt_readonly() возвращать true, поскольку, хотя эти операторы * изменяют конфигурацию соединения с базой данных, они не вносят * изменений в содержимое файлов базы данных на диске. * ^Интерфейс sqlite3_stmt_readonly() возвращает true для [BEGIN], поскольку * [BEGIN] просто устанавливает внутренние flag, но команды [BEGIN|BEGIN IMMEDIATE] and * [BEGIN|BEGIN EXCLUSIVE] ] затрагивают базу данных, поэтому * sqlite3_stmt_readonly() возвращает false для этих команд. * * ^Эта процедура возвращает false, если существует вероятность того, что оператор * может изменить файл базы данных. ^Ложный возврат * не гарантирует, что оператор изменит файл базы данных. * ^Например, оператор UPDATE может иметь предложение WHERE, которое * делает его неактивным, но результат sqlite3_stmt_readonly() все равно будет * ложным. ^Аналогично, оператор CREATE TABLE IF not EXISTS является * неактивным, read-only, если таблица уже существует, но * sqlite3_stmt_readonly() по-прежнему возвращает false для такого оператора. * * ^Если подготовленный оператор X представляет собой оператор [EXPLAIN] или [EXPLAIN QUERY PLAN] * , то sqlite3_stmt_readonly(X) возвращает то же значение, что и *, если префикс EXPLAIN или EXPLAIN QUERY PLAN  опущен.

  **Форма вызова [`sqlite3_stmt_readonly`](../../docs/core_catalog/bindings/db.lm2#L29487):**

  ```lm2
  db\sql\sqlite3\stmt_readonly(input_pStmt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:95376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95376)

  Источник: [sqlite3.c:95372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95372) · [sqlite3.h:4736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4736)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_c1ea8e4fa8c2fa9e).

  **По теме:** [DevDocs: sqlite3_stmt_readonly](https://devdocs.io/sqlite/c3ref/stmt_readonly) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_stmt_readonly](https://www.sqlite.org/c3ref/stmt_readonly.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\stmt_scanstatus`](../../docs/core_catalog/bindings/db.lm2#L28190)

  * CAPI3REF: Статус сканирования подготовленных операторов * METHOD: sqlite3_stmt * * Эти интерфейсы возвращают информацию о прогнозируемой и измеренной * производительности для pStmt. Расширенные приложения могут использовать этот * интерфейс для сравнения прогнозируемой и измеренной производительности и * выдавать предупреждения и/или повторно запускать [ANALYZE] в случае обнаружения расхождений. * * Поскольку ожидается, что этот интерфейс будет использоваться редко, он * доступен только в том случае, если SQLite скомпилирован с использованием опции [SQLITE_ENABLE_STMT_SCANSTATUS] * времени компиляции. * * parameter "iScanStatusOp" определяет, какую информацию о состоянии следует возвращать. * "iScanStatusOp" должен быть одним из [parameter состояния сканирования], иначе поведение * этого интерфейса не определено. ^Запрошенное измерение записывается в * переменную, на которую указывает parameter "pOut". * * parameter "flags" необходимо передать mask flag. На данный момент определен только * один flag - [SQLITE_SCANSTAT_COMPLEX]. Если указан SQLITE_SCANSTAT_COMPLEX *, то информация о состоянии доступна для всех элементов * плана запроса, о которых сообщает вывод "[EXPLAIN QUERY PLAN]". Если * SQLITE_SCANSTAT_COMPLEX не указан, то доступны только элементы плана запроса *, соответствующие циклам запроса (элементы "SCAN..." и "SEARCH..." * вывода EXPLAIN QUERY PLAN ). Вызов API * sqlite3_stmt_scanstatus()  эквивалентен вызову * sqlite3_stmt_scanstatus_v2() с обнуленным parameter flags. * * parameter "idx" определяет конкретный элемент запроса, * для которого требуется получить статистику. Элементы запроса нумеруются, начиная с нуля. Значение -1 может * получить статистику для всего запроса. ^Если idx выходит за пределы диапазона * - меньше -1 или больше или равно общему количеству элементов запроса *, используемых для реализации оператора - возвращается ненулевое значение и * переменная, на которую указывает pOut, не изменяется. * * См. также: [sqlite3_stmt_scanstatus_reset()] и столбцы * [nexec и ncycle] [виртуальной таблицы байт-кода].

  **Форма вызова [`sqlite3_stmt_scanstatus`](../../docs/core_catalog/bindings/db.lm2#L28190):**

  ```lm2
  db\sql\sqlite3\stmt_scanstatus(input_pStmt input_idx input_iScanStatusOp input_pOut)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:95969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95969)

  Источник: [sqlite3.h:10788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10788) · [sqlite3.h:10826](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10826)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_c112a505449d3779).

  **По теме:** [DevDocs: sqlite3_stmt_scanstatus](https://devdocs.io/sqlite/c3ref/stmt_scanstatus) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_stmt_scanstatus](https://www.sqlite.org/c3ref/stmt_scanstatus.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\stmt_scanstatus_reset`](../../docs/core_catalog/bindings/db.lm2#L29403)

  * CAPI3REF: нулевые счетчики состояния сканирования. * METHOD: sqlite3_stmt * * ^Обнуление всех счетчиков событий, связанных с [sqlite3_stmt_scanstatus()]. * * Этот API доступен только в том случае, если библиотека построена с определенным * символом препроцессора [SQLITE_ENABLE_STMT_SCANSTATUS].

  **Форма вызова [`sqlite3_stmt_scanstatus_reset`](../../docs/core_catalog/bindings/db.lm2#L29403):**

  ```lm2
  db\sql\sqlite3\stmt_scanstatus_reset(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:95981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95981)

  Источник: [sqlite3.c:95978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95978) · [sqlite3.h:10846](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10846)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_be9efe1182b5deca).

  **По теме:** [DevDocs: sqlite3_stmt_scanstatus_reset](https://devdocs.io/sqlite/c3ref/stmt_scanstatus_reset) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_stmt_scanstatus_reset](https://www.sqlite.org/c3ref/stmt_scanstatus_reset.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\stmt_scanstatus_v2`](../../docs/core_catalog/bindings/db.lm2#L28170)

  **Форма вызова [`sqlite3_stmt_scanstatus_v2`](../../docs/core_catalog/bindings/db.lm2#L28170):**

  ```lm2
  db\sql\sqlite3\stmt_scanstatus_v2(input_pStmt input_idx input_iScanStatusOp input_flags input_pOut)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:95815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95815)

  Источник: [sqlite3.h:10832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10832) · [sqlite3.c:11157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L11157)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_13d40be35b8d9e79).

  **По теме:** [DevDocs: sqlite3_stmt_scanstatus_v2](https://devdocs.io/sqlite/c3ref/stmt_scanstatus) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_stmt_scanstatus_v2](https://www.sqlite.org/c3ref/stmt_scanstatus.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\stmt_status`](../../docs/core_catalog/bindings/db.lm2#L28152)

  * CAPI3REF: Статус подготовленного оператора * METHOD: sqlite3_stmt * * ^(Каждый подготовленный оператор поддерживает различные * [счетчики SQLITE_STMTSTATUS], которые измеряют количество * раз, когда он выполнил определенные операции.)^ Эти счетчики могут * использоваться для мониторинга характеристик производительности подготовленных * операторов. Например, если количество шагов таблицы значительно превышает * количество поисков в таблице или строк результатов, это будет указывать * на то, что подготовленный оператор использует полное сканирование таблицы, а не * index. * * ^(Этот интерфейс используется для получения и сброса значений счетчика * из [подготовленного оператора]. Первый argument — это object подготовленного оператора, * который будет запрошен. Второй argument * — это integer код для определенного [SQLITE_STMTSTATUS счетчик] *, который будет запрошен.)^ * ^Возвращается текущее значение запрошенного счетчика. * ^Если resetFlg истинно, то счетчик сбрасывается в ноль после возврата * этого вызова интерфейса. * * См. также: [sqlite3_status()] и [sqlite3_db_status()].

  **Форма вызова [`sqlite3_stmt_status`](../../docs/core_catalog/bindings/db.lm2#L28152):**

  ```lm2
  db\sql\sqlite3\stmt_status(input_arg1 input_op input_resetFlg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:95459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95459)

  Источник: [sqlite3.c:95456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95456) · [sqlite3.h:9300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9300)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_07fee3bab546c83b).

  **По теме:** [DevDocs: sqlite3_stmt_status](https://devdocs.io/sqlite/c3ref/stmt_status) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_stmt_status](https://www.sqlite.org/c3ref/stmt_status.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\str_reset`](../../docs/core_catalog/bindings/db.lm2#L29553)

  **Форма вызова [`sqlite3_str_reset`](../../docs/core_catalog/bindings/db.lm2#L29553):**

  ```lm2
  db\sql\sqlite3\str_reset(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:34134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34134)

  Источник: [sqlite3.h:8971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8971)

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

- [`db\sql\PQconnectStartParams`](../../docs/core_catalog/bindings/db.lm2#L22410)

  PQconnectStartParams

  **Форма вызова [`PQconnectStartParams`](../../docs/core_catalog/bindings/db.lm2#L22410):**

  ```lm2
  db\sql\postgresql_libpq\PQconnectStartParams(input_keywords input_values input_expand_dbname)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-867)

  Источник: [fe-connect.c:847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L847) · [libpq-fe.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L326)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_4b1e62b8ab47b6d0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconnectStartParams](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQconnectdbParams`](../../docs/core_catalog/bindings/db.lm2#L22418)

  PQconnectdbParams

  **Форма вызова [`PQconnectdbParams`](../../docs/core_catalog/bindings/db.lm2#L22418):**

  ```lm2
  db\sql\postgresql_libpq\PQconnectdbParams(input_keywords input_values input_expand_dbname)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-765)

  Источник: [fe-connect.c:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L742) · [libpq-fe.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L332)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_c898e74dc9435a92).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconnectdbParams](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQescapeBytea`](../../docs/core_catalog/bindings/db.lm2#L22487)

  **Форма вызова [`PQescapeBytea`](../../docs/core_catalog/bindings/db.lm2#L22487):**

  ```lm2
  db\sql\postgresql_libpq\PQescapeBytea(input_from input_from_length input_to_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:4606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4606)

  Источник: [libpq-fe.h:657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L657)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_4801a5bb6dee5f76).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQescapeBytea](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQescapeByteaConn`](../../docs/core_catalog/bindings/db.lm2#L23105)

  **Форма вызова [`PQescapeByteaConn`](../../docs/core_catalog/bindings/db.lm2#L23105):**

  ```lm2
  db\sql\postgresql_libpq\PQescapeByteaConn(input_conn input_from input_from_length input_to_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:4590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4590)

  Источник: [libpq-fe.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L649)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_2dcf6f0593c42d6d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQescapeByteaConn](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQescapeIdentifier`](../../docs/core_catalog/bindings/db.lm2#L23082)

  **Форма вызова [`PQescapeIdentifier`](../../docs/core_catalog/bindings/db.lm2#L23082):**

  ```lm2
  db\sql\postgresql_libpq\PQescapeIdentifier(input_conn input_str input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:4419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4419)

  Источник: [libpq-fe.h:648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L648)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_fb072368b8ed0801).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQescapeIdentifier](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQescapeLiteral`](../../docs/core_catalog/bindings/db.lm2#L23089)

  **Форма вызова [`PQescapeLiteral`](../../docs/core_catalog/bindings/db.lm2#L23089):**

  ```lm2
  db\sql\postgresql_libpq\PQescapeLiteral(input_conn input_str input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:4413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4413)

  Источник: [libpq-fe.h:647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L647)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_755f7e79098d9688).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQescapeLiteral](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQescapeString`](../../docs/core_catalog/bindings/db.lm2#L23481)

  Эти формы устарели!

  **Форма вызова [`PQescapeString`](../../docs/core_catalog/bindings/db.lm2#L23481):**

  ```lm2
  db\sql\postgresql_libpq\PQescapeString(input_to input_from input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:4230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4230)

  Источник: [libpq-fe.h:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L655) · [libpq-fe.h:656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L656)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_cb809d9831100d05).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQescapeString](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQescapeStringConn`](../../docs/core_catalog/bindings/db.lm2#L23350)

  Заключение string в кавычки перед включением в запросы.

  **Форма вызова [`PQescapeStringConn`](../../docs/core_catalog/bindings/db.lm2#L23350):**

  ```lm2
  db\sql\postgresql_libpq\PQescapeStringConn(input_conn input_to input_from input_length input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:4208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4208)

  Источник: [libpq-fe.h:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L643) · [libpq-fe.h:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L644)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_7a104d6b4d9c65ba).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQescapeStringConn](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQexecParams`](../../docs/core_catalog/bindings/db.lm2#L23068)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp). Пример не запускался (NOT_RUN). Условия запуска: PostgreSQL; сначала выполните соседний testlibpq3.sql в отдельной тестовой БД.

  **Форма вызова [`PQexecParams`](../../docs/core_catalog/bindings/db.lm2#L23068):**

  ```lm2
  db\sql\postgresql_libpq\PQexecParams(input_conn input_command input_nParams input_paramTypes input_paramValues input_paramLengths input_paramFormats input_resultFormat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:2293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2293)

  Источник: [fe-exec.c:2288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2288) · [libpq-fe.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L487)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_7cca44c86807a073).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQexecParams](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQnparams`](../../docs/core_catalog/bindings/db.lm2#L24330)

  PQnparams: возвращает количество входных parameter подготовленного оператора.

  **Форма вызова [`PQnparams`](../../docs/core_catalog/bindings/db.lm2#L24330):**

  ```lm2
  db\sql\postgresql_libpq\PQnparams(input_res)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:3946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3946)

  Источник: [fe-exec.c:3942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3942) · [libpq-fe.h:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L607)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_a14ba45879f8d0ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQnparams](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQparameterStatus`](../../docs/core_catalog/bindings/db.lm2#L23522)

  **Форма вызова [`PQparameterStatus`](../../docs/core_catalog/bindings/db.lm2#L23522):**

  ```lm2
  db\sql\postgresql_libpq\PQparameterStatus(input_conn input_paramName)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:7599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7599)

  Источник: [libpq-fe.h:409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L409)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_6a20c39eea6ac8ad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQparameterStatus](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQparamtype`](../../docs/core_catalog/bindings/db.lm2#L23644)

  PQparamtype: возвращает type Oid указанного parameter оператора.

  **Форма вызова [`PQparamtype`](../../docs/core_catalog/bindings/db.lm2#L23644):**

  ```lm2
  db\sql\postgresql_libpq\PQparamtype(input_res input_param_num)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:3957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3957)

  Источник: [fe-exec.c:3953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3953) · [libpq-fe.h:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L608)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_8b8b260757aca338).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQparamtype](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQpingParams`](../../docs/core_catalog/bindings/db.lm2#L22396)

  PQpingParams

  **Форма вызова [`PQpingParams`](../../docs/core_catalog/bindings/db.lm2#L22396):**

  ```lm2
  db\sql\postgresql_libpq\PQpingParams(input_keywords input_values input_expand_dbname)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-783)

  Источник: [fe-connect.c:777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L777) · [libpq-fe.h:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L563)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_f7efc3a945203fa4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQpingParams](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsendQueryParams`](../../docs/core_catalog/bindings/db.lm2#L23044)

  PQsendQueryParams Как и PQsendQuery, но использует расширенный протокол запросов, чтобы можно было передавать parameter.

  **Форма вызова [`PQsendQueryParams`](../../docs/core_catalog/bindings/db.lm2#L23044):**

  ```lm2
  db\sql\postgresql_libpq\PQsendQueryParams(input_conn input_command input_nParams input_paramTypes input_paramValues input_paramLengths input_paramFormats input_resultFormat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:1509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1509)

  Источник: [fe-exec.c:1504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L1504) · [libpq-fe.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L510)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_f666e02076d960fb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendQueryParams](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQunescapeBytea`](../../docs/core_catalog/bindings/db.lm2#L22473)

  PQunescapeBytea — преобразует строковое представление байта с нулевым завершением, strtext, в двоичное, заполняя buffer. Он возвращает pointer на buffer (или NULL в случае ошибки) и размер buffer в retbuflen. pointer впоследствии может быть использован в качестве argument function PQfreemem.

  **Форма вызова [`PQunescapeBytea`](../../docs/core_catalog/bindings/db.lm2#L22473):**

  ```lm2
  db\sql\postgresql_libpq\PQunescapeBytea(input_strtext input_retbuflen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4631)

  Источник: [fe-exec.c:4618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L4618) · [libpq-fe.h:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L652)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_6336daac7f012c89).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQunescapeBytea](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\dbd_escape`](../../docs/core_catalog/bindings/db.lm2#L21602)

  apr_dbd_escape: экранируйте string, чтобы ее можно было безопасно использовать в запросе/выборе.

  **Результат:** сбежавшая, безопасная string

  **Форма вызова [`apr_dbd_escape`](../../docs/core_catalog/bindings/db.lm2#L21602):**

  ```lm2
  db\sql\apr_util\dbd_escape(input_driver input_pool input_string input_handle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_dbd.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-360)

  Источник: [apr_dbd.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L355) · [apr_dbd.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L363)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_accc3489094b6d87).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\bind_blob`](../../docs/core_catalog/bindings/db.lm2#L28052)

  * CAPI3REF: binding значений к подготовленным операторам * KEYWORDS: {parameter хоста} {parameter хоста} {имя parameter хоста} * KEYWORDS: {parameter SQL} {parameter SQL} {binding parameter} * METHOD: sqlite3_stmt * * ^(В Для ввода текста оператора SQL в [sqlite3_prepare_v2()] и его варианты * литералы могут быть заменены [parameter], который соответствует одному из следующих * шаблонов: * * <ul> * <li>  * <li>? ?NNN * <li> :VVV * <li> @VVV * <li> $VVV * </ul> * * В приведенных выше шаблонах NNN представляет собой integer литерал *, а VVV представляет собой буквенно-цифровой идентификатор.)^ ^Значения этих * parameter (также называемых "host parameter names" или "SQL parameters") * можно установить с помощью определенных здесь процедур sqlite3_bind_*(). * * ^Первый argument подпрограммы sqlite3_bind_*() всегда * является pointer на object [sqlite3_stmt], возвращаемый из * [sqlite3_prepare_v2()] или его вариантов. * * ^Второй argument — это index устанавливаемого parameter SQL. * ^Крайний левый parameter SQL имеет index 1. ^Если parameter с одним и тем же именем * SQL используется более одного раза, второе и последующие * вхождения имеют тот же index, что и первое вхождение. * ^index именованных parameter можно найти с помощью * [sqlite3_bind_parameter_index()] API , если необходимо. ^index * для parameter "?NNN" соответствует значению NNN. * ^Значение NNN должно находиться между 1 и parameter [sqlite3_limit()] * [SQLITE_LIMIT_VARIABLE_NUMBER] (значение по умолчанию: 32766). * * ^Третий argument — это значение, которое необходимо привязать к parameter. * ^Если третий parameter sqlite3_bind_text() или sqlite3_bind_text16() * или sqlite3_bind_blob() является pointer NULL, то четвертый parameter * игнорируется, и конечный результат тот же, что и sqlite3_bind_null(). * ^Если третий parameter sqlite3_bind_text() не NULL, то * это должен быть pointer на правильно сформированный текст UTF8. * ^Если третий parameter sqlite3_bind_text16() не NULL, то * это должен быть pointer на правильно сформированный текст UTF16. * ^Если третий parameter sqlite3_bind_text64() не NULL, то * он должен быть pointer на правильно сформированную string Юникода, которая имеет * либо UTF8, если шестой parameter равен SQLITE_UTF8, либо SQLITE_UTF8_ZT, * или UTF16 в противном случае. * * [[правила определения byte order]] ^byte order * входного текста UTF16 определяется меткой byte order (BOM, U+FEFF) *, находящейся в первом символе, который удаляется, или при отсутствии BOM * byte order является собственным byte order хоста * машины для sqlite3_bind_text16() или byte order, указанный в * 6-м parameter для sqlite3_bind_text64().)^ * ^Если входной текст UTF16 содержит недопустимые * символы Юникода, то SQLite может заменить эти недопустимые символы * на символ замены Юникода: U+FFFD. * * ^(В тех программах, которые имеют четвертый argument, его значением является * количество byte в parameter. Для ясности: значением является * количество <u>bytes</u> в значении, а не количество символов.)^ * ^Если четвертый parameter sqlite3_bind_text() или sqlite3_bind_text16() * отрицательен, то длина string — это * количество byte до первого нулевого терминатора. * Если четвертый parameter sqlite3_bind_blob() отрицательный, * поведение не определено. * Если для sqlite3_bind_text() * или sqlite3_bind_text16() или sqlite3_bind_text64() предоставлен неотрицательный четвертый parameter, то * этот parameter должен быть offset byte *, где будет стоять терминатор NUL, если предположить, что string завершена NUL *. Если какие-либо символы NUL встречаются со offset byte, меньшим * значения четвертого parameter, то результирующее строковое значение * будет содержать встроенные NUL. Результат выражений, включающих string * со встроенными NUL, не определен. * * ^Пятый argument интерфейса BLOB и binding string управляет * или указывает lifetime object, на который ссылается третий parameter. * Существуют следующие три parameter: * ^ (1) Можно передать деструктор для удаления BLOB или string после завершения работы SQLite. ^Он вызывается для удаления BLOB или string, даже * если вызов binding API завершается неудачно, за исключением того, что деструктор не вызывается, * если третий parameter является pointer NULL или четвертый parameter отрицательный. * ^ (2) Можно передать специальную константу [SQLITE_STATIC], чтобы указать, * что приложение продолжает отвечать за удаление object. ^В этом * случае object и предоставленный pointer на него должны оставаться действительными до тех пор, пока * либо подготовленный оператор не будет финализирован, либо тот же parameter SQL * не будет привязан к чему-то другому, в зависимости от того, что произойдет раньше. * ^ (3) Константу [SQLITE_TRANSIENT] можно передать, чтобы указать, что * object должен быть скопирован перед возвратом из sqlite3_bind_*(). ^object * и pointer на него должны оставаться действительными до этого момента. ^SQLite затем * будет управлять lifetime своей частной копии. * * ^Шестой argument (argument E) * для sqlite3_bind_text64(S,K,Z,N,D,E) должен быть одним из * [SQLITE_UTF8], [SQLITE_UTF8_ZT], [SQLITE_UTF16], [SQLITE_UTF16BE], * или [SQLITE_UTF16LE], чтобы указать кодировку текста * в третьем parameter, Z. Специальное значение [SQLITE_UTF8_ZT] означает, что строковый argument * является одновременно UTF-8 encoded и имеет нулевой конец. Другими словами, SQLITE_UTF8_ZT означает, что array Z выделен для хранения не менее * N+1 byte и что byte Z[N] равен нулю. Если * argument E для sqlite3_bind_text64(S,K,Z,N,D,E) не является одним из * допустимых значений, показанных выше, или если кодировка текста отличается * от кодировки, указанной шестым parameter, то поведение * не определено. * * ^Программа sqlite3_bind_zeroblob() связывает BLOB длины N, * заполненный нулями. ^ Нулевой object использует фиксированный объем memory * (просто integer для хранения его размера) во время обработки. * Zeroblobs предназначены для использования в качестве заполнителей для BLOB-object, * содержимое которых позже записывается с использованием * [sqlite3_blob_open | процедуры инкрементного ввода-вывода BLOB]. * ^Отрицательное значение для нулевого object приводит к нулевой длине BLOB. * * ^Подпрограмма sqlite3_bind_pointer(S,I,P,T,D) приводит к тому, что I-й parameter в * [prepared оператор] S имеет значение SQL, равное NULL, но также * связан с pointer P type T. ^D является либо pointer NULL, либо * pointer на function-деструктор для P. ^SQLite вызовет * деструктор D с одним argument P, когда он завершится с использованием * P, даже если вызов sqlite3_bind_pointer() завершится неудачей. Из-за особенностей * исторического дизайна результаты не определены, если D равно * SQLITE_TRANSIENT. parameter T должен быть статической string, * желательно строковым литералом. Подпрограмма sqlite3_bind_pointer() является * частью [интерфейса передачи pointer], добавленного для SQLite 3.20.0. * * ^Если какая-либо из подпрограмм sqlite3_bind_*() вызывается с pointer NULL * для [подготовленного оператора] или с подготовленным оператором, для которого * [sqlite3_step()] был вызван совсем недавно, чем [sqlite3_reset()], * тогда вызов вернет [SQLITE_MISUSE]. Если какой-либо подпрограмме sqlite3_bind_() * передается [подготовленный оператор], * который был финализирован, результат * не определен и, вероятно, вреден. * * ^binding не очищаются процедурой [sqlite3_reset()]. * ^Непривязанные parameter интерпретируются как NULL. * * ^Процедуры sqlite3_bind_* возвращают [SQLITE_OK] в случае успеха или * [error code], если что-то пойдет не так. * ^[SQLITE_TOOBIG] может быть возвращено, если размер string или BLOB * превышает ограничения, установленные [sqlite3_limit]([SQLITE_LIMIT_LENGTH]) or * [SQLITE_MAX_LENGTH]. * ^[SQLITE_RANGE] возвращается, если index parameter * выходит за пределы допустимого диапазона. ^[SQLITE_NOMEM] возвращается в случае сбоя malloc(). * * См. также: [sqlite3_bind_parameter_count()], * [sqlite3_bind_parameter_name()],  и [sqlite3_bind_parameter_index()].

  **Форма вызова [`sqlite3_bind_blob`](../../docs/core_catalog/bindings/db.lm2#L28052):**

  ```lm2
  db\sql\sqlite3\bind_blob(input_arg1 input_arg2 input_arg3 input_n input_arg5)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:95071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95071)

  Источник: [sqlite3.c:95068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95068) · [sqlite3.h:4911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4911)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_4b88e6185656bda2).

  **По теме:** [DevDocs: sqlite3_bind_blob](https://devdocs.io/sqlite/c3ref/bind_blob) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_bind_blob](https://www.sqlite.org/c3ref/bind_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_blob64`](../../docs/core_catalog/bindings/db.lm2#L28090)

  **Форма вызова [`sqlite3_bind_blob64`](../../docs/core_catalog/bindings/db.lm2#L28090):**

  ```lm2
  db\sql\sqlite3\bind_blob64(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:95083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95083)

  Источник: [sqlite3.h:5059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5059) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_2a6bd9ac6654fef6).

  **По теме:** [DevDocs: sqlite3_bind_blob64](https://devdocs.io/sqlite/c3ref/bind_blob) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_bind_blob64](https://www.sqlite.org/c3ref/bind_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_double`](../../docs/core_catalog/bindings/db.lm2#L28105)

  **Форма вызова [`sqlite3_bind_double`](../../docs/core_catalog/bindings/db.lm2#L28105):**

  ```lm2
  db\sql\sqlite3\bind_double(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:95093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95093)

  Источник: [sqlite3.h:5061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5061) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_5fceffb6a8c90c8d).

  **По теме:** [DevDocs: sqlite3_bind_double](https://devdocs.io/sqlite/c3ref/bind_blob) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_bind_double](https://www.sqlite.org/c3ref/bind_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_int`](../../docs/core_catalog/bindings/db.lm2#L28120)

  **Форма вызова [`sqlite3_bind_int`](../../docs/core_catalog/bindings/db.lm2#L28120):**

  ```lm2
  db\sql\sqlite3\bind_int(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:95104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95104)

  Источник: [sqlite3.h:5062](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5062) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_de6428445d4f8c48).

  **По теме:** [DevDocs: sqlite3_bind_int](https://devdocs.io/sqlite/c3ref/bind_blob) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_bind_int](https://www.sqlite.org/c3ref/bind_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_int64`](../../docs/core_catalog/bindings/db.lm2#L28288)

  **Форма вызова [`sqlite3_bind_int64`](../../docs/core_catalog/bindings/db.lm2#L28288):**

  ```lm2
  db\sql\sqlite3\bind_int64(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:95107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95107)

  Источник: [sqlite3.h:5063](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5063) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3dd3e1520f137066).

  **По теме:** [DevDocs: sqlite3_bind_int64](https://devdocs.io/sqlite/c3ref/bind_blob) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_bind_int64](https://www.sqlite.org/c3ref/bind_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_null`](../../docs/core_catalog/bindings/db.lm2#L27871)

  **Форма вызова [`sqlite3_bind_null`](../../docs/core_catalog/bindings/db.lm2#L27871):**

  ```lm2
  db\sql\sqlite3\bind_null(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:95149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95149)

  Источник: [sqlite3.h:5064](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5064) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_fa82b371cd451190).

  **По теме:** [DevDocs: sqlite3_bind_null](https://devdocs.io/sqlite/c3ref/bind_blob) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_bind_null](https://www.sqlite.org/c3ref/bind_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_parameter_count`](../../docs/core_catalog/bindings/db.lm2#L29338)

  * CAPI3REF: Количество parameter SQL * METHOD: sqlite3_stmt * * ^Эта процедура может использоваться для определения количества [parameter SQL] * в [подготовленном операторе]. parameter SQL — это token * формы "?", "?NNN", ":AAA", "$AAA",  или "@AAA", которые служат * заполнителями для значений [sqlite3_bind_blob | привязано] * к parameter позже. * * ^(Эта процедура фактически возвращает index самого большого (самого правого) * parameter. Для всех форм, кроме ?NNN, это будет соответствовать * количеству уникальных parameter. Если используются parameter формы ?NNN, * в списке могут быть пробелы.)^ * * См. также: [sqlite3_bind_blob|sqlite3_bind()], * [sqlite3_bind_parameter_name()], and * [sqlite3_bind_parameter_index()].

  **Форма вызова [`sqlite3_bind_parameter_count`](../../docs/core_catalog/bindings/db.lm2#L29338):**

  ```lm2
  db\sql\sqlite3\bind_parameter_count(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:95284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95284)

  Источник: [sqlite3.c:95280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95280) · [sqlite3.h:5074](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5074)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_579dfd6c2576c7ba).

  **По теме:** [DevDocs: sqlite3_bind_parameter_count](https://devdocs.io/sqlite/c3ref/bind_parameter_count) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_bind_parameter_count](https://www.sqlite.org/c3ref/bind_parameter_count.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_parameter_index`](../../docs/core_catalog/bindings/db.lm2#L27742)

  * CAPI3REF: index parameter с заданным именем * METHOD: sqlite3_stmt * * ^Возвращает index parameter SQL с учетом его имени. ^Возвращённое * значение index подходит для использования в качестве второго * parameter для [sqlite3_bind_blob|sqlite3_bind()]. ^Нулевой * возвращается, если соответствующий parameter не найден. ^Имя parameter * должно быть указано в UTF-8 , даже если исходный оператор * был подготовлен из UTF-16 text с использованием [sqlite3_prepare16_v2()] или * [sqlite3_prepare16_v3()]. * * См. также: [sqlite3_bind_blob|sqlite3_bind()], * [sqlite3_bind_parameter_count()],  и *[sqlite3_bind_parameter_name()].

  **Форма вызова [`sqlite3_bind_parameter_index`](../../docs/core_catalog/bindings/db.lm2#L27742):**

  ```lm2
  db\sql\sqlite3\bind_parameter_index(input_arg1 input_zName)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:95310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95310)

  Источник: [sqlite3.h:5123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5123) · [sqlite3.h:5139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5139)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_23a68b4083209536).

  **По теме:** [DevDocs: sqlite3_bind_parameter_index](https://devdocs.io/sqlite/c3ref/bind_parameter_index) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_bind_parameter_index](https://www.sqlite.org/c3ref/bind_parameter_index.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_parameter_name`](../../docs/core_catalog/bindings/db.lm2#L27786)

  * CAPI3REF: Имя parameter хоста * METHOD: sqlite3_stmt * * ^Интерфейс sqlite3_bind_parameter_name(P,N) возвращает * имя N-го [parameter SQL] в [подготовленном операторе] P. * ^(SQL parameter формы "?NNN" или ":AAA" или "@AAA" или "$AAA" * имеют имя, представляющее собой string "?NNN" или ":AAA" или "@AAA" или "$AAA" * соответственно. * Другими словами, начальный ":" или "$" или "@" или "?" * включается как часть имени.)^ * ^parameter формы "?" без следующего integer не имеют имени * и называются "nameless" или "anonymous parameters". * * ^Первый parameter хоста имеет index 1, а не 0. * * ^Если значение N выходит за пределы допустимого диапазона или N-й parameter * безымянный, то возвращается NULL. ^Возвращаемая string * всегда имеет кодировку UTF-8 , даже если именованный parameter * изначально указан как UTF-16 in [sqlite3_prepare16()], * [sqlite3_prepare16_v2()], or [sqlite3_prepare16_v3()]. * * См. также: [sqlite3_bind_blob|sqlite3_bind()], * [sqlite3_bind_parameter_count()],  и *[sqlite3_bind_parameter_index()].

  **Форма вызова [`sqlite3_bind_parameter_name`](../../docs/core_catalog/bindings/db.lm2#L27786):**

  ```lm2
  db\sql\sqlite3\bind_parameter_name(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:95295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95295)

  Источник: [sqlite3.c:95289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95289) · [sqlite3.h:5095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5095)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_ed30168210232fa0).

  **По теме:** [DevDocs: sqlite3_bind_parameter_name](https://devdocs.io/sqlite/c3ref/bind_parameter_name) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_bind_parameter_name](https://www.sqlite.org/c3ref/bind_parameter_name.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_pointer`](../../docs/core_catalog/bindings/db.lm2#L28209)

  **Форма вызова [`sqlite3_bind_pointer`](../../docs/core_catalog/bindings/db.lm2#L28209):**

  ```lm2
  db\sql\sqlite3\bind_pointer(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:95159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95159)

  Источник: [sqlite3.h:5070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5070) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_5ef09556ab33e07e).

  **По теме:** [DevDocs: sqlite3_bind_pointer](https://devdocs.io/sqlite/c3ref/bind_blob) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_bind_pointer](https://www.sqlite.org/c3ref/bind_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_text`](../../docs/core_catalog/bindings/db.lm2#L28009)

  **Форма вызова [`sqlite3_bind_text`](../../docs/core_catalog/bindings/db.lm2#L28009):**

  ```lm2
  db\sql\sqlite3\bind_text(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:95178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95178)

  Источник: [sqlite3.h:5065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5065) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_adf86a231048feef).

  **По теме:** [DevDocs: sqlite3_bind_text](https://devdocs.io/sqlite/c3ref/bind_blob) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_bind_text](https://www.sqlite.org/c3ref/bind_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_text16`](../../docs/core_catalog/bindings/db.lm2#L28071)

  **Форма вызова [`sqlite3_bind_text16`](../../docs/core_catalog/bindings/db.lm2#L28071):**

  ```lm2
  db\sql\sqlite3\bind_text16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:95203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95203)

  Источник: [sqlite3.h:5066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5066) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_269f6b394356755f).

  **По теме:** [DevDocs: sqlite3_bind_text16](https://devdocs.io/sqlite/c3ref/bind_blob) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_bind_text16](https://www.sqlite.org/c3ref/bind_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_text64`](../../docs/core_catalog/bindings/db.lm2#L28030)

  **Форма вызова [`sqlite3_bind_text64`](../../docs/core_catalog/bindings/db.lm2#L28030):**

  ```lm2
  db\sql\sqlite3\bind_text64(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_encoding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:95187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95187)

  Источник: [sqlite3.h:5067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5067) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_957927c1345f2728).

  **По теме:** [DevDocs: sqlite3_bind_text64](https://devdocs.io/sqlite/c3ref/bind_blob) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_bind_text64](https://www.sqlite.org/c3ref/bind_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_value`](../../docs/core_catalog/bindings/db.lm2#L28273)

  **Форма вызова [`sqlite3_bind_value`](../../docs/core_catalog/bindings/db.lm2#L28273):**

  ```lm2
  db\sql\sqlite3\bind_value(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:95213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95213)

  Источник: [sqlite3.h:5069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5069) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_959cec1556151451).

  **По теме:** [DevDocs: sqlite3_bind_value](https://devdocs.io/sqlite/c3ref/bind_blob) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_bind_value](https://www.sqlite.org/c3ref/bind_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_zeroblob`](../../docs/core_catalog/bindings/db.lm2#L28134)

  **Форма вызова [`sqlite3_bind_zeroblob`](../../docs/core_catalog/bindings/db.lm2#L28134):**

  ```lm2
  db\sql\sqlite3\bind_zeroblob(input_arg1 input_arg2 input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:95247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95247)

  Источник: [sqlite3.h:5071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5071) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_69d4ddcff1e0cbd0).

  **По теме:** [DevDocs: sqlite3_bind_zeroblob](https://devdocs.io/sqlite/c3ref/bind_blob) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_bind_zeroblob](https://www.sqlite.org/c3ref/bind_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\bind_zeroblob64`](../../docs/core_catalog/bindings/db.lm2#L28303)

  **Форма вызова [`sqlite3_bind_zeroblob64`](../../docs/core_catalog/bindings/db.lm2#L28303):**

  ```lm2
  db\sql\sqlite3\bind_zeroblob64(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:95262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95262)

  Источник: [sqlite3.h:5072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5072) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3efae8bf0a97287c).

  **По теме:** [DevDocs: sqlite3_bind_zeroblob64](https://devdocs.io/sqlite/c3ref/bind_blob) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_bind_zeroblob64](https://www.sqlite.org/c3ref/bind_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\carray_bind`](../../docs/core_catalog/bindings/db.lm2#L28257)

  * Вызовите этот интерфейс для привязки к версии CARRAY() с одним argument. То же, что sqlite3_carray_bind_v2() с parameter * pDestroy, установленным на NULL.

  **Форма вызова [`sqlite3_carray_bind`](../../docs/core_catalog/bindings/db.lm2#L28257):**

  ```lm2
  db\sql\sqlite3\carray_bind(input_pStmt input_i input_aData input_nData input_mFlags input_xDel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:235033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-235033)

  Источник: [sqlite3.c:235028](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L235028) · [sqlite3.h:11413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11413)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_02e74ddf4bf8b466).

  **По теме:** [DevDocs: sqlite3_carray_bind](https://devdocs.io/sqlite/c3ref/carray_bind) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_carray_bind](https://www.sqlite.org/c3ref/carray_bind.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\carray_bind_v2`](../../docs/core_catalog/bindings/db.lm2#L28235)

  * CAPI3REF: привязка значений array к табличной function CARRAY * * Интерфейс sqlite3_carray_bind_v2(S,I,P,N,F,X,D) привязывает значение array к * parameter, который является первым argument табличной function [carray()]. * parameter S — это pointer на [подготовленный оператор], который использует function * carray(). I — index parameter, который нужно привязать. I должен быть * index parameter, который является первым argument function carray() * с табличным значением. P — pointer на array, который нужно привязать, а N * — количество элементов в array. argument F является одной из * констант [SQLITE_CARRAY_INT32], [SQLITE_CARRAY_INT64], * [SQLITE_CARRAY_DOUBLE], [SQLITE_CARRAY_TEXT], *  или [SQLITE_CARRAY_BLOB] для указания datatype array P. * * Если argument X не является pointer NULL или одним из специальных * значений [SQLITE_STATIC] или [SQLITE_TRANSIENT], то SQLite * вызовет function X с argument D по завершении работы. используя данные из P. * Вызов X(D) является деструктором array P. Деструктор X(D) * вызывается, даже если вызов sqlite3_carray_bind_v2() завершается неудачей. Если parameter X * является значением особого случая [SQLITE_STATIC], то SQLite предполагает *, что статические данные и деструктор никогда не вызываются. Если parameter X * является значением особого случая [SQLITE_TRANSIENT], то * sqlite3_carray_bind_v2() создает свою собственную копию данных перед * возвратом и никогда не вызывает деструктор X. * * function sqlite3_carray_bind() работает так же, как sqlite3_carray_bind_v2() * с parameter D, установленным в P. Другими словами, * sqlite3_carray_bind(S,I,P,N,F,X) аналогичен * sqlite3_carray_bind_v2(S,I,P,N,F,X,P).

  **Форма вызова [`sqlite3_carray_bind_v2`](../../docs/core_catalog/bindings/db.lm2#L28235):**

  ```lm2
  db\sql\sqlite3\carray_bind_v2(input_pStmt input_i input_aData input_nData input_mFlags input_xDel input_pDel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:234928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-234928)

  Источник: [sqlite3.c:234913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L234913) · [sqlite3.h:11374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11374)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_2e2b77e247af4594).

  **По теме:** [DevDocs: sqlite3_carray_bind_v2](https://devdocs.io/sqlite/c3ref/carray_bind) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_carray_bind_v2](https://www.sqlite.org/c3ref/carray_bind.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\clear_bindings`](../../docs/core_catalog/bindings/db.lm2#L29347)

  * CAPI3REF: сброс всех привязок для подготовленного оператора * METHOD: sqlite3_stmt * * ^Вопреки интуиции многих, [sqlite3_reset()] не сбрасывает * [sqlite3_bind_blob | binding] в [подготовленном операторе]. * ^Используйте эту процедуру для сброса всех parameter хоста на NULL.

  **Форма вызова [`sqlite3_clear_bindings`](../../docs/core_catalog/bindings/db.lm2#L29347):**

  ```lm2
  db\sql\sqlite3\clear_bindings(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93399)

  Источник: [sqlite3.c:93396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93396) · [sqlite3.h:5141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5141)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_128f9e8b5fcf0c29).

  **По теме:** [DevDocs: sqlite3_clear_bindings](https://devdocs.io/sqlite/c3ref/clear_bindings) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_clear_bindings](https://www.sqlite.org/c3ref/clear_bindings.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\transfer_bindings`](../../docs/core_catalog/bindings/db.lm2#L29324)

  * Устаревший внешний интерфейс. Внутренний/основной код SQLite * должен вызывать sqlite3TransferBindings. * * Неправильно вызывать эту подпрограмму с операторами из * разных подключений к базе данных. Но поскольку это устаревший интерфейс, мы * не будем проверять это условие. * * Если два оператора содержат разное количество привязок, * возвращается SQLITE_ERROR. Ничто другое не может пойти не так, иначе возвращается * SQLITE_OK.

  **Форма вызова [`sqlite3_transfer_bindings`](../../docs/core_catalog/bindings/db.lm2#L29324):**

  ```lm2
  db\sql\sqlite3\transfer_bindings(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:95344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95344)

  Источник: [sqlite3.c:95332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95332) · [sqlite3.h:6054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6054)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_424b9c201b1e612b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\uri_parameter`](../../docs/core_catalog/bindings/db.lm2#L28459)

  * CAPI3REF: Получение значений для parameter URI * * Это служебные процедуры, полезные для [VFS|пользовательских реализаций VFS], * которые проверяют, является ли файл базы данных URI, содержащим определенный parameter запроса *, и если да, получают значение этого parameter запроса. * * Первый parameter этих интерфейсов (далее * именуемый F) должен быть одним из: * <ul> * <li> A pointer имени файла базы данных, созданный ядром SQLite и * переданный в method xOpen() реализации VFS, или * <li> Имя файла, полученное из [sqlite3_db_filename()], или * <li> Новое имя файла, созданное с использованием [sqlite3_create_filename()]. * </ul> * . Если parameter F не является одним из указанных выше, то поведение * не определено и, вероятно, нежелательно. Старые версии SQLite * были более терпимы к недопустимым parameter F, чем новые версии. * * Если F — подходящее имя файла (как описано в предыдущем абзаце) * и если P — имя parameter запроса, то * sqlite3_uri_parameter(F,P) возвращает значение parameter P *, если он существует, или pointer NULL, если P не отображается в качестве * parameter запроса в F. Если P — parameter запроса F и он * не имеет явного значения, тогда sqlite3_uri_parameter(F,P) возвращает * pointer на пустую string. * * Подпрограмма sqlite3_uri_boolean(F,P,B) предполагает, что P является boolean * parameter, и возвращает true (1) или ложь (0) в соответствии со значением * P. Подпрограмма sqlite3_uri_boolean(F,P,B) возвращает true (1), если * значение parameter запроса P равно единице. "yes", "true", или "on" в любом регистре * или если значение начинается с ненулевого числа. Подпрограммы * sqlite3_uri_boolean(F,P,B) возвращают значение false (0), если значение * parameter запроса P является одним из "no", "false",  или "off" в любом случае или *, если значение начинается с числового нуля. Если P не является parameter запроса * для F или если значение P не соответствует ни одному из * выше, то sqlite3_uri_boolean(F,P,B) возвращает (B!=0). * * Процедура sqlite3_uri_int64(F,P,D) преобразует значение P в * 64-битное integer со знаком и возвращает это integer или D, если P не * существует или если значение P не является integer. * * sqlite3_uri_key(F,N) возвращает pointer на имя (а не * значение) N-го parameter запроса для имени файла F или pointer NULL *, если N меньше нуля или больше, чем количество * parameter запроса минус 1. Значение N начинается с нуля, поэтому N должно быть 0 для получения * имени первого parameter запроса, 1 для второго parameter и * и т. д. * * Если F является pointer NULL, то sqlite3_uri_parameter(F,P) возвращает NULL и * sqlite3_uri_boolean(F,P,B) возвращает B. Если F не является pointer NULL и * не является pointer пути к файлу базы данных, который ядро SQLite передало * в xOpen VFS , то поведение этой подпрограммы неопределенно * и, вероятно, нежелательно. * * Начиная с SQLite [версия 3.31.0] ([dateof:3.31.0]) , входной parameter F * также может быть именем файла журнала отката или файла WAL * в дополнение к основному файлу базы данных. До версии 3.31.0,  эти * процедуры работали только в том случае, если F было именем основного файла базы данных. * Если parameter F является именем журнала отката или файла WAL, * он имеет доступ ко всем тем же parameter запроса, которые были найдены в * основном файле базы данных. * * Дополнительную информацию см. в документации [URI filename].

  **Форма вызова [`sqlite3_uri_parameter`](../../docs/core_catalog/bindings/db.lm2#L28459):**

  ```lm2
  db\sql\sqlite3\uri_parameter(input_z input_zParam)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:193297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193297)

  Источник: [sqlite3.h:4043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4043) · [sqlite3.h:4108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4108)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_e821ff11397cf67c).

  **По теме:** [DevDocs: sqlite3_uri_parameter](https://devdocs.io/sqlite/c3ref/uri_boolean) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_uri_parameter](https://www.sqlite.org/c3ref/uri_boolean.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_frombind`](../../docs/core_catalog/bindings/db.lm2#L29639)

  Возвращайте true, если значение parameter получено из sqlite3_bind().

  **Форма вызова [`sqlite3_value_frombind`](../../docs/core_catalog/bindings/db.lm2#L29639):**

  ```lm2
  db\sql\sqlite3\value_frombind(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93589)

  Источник: [sqlite3.c:93588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93588) · [sqlite3.h:6199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6199)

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

- [`db\sql\PQputCopyData`](../../docs/core_catalog/bindings/db.lm2#L22964)

  Подпрограммы для копирования/вывода

  **Форма вызова [`PQputCopyData`](../../docs/core_catalog/bindings/db.lm2#L22964):**

  ```lm2
  db\sql\postgresql_libpq\PQputCopyData(input_conn input_buffer input_nbytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:2712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2712)

  Источник: [fe-exec.c:2705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2705) · [libpq-fe.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L546)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_dc07b41fde6a582f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQputCopyData](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-SEND) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQputCopyEnd`](../../docs/core_catalog/bindings/db.lm2#L22723)

  PQputCopyEnd — отправить индикацию EOF на серверную часть во время COPY IN.

  **Форма вызова [`PQputCopyEnd`](../../docs/core_catalog/bindings/db.lm2#L22723):**

  ```lm2
  db\sql\postgresql_libpq\PQputCopyEnd(input_conn input_errormsg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:2766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2766)

  Источник: [fe-exec.c:2758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2758) · [libpq-fe.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L548)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_d8bd8e97a94ab97e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQputCopyEnd](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-SEND) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQputline`](../../docs/core_catalog/bindings/db.lm2#L22853)

  PQputline — отправляет string на сервер во время COPY IN. . Возвращает 0, если OK, EOF , если нет.

  **Форма вызова [`PQputline`](../../docs/core_catalog/bindings/db.lm2#L22853):**

  ```lm2
  db\sql\postgresql_libpq\PQputline(input_conn input_string)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:2935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2935)

  Источник: [fe-exec.c:2926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2926) · [libpq-fe.h:553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L553)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_8c4e46202d2e9589).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQputline](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-DEPRECATED) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_close`](../../docs/core_catalog/bindings/db.lm2#L23142)

  lo_close закрывает существующий большой object.

  **Форма вызова [`lo_close`](../../docs/core_catalog/bindings/db.lm2#L23142):**

  ```lm2
  db\sql\postgresql_libpq\lo_close(input_conn input_fd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-lobj.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-96)

  Источник: [fe-lobj.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L88) · [libpq-fe.h:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L690)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_b73d4797df732f6b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_creat`](../../docs/core_catalog/bindings/db.lm2#L23184)

  lo_creat создать новый большой object, режим игнорируется (когда-то он использовался)

  **Форма вызова [`lo_creat`](../../docs/core_catalog/bindings/db.lm2#L23184):**

  ```lm2
  db\sql\postgresql_libpq\lo_creat(input_conn input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-lobj.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-438)

  Источник: [fe-lobj.c:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L429) · [libpq-fe.h:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L695)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_5d119dfa6bd9dafe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_create`](../../docs/core_catalog/bindings/db.lm2#L22559)

  lo_create создает новый большой object, если lobjId не InvalidOid, он указывает OID для (попытки) создания

  **Форма вызова [`lo_create`](../../docs/core_catalog/bindings/db.lm2#L22559):**

  ```lm2
  db\sql\postgresql_libpq\lo_create(input_conn input_lobjId)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-lobj.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-474)

  Источник: [fe-lobj.c:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L465) · [libpq-fe.h:696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L696)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_be672b335b628e40).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_export`](../../docs/core_catalog/bindings/db.lm2#L22586)

  lo_export — экспортирует (инверсию) большой object. возвращает -1 в случае сбоя, 1, если OK

  **Форма вызова [`lo_export`](../../docs/core_catalog/bindings/db.lm2#L22586):**

  ```lm2
  db\sql\postgresql_libpq\lo_export(input_conn input_lobjId input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-lobj.c:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-748)

  Источник: [fe-lobj.c:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L742) · [libpq-fe.h:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L704)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_f215e8ad605065c6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_import`](../../docs/core_catalog/bindings/db.lm2#L22735)

  lo_import — импортирует файл как (инверсный) большой object.

  **Форма вызова [`lo_import`](../../docs/core_catalog/bindings/db.lm2#L22735):**

  ```lm2
  db\sql\postgresql_libpq\lo_import(input_conn input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-lobj.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-626)

  Источник: [fe-lobj.c:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L617) · [libpq-fe.h:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L702)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_1caf7baff5337260).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_import_with_oid`](../../docs/core_catalog/bindings/db.lm2#L22879)

  lo_import_with_oid — импортирует файл как (инверсный) большой object. можно указать большой идентификатор object.

  **Форма вызова [`lo_import_with_oid`](../../docs/core_catalog/bindings/db.lm2#L22879):**

  ```lm2
  db\sql\postgresql_libpq\lo_import_with_oid(input_conn input_filename input_lobjId)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-lobj.c:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-641)

  Источник: [fe-lobj.c:631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L631) · [libpq-fe.h:703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L703)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_6890e9f26bc40f9e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_lseek`](../../docs/core_catalog/bindings/db.lm2#L23250)

  lo_lseek изменить текущее местоположение чтения или записи на большом object

  **Форма вызова [`lo_lseek`](../../docs/core_catalog/bindings/db.lm2#L23250):**

  ```lm2
  db\sql\postgresql_libpq\lo_lseek(input_conn input_fd input_offset input_whence)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-lobj.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-344)

  Источник: [fe-lobj.c:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L339) · [libpq-fe.h:693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L693)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_be303b7b603bdd67).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_lseek64`](../../docs/core_catalog/bindings/db.lm2#L23233)

  lo_lseek64 изменить текущее местоположение чтения или записи на большом object

  **Форма вызова [`lo_lseek64`](../../docs/core_catalog/bindings/db.lm2#L23233):**

  ```lm2
  db\sql\postgresql_libpq\lo_lseek64(input_conn input_fd input_offset input_whence)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-lobj.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-385)

  Источник: [fe-lobj.c:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L380) · [libpq-fe.h:694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L694)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_cf15bec7a2e71bb0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_open`](../../docs/core_catalog/bindings/db.lm2#L22601)

  Процедуры доступа к большим object

  **Форма вызова [`lo_open`](../../docs/core_catalog/bindings/db.lm2#L22601):**

  ```lm2
  db\sql\postgresql_libpq\lo_open(input_conn input_lobjId input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-lobj.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-57)

  Источник: [fe-lobj.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L49) · [libpq-fe.h:688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L688)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_e564f94d327dea04).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_read`](../../docs/core_catalog/bindings/db.lm2#L23267)

  lo_read читает len byte большого object в buf

  **Форма вызова [`lo_read`](../../docs/core_catalog/bindings/db.lm2#L23267):**

  ```lm2
  db\sql\postgresql_libpq\lo_read(input_conn input_fd input_buf input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-lobj.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-245)

  Источник: [fe-lobj.c:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L236) · [libpq-fe.h:691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L691)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_20788dcc76eaf198).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_tell`](../../docs/core_catalog/bindings/db.lm2#L23149)

  lo_tell возвращает текущее местоположение поиска большого object.

  **Форма вызова [`lo_tell`](../../docs/core_catalog/bindings/db.lm2#L23149):**

  ```lm2
  db\sql\postgresql_libpq\lo_tell(input_conn input_fd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-lobj.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-515)

  Источник: [fe-lobj.c:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L510) · [libpq-fe.h:697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L697)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_41757a893ccf2860).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_tell64`](../../docs/core_catalog/bindings/db.lm2#L23161)

  lo_tell64 возвращает текущее местоположение поиска большого object.

  **Форма вызова [`lo_tell64`](../../docs/core_catalog/bindings/db.lm2#L23161):**

  ```lm2
  db\sql\postgresql_libpq\lo_tell64(input_conn input_fd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-lobj.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-548)

  Источник: [fe-lobj.c:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L543) · [libpq-fe.h:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L698)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_94e9269a9d49e41e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_truncate`](../../docs/core_catalog/bindings/db.lm2#L23306)

  lo_truncate усекает существующий большой object до заданного размера.

  **Форма вызова [`lo_truncate`](../../docs/core_catalog/bindings/db.lm2#L23306):**

  ```lm2
  db\sql\postgresql_libpq\lo_truncate(input_conn input_fd input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-lobj.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-131)

  Источник: [fe-lobj.c:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L123) · [libpq-fe.h:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L699)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_b63d35d389fbf0a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_truncate64`](../../docs/core_catalog/bindings/db.lm2#L23216)

  lo_truncate64 усекает существующий большой object до заданного размера.

  **Форма вызова [`lo_truncate64`](../../docs/core_catalog/bindings/db.lm2#L23216):**

  ```lm2
  db\sql\postgresql_libpq\lo_truncate64(input_conn input_fd input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-lobj.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-195)

  Источник: [fe-lobj.c:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L187) · [libpq-fe.h:700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L700)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_4e08eab15b69b572).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_unlink`](../../docs/core_catalog/bindings/db.lm2#L22571)

  lo_unlink удалить файл

  **Форма вызова [`lo_unlink`](../../docs/core_catalog/bindings/db.lm2#L22571):**

  ```lm2
  db\sql\postgresql_libpq\lo_unlink(input_conn input_lobjId)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-lobj.c:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-589)

  Источник: [fe-lobj.c:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L583) · [libpq-fe.h:701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L701)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_a2ba3fefd354c8f1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\lo_write`](../../docs/core_catalog/bindings/db.lm2#L23201)

  lo_write записать len byte buf в большой object fd

  **Форма вызова [`lo_write`](../../docs/core_catalog/bindings/db.lm2#L23201):**

  ```lm2
  db\sql\postgresql_libpq\lo_write(input_conn input_fd input_buf input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-lobj.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-295)

  Источник: [fe-lobj.c:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-lobj.c#L288) · [libpq-fe.h:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L692)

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

- [`db\sql\aggregate_context`](../../docs/core_catalog/bindings/db.lm2#L26694)

  * CAPI3REF: Получение context агрегатной function * METHOD: sqlite3_context * * Реализации агрегатных function SQL используют эту * процедуру для выделения memory для хранения своего состояния. * * ^При первом вызове подпрограммы sqlite3_aggregate_context(C,N) * для конкретной агрегатной function SQLite выделяет * N byte memory, обнуляет эту memory и возвращает * pointer на новую memory. ^При втором и последующих вызовах * sqlite3_aggregate_context() для одного и того же instance агрегатной function * возвращается один и тот же buffer. Sqlite3_aggregate_context() обычно * вызывается один раз при каждом вызове callback xStep, а затем один * последний раз при вызове callback xFinal. ^(Если ни одна строка не соответствует * агрегатному запросу, callback xStep() реализации агрегатной function * никогда не вызывается, а xFinal() вызывается ровно один раз. * В этих случаях sqlite3_aggregate_context() может быть вызван * в первый раз из xFinal().)^ * * ^The Подпрограмма sqlite3_aggregate_context(C,N) возвращает pointer NULL * при первом вызове, если N меньше или равно нулю или если * произошла ошибка выделения memory. * * ^(Объем пространства, выделенного sqlite3_aggregate_context(C,N) * определяется parameter N при первом успешном вызове. Изменение * значения N при любом последующем вызове sqlite3_aggregate_context() внутри * того же instance агрегатной function не приведет к изменению размера * выделения memory.)^ В callback xFinal принято устанавливать * N=0 в вызовах sqlite3_aggregate_context(C,N), чтобы * не происходило бессмысленного выделения memory. * * ^SQLite автоматически освобождает memory, выделенную * sqlite3_aggregate_context(), когда агрегатный запрос завершается. * * Первый parameter должен быть копией * [sqlite3_context | SQL function context], который является первым parameter * процедуры callback xStep или xFinal, реализующей агрегатную * function. * * Эта подпрограмма должна вызываться из того же thread, * в котором выполняется агрегатная function SQL.

  **Форма вызова [`sqlite3_aggregate_context`](../../docs/core_catalog/bindings/db.lm2#L26694):**

  ```lm2
  db\sql\sqlite3\aggregate_context(input_arg1 input_nBytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:94459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94459)

  Источник: [sqlite3.c:94454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94454) · [sqlite3.h:6260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6260)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_e1cc24bef5c63f33).

  **По теме:** [DevDocs: sqlite3_aggregate_context](https://devdocs.io/sqlite/c3ref/aggregate_context) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_aggregate_context](https://www.sqlite.org/c3ref/aggregate_context.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\aggregate_count`](../../docs/core_catalog/bindings/db.lm2#L29101)

  * CAPI3REF: Устаревшие function * устарели * * Эти function [устарели]. Для обеспечения * обратной совместимости со старым кодом эти function продолжают * поддерживаться. Однако новым приложениям следует * избегать использования этих function. Чтобы побудить программистов избегать * этих function, мы не будем объяснять, что они делают.

  **Форма вызова [`sqlite3_aggregate_count`](../../docs/core_catalog/bindings/db.lm2#L29101):**

  ```lm2
  db\sql\sqlite3\aggregate_count(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:94568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94568)

  Источник: [sqlite3.c:94559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94559) · [sqlite3.h:6041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6041)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_56b29468625ce303).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\auto_extension`](../../docs/core_catalog/bindings/db.lm2#L29748)

  * CAPI3REF: автоматическая загрузка статически связанных расширений * * ^Этот интерфейс вызывает вызов function xEntryPoint() для * каждого нового [соединения с базой данных], которое создается. Идея здесь в том, что * xEntryPoint() является точкой входа для статически связанного [расширения SQLite] *, которое должно автоматически загружаться во все новые подключения к базе данных. * * ^(Хотя прототип function показывает, что xEntryPoint() не принимает * никаких argument и возвращает void, SQLite вызывает xEntryPoint() с тремя * argument и ожидает integer результат, как если бы signature точки входа * была следующей: * * * int xEntryPoint( * sqlite3 *db, * char **pzErrMsg, * const struct sqlite3_api_routines *pThunk * ); * )^ * * Если подпрограмма xEntryPoint обнаруживает ошибку, она должна указать *pzErrMsg * на соответствующее сообщение об ошибке (полученное из [sqlite3_mprintf()]) * и вернуть соответствующий [error code] ^SQLite гарантирует, что *pzErrMsg *. является NULL перед вызовом xEntryPoint(). ^SQLite вызовет * [sqlite3_free()] для *pzErrMsg после возврата xEntryPoint(). ^ Если какой-либо * xEntryPoint() возвращает ошибку, [sqlite3_open()], [sqlite3_open16()], * or] Вызов [sqlite3_open_v2()], вызвавший xEntryPoint(), завершится неудачно. * * ^Вызов sqlite3_auto_extension(X) с точкой входа X, которая уже * находится в списке автоматических расширений, является безобидным бездействием. ^Никакая точка входа * не будет вызываться более одного раза для каждого открытого соединения с базой данных. * * См. также: [sqlite3_reset_auto_extension()] * и [sqlite3_cancel_auto_extension()]

  **Форма вызова [`sqlite3_auto_extension`](../../docs/core_catalog/bindings/db.lm2#L29748):**

  ```lm2
  db\sql\sqlite3\auto_extension(input_xEntryPoint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:144512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-144512)

  Источник: [sqlite3.c:144508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L144508) · [sqlite3.h:7657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7657)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_c30f9febd05f0729).

  **По теме:** [DevDocs: sqlite3_auto_extension](https://devdocs.io/sqlite/c3ref/auto_extension) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_auto_extension](https://www.sqlite.org/c3ref/auto_extension.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\cancel_auto_extension`](../../docs/core_catalog/bindings/db.lm2#L29882)

  * CAPI3REF: Отмена автоматической загрузки расширений * * ^Интерфейс [sqlite3_cancel_auto_extension(X)] отменяет регистрацию * процедуры инициализации X, которая была зарегистрирована с помощью предварительного вызова * [sqlite3_auto_extension(X)]. ^Процедура [sqlite3_cancel_auto_extension(X)] * возвращает 1, если процедура инициализации X была * успешно отменена, и возвращает 0, если X не было в списке процедур инициализации *.

  **Форма вызова [`sqlite3_cancel_auto_extension`](../../docs/core_catalog/bindings/db.lm2#L29882):**

  ```lm2
  db\sql\sqlite3\cancel_auto_extension(input_xEntryPoint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:144562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-144562)

  Источник: [sqlite3.c:144553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L144553) · [sqlite3.h:7695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7695)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_7fdfdaa979aac69c).

  **По теме:** [DevDocs: sqlite3_cancel_auto_extension](https://devdocs.io/sqlite/c3ref/cancel_auto_extension) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_cancel_auto_extension](https://www.sqlite.org/c3ref/cancel_auto_extension.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\collation_needed`](../../docs/core_catalog/bindings/db.lm2#L27254)

  * CAPI3REF: callback, необходимые для сопоставления * METHOD: sqlite3 * * ^Чтобы избежать необходимости регистрировать все последовательности сопоставления перед использованием * базы данных, можно зарегистрировать одну callback с * [соединением с базой данных], которая будет вызываться каждый раз, когда требуется неопределенная последовательность сопоставления *. * * ^Если function зарегистрирована с использованием sqlite3_collation_needed() API, * , то ей передаются имена неопределенных последовательностей сопоставления в виде string, * закодированных в UTF-8. ^Если используется sqlite3_collation_needed16(), * имена передаются как UTF-16  в машинном машинном byte order. * ^Вызов любой function заменяет существующий callback, необходимый для сопоставления. * * ^(При вызове callback первый передаваемый argument является копией * второго argument для sqlite3_collation_needed() или * sqlite3_collation_needed16(). Второй argument - это * соединение с базой данных. Третий argument - один из [SQLITE_UTF8], [SQLITE_UTF16BE], * or [SQLITE_UTF16LE], указывающий наиболее желательную форму требуемой function сортировки *. Четвертый parameter - имя * требуемая последовательность сопоставления.)^ * * callback должна зарегистрировать желаемое сопоставление, используя * [sqlite3_create_collation()], [sqlite3_create_collation16()], or * [sqlite3_create_collation_v2()].

  **Форма вызова [`sqlite3_collation_needed`](../../docs/core_catalog/bindings/db.lm2#L27254):**

  ```lm2
  db\sql\sqlite3\collation_needed(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:192231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192231)

  Источник: [sqlite3.c:192227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192227) · [sqlite3.h:6792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6792)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_9424d673e14467f2).

  **По теме:** [DevDocs: sqlite3_collation_needed](https://devdocs.io/sqlite/c3ref/collation_needed) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_collation_needed](https://www.sqlite.org/c3ref/collation_needed.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\collation_needed16`](../../docs/core_catalog/bindings/db.lm2#L27235)

  * Зарегистрируйте callback фабрики последовательности сопоставления с handle базы данных * db. Замените любую ранее установленную фабрику последовательности сортировки.

  **Форма вызова [`sqlite3_collation_needed16`](../../docs/core_catalog/bindings/db.lm2#L27235):**

  ```lm2
  db\sql\sqlite3\collation_needed16(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:192252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192252)

  Источник: [sqlite3.c:192248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192248) · [sqlite3.h:6824](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6824)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_d044925e89887ca6).

  **По теме:** [DevDocs: sqlite3_collation_needed16](https://devdocs.io/sqlite/c3ref/collation_needed) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_collation_needed16](https://www.sqlite.org/c3ref/collation_needed.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\create_collation`](../../docs/core_catalog/bindings/db.lm2#L26048)

  * CAPI3REF: определение новых последовательностей сортировки * METHOD: sqlite3 * * ^Эти function добавляют, удаляют или изменяют [сортировку], связанную * с [соединением с базой данных], указанным в качестве первого argument. * * ^Имя сопоставления — это string UTF-8  * для sqlite3_create_collation() и sqlite3_create_collation_v2() * и string UTF-16  в собственном byte order для sqlite3_create_collation16(). * ^Имена parameter сортировки, которые сравниваются равными согласно [sqlite3_strnicmp()], * считаются одним и тем же именем. * * ^(Третий argument (eTextRep) должен быть одной из констант: * <ul> * <li> [SQLITE_UTF8], * <li> [SQLITE_UTF16LE], * <li> [SQLITE_UTF16BE], * <li> [SQLITE_UTF16], or * <li> [SQLITE_UTF16_ALIGNED]. * </ul>)^ * ^argument eTextRep определяет кодировку string, передаваемых * в callback function сортировки, xCompare. * ^[SQLITE_UTF16] и значения [SQLITE_UTF16_ALIGNED] для eTextRep * заставляют string быть UTF16 с собственным byte order * ^Значение [SQLITE_UTF16_ALIGNED] для eTextRep заставляет string начинаться * с четного адреса byte. * * ^Четвертый argument, pArg, представляет собой pointer данных приложения, который передается * в качестве первого argument callback function сортировки. * * ^Пятый argument, xCompare, является pointer на function сортировки. * ^Несколько function сортировки могут быть зарегистрированы с одним и тем же именем, * с разными parameter eTextRep, и SQLite будет использовать ту * function, которая требует наименьшего объема преобразования данных. * ^Если argument xCompare равен NULL, то function сортировки * удаляется. ^Когда все function сортировки с одинаковым именем будут удалены, * эта сортировка больше не будет использоваться. * * ^callback function сортировки вызывается с копией pointer данных приложения pArg * и с двумя string в кодировке, указанной * argument eTextRep. Два integer parameter callback function сортировки * представляют собой длину двух string в byte. function сортировки * должна возвращать integer, которое является отрицательным, нулевым или положительным *, если первая string меньше, равна или больше второй * соответственно. function сопоставления должна всегда возвращать один и тот же ответ * при одних и тех же входных данных. Если две или более function сортировки зарегистрированы * с одним и тем же именем сортировки (с использованием разных значений eTextRep), то все * должны давать эквивалентный ответ при вызове с эквивалентными string. * function сортировки должна подчиняться следующим свойствам для всех * string A, B и C: * * <ol> * <li> If A==B then B==A. * <li> Если A==B и B==C, то A==C. * <li> Если A<B THEN B>A. * <li> Если A<B and B<C then A<C. * </ol> * * Если function сортировки не соответствует любому из вышеуказанных ограничений и эта * function сортировки зарегистрирована и используется, то поведение SQLite * не определено. * * ^sqlite3_create_collation_v2() работает аналогично sqlite3_create_collation() * с тем дополнением, что callback xDestroy вызывается для pArg, * когда function сортировки удаляется. * ^function сортировки удаляются, когда они переопределяются последующими * вызовами function создания сортировки или когда * [соединение с базой данных] закрывается с помощью [sqlite3_close()]. * * ^callback xDestroy — это <u>not</u>, вызываемый в случае сбоя function * sqlite3_create_collation_v2(). Приложения, которые вызывают * sqlite3_create_collation_v2() с argument, отличным от NULL xDestroy Zargument, должны * проверять код возврата и удалять pointer данных приложения * самостоятельно, а не ожидать, что SQLite справится с этим за них. * Он отличается от любого другого интерфейса SQLite. Несогласованность * досадна, но ее нельзя изменить, не нарушив * обратную совместимость. * * См. также: [sqlite3_collation_needed()] и [sqlite3_collation_needed16()].

  **Форма вызова [`sqlite3_create_collation`](../../docs/core_catalog/bindings/db.lm2#L26048):**

  ```lm2
  db\sql\sqlite3\create_collation(input_arg1 input_zName input_eTextRep input_pArg input_xCompare)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:192163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192163)

  Источник: [sqlite3.c:192160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192160) · [sqlite3.h:6688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6688)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_f6c428424784cdee).

  **По теме:** [DevDocs: sqlite3_create_collation](https://devdocs.io/sqlite/c3ref/create_collation) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_create_collation](https://www.sqlite.org/c3ref/create_collation.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\create_collation16`](../../docs/core_catalog/bindings/db.lm2#L26438)

  * Зарегистрируйте новую последовательность сопоставления с handle базы данных db.

  **Форма вызова [`sqlite3_create_collation16`](../../docs/core_catalog/bindings/db.lm2#L26438):**

  ```lm2
  db\sql\sqlite3\create_collation16(input_arg1 input_zName input_eTextRep input_pArg input_xCompare)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:192201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192201)

  Источник: [sqlite3.c:192198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192198) · [sqlite3.h:6784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6784)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3a8d729435fd0530).

  **По теме:** [DevDocs: sqlite3_create_collation16](https://devdocs.io/sqlite/c3ref/create_collation) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_create_collation16](https://www.sqlite.org/c3ref/create_collation.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\create_collation_v2`](../../docs/core_catalog/bindings/db.lm2#L26025)

  * Зарегистрируйте новую последовательность сопоставления с handle базы данных db.

  **Форма вызова [`sqlite3_create_collation_v2`](../../docs/core_catalog/bindings/db.lm2#L26025):**

  ```lm2
  db\sql\sqlite3\create_collation_v2(input_arg1 input_zName input_eTextRep input_pArg input_xCompare input_xDestroy)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:192176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192176)

  Источник: [sqlite3.c:192173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192173) · [sqlite3.h:6776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6776)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_5682692c21a93532).

  **По теме:** [DevDocs: sqlite3_create_collation_v2](https://devdocs.io/sqlite/c3ref/create_collation) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_create_collation_v2](https://www.sqlite.org/c3ref/create_collation.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\create_function`](../../docs/core_catalog/bindings/db.lm2#L25953)

  * CAPI3REF: Создать или переопределить function SQL * KEYWORDS: {процедуры создания function} * METHOD: sqlite3 * * ^Эти function (совместно известные как "function creation routines") * используются для добавления SQL function или агрегатов или для переопределения поведения * существующих function или агрегатов SQL. Единственными различиями между * тремя подпрограммами "sqlite3_create_function*" являются кодировка текста, * ожидаемая для второго parameter (имя создаваемой function), а также наличие или отсутствие callback деструктора для * pointer данных приложения. function sqlite3_create_window_function() * аналогична, но позволяет пользователю предоставлять дополнительные callback, * необходимые для [агрегированных оконных function]. * * ^Первый parameter — это [соединение с базой данных], к которому необходимо добавить function SQL *. ^Если приложение использует более одного * соединения с базой данных, то определяемые приложением function SQL необходимо * добавить к каждому соединению с базой данных отдельно. * * ^Второй parameter — это имя function SQL, которую необходимо создать или * переопределить. ^Длина имени ограничена byte 255 в представлении UTF-8 * , за исключением нулевого терминатора. ^Обратите внимание, что предельная длина имени * указана в UTF-8 byte, а не в символах или UTF-16 byte. * ^Любая попытка создать function с более длинным именем * приведет к возврату [SQLITE_MISUSE]. * * ^Третий parameter (nArg) * — это количество argument, которые принимает function SQL или * агрегат. ^Если этот parameter равен -1, то function SQL или * агрегат может принимать любое количество argument между 0 и пределом, * установленным [sqlite3_limit]([SQLITE_LIMIT_FUNCTION_ARG]). . Если третий * parameter меньше -1 или больше 127, тогда поведение * не определено. * * ^Четвертый parameter, eTextRep, определяет, что * [SQLITE_UTF8 | кодировка текста] эта function SQL предпочитает * свои parameter. Приложение должно установить для этого parameter значение * [SQLITE_UTF16LE], если реализация function вызывает * [sqlite3_value_text16le()] на входе, или [SQLITE_UTF16BE], если * реализация вызывает [sqlite3_value_text16be()] на входе, или * [SQLITE_UTF16], если используется [sqlite3_value_text16()], или [SQLITE_UTF8] * иначе. ^Одну и ту же function SQL можно зарегистрировать несколько раз, используя * разные предпочтительные кодировки текста, с разными реализациями * для каждой кодировки. * ^Если доступно несколько реализаций одной и той же function, SQLite * выберет ту, которая требует наименьшего объема преобразования данных. * * ^Четвертый parameter может быть дополнительно объединён побитовой операцией OR с [SQLITE_DETERMINISTIC] *, чтобы указать, что function всегда будет возвращать один и тот же результат при * одних и тех же входных данных в одном операторе SQL. Большинство function SQL * являются детерминированными. Встроенная function [random()] SQL является примером * function, которая не является детерминированной. Планировщик запросов SQLite может * выполнять дополнительную оптимизацию детерминированных function, поэтому использование * flag [SQLITE_DETERMINISTIC] рекомендуется там, где это возможно. * * ^Четвертый parameter также может дополнительно включать flag [SQLITE_DIRECTONLY] *, который, если он присутствует, предотвращает вызов function из * внутри VIEW, TRIGGER, ограничений CHECK, сгенерированных выражений столбцов, * индексных выражений или предложения WHERE частичных index. * * Для обеспечения максимальной безопасности flag [SQLITE_DIRECTONLY] рекомендуется * для всех определяемых приложением function SQL, которые не нужно * использовать внутри триггеров, представлений, ограничений CHECK или других элементов * схемы базы данных. Этот flag особенно рекомендуется для function SQL *, которые имеют побочные эффекты или раскрывают внутреннее состояние приложения. * Без этого flag злоумышленник может изменить схему * файла базы данных, включив в нее вызовы function с parameter, * выбранными злоумышленником, которые приложение затем выполнит, * когда файл базы данных будет открыт и прочитан. * * ^(Пятый parameter представляет собой произвольный pointer. Реализация function * может получить доступ к этому pointer с помощью [sqlite3_user_data()].)^ * * ^Шестой, седьмой и восьмой parameter, передаваемые трем * function "sqlite3_create_function*", xFunc, xStep  и xFinal, являются * pointer на function языка C, которые реализуют SQL function или * агрегат. ^ Скалярная function SQL требует реализации только callback xFunc *; pointer NULL должны передаваться как parameter xStep и xFinal *. ^Агрегатная function SQL требует реализации xStep *, а для xFunc должен быть передан pointer xFinal и NULL. ^Чтобы удалить существующую * function или агрегат SQL, передайте pointer NULL для всех трех callback * function. * * ^Шестой, седьмой, восьмой и девятый parameter (xStep, xFinal, xValue *  и xInverse), передаваемые в sqlite3_create_window_function, являются pointer на * callback языка C, реализующие новую function. xStep и xFinal * оба должны быть отличными от NULL. xValue , а xInverse могут быть либо NULL, * в этом случае создается обычная агрегатная function, либо обе должны быть * отличными от NULL, и в этом случае новая function может использоваться либо как агрегатная *, либо как агрегатная оконная function. Более подробную информацию о реализации * агрегатных оконных function можно найти * в [пользовательских оконных function|доступно здесь]. * * ^(Если последний parameter sqlite3_create_function_v2() или * sqlite3_create_window_function() не NULL, то это деструктор для * pointer данных приложения. Деструктор вызывается, когда function * удаляется, либо при перегрузке, либо при закрытии соединения с базой данных *.)^ ^Деструктор также вызывается, если вызывается * sqlite3_create_function_v2() завершается с ошибкой. ^При вызове callback деструктора * ему передается единственный argument, который является копией pointer данных приложения, * который был пятым parameter для sqlite3_create_function_v2(). * * ^Допускается зарегистрировать несколько реализаций одних и тех же * function с одним и тем же именем, но либо с разным количеством * argument, либо с разными предпочтительными кодировками текста. ^SQLite будет использовать * реализацию, которая наиболее точно соответствует способу использования * function SQL. ^Реализация function с неотрицательным * parameter nArg лучше подходит, чем реализация function с * отрицательным nArg. ^function, в которой предпочтительная кодировка текста * соответствует кодировке базы данных, * лучше соответствует, чем function, в которой кодировка отличается. * ^function, в которой разница в кодировке * находится между UTF16le и UTF16be *, является более близким соответствием, чем function, в которой разница в кодировке * находится между UTF8 и UTF16. * * ^Встроенные function могут быть перегружены новыми function, определяемыми приложением. * * ^function, определяемая приложением, может вызывать другие * интерфейсы SQLite. Однако такие вызовы не должны * закрывать соединение с базой данных, а также завершать или сбрасывать подготовленный * оператор, в котором выполняется function.

  **Форма вызова [`sqlite3_create_function`](../../docs/core_catalog/bindings/db.lm2#L25953):**

  ```lm2
  db\sql\sqlite3\create_function(input_db input_zFunctionName input_nArg input_eTextRep input_pApp input_xFunc input_xStep input_xFinal)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:190503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190503)

  Источник: [sqlite3.c:190500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190500) · [sqlite3.h:5708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5708)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_d132d1088f54f0e9).

  **По теме:** [DevDocs: sqlite3_create_function](https://devdocs.io/sqlite/c3ref/create_function) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_create_function](https://www.sqlite.org/c3ref/create_function.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\create_function16`](../../docs/core_catalog/bindings/db.lm2#L26418)

  **Форма вызова [`sqlite3_create_function16`](../../docs/core_catalog/bindings/db.lm2#L26418):**

  ```lm2
  db\sql\sqlite3\create_function16(input_db input_zFunctionName input_nArg input_eTextRep input_pApp input_xFunc input_xStep input_xFinal)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:190547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190547)

  Источник: [sqlite3.h:5841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5841) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_cb1c3cb3c8181415).

  **По теме:** [DevDocs: sqlite3_create_function16](https://devdocs.io/sqlite/c3ref/create_function) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_create_function16](https://www.sqlite.org/c3ref/create_function.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\create_function_v2`](../../docs/core_catalog/bindings/db.lm2#L25924)

  **Форма вызова [`sqlite3_create_function_v2`](../../docs/core_catalog/bindings/db.lm2#L25924):**

  ```lm2
  db\sql\sqlite3\create_function_v2(input_db input_zFunctionName input_nArg input_eTextRep input_pApp input_xFunc input_xStep input_xFinal input_xDestroy)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:190516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190516)

  Источник: [sqlite3.h:5851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5851) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a454d992d93140a2).

  **По теме:** [DevDocs: sqlite3_create_function_v2](https://devdocs.io/sqlite/c3ref/create_function) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_create_function_v2](https://www.sqlite.org/c3ref/create_function.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\create_module`](../../docs/core_catalog/bindings/db.lm2#L26172)

  * CAPI3REF: Регистрация реализации виртуальной таблицы * METHOD: sqlite3 * * ^Эти процедуры используются для регистрации нового имени [модуля виртуальной таблицы]. * ^Имена модулей должны быть зарегистрированы перед * созданием новой [виртуальной таблицы] с использованием модуля и перед использованием * уже существующей [виртуальной таблицы] для модуля. * * ^Имя модуля регистрируется в [подключении к базе данных], указанном * первым parameter. ^Имя модуля задается вторым parameter *. ^Третий parameter — это pointer на * реализацию [модуля виртуальной таблицы]. ^Четвертый * parameter — это произвольный pointer данных клиента, который передается * в method [xCreate] и [xConnect] модуля виртуальной таблицы * при создании или повторной инициализации новой виртуальной таблицы. * * ^Интерфейс sqlite3_create_module_v2() имеет пятый parameter, который * является pointer на деструктор для pClientData. ^SQLite * вызовет function деструктора (если это не NULL), когда SQLite * больше не нуждается в pointer pClientData. ^Деструктор также будет * вызван в случае сбоя вызова sqlite3_create_module_v2(). * ^Интерфейс sqlite3_create_module() * эквивалентен sqlite3_create_module_v2() с деструктором NULL *. * * ^Если третий parameter (pointer на object sqlite3_module) равен * NULL, то новый модуль не создается, а все существующие модули с * таким же именем удаляются. * * См. также: [sqlite3_drop_modules()]

  **Форма вызова [`sqlite3_create_module`](../../docs/core_catalog/bindings/db.lm2#L26172):**

  ```lm2
  db\sql\sqlite3\create_module(input_db input_zName input_p input_pClientData)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:162712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-162712)

  Источник: [sqlite3.h:7984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7984) · [sqlite3.h:8016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8016)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_33f58545b6168db9).

  **По теме:** [DevDocs: sqlite3_create_module](https://devdocs.io/sqlite/c3ref/create_module) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_create_module](https://www.sqlite.org/c3ref/create_module.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\create_module_v2`](../../docs/core_catalog/bindings/db.lm2#L26190)

  **Форма вызова [`sqlite3_create_module_v2`](../../docs/core_catalog/bindings/db.lm2#L26190):**

  ```lm2
  db\sql\sqlite3\create_module_v2(input_db input_zName input_p input_pClientData input_xDestroy)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:162727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-162727)

  Источник: [sqlite3.h:8022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8022) · [sqlite3.c:8344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L8344)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_9eb114e65b7ef038).

  **По теме:** [DevDocs: sqlite3_create_module_v2](https://devdocs.io/sqlite/c3ref/create_module) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_create_module_v2](https://www.sqlite.org/c3ref/create_module.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\create_window_function`](../../docs/core_catalog/bindings/db.lm2#L25982)

  **Форма вызова [`sqlite3_create_window_function`](../../docs/core_catalog/bindings/db.lm2#L25982):**

  ```lm2
  db\sql\sqlite3\create_window_function(input_db input_zFunctionName input_nArg input_eTextRep input_pApp input_xStep input_xFinal input_xValue input_xInverse input_xDestroy)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:190530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190530)

  Источник: [sqlite3.h:5862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5862) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_4b7674e6e82f4ae7).

  **По теме:** [DevDocs: sqlite3_create_window_function](https://devdocs.io/sqlite/c3ref/create_function) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_create_window_function](https://www.sqlite.org/c3ref/create_function.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\declare_vtab`](../../docs/core_catalog/bindings/db.lm2#L25727)

  * CAPI3REF: Объявление схемы виртуальной таблицы * * ^method [xCreate] и [xConnect] * [модуля виртуальной таблицы] вызывают этот интерфейс * для объявления format (имен и datatype столбцов) * виртуальных таблиц, которые они реализуют.

  **Форма вызова [`sqlite3_declare_vtab`](../../docs/core_catalog/bindings/db.lm2#L25727):**

  ```lm2
  db\sql\sqlite3\declare_vtab(input_arg1 input_zSQL)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:163419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-163419)

  Источник: [sqlite3.c:163414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L163414) · [sqlite3.h:8094](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8094)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_9bec26b758685e98).

  **По теме:** [DevDocs: sqlite3_declare_vtab](https://devdocs.io/sqlite/c3ref/declare_vtab) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_declare_vtab](https://www.sqlite.org/c3ref/declare_vtab.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\drop_modules`](../../docs/core_catalog/bindings/db.lm2#L26137)

  * CAPI3REF: удаление ненужных реализаций виртуальных таблиц * METHOD: sqlite3 * * ^Интерфейс sqlite3_drop_modules(D,L) удаляет все модули виртуальных * таблиц из соединения с базой данных D, за исключением тех, которые указаны в списке L. * parameter L должен быть либо NULL, либо pointer на array pointer * на string, в которых указан array. завершается одним pointer NULL. * ^Если parameter L равен NULL, то все модули виртуальных таблиц удаляются. * * См. также: [sqlite3_create_module()]

  **Форма вызова [`sqlite3_drop_modules`](../../docs/core_catalog/bindings/db.lm2#L26137):**

  ```lm2
  db\sql\sqlite3\drop_modules(input_db input_azKeep)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:162744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-162744)

  Источник: [sqlite3.c:162740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L162740) · [sqlite3.h:8030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8030)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_72642a09848bf6db).

  **По теме:** [DevDocs: sqlite3_drop_modules](https://devdocs.io/sqlite/c3ref/drop_modules) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_drop_modules](https://www.sqlite.org/c3ref/drop_modules.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\enable_load_extension`](../../docs/core_catalog/bindings/db.lm2#L26941)

  * CAPI3REF: включить или отключить загрузку расширений * METHOD: sqlite3 * * ^ Чтобы не открывать бреши в безопасности в старых приложениях, которые * не готовы к работе с [загрузкой расширений], а также в качестве средства отключения * [загрузки расширений] при оценке введенного пользователем SQL, для включения предусмотрен следующий API * механизм [sqlite3_load_extension()] включается и выключается. * * ^По умолчанию загрузка расширений отключена. * ^Вызовите процедуру sqlite3_enable_load_extension() с onoff==1 *, чтобы включить загрузку расширения, и вызовите ее с onoff==0, чтобы * снова выключить ее. * * ^Этот интерфейс включает или отключает function C-API * [sqlite3_load_extension()]  и SQL [load_extension()]. * ^(Используйте [sqlite3_db_config](db,[SQLITE_DBCONFIG_ENABLE_LOAD_EXTENSION],..) * для включения или отключения только C-API.)^ * * Предупреждение системы безопасности: рекомендуется, чтобы загрузка расширения * была включена с использованием method [SQLITE_DBCONFIG_ENABLE_LOAD_EXTENSION] *, а не этого интерфейса, поэтому function [load_extension()] SQL * остается отключенной. Это не позволит внедрениям SQL предоставить злоумышленникам * доступ к возможностям загрузки расширений.

  **Форма вызова [`sqlite3_enable_load_extension`](../../docs/core_catalog/bindings/db.lm2#L26941):**

  ```lm2
  db\sql\sqlite3\enable_load_extension(input_db input_onoff)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:144463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-144463)

  Источник: [sqlite3.c:144459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L144459) · [sqlite3.h:7630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7630)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_765210a3574f3ad4).

  **По теме:** [DevDocs: sqlite3_enable_load_extension](https://devdocs.io/sqlite/c3ref/enable_load_extension) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_enable_load_extension](https://www.sqlite.org/c3ref/enable_load_extension.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\load_extension`](../../docs/core_catalog/bindings/db.lm2#L25878)

  * CAPI3REF: загрузить расширение * METHOD: sqlite3 * * ^Этот интерфейс загружает библиотеку расширений SQLite из указанного файла. * * ^Интерфейс sqlite3_load_extension() пытается загрузить библиотеку * [расширение SQLite], содержащуюся в файле zFile. Если * файл не может быть загружен напрямую, предпринимаются попытки загрузить * с добавлением различных расширений имени файла, специфичных для операционной системы. * Например, если "samplelib" не может быть загружен, то можно * также попробовать такие имена, как * "samplelib.so" или "samplelib.dylib" или "samplelib.dll". * * ^Точка входа — zProc. * ^(zProc может быть 0, и в этом случае SQLite попытается придумать * имя точки входа самостоятельно. Сначала он пробует "sqlite3_extension_init". * Если это не сработает, он пробует имена в форме "sqlite3_X_init" * где X состоит из строчных букв, эквивалентных всем буквенным * символам ASCII или всем ASCII буквенно-цифровые символы в имени файла от * последнего "/" до первого следующего за "." и опуская начальные "lib".)^ * ^Интерфейс sqlite3_load_extension() возвращает * [SQLITE_OK] в случае успеха и [SQLITE_ERROR] в случае успеха. что-то идет не так. * ^Если произошла ошибка и pzErrMsg не является 0, то интерфейс * [sqlite3_load_extension()] попытается * заполнить *pzErrMsg текстом сообщения об ошибке, хранящимся в memory, * полученным из [sqlite3_malloc()]. Вызывающая function * должна освободить эту memory, вызвав [sqlite3_free()]. * * ^Загрузка расширений должна быть включена с помощью * [sqlite3_enable_load_extension()] или * [sqlite3_db_config](db,[SQLITE_DBCONFIG_ENABLE_LOAD_EXTENSION],1,NULL) * ) перед вызовом этого API, * в противном случае будет возвращена ошибка. * * Предупреждение системы безопасности: рекомендуется использовать * [SQLITE_DBCONFIG_ENABLE_LOAD_EXTENSION] method для включения только этого * интерфейса. Следует избегать использования интерфейса [sqlite3_enable_load_extension()] *. Это оставит function SQL [load_extension()] * отключенной и не позволит внедрениям SQL предоставить злоумышленникам * доступ к возможностям загрузки расширений. * * См. также [load_extension() SQL function].

  **Форма вызова [`sqlite3_load_extension`](../../docs/core_catalog/bindings/db.lm2#L25878):**

  ```lm2
  db\sql\sqlite3\load_extension(input_db input_zFile input_zProc input_pzErrMsg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:144432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-144432)

  Источник: [sqlite3.h:7579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7579) · [sqlite3.h:7623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7623)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_1b542938561bb8be).

  **По теме:** [DevDocs: sqlite3_load_extension](https://devdocs.io/sqlite/c3ref/load_extension) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_load_extension](https://www.sqlite.org/c3ref/load_extension.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\overload_function`](../../docs/core_catalog/bindings/db.lm2#L25897)

  * CAPI3REF: перегрузка function для виртуальной таблицы * METHOD: sqlite3 * * ^(Виртуальные таблицы могут предоставлять альтернативные реализации function * с использованием method [xFindFunction] [модуля виртуальной таблицы]. * Но для перегрузки должны существовать глобальные версии этих function *.)^ * * ^(Этот API гарантирует, что существует глобальная версия function с определенным * именем и количеством parameter. Если такая function не существует * до вызова этого API, создается новая function.)^ ^Реализация * новой function всегда вызывает исключение. Так что * новая function сама по себе ни на что не годится. Его единственная * цель — быть function-заполнителем, которую можно * перегрузить [виртуальной таблицей].

  **Форма вызова [`sqlite3_overload_function`](../../docs/core_catalog/bindings/db.lm2#L25897):**

  ```lm2
  db\sql\sqlite3\overload_function(input_arg1 input_zFuncName input_nArg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:190609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190609)

  Источник: [sqlite3.c:190597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190597) · [sqlite3.h:8104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8104)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_cc94764d6cfe1520).

  **По теме:** [DevDocs: sqlite3_overload_function](https://devdocs.io/sqlite/c3ref/overload_function) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_overload_function](https://www.sqlite.org/c3ref/overload_function.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\reset_auto_extension`](../../docs/core_catalog/bindings/db.lm2#L28693)

  * CAPI3REF: Сброс автоматической загрузки расширений * * ^Этот интерфейс отключает все автоматические расширения, ранее * зарегистрированные с помощью [sqlite3_auto_extension()].

  **Форма вызова [`sqlite3_reset_auto_extension`](../../docs/core_catalog/bindings/db.lm2#L28693):**

  ```lm2
  db\sql\sqlite3\reset_auto_extension()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [sqlite3.c:144590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-144590)

  Источник: [sqlite3.c:144587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L144587) · [sqlite3.h:7707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7707)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_ecd28999897e73ab).

  **По теме:** [DevDocs: sqlite3_reset_auto_extension](https://devdocs.io/sqlite/c3ref/reset_auto_extension) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_reset_auto_extension](https://www.sqlite.org/c3ref/reset_auto_extension.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vfs_find`](../../docs/core_catalog/bindings/db.lm2#L24789)

  * CAPI3REF: object виртуальной файловой системы * * Виртуальная файловая система (VFS) — это object [sqlite3_vfs] *, который SQLite использует для взаимодействия * с базовой операционной системой. Большинство сборок SQLite * поставляются с одним VFS по умолчанию, подходящим для хост-компьютера. * Новые VFS можно зарегистрировать, а существующие VFS можно отменить. * Предусмотрены следующие интерфейсы. * * ^Интерфейс sqlite3_vfs_find() возвращает pointer на VFS по его имени. * ^Имена чувствительны к регистру. * ^Имена представляют собой string UTF-8  с нулевым завершением. * ^Если совпадений нет, возвращается pointer NULL. * ^Если zVfsName равен NULL, то возвращается VFS по умолчанию. * * ^Новые VFS регистрируются с помощью sqlite3_vfs_register(). * ^Каждый новый VFS становится VFS по умолчанию, если установлен flag makeDflt. * ^Один и тот же VFS можно зарегистрировать несколько раз без травм. * ^Чтобы превратить существующий VFS в VFS по умолчанию, зарегистрируйте его снова * с установленным flag makeDflt. Если зарегистрированы две разные VFS с * одинаковым именем, поведение не определено. Если * VFS зарегистрирован с именем NULL или пустой string, * тогда поведение не определено. * * ^Отмените регистрацию VFS с помощью интерфейса sqlite3_vfs_unregister(). * ^(Если VFS по умолчанию не зарегистрирован, в качестве * значения по умолчанию выбирается другой VFS. Выбор нового VFS произволен.)^

  **Форма вызова [`sqlite3_vfs_find`](../../docs/core_catalog/bindings/db.lm2#L24789):**

  ```lm2
  db\sql\sqlite3\vfs_find(input_zVfsName)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:28027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-28027)

  Источник: [sqlite3.c:28023](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L28023) · [sqlite3.h:8365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8365)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_c39c0f5f2346922f).

  **По теме:** [DevDocs: sqlite3_vfs_find](https://devdocs.io/sqlite/c3ref/vfs_find) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_vfs_find](https://www.sqlite.org/c3ref/vfs_find.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vfs_register`](../../docs/core_catalog/bindings/db.lm2#L28443)

  * Зарегистрируйте VFS в системе. Регистрация одного и того же *VFS несколько раз безвредна. Новый VFS становится значением по умолчанию, если makeDflt имеет значение * true.

  **Форма вызова [`sqlite3_vfs_register`](../../docs/core_catalog/bindings/db.lm2#L28443):**

  ```lm2
  db\sql\sqlite3\vfs_register(input_arg1 input_makeDflt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:28073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-28073)

  Источник: [sqlite3.c:28068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L28068) · [sqlite3.h:8395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8395)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_cac70e656999c107).

  **По теме:** [DevDocs: sqlite3_vfs_register](https://devdocs.io/sqlite/c3ref/vfs_find) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_vfs_register](https://www.sqlite.org/c3ref/vfs_find.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vfs_unregister`](../../docs/core_catalog/bindings/db.lm2#L29714)

  * Отмените регистрацию VFS, чтобы он больше не был доступен.

  **Форма вызова [`sqlite3_vfs_unregister`](../../docs/core_catalog/bindings/db.lm2#L29714):**

  ```lm2
  db\sql\sqlite3\vfs_unregister(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:28101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-28101)

  Источник: [sqlite3.c:28098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L28098) · [sqlite3.h:8396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8396)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_8d4407d8b68419b8).

  **По теме:** [DevDocs: sqlite3_vfs_unregister](https://devdocs.io/sqlite/c3ref/vfs_find) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_vfs_unregister](https://www.sqlite.org/c3ref/vfs_find.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vtab_collation`](../../docs/core_catalog/bindings/db.lm2#L26827)

  * CAPI3REF: определение parameter сортировки для ограничения виртуальной таблицы * METHOD: sqlite3_index_info * * Эту function можно вызвать только из вызова method [xBestIndex] * [виртуальной таблицы]. Эта function возвращает pointer на string *, которая является именем соответствующей последовательности сопоставления, используемой для сравнения * текста по ограничению, определенному ее argument. * * Первый argument должен быть pointer на object [sqlite3_index_info], * который является первым parameter method xBestIndex(). Второй argument * должен быть index array aConstraint[], принадлежащего * structure sqlite3_index_info, переданной в xBestIndex. * * Важно: * Первый parameter должен быть тем же pointer, который передается в method * xBestMethod(). Первый parameter не может быть * pointer на другой object [sqlite3_index_info], даже на его точную копию. * * return value вычисляется следующим образом: * * <ol> * <li> Если ограничение происходит из выражения предложения WHERE, которое содержит * [operator COLLATE], то возвращается имя сопоставления, указанное * этим operator COLLATE. * <li> Если operator COLLATE отсутствует, но столбец, являющийся субъектом * ограничения, указывает альтернативную последовательность сортировки посредством * [предложения COLLATE] в определении столбца в operator CREATE TABLE * , который был передан в [sqlite3_declare_vtab()], тогда возвращается * имя этой альтернативной последовательности сортировки. * <li> В противном случае возвращается "BINARY". * </ol>

  **Форма вызова [`sqlite3_vtab_collation`](../../docs/core_catalog/bindings/db.lm2#L26827):**

  ```lm2
  db\sql\sqlite3\vtab_collation(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:174263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-174263)

  Источник: [sqlite3.c:174248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L174248) · [sqlite3.h:10405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10405)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_435f75d82979ea37).

  **По теме:** [DevDocs: sqlite3_vtab_collation](https://devdocs.io/sqlite/c3ref/vtab_collation) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_vtab_collation](https://www.sqlite.org/c3ref/vtab_collation.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vtab_config`](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_8004521cee66e694)

  * CAPI3REF: Конфигурация интерфейса виртуальной таблицы * * Эту function можно вызвать method [xConnect] или [xCreate] * реализации [виртуальной таблицы] для настройки * различных аспектов интерфейса виртуальной таблицы. * * Если этот интерфейс вызывается вне context method виртуальной таблицы xConnect или * xCreate, то поведение не определено. * * В вызове sqlite3_vtab_config(D,C,...) parameter D — это * [соединение с базой данных], в котором создается виртуальная таблица, и * который передается в качестве первого argument в method [xConnect] или [xCreate] *, вызывающий sqlite3_vtab_config(). parameter C является одним * из [опций конфигурации виртуальной таблицы]. Наличие и значение * parameter после C зависит от того, какой [опция конфигурации виртуальной таблицы] * используется.

  **Форма вызова `sqlite3_vtab_config`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [sqlite3.c:163954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-163954)

  Источник: [sqlite3.h:10271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10271) · [sqlite3.h:10289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10289)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_8004521cee66e694).

  **По теме:** [DevDocs: sqlite3_vtab_config](https://devdocs.io/sqlite/c3ref/vtab_config) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_vtab_config](https://www.sqlite.org/c3ref/vtab_config.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vtab_distinct`](../../docs/core_catalog/bindings/db.lm2#L29174)

  * CAPI3REF: Определите, является ли запрос к виртуальной таблице DISTINCT * METHOD: sqlite3_index_info * * . Этот API можно использовать только из [xBestIndex|xBestIndex method] * реализации [виртуальной таблицы]. Результат вызова этого * интерфейса извне xBestIndex() не определен и, возможно, вреден. * * ^Интерфейс sqlite3_vtab_distinct() возвращает integer от 0 до * 3. integer, возвращаемое функцией sqlite3_vtab_distinct() *, дает виртуальной таблице дополнительную информацию о том, как планировщик запросов * хочет упорядочить выходные данные. Если виртуальная таблица * соответствует требованиям планировщика запросов к порядку, она может * установить flag "orderByConsumed". * * <ol><li value="0"> * ^Если интерфейс sqlite3_vtab_distinct() возвращает 0, это означает, * что планировщику запросов требуется, чтобы виртуальная таблица возвращала все строки в * порядке сортировки, определенном field "nOrderBy" и "aOrderBy" object * [sqlite3_index_info]. Это ожидание по умолчанию. Если * виртуальная таблица выводит все строки в отсортированном порядке, то для * method xBestIndex всегда безопасно установить flag "orderByConsumed", независимо от * return value из sqlite3_vtab_distinct(). * <li value="1"> * ^(Если интерфейс sqlite3_vtab_distinct() возвращает 1, это означает *, что планировщику запросов не нужны строки, которые должны быть возвращены в отсортированный порядок * при условии, что все строки с одинаковыми значениями во всех столбцах, определенных * field "aOrderBy", являются соседними.)^ Этот режим используется, когда планировщик запросов * выполняет GROUP BY. * <li value="2"> * ^(Если интерфейс sqlite3_vtab_distinct() возвращает 2, это означает *, что планировщику запросов не нужны строки, возвращаемые * в каком-либо конкретном порядке, пока строки с одинаковыми значениями во всех столбцах, * идентифицированных "aOrderBy", являются соседними.)^ ^(Кроме того, когда две или более строк * содержат одинаковые значения для всех столбцов, идентифицированных "colUsed", все такие строки, кроме *, могут быть дополнительно исключены из результата.)^ * Виртуальная таблица не обязана исключать строки это дубликаты * в столбцах "colUsed", но если виртуальная таблица может сделать это без * особых дополнительных усилий, это потенциально может помочь запросу выполняться быстрее. * Этот режим используется для запроса DISTINCT. * <li value="3"> * ^(Если интерфейс sqlite3_vtab_distinct() возвращает 3, это означает, что * виртуальная таблица должна возвращать строки в порядке, определенном "aOrderBy", как * если бы интерфейс sqlite3_vtab_distinct() вернул 0. Однако, если * две или более строк в результате имеют одинаковые значения для все столбцы * идентифицированы как "colUsed", тогда все такие строки, кроме одной, могут быть * опущены.)^ Как и в случае, когда return value равно 2, виртуальная таблица * не обязана исключать строки, дублирующиеся в столбцах "colUsed" *, но если виртуальная таблица может сделать это * без особых дополнительных усилий, это потенциально может помочь запросу выполняться быстрее. * Этот режим используется для запросов, * имеющих как DISTINCT, так и ORDER BY . * </ol> * * В следующей таблице приведены условия, при которых * виртуальной таблице разрешено устанавливать flag "orderByConsumed" на основе * значения, возвращаемого функцией sqlite3_vtab_distinct(). Эта таблица является * повторением предыдущих четырех абзацев: * * <table border=1 cellspacing=0 cellpadding=10 width="90%"> * <tr> * <td valign="top">sqlite3_vtab_distinct() return value * <td valign="top">Rows возвращаются в порядке aOrderBy * <td valign="top">Rows с одинаковым значением во всех столбцах aOrderBy * являются соседними * <td valign="top">Дубликаты во всех Столбцы colUsed могут быть опущены * <tr><td>0<td>yes<td>yes<td>no * <tr><td>1<td>no<td>yes<td>no * <tr><td>2<td>no<td>yes<td>yes * <tr><td>3<td>yes<td>yes<td>yes * </table> * * ^В целях сравнения выходных значений виртуальной таблицы, чтобы увидеть, являются ли значения * одним и тем же значением для целей сортировки, два значения NULL * считаются одинаковыми. Другими словами, operator сравнения — "IS"* (или "IS NOT DISTINCT FROM"), а не "==". * * Если реализация виртуальной таблицы не может удовлетворить * указанным выше требованиям, то она не должна устанавливать flag "orderByConsumed" в object * [sqlite3_index_info], иначе может получиться неправильный ответ. * * ^Реализация виртуальной таблицы всегда может возвращать строки в любом * порядке, если не установлен flag "orderByConsumed". ^Если flag * "orderByConsumed" не установлен, планировщик запросов добавит дополнительный * [байт-код], чтобы гарантировать, что окончательные результаты, возвращаемые запросом SQL, * упорядочены правильно. Использование flag "orderByConsumed" и интерфейса * sqlite3_vtab_distinct() — это всего лишь оптимизация. ^Осторожное * использование интерфейса sqlite3_vtab_distinct() и flag "orderByConsumed" * может помочь ускорить выполнение запросов к виртуальной таблице. С другой стороны, чрезмерная агрессивность и установка flag "orderByConsumed", когда он * недопустим, может привести к тому, что SQLite будет возвращать неверные * результаты.

  **Форма вызова [`sqlite3_vtab_distinct`](../../docs/core_catalog/bindings/db.lm2#L29174):**

  ```lm2
  db\sql\sqlite3\vtab_distinct(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:174338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-174338)

  Источник: [sqlite3.c:174335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L174335) · [sqlite3.h:10440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10440)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_71b5daf6e387da22).

  **По теме:** [DevDocs: sqlite3_vtab_distinct](https://devdocs.io/sqlite/c3ref/vtab_distinct) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_vtab_distinct](https://www.sqlite.org/c3ref/vtab_distinct.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vtab_in`](../../docs/core_catalog/bindings/db.lm2#L26845)

  * CAPI3REF: Идентификация и обработка ограничений IN в xBestIndex * * Этот интерфейс можно использовать только из * [xBestIndex|xBestIndex() method] реализации [виртуальной таблицы]. * Результат вызова этого интерфейса из любого другого context * не определен и, вероятно, вреден. * * ^(Ограничение виртуальной таблицы вида * "[IN operator|column IN (...)]" * передается method xBestIndex как ограничение * [SQLITE_INDEX_CONSTRAINT_EQ].)^ Если xBestIndex хочет использовать * это ограничение, он должен установить для соответствующего * aConstraintUsage[].argvIndex  положительное integer. ^(Затем, в * обычном режиме обработки operator IN, SQLite генерирует [байт-код] *, который вызывает [xFilter|xFilter() method] один раз для каждого значения * в правой части operator IN.)^ Таким образом, виртуальная таблица * видит только одно значение из правой части operator IN * в время. * * Однако в некоторых случаях было бы полезно, чтобы виртуальная * таблица видела все значения справа от operator IN, * все сразу. Интерфейсы sqlite3_vtab_in() облегчают это двумя способами: * * <ol> * <li> * ^Вызов sqlite3_vtab_in(P,N,-1) вернет true (не ноль) * тогда и только тогда, когда ограничение [sqlite3_index_info|P->aConstraint][N] * является [operator IN], который можно обработать все сразу. ^Другими словами, * sqlite3_vtab_in() с -1 в третьем argument - это механизм, * с помощью которого виртуальная таблица может спросить SQLite, возможна ли вообще * одновременная обработка * operator IN. * * <li> * ^Вызов sqlite3_vtab_in(P,N,F) с F==1 или F==0 указывает * SQLite, что виртуальная таблица обрабатывает или не хочет обрабатывать * operator IN одновременно, соответственно. ^Таким образом, когда третий parameter * (F) неотрицательен, этот интерфейс является механизмом, * с помощью которого виртуальная таблица сообщает SQLite, как он хочет обрабатывать operator * IN. * </ol> * * ^Интерфейс sqlite3_vtab_in(P,N,F) может вызываться несколько раз * в рамках одного и того же вызова method xBestIndex. ^Для любой пары P,N * return value из sqlite3_vtab_in(P,N,F) всегда будет одинаковым * в пределах одного и того же вызова xBestIndex. ^Если интерфейс возвращает true * (не ноль), это означает, что ограничение представляет собой operator IN *, который может быть обработан все сразу. ^Если ограничение не является operator IN * или не может быть обработано все сразу, интерфейс возвращает * false. * * ^(Комплексная обработка operator IN выбирается, если выполняются оба * следующих условия: * * <ol> * <li> Значение P->aConstraintUsage[N].argvIndex установлено в положительное * integer. Таким образом виртуальная таблица сообщает SQLite, что он хочет * использовать N-е ограничение. * * <li> Последний вызов sqlite3_vtab_in(P,N,F), для которого F был * неотрицательным, имел F>=1. * </ol>)^ * * ^Если одно или оба условия выше ложны, то SQLite использует * традиционную стратегию поочередной обработки для ограничения IN * * ^Если оба условия истинны, то argvIndex-м parameter * method xFilter будет [sqlite3_value], который выглядит как NULL, * но который можно передать в [sqlite3_vtab_in_first()] и * [sqlite3_vtab_in_next()], чтобы найти все значения в правой * части Ограничение IN.

  **Форма вызова [`sqlite3_vtab_in`](../../docs/core_catalog/bindings/db.lm2#L26845):**

  ```lm2
  db\sql\sqlite3\vtab_in(input_arg1 input_iCons input_bHandle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:174283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-174283)

  Источник: [sqlite3.c:174278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L174278) · [sqlite3.h:10535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10535)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_f398c596bc8a5f45).

  **По теме:** [DevDocs: sqlite3_vtab_in](https://devdocs.io/sqlite/c3ref/vtab_in) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_vtab_in](https://www.sqlite.org/c3ref/vtab_in.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vtab_in_first`](../../docs/core_catalog/bindings/db.lm2#L28419)

  * CAPI3REF: Найдите все элементы в правой части ограничения IN. * * Эти интерфейсы полезны только внутри * [xFilter|xFilter() method] реализации [виртуальной таблицы]. * Результат вызова этих интерфейсов из любого другого context * не определен и, вероятно, вреден. * * parameter X в вызове sqlite3_vtab_in_first(X,P) или * sqlite3_vtab_in_next(X,P) должен быть одним из parameter * method xFilter, который вызывает эти подпрограммы, и, в частности, * parameter, который был ранее выбран для обработки ограничения «все сразу» * с использованием ограничения IN * с использованием [sqlite3_vtab_in()] интерфейс в *[xBestIndex|xBestIndex method]. ^(Если parameter X не является * argument xFilter, выбранным для одновременной обработки * ограничения IN, то эти процедуры возвращают [SQLITE_ERROR].)^ * * ^(Используйте эти процедуры для доступа ко всем значениям в правой части * ограничения IN, используя следующий код: * * * for(rc=sqlite3_vtab_in_first(pList, &pVal); * rc==SQLITE_OK && pVal; * rc=sqlite3_vtab_in_next(pList, &pVal) * ){ * // делаем что-нибудь с pVal * } * if( rc!=SQLITE_DONE ){ * // произошла ошибка * } * )^ * * ^В случае успеха процедуры sqlite3_vtab_in_first(X,P) и sqlite3_vtab_in_next(X,P) * возвращают SQLITE_OK и устанавливают *P, чтобы указать на первое или следующее значение * в RHS Ограничение IN. ^Если в * правой части ограничения IN больше нет значений, то для *P устанавливается значение NULL, и эти * процедуры возвращают [SQLITE_DONE]. ^В случае неисправности return value может быть * каким-либо другим значением, например SQLITE_NOMEM. * * Значения *ppOut, возвращаемые этими подпрограммами, действительны только до * следующего вызова любой из этих подпрограмм или до завершения method xFilter *, из которого были вызваны эти подпрограммы. Если реализация виртуальной таблицы * должна сохранять значения *ppOut дольше, она должна * создать копии. Значения *ppOut являются [защищенными sqlite3_value|защищенными].

  **Форма вызова [`sqlite3_vtab_in_first`](../../docs/core_catalog/bindings/db.lm2#L28419):**

  ```lm2
  db\sql\sqlite3\vtab_in_first(input_pVal input_ppOut)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:94398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94398)

  Источник: [sqlite3.c:94394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94394) · [sqlite3.h:10608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10608)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_2bf073cd39c96c05).

  **По теме:** [DevDocs: sqlite3_vtab_in_first](https://devdocs.io/sqlite/c3ref/vtab_in_first) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_vtab_in_first](https://www.sqlite.org/c3ref/vtab_in_first.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vtab_in_next`](../../docs/core_catalog/bindings/db.lm2#L28429)

  * Установите значение iterator pVal, чтобы оно указывало на следующее значение в наборе. * Установите (*ppOut), чтобы указать на это значение перед возвратом.

  **Форма вызова [`sqlite3_vtab_in_next`](../../docs/core_catalog/bindings/db.lm2#L28429):**

  ```lm2
  db\sql\sqlite3\vtab_in_next(input_pVal input_ppOut)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:94406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94406)

  Источник: [sqlite3.c:94402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94402) · [sqlite3.h:10654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10654)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3246dd7ed98745e9).

  **По теме:** [DevDocs: sqlite3_vtab_in_next](https://devdocs.io/sqlite/c3ref/vtab_in_first) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_vtab_in_next](https://www.sqlite.org/c3ref/vtab_in_first.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vtab_nochange`](../../docs/core_catalog/bindings/db.lm2#L29110)

  * CAPI3REF: определить, предназначен ли доступ к столбцу виртуальной таблицы для UPDATE * * Если подпрограмма sqlite3_vtab_nochange(X) вызывается в method [xColumn] * [виртуальной таблицы], то она может вернуть true, если * столбец извлекается как часть операции UPDATE, во время которой значение столбца * будет не измениться. Реализация виртуальной таблицы может использовать * эту подсказку в качестве разрешения на замену return value, которое * менее затратно в вычислении и которое соответствующий * method [xUpdate] воспринимает как значение "no-change". * * Если method [xColumn] вызывает sqlite3_vtab_nochange() и обнаруживает, что * столбец не изменен оператором UPDATE, то method xColumn * может опционально вернуться без установки результата, без вызова * любого из [sqlite3_result_int|sqlite3_result_xxxxx() interfaces]. * В этом случае [sqlite3_value_nochange(X)] вернет true для * того же столбца в method [xUpdate]. * * Процедура sqlite3_vtab_nochange() представляет собой оптимизацию. Реализации виртуальной таблицы * должны продолжать давать правильный ответ, даже если интерфейс * sqlite3_vtab_nochange() всегда будет возвращать false. В * текущей реализации интерфейс sqlite3_vtab_nochange() всегда * возвращает false для расширенного [UPDATE FROM] statement.

  **Форма вызова [`sqlite3_vtab_nochange`](../../docs/core_catalog/bindings/db.lm2#L29110):**

  ```lm2
  db\sql\sqlite3\vtab_nochange(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:94319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94319)

  Источник: [sqlite3.c:94305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94305) · [sqlite3.h:10379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10379)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_90b5ffe7716920f9).

  **По теме:** [DevDocs: sqlite3_vtab_nochange](https://devdocs.io/sqlite/c3ref/vtab_nochange) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_vtab_nochange](https://www.sqlite.org/c3ref/vtab_nochange.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vtab_on_conflict`](../../docs/core_catalog/bindings/db.lm2#L28914)

  * CAPI3REF: определение политики конфликта виртуальных таблиц * * Эту function можно вызывать только из вызова method [xUpdate] * реализации [виртуальной таблицы] для операции INSERT или UPDATE. ^Возвращаемое * значение является одним из [SQLITE_ROLLBACK], [SQLITE_IGNORE], [SQLITE_FAIL], * [SQLITE_ABORT], or [SQLITE_REPLACE] в соответствии с [ON CONFLICT] mode * оператора SQL, который инициировал вызов method [xUpdate] * [виртуальной таблицы].

  **Форма вызова [`sqlite3_vtab_on_conflict`](../../docs/core_catalog/bindings/db.lm2#L28914):**

  ```lm2
  db\sql\sqlite3\vtab_on_conflict(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:163936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-163936)

  Источник: [sqlite3.c:163929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L163929) · [sqlite3.h:10367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10367)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_dcd37d9098dd0fa7).

  **По теме:** [DevDocs: sqlite3_vtab_on_conflict](https://devdocs.io/sqlite/c3ref/vtab_on_conflict) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_vtab_on_conflict](https://www.sqlite.org/c3ref/vtab_on_conflict.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

[Все группы операторов](../operators.ru.md)
