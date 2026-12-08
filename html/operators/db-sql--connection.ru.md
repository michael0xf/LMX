# Соединения и параметры

Соединения и параметры — библиотеки Apache APR-util, libpq и SQLite.

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\sql`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SQLite | [Справка](../../docs/core_catalog/bindings/base_sqlite3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L24690) | Встраиваемые SQL-базы, подготовленные запросы, транзакции и расширения. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L21313) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libpq | [Справка](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L21951) | Подключение к PostgreSQL, выполнение SQL-запросов и чтение результатов. |

<a id="purpose-connection"></a>
## Соединения и параметры

Соединение открывают с параметрами базы, затем настраивают кодировку, ограничения и обработчики. Закрытие освобождает соединение после завершения зависимых запросов и результатов.

### Открытие и закрытие соединений

| Аргументы | Назначение и использование |
| --- | --- |
| `conn`, `handle` | Открытое соединение с базой данных, в котором выполняется операция. |
| `driver`, `pool` | Driver выбирает реализацию SQL-доступа APR; pool задаёт время жизни создаваемых объектов APR. |
| `filename`, `ppDb`, `conninfo`, `params`, `flags`, `zVfs` | Путь SQLite либо параметры подключения libpq/APR. flags и zVfs выбирают режим/VFS SQLite; ppDb получает открытое соединение. |
| `arg1` | В sqlite3_close arg1 — соединение, в sqlite3_busy_timeout — соединение и миллисекунды (arg1, ms). У db_config arg1 — соединение, далее op выбирает смысл следующих аргументов. |

- [`db\sql\PQclosePortal`](../../docs/core_catalog/bindings/db.lm2#L22768)

  PQclosePortal Закрыть ранее созданный портал.

  **Форма вызова [`PQclosePortal`](../../docs/core_catalog/bindings/db.lm2#L22768):**

  ```lm2
  db\sql\postgresql_libpq\PQclosePortal(input_conn input_portal)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:2556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2556)

  Источник: [fe-exec.c:2547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2547) · [libpq-fe.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L618)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_a0999f2735e6cf5f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQclosePortal](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQconnectPoll`](../../docs/core_catalog/bindings/db.lm2#L23890)

  ---------------- PQconnectPoll

  **Форма вызова [`PQconnectPoll`](../../docs/core_catalog/bindings/db.lm2#L23890):**

  ```lm2
  db\sql\postgresql_libpq\PQconnectPoll(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:2908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-2908)

  Источник: [fe-connect.c:2880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L2880) · [libpq-fe.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L328)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_40aedac9b316bbf2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconnectPoll](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQconnectStart`](../../docs/core_catalog/bindings/db.lm2#L22278)

  Асинхронный (неблокирующий)

  **Форма вызова [`PQconnectStart`](../../docs/core_catalog/bindings/db.lm2#L22278):**

  ```lm2
  db\sql\postgresql_libpq\PQconnectStart(input_conninfo)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-948)

  Источник: [fe-connect.c:928](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L928) · [libpq-fe.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L324)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_eef84ccdc21c5c80).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconnectStart](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQconnectdb`](../../docs/core_catalog/bindings/db.lm2#L22284)

  Синхронный (блокирующий)

  **Фрагмент исходного примера:**

  ```c
          conninfo = argv[1];
  else
          conninfo = "dbname = postgres";

  /* Make a connection to the database */
  conn = PQconnectdb(conninfo);

  /* Check to see that the backend connection was successfully made */
  if (PQstatus(conn) != CONNECTION_OK)
  {
          fprintf(stderr, "%s", PQerrorMessage(conn));
          exit_nicely(conn);
  }
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp). Пример не запускался (NOT_RUN). Условия запуска: PostgreSQL и conninfo в argv либо переменных окружения PG*; по умолчанию dbname=postgres.

  **Форма вызова [`PQconnectdb`](../../docs/core_catalog/bindings/db.lm2#L22284):**

  ```lm2
  db\sql\postgresql_libpq\PQconnectdb(input_conninfo)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-820)

  Источник: [fe-connect.c:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L796) · [libpq-fe.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L330)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_2ddfc3605fd1818d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconnectdb](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQconnectionNeedsPassword`](../../docs/core_catalog/bindings/db.lm2#L24199)

  **Форма вызова [`PQconnectionNeedsPassword`](../../docs/core_catalog/bindings/db.lm2#L24199):**

  ```lm2
  db\sql\postgresql_libpq\PQconnectionNeedsPassword(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:7697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7697)

  Источник: [libpq-fe.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L418)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_c3a619e8250a7eeb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconnectionNeedsPassword](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQconnectionUsedGSSAPI`](../../docs/core_catalog/bindings/db.lm2#L24204)

  **Форма вызова [`PQconnectionUsedGSSAPI`](../../docs/core_catalog/bindings/db.lm2#L24204):**

  ```lm2
  db\sql\postgresql_libpq\PQconnectionUsedGSSAPI(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:7723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7723)

  Источник: [libpq-fe.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L420)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_3567d8859dfc4107).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconnectionUsedGSSAPI](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQconnectionUsedPassword`](../../docs/core_catalog/bindings/db.lm2#L24209)

  **Форма вызова [`PQconnectionUsedPassword`](../../docs/core_catalog/bindings/db.lm2#L24209):**

  ```lm2
  db\sql\postgresql_libpq\PQconnectionUsedPassword(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:7712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7712)

  Источник: [libpq-fe.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L419)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_fd90d2e5a36024f0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconnectionUsedPassword](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQdefaultSSLKeyPassHook_OpenSSL`](../../docs/core_catalog/bindings/db.lm2#L23497)

  Это обработчик по умолчанию, возвращающий пароль сертификата клиента из conn->sslpassword. Приложения могут установить его явно, если они хотят запретить openssl когда-либо запрашивать стандартный ввод.

  **Форма вызова [`PQdefaultSSLKeyPassHook_OpenSSL`](../../docs/core_catalog/bindings/db.lm2#L23497):**

  ```lm2
  db\sql\postgresql_libpq\PQdefaultSSLKeyPassHook_OpenSSL(input_buf input_size input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [fe-secure-openssl.c:1936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=ru#line-1936) · [fe-secure.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-497)

  Источник: [fe-secure-openssl.c:1930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-secure-openssl.c#L1930) · [libpq-fe.h:831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L831)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_1848d80ca12651af).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQfinish`](../../docs/core_catalog/bindings/db.lm2#L24073)

  закройте текущее соединение и освободите structure данных PGconn

  **Фрагмент исходного примера:**

  ```c
  #include "libpq-fe.h"

  static void
  exit_nicely(PGconn *conn)
  {
          PQfinish(conn);
          exit(1);
  }

  int
  main(int argc, char **argv)
  {
          const char *conninfo;
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp). Пример не запускался (NOT_RUN). Условия запуска: PostgreSQL и conninfo в argv либо переменных окружения PG*; по умолчанию dbname=postgres.

  **Форма вызова [`PQfinish`](../../docs/core_catalog/bindings/db.lm2#L24073):**

  ```lm2
  db\sql\postgresql_libpq\PQfinish(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:5307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-5307)

  Источник: [fe-connect.c:5302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L5302) · [libpq-fe.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L342)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_135fd64ce24116bc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfinish](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQinitOpenSSL`](../../docs/core_catalog/bindings/db.lm2#L22349)

  Более подробный способ сообщить libpq, нужно ли ему инициализировать OpenSSL.

  **Форма вызова [`PQinitOpenSSL`](../../docs/core_catalog/bindings/db.lm2#L22349):**

  ```lm2
  db\sql\postgresql_libpq\PQinitOpenSSL(input_do_ssl input_do_crypto)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-secure.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-129)

  Источник: [fe-secure.c:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-secure.c#L122) · [libpq-fe.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L437)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_9a93daf5c6108986).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQinitOpenSSL](https://www.postgresql.org/docs/18/libpq-ssl.html#LIBPQ-SSL-INITIALIZE) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQreset`](../../docs/core_catalog/bindings/db.lm2#L24079)

  Синхронный (блокирующий)

  **Форма вызова [`PQreset`](../../docs/core_catalog/bindings/db.lm2#L24079):**

  ```lm2
  db\sql\postgresql_libpq\PQreset(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:5321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-5321)

  Источник: [fe-connect.c:5316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L5316) · [libpq-fe.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L365)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_2a5e68a16c1c201c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQreset](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQresetPoll`](../../docs/core_catalog/bindings/db.lm2#L23896)

  PQresetPoll: сбрасывает соединение с серверной частью, закрывает существующее соединение и создает новое.

  **Форма вызова [`PQresetPoll`](../../docs/core_catalog/bindings/db.lm2#L23896):**

  ```lm2
  db\sql\postgresql_libpq\PQresetPoll(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:5373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-5373)

  Источник: [fe-connect.c:5367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L5367) · [libpq-fe.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L363)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_c1e3bbf5e177a551).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresetPoll](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQresetStart`](../../docs/core_catalog/bindings/db.lm2#L23971)

  Асинхронный (неблокирующий)

  **Форма вызова [`PQresetStart`](../../docs/core_catalog/bindings/db.lm2#L23971):**

  ```lm2
  db\sql\postgresql_libpq\PQresetStart(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:5354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-5354)

  Источник: [fe-connect.c:5347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L5347) · [libpq-fe.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L361)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_fb6b9afa7f627f9e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresetStart](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsendClosePortal`](../../docs/core_catalog/bindings/db.lm2#L22748)

  PQsendClosePortal Отправьте команду закрытия портала, но не ждите ее завершения.

  **Результат:** 1 в случае успешной отправки 0 в случае ошибки (установлен conn->errorMessage)

  **Форма вызова [`PQsendClosePortal`](../../docs/core_catalog/bindings/db.lm2#L22748):**

  ```lm2
  db\sql\postgresql_libpq\PQsendClosePortal(input_conn input_portal)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:2586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2586)

  Источник: [fe-exec.c:2578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2578) · [libpq-fe.h:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L620)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_1574e6bb85dda079).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendClosePortal](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetSSLKeyPassHook_OpenSSL`](../../docs/core_catalog/bindings/db.lm2#L22187)

  **Форма вызова [`PQsetSSLKeyPassHook_OpenSSL`](../../docs/core_catalog/bindings/db.lm2#L22187):**

  ```lm2
  db\sql\postgresql_libpq\PQsetSSLKeyPassHook_OpenSSL(input_hook)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [fe-secure-openssl.c:1960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=ru#line-1960) · [fe-secure.c:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-491)

  Источник: [libpq-fe.h:830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L830)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_841abab3e29dbefb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetSSLKeyPassHook_OpenSSL](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\dbd_close`](../../docs/core_catalog/bindings/db.lm2#L21506)

  apr_dbd_close: закрыть соединение с серверной частью.

  **Результат:** APR_SUCCESS для статуса успеха или ошибки.

  **Форма вызова [`apr_dbd_close`](../../docs/core_catalog/bindings/db.lm2#L21506):**

  ```lm2
  db\sql\apr_util\dbd_close(input_driver input_handle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_dbd.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-276)

  Источник: [apr_dbd.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L159) · [apr_dbd.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_a0419a6ef21d4ade).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_open`](../../docs/core_catalog/bindings/db.lm2#L21640)

  apr_dbd_open: открыть соединение с серверной частью.

  **Результат:** APR_SUCCESS для успеха APR_EGENERAL, если драйвер существует, но соединение не удалось

  **Форма вызова [`apr_dbd_open`](../../docs/core_catalog/bindings/db.lm2#L21640):**

  ```lm2
  db\sql\apr_util\dbd_open(input_driver input_pool input_params input_handle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_dbd.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-235)

  Источник: [apr_dbd.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L145) · [apr_dbd.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L155)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_1dc9920e6c348060).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_open_ex`](../../docs/core_catalog/bindings/db.lm2#L21622)

  apr_dbd_open_ex: открыть соединение с серверной частью.

  **Результат:** APR_SUCCESS для успеха APR_EGENERAL, если драйвер существует, но соединение не удалось

  **Форма вызова [`apr_dbd_open_ex`](../../docs/core_catalog/bindings/db.lm2#L21622):**

  ```lm2
  db\sql\apr_util\dbd_open_ex(input_driver input_pool input_params input_handle input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_dbd.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-213)

  Источник: [apr_dbd.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L108) · [apr_dbd.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_75d9368837832de1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\close`](../../docs/core_catalog/bindings/db.lm2#L28818)

  * CAPI3REF: Закрытие соединения с базой данных * DESTRUCTOR: sqlite3 * * ^Процедуры sqlite3_close() и sqlite3_close_v2() являются деструкторами * для object [sqlite3]. * ^Вызовы sqlite3_close() и sqlite3_close_v2() возвращают [SQLITE_OK], если * object [sqlite3] успешно уничтожен и все связанные * ресурсы освобождены. * * В идеале приложения должны [sqlite3_finalize | завершить] все * [подготовленные заявления], [sqlite3_blob_close | close] все [handle BLOB] и * [sqlite3_backup_finish | Finish] все object [sqlite3_backup], связанные * с object [sqlite3], перед попыткой закрытия object. * ^Если соединение с базой данных связано с незавершенными подготовленными * операторами, обработчиками BLOB и/или незавершенными object sqlite3_backup, то * sqlite3_close() оставит соединение с базой данных открытым и вернет * [SQLITE_BUSY]. ^Если sqlite3_close_v2() вызывается с незавершенными подготовленными * операторами, незакрытыми обработчиками BLOB и/или незавершенным sqlite3_backups, * он возвращает [SQLITE_OK] независимо, но вместо немедленного освобождения * соединения с базой данных он помечает соединение с базой данных как непригодное * "zombie" и принимает меры для автоматически освобождать соединение с базой данных * после завершения всех подготовленных операторов, закрытия всех handle BLOB и завершения всех резервных копий. Интерфейс sqlite3_close_v2() * предназначен для использования с основными языками, в которых используется сборщик мусора, и * где порядок вызова деструкторов является произвольным. * * ^Если object [sqlite3] уничтожается во время открытой транзакции, * транзакция автоматически откатывается. * * parameter C для [sqlite3_close(C)] и [sqlite3_close_v2(C)] * должен быть либо pointer NULL *, либо pointer object [sqlite3], полученным * из [sqlite3_open()], [sqlite3_open16()], or * [sqlite3_open_v2()] и ранее не закрытым. * ^Вызов sqlite3_close() или sqlite3_close_v2() с argument pointer NULL * является безобидным бездействием.

  **Форма вызова [`sqlite3_close`](../../docs/core_catalog/bindings/db.lm2#L28818):**

  ```lm2
  db\sql\sqlite3\close(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:189735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-189735)

  Источник: [sqlite3.c:189726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L189726) · [sqlite3.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L318)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_cb59b44b1ad13b08).

  **По теме:** [DevDocs: sqlite3_close](https://devdocs.io/sqlite/c3ref/close) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_close](https://www.sqlite.org/c3ref/close.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\close_v2`](../../docs/core_catalog/bindings/db.lm2#L28824)

  **Форма вызова [`sqlite3_close_v2`](../../docs/core_catalog/bindings/db.lm2#L28824):**

  ```lm2
  db\sql\sqlite3\close_v2(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:189736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-189736)

  Источник: [sqlite3.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L357) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_f934fefe31fd494d).

  **По теме:** [DevDocs: sqlite3_close_v2](https://devdocs.io/sqlite/c3ref/close) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_close_v2](https://www.sqlite.org/c3ref/close.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\open`](../../docs/core_catalog/bindings/db.lm2#L25002)

  * CAPI3REF: Открытие нового подключения к базе данных * CONSTRUCTOR: sqlite3 * * ^Эти процедуры открывают файл базы данных SQLite, как указано в argument * filename. ^argument имени файла интерпретируется как UTF-8  для * sqlite3_open() и sqlite3_open_v2() и как UTF-16  в собственном * byte order для sqlite3_open16(). ^(handle [соединения с базой данных] обычно * возвращается в *ppDb, даже если происходит ошибка. Единственным исключением является то, что * если SQLite не может выделить memory для хранения object [sqlite3], * в *ppDb будет записан NULL вместо pointer на object [sqlite3] *.)^ ^(Если база данных открыта (и/или создано) успешно, то * возвращается [SQLITE_OK]. В противном случае возвращается [error code].)^ ^Процедуры * [sqlite3_errmsg()] или [sqlite3_errmsg16()] можно использовать для получения * описания ошибки на английском языке после сбоя любой * процедуры sqlite3_open(). * * ^Кодировка по умолчанию — UTF-8  для баз данных, созданных с помощью * sqlite3_open() или sqlite3_open_v2(). ^Кодировка по умолчанию для баз данных, * созданных с помощью sqlite3_open16(), будет UTF-16  в собственном byte order. * * Независимо от того, происходит ли ошибка при открытии, ресурсы, * связанные с handle [подключения к базе данных], должны быть освобождены путем * передачи его в [sqlite3_close()], когда он больше не требуется. * * Интерфейс sqlite3_open_v2() работает аналогично sqlite3_open() * за исключением того, что он принимает два дополнительных parameter для дополнительного контроля * над новым соединением с базой данных. ^(parameter flags для * sqlite3_open_v2() должен включать как минимум одну из следующих * трех комбинаций flag:)^ * * <dl> * ^(<dt>[SQLITE_OPEN_READONLY]</dt> * <dd>База данных открывается в режиме read-only. Если база данных * еще не существует, возвращается ошибка.</dd>)^ * * ^(<dt>[SQLITE_OPEN_READWRITE]</dt> * <dd>База данных открывается read-write, если это возможно, или * read-only, если файл защищен от записи операционной * системой. В любом случае база данных должна уже существовать, в противном случае * возвращается ошибка. По историческим причинам, если открытие * в режиме чтения-записи не удается из-за уровня OS разрешений * делается попытка открыть ее в режиме read-only. [sqlite3_db_readonly()] может * использоваться для определения того, действительно ли база данных * доступна read-write.</dd>)^ * * ^(<dt>[SQLITE_OPEN_READWRITE] | [SQLITE_OPEN_CREATE]</dt> * <dd>База данных открывается read-write и создается, если * она еще не существует. Это поведение, которое всегда используется для * sqlite3_open() и sqlite3_open16().</dd>)^ * </dl> * * В дополнение к обязательным flag * также поддерживаются следующие дополнительные flag: * * <dl> * ^(<dt>[SQLITE_OPEN_URI]</dt> * <dd>Имя файла может интерпретироваться как URI, если этот flag установлен set.</dd>)^ * * ^(<dt>[SQLITE_OPEN_MEMORY]</dt> * <dd>База данных будет открыта как база данных в memory. База данных * именуется argument "filename" для целей совместного использования cache, * если включен режим общего cache, но в противном случае "filename" игнорируется. * </dd>)^ * * ^(<dt>[SQLITE_OPEN_NOMUTEX]</dt> * <dd>Новое соединение с базой данных будет использовать "multi-thread" * [режим потоковой обработки].)^ Это означает, что отдельные thread могут * использовать SQLite одновременно, при условии, что каждый thread использует * другое [соединение с базой данных]. * * ^(<dt>[SQLITE_OPEN_FULLMUTEX]</dt> * <dd>Новое соединение с базой данных будет использовать "serialized" * [режим потоковой обработки].)^ Это означает, что несколько thread могут * безопасно попытаться использовать одно и то же соединение с базой данных одновременно. * (mutex будут блокировать любой реальный параллелизм, но в этом режиме * попытка не причинит вреда.) * * ^(<dt>[SQLITE_OPEN_SHAREDCACHE]</dt> * <dd>База данных открывается с включенным [общим cache], переопределяя * настройку общего cache по умолчанию, предоставляемую * [sqlite3_enable_shared_cache()].)^ * [использование режима общего cache не рекомендуется] и, следовательно, возможности общего cache * могут быть опущены во многих сборках SQLite. В таких случаях * эта опция не используется. * * ^(<dt>[SQLITE_OPEN_PRIVATECACHE]</dt> * <dd>База данных открывается с отключенным [общим cache], переопределяя * настройку общего cache по умолчанию, предоставленную * [sqlite3_enable_shared_cache()].)^ * * [[OPEN_EXRESCODE]] ^(<dt>[SQLITE_OPEN_EXRESCODE]</dt> * <dd>Соединение с базой данных происходит в "extended result code mode". * Другими словами, база данных ведет себя так, как будто * [sqlite3_extended_result_codes(db,1)] вызывались при соединении с базой данных * сразу после создания соединения. Помимо установки * режима расширенного кода результата, этот flag также заставляет [sqlite3_open_v2()] * возвращать расширенный код результата. </dd> * * [[OPEN_NOFOLLOW]] ^(<dt>[SQLITE_OPEN_NOFOLLOW]</dt> * <dd>Имя файла базы данных не может содержать символическое значение. link</dd> * </dl>)^ * * Если третий parameter sqlite3_open_v2() не является одной из * обязательных комбинаций, показанных выше, в сочетании с другими * [SQLITE_OPEN_READONLY | SQLITE_OPEN_* bits] *, тогда поведение не определено. Исторические версии SQLite * молча игнорировали лишние bit в parameter flags для * sqlite3_open_v2(), однако такое поведение может не поддерживаться. * в будущие версии SQLite, поэтому приложения не должны * полагаться на него. Обратите внимание, что flag SQLITE_OPEN_EXCLUSIVE не используется * для sqlite3_open_v2(). SQLITE_OPEN_EXCLUSIVE * не вызывает * сбой при открытии, если база данных уже существует. flag SQLITE_OPEN_EXCLUSIVE * предназначен для использования [sqlite3_vfs|VFS interface]. только, а не * с помощью sqlite3_open_v2(). * * ^Четвертый parameter sqlite3_open_v2() — это имя object * [sqlite3_vfs], который определяет интерфейс операционной системы, который * должно использовать новое соединение с базой данных. ^Если четвертый parameter * является pointer NULL, то используется object по умолчанию [sqlite3_vfs]. * * ^Если имя файла — ":memory:", то для соединения * создается частная временная база данных в memory. ^Эта база данных в memory исчезнет, * когда соединение с базой данных будет закрыто. Будущие версии SQLite могут * использовать дополнительные специальные имена файлов, начинающиеся с символа ":". * Если имя файла базы данных действительно начинается с * символа ":", рекомендуется добавлять к имени файла путь, например * "./", чтобы избежать двусмысленности. * * ^Если имя файла представляет собой пустую string, то будет создана частная временная * база данных на диске. ^Эта частная база данных будет * автоматически удалена, как только соединение с базой данных будет закрыто. * * [[Имена файлов URI в sqlite3_open()]] <h3>URI Filenames</h3> * * ^Если включена интерпретация [URI filename] и argument имени файла * начинается с "file:", то имя файла интерпретируется как URI. ^URI * интерпретация имени файла включена, если flag [SQLITE_OPEN_URI] * установлен в третьем argument sqlite3_open_v2(), или если он * включен глобально с помощью опции [SQLITE_CONFIG_URI] с помощью * method [sqlite3_config()] или с помощью [SQLITE_USE_URI] опция времени компиляции. * Интерпретация имени файла URI отключена * по умолчанию, но будущие выпуски SQLite могут включать интерпретацию имени файла URI * по умолчанию. Дополнительную * информацию см. в "[URI filenames]". * * Имена файлов URI анализируются в соответствии с RFC 3986. ^Если URI содержит полномочия *, то это должна быть либо пустая string, либо string * "localhost". ^Если полномочия не являются пустой string или "localhost", вызывающей стороне возвращается ошибка *. ^Компонент фрагмента URI, * если он присутствует, игнорируется. * * ^SQLite использует компонент пути URI в качестве имени дискового файла, * содержащего базу данных. ^Если путь начинается с символа '/', * тогда он интерпретируется как абсолютный путь. ^Если путь не начинается * с '/' (это означает, что раздел полномочий опущен в URI) * тогда путь интерпретируется как относительный путь. * ^(В Windows первым компонентом абсолютного пути * является спецификация диска (например, "C:").)^ * * [[основные parameter запроса URI]] * Компонент запроса URI может содержать parameter, которые интерпретируются * либо самим SQLite, либо [VFS | пользовательская реализация VFS]. * SQLite и его встроенные [VFSes] интерпретируют * следующие parameter запроса: * * <ul> * <li> vfs : ^parameter "vfs" может использоваться для указания имени * object VFS, который предоставляет интерфейс операционной системы, который * должен использоваться для доступа к файлу базы данных на диске. ^Если для этой опции установлено значение * пустая string, используется object VFS по умолчанию. ^Указание неизвестного * VFS является ошибкой. ^ Если используется sqlite3_open_v2() и * присутствует опция vfs, то VFS, указанный в этой опции, имеет приоритет над * значением, переданным в качестве четвертого parameter в sqlite3_open_v2(). * * <li> mode : ^(parameter режима может быть установлен как "ro", "rw", * "rwc", , так и "memory". Попытка установить для него любое другое значение это * ошибка)^. * ^Если указан "ro", база данных открывается * read-only, как если бы flag [SQLITE_OPEN_READONLY] был установлен в * третьем argument функции sqlite3_open_v2(). ^Если для parameter режима установлено значение * "rw", то база данных открывается read-write (но не создания) * доступа, как если бы был * установлен SQLITE_OPEN_READWRITE (но не SQLITE_OPEN_CREATE). ^Значение "rwc" эквивалентно настройке * SQLITE_OPEN_READWRITE и SQLITE_OPEN_CREATE. ^Если для parameter режима * установлено значение "memory", то используется чистая [база данных в memory], которая никогда не читает * и не записывает с диска. ^Ошибкой является указание значения * parameter режима, которое является менее ограничительным, чем значение, указанное * flag, передаваемыми в третьем parameter в sqlite3_open_v2(). * * <li> cache : ^parameter cache может быть установлен как "shared", так и * "private". ^Установка "shared" эквивалентна установке bit * SQLITE_OPEN_SHAREDCACHE в argument flags, передаваемом в * sqlite3_open_v2(). ^Установка parameter cache на "private" * эквивалентна установке bit SQLITE_OPEN_PRIVATECACHE. * ^Если используется sqlite3_open_v2() и parameter "cache" присутствует в * имени файла URI, его значение переопределяет любое поведение, запрошенное установкой * SQLITE_OPEN_PRIVATECACHE или SQLITE_OPEN_SHAREDCACHE flag. * * <li> psow : ^parameter psow указывает, применяется или нет свойство * [powersafe overwrite] к носителю *, на котором находится файл базы данных. * * <li> nolock : ^parameter nolock — это boolean parameter запроса, * который, если он установлен, отключает блокировку файлов в режимах журнала отката. Это * полезно для доступа к базе данных в файловой системе, * которая не поддерживает блокировку. Внимание: повреждение базы данных может произойти, если два * или более процесса записывают данные в одну и ту же базу данных, и любой из этих * процессов использует nolock=1. * * <li> immutable : ^immutable parameter — это boolean parameter запроса, * который указывает, что файл базы данных хранится на * носителе, доступном read-only. ^Когда установлен immutable, SQLite предполагает, что * файл базы данных не может быть изменен даже процессом с более высокими * привилегиями, поэтому база данных открывается read-only, а все блокировки * и обнаружение изменений отключены. Внимание: Установка immutable * свойства в файле базы данных, который действительно изменяется, может * привести к неверным результатам запроса и/или ошибкам [SQLITE_CORRUPT]. * См. также: [SQLITE_IOCAP_IMMUTABLE]. * * </ul> * * ^Указание неизвестного parameter в компоненте запроса URI * не является ошибкой. Будущие версии SQLite могут * понимать дополнительные parameter запроса. Дополнительную информацию см. в "[query parameters with special meaning to SQLite]" *. * * [[URI примеры имен файлов]] <h3>URI примеры имен файлов</h3> * * <table border="1" align=center cellpadding=5> * <tr><th> URI filenames <th> Результаты * <tr><td> file:data.db <td> * Откройте файл "data.db" в текущем каталоге. * <tr><td> file:/home/fred/data.db * file:///home/fred/data.db * file://localhost/home/fred/data.db <td> * Откройте файл базы данных "/home/fred/data.db". * <tr><td> file://darkstar/home/fred/data.db <td> * Ошибка. "darkstar" не является признанным авторитетом. * <tr><td style="white-space:nowrap"> * file:///C:/Documents%20and%20Settings/fred/Desktop/data.db * <td> Только для Windows: откройте файл "data.db" на рабочем столе Фреда на диске * C:. Обратите внимание, что экранирование %20 в этом примере не является * строго обязательным - символы пробела могут использоваться * буквально * в именах файлов URI. * <tr><td> file:data.db?mode=ro&cache=private <td> * Откройте файл "data.db" в текущем каталоге для доступа read-only. * Независимо от того, включен ли режим общего cache по * умолчанию, используйте частный cache. * <tr><td> file:/home/fred/data.db?vfs=unix-dotfile <td> * Откройте файл "/home/fred/data.db". Используйте специальный VFS "unix-dotfile" * , который использует точечные файлы вместо рекомендательной блокировки posix. * <tr><td> file:data.db?mode=read-only <td> * Ошибка. "readonly" не является допустимым вариантом для parameter "mode". * Вместо этого используйте "ro": "file:data.db?mode=ro". * </table> * * ^URI шестнадцатеричные escape-последовательности (%HH) поддерживаются в компонентах пути и * запроса URI. Шестнадцатеричная escape-последовательность состоит из знака процента * — "%", за которым следуют ровно две шестнадцатеричные цифры *, определяющие значение октета. ^Перед интерпретацией компонентов пути или запроса имени файла * URI они кодируются с использованием UTF-8 , и все * шестнадцатеричные escape-последовательности заменяются одним byte, содержащим * соответствующий октет. Если этот процесс генерирует недопустимую кодировку UTF-8 encoding, * результаты не определены. * * Примечание для пользователей Windows: кодировка, используемая для argument имени файла * в sqlite3_open() и sqlite3_open_v2(), должна быть UTF-8, , а не какая бы * кодовая страница ни была определена в данный момент. Имена файлов, содержащие международные символы *, должны быть преобразованы в UTF-8  перед передачей их в * sqlite3_open() или sqlite3_open_v2(). * * Примечание для пользователей среды выполнения Windows: временный каталог должен быть установлен * до вызова sqlite3_open() или sqlite3_open_v2(). В противном случае различные * функции, требующие использования временных файлов, могут не работать. * * См. также: [sqlite3_temp_directory]

  **Форма вызова [`sqlite3_open`](../../docs/core_catalog/bindings/db.lm2#L25002):**

  ```lm2
  db\sql\sqlite3\open(input_filename input_ppDb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:192104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192104)

  Источник: [sqlite3.c:192101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192101) · [sqlite3.h:3750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3750)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_b1344ff538ee4437).

  **По теме:** [DevDocs: sqlite3_open](https://devdocs.io/sqlite/c3ref/open) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_open](https://www.sqlite.org/c3ref/open.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\open16`](../../docs/core_catalog/bindings/db.lm2#L25044)

  * Откройте новый handle базы данных.

  **Форма вызова [`sqlite3_open16`](../../docs/core_catalog/bindings/db.lm2#L25044):**

  ```lm2
  db\sql\sqlite3\open16(input_filename input_ppDb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:192124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192124)

  Источник: [sqlite3.c:192121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192121) · [sqlite3.h:4032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4032)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_f3f4e2577c4c258b).

  **По теме:** [DevDocs: sqlite3_open16](https://devdocs.io/sqlite/c3ref/open) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_open16](https://www.sqlite.org/c3ref/open.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\open_v2`](../../docs/core_catalog/bindings/db.lm2#L25018)

  **Форма вызова [`sqlite3_open_v2`](../../docs/core_catalog/bindings/db.lm2#L25018):**

  ```lm2
  db\sql\sqlite3\open_v2(input_filename input_ppDb input_flags input_zVfs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:192111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192111)

  Источник: [sqlite3.h:4036](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4036) · [sqlite3.c:4358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L4358)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_bfa0ea99e1c243fe).

  **По теме:** [DevDocs: sqlite3_open_v2](https://devdocs.io/sqlite/c3ref/open) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_open_v2](https://www.sqlite.org/c3ref/open.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

### Параметры соединения и доступа

| Аргументы | Назначение и использование |
| --- | --- |
| `conn` | Открытое соединение с базой данных, в котором выполняется операция. |
| `conninfo`, `connOptions`, `flags` | Путь SQLite либо параметры подключения libpq/APR. flags и zVfs выбирают режим/VFS SQLite; ppDb получает открытое соединение. |
| `ms`, `varargs`, `encoding`, `op`, `N` | Таймаут, кодировка, код настройки или конкретная база/файл. Для ожидания сокета forRead/forWrite выбирают события, end_time задаёт срок. |
| `arg1`, `arg2`, `arg3` | В sqlite3_close arg1 — соединение, в sqlite3_busy_timeout — соединение и миллисекунды (arg1, ms). У db_config arg1 — соединение, далее op выбирает смысл следующих аргументов. |

- [`db\sql\PQclientEncoding`](../../docs/core_catalog/bindings/db.lm2#L24194)

  **Форма вызова [`PQclientEncoding`](../../docs/core_catalog/bindings/db.lm2#L24194):**

  ```lm2
  db\sql\postgresql_libpq\PQclientEncoding(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:7734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7734)

  Источник: [libpq-fe.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L421)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_8dde6bdd53981b7c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQclientEncoding](https://www.postgresql.org/docs/18/libpq-control.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQconninfo`](../../docs/core_catalog/bindings/db.lm2#L24064)

  вернуть параметры подключения, используемые при реальном соединении

  **Форма вызова [`PQconninfo`](../../docs/core_catalog/bindings/db.lm2#L24064):**

  ```lm2
  db\sql\postgresql_libpq\PQconninfo(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:7421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7421)

  Источник: [fe-connect.c:7417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L7417) · [libpq-fe.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L351)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_6cf3398d17f83664).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconninfo](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQconninfoFree`](../../docs/core_catalog/bindings/db.lm2#L24121)

  освободить structure данных, возвращаемую PQconndefaults() или PQconninfoParse()

  **Форма вызова [`PQconninfoFree`](../../docs/core_catalog/bindings/db.lm2#L24121):**

  ```lm2
  db\sql\postgresql_libpq\PQconninfoFree(input_connOptions)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:7465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7465)

  Источник: [libpq-fe.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L354) · [libpq-fe.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L355)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_52121c86e83cf04b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconninfoFree](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQconninfoParse`](../../docs/core_catalog/bindings/db.lm2#L22458)

  проанализировать параметры подключения так же, как PQconnectdb

  **Форма вызова [`PQconninfoParse`](../../docs/core_catalog/bindings/db.lm2#L22458):**

  ```lm2
  db\sql\postgresql_libpq\PQconninfoParse(input_conninfo input_errmsg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:6181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-6181)

  Источник: [fe-connect.c:6165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L6165) · [libpq-fe.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L348)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_40dd27759e00f603).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconninfoParse](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQisBusy`](../../docs/core_catalog/bindings/db.lm2#L23953)

  Подпрограммы для управления асинхронным запросом

  **Форма вызова [`PQisBusy`](../../docs/core_catalog/bindings/db.lm2#L23953):**

  ```lm2
  db\sql\postgresql_libpq\PQisBusy(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:2048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2048)

  Источник: [fe-exec.c:2042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2042) · [libpq-fe.h:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L532)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_eb9f0e6c4b851751).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQisBusy](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQoptions`](../../docs/core_catalog/bindings/db.lm2#L24268)

  **Форма вызова [`PQoptions`](../../docs/core_catalog/bindings/db.lm2#L24268):**

  ```lm2
  db\sql\postgresql_libpq\PQoptions(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:7573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7573)

  Источник: [libpq-fe.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L406)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_659cd3481e2a06ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQoptions](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetClientEncoding`](../../docs/core_catalog/bindings/db.lm2#L22711)

  **Форма вызова [`PQsetClientEncoding`](../../docs/core_catalog/bindings/db.lm2#L22711):**

  ```lm2
  db\sql\postgresql_libpq\PQsetClientEncoding(input_conn input_encoding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:7742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7742)

  Источник: [libpq-fe.h:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L422)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_c0ec5f7560a1f09c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetClientEncoding](https://www.postgresql.org/docs/18/libpq-control.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsslAttribute`](../../docs/core_catalog/bindings/db.lm2#L22700)

  **Форма вызова [`PQsslAttribute`](../../docs/core_catalog/bindings/db.lm2#L22700):**

  ```lm2
  db\sql\postgresql_libpq\PQsslAttribute(input_conn input_attribute_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [fe-secure-openssl.c:1703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=ru#line-1703) · [fe-secure.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-464)

  Источник: [libpq-fe.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L427)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_e13bce1f165db1d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsslAttribute](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsslAttributeNames`](../../docs/core_catalog/bindings/db.lm2#L23905)

  **Форма вызова [`PQsslAttributeNames`](../../docs/core_catalog/bindings/db.lm2#L23905):**

  ```lm2
  db\sql\postgresql_libpq\PQsslAttributeNames(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [fe-secure-openssl.c:1676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=ru#line-1676) · [fe-secure.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-470)

  Источник: [libpq-fe.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L428)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_168a90da81afb603).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsslAttributeNames](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsslInUse`](../../docs/core_catalog/bindings/db.lm2#L23996)

  SSL информационные function

  **Форма вызова [`PQsslInUse`](../../docs/core_catalog/bindings/db.lm2#L23996):**

  ```lm2
  db\sql\postgresql_libpq\PQsslInUse(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-secure.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-103)

  Источник: [libpq-fe.h:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L424) · [libpq-fe.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L425)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_6437f8275ec19391).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsslInUse](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsslStruct`](../../docs/core_catalog/bindings/db.lm2#L22864)

  **Форма вызова [`PQsslStruct`](../../docs/core_catalog/bindings/db.lm2#L22864):**

  ```lm2
  db\sql\postgresql_libpq\PQsslStruct(input_conn input_struct_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [fe-secure-openssl.c:1666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=ru#line-1666) · [fe-secure.c:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-458)

  Источник: [libpq-fe.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L426)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_ebbc602c948bdeef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsslStruct](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\busy_handler`](../../docs/core_catalog/bindings/db.lm2#L27475)

  * CAPI3REF: зарегистрировать callback для обработки ошибок SQLITE_BUSY * KEYWORDS: {callback обработчика занятости} {обработчик занятости} * METHOD: sqlite3 * * ^Процедура sqlite3_busy_handler(D,X,P) устанавливает callback X *, которая может быть вызвана с argument P всякий раз, * когда предпринимается попытка доступа к таблице базы данных, связанной с * [соединением с базой данных] D, когда другой thread * или процесс блокирует таблицу. * Интерфейс sqlite3_busy_handler() используется для реализации * [sqlite3_busy_timeout()] и [PRAGMA busy_timeout]. * * ^Если callback занятости равен NULL, то [SQLITE_BUSY] * возвращается немедленно при обнаружении lock. ^Если callback занятости * не NULL, то callback может быть вызван с двумя argument. * * ^Первый argument обработчика занятости — это копия pointer void*, который * является третьим argument sqlite3_busy_handler(). ^Второй argument * callback обработчика занятости — это количество раз, которое обработчик занятости * вызывался ранее для одного и того же события lock. ^Если * callback «занято» возвращает 0, то никаких дополнительных попыток * доступа к базе данных не предпринимается и [SQLITE_BUSY] возвращается * в приложение. * ^Если callback возвращает ненулевое значение, то делается еще одна попытка * доступа к базе данных, и цикл повторяется. * * Наличие обработчика занятости не гарантирует, что он будет вызван * при возникновении конфликта блокировок. ^Если SQLite определит, что вызов обработчика занятости * может привести к взаимоблокировке, он продолжит работу и вернет [SQLITE_BUSY] * приложению вместо вызова обработчика * занятости. * Рассмотрим сценарий, в котором один процесс удерживает lock чтения, которую * он пытается повысить до зарезервированной lock, а * второй процесс удерживает зарезервированную lock, которую он пытается * превратить в монопольную lock. Первый процесс не может продолжиться *, потому что он заблокирован вторым, а второй процесс не может * продолжиться, потому что он заблокирован первым. Если оба процесса * вызовут обработчики занятости, ни один из них не достигнет никакого прогресса. Поэтому * SQLite возвращает [SQLITE_BUSY] для первого процесса, надеясь, что это * заставит первый процесс снять lock чтения и позволит * второму процессу продолжить работу. * * ^callback занятости по умолчанию — NULL. * * ^(Для каждого * [соединения с базой данных] может быть определен только один обработчик занятости. Установка нового обработчика занятости очищает * любой ранее установленный обработчик.)^ ^Обратите внимание, что вызов [sqlite3_busy_timeout()] * или оценка [PRAGMA busy_timeout=N] изменит * обработчик занятости и, таким образом, очистит любой ранее установленный обработчик занятости. * * callback занятости не должен предпринимать никаких действий, * изменяющих соединение с базой данных, которое вызвало обработчик занятости. Другими словами, * обработчик занятости не является реентерабельным. Любые такие действия * приводят к неопределенному поведению. * * Обработчик занятости не должен закрывать соединение с базой данных, * или [подготовленный оператор], вызвавший обработчик занятости.

  **Форма вызова [`sqlite3_busy_handler`](../../docs/core_catalog/bindings/db.lm2#L27475):**

  ```lm2
  db\sql\sqlite3\busy_handler(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:190170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190170)

  Источник: [sqlite3.c:190166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190166) · [sqlite3.h:3009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3009)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_fe74d2bb7cd96f4d).

  **По теме:** [DevDocs: sqlite3_busy_handler](https://devdocs.io/sqlite/c3ref/busy_handler) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_busy_handler](https://www.sqlite.org/c3ref/busy_handler.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\busy_timeout`](../../docs/core_catalog/bindings/db.lm2#L26879)

  * CAPI3REF: Установить timeout занятости * METHOD: sqlite3 * * ^Эта процедура устанавливает [sqlite3_busy_handler | обработчик занятости], который спит * в течение указанного периода времени, когда таблица заблокирована. ^Обработчик * перейдет в режим сна несколько раз, пока не накопится хотя бы "ms" миллисекунд сна *. ^После как минимум "ms" миллисекунд сна * обработчик возвращает 0, что заставляет [sqlite3_step()] возвращать * [SQLITE_BUSY]. * * ^Вызов этой процедуры с argument, меньшим или равным нулю, * отключает все занятые обработчики. * * ^(В любой момент времени для конкретного * [соединения с базой данных] может быть только один обработчик занятости. Если другой обработчик занятости * был определен (с помощью [sqlite3_busy_handler()]) до вызова * этой процедуры, другой обработчик занятости очищается.)^ * * См. также: [PRAGMA busy_timeout]

  **Форма вызова [`sqlite3_busy_timeout`](../../docs/core_catalog/bindings/db.lm2#L26879):**

  ```lm2
  db\sql\sqlite3\busy_timeout(input_arg1 input_ms)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:190227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190227)

  Источник: [sqlite3.c:190223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190223) · [sqlite3.h:3070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3070)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_38df05db6916d7dd).

  **По теме:** [DevDocs: sqlite3_busy_timeout](https://devdocs.io/sqlite/c3ref/busy_timeout) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_busy_timeout](https://www.sqlite.org/c3ref/busy_timeout.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\compileoption_get`](../../docs/core_catalog/bindings/db.lm2#L24832)

  * Возвращает N-ю string параметра времени компиляции. Если N выходит за пределы диапазона, * верните pointer NULL.

  **Форма вызова [`sqlite3_compileoption_get`](../../docs/core_catalog/bindings/db.lm2#L24832):**

  ```lm2
  db\sql\sqlite3\compileoption_get(input_N)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:193615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193615)

  Источник: [sqlite3.c:193611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L193611) · [sqlite3.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_5ef40bfcfae99a6b).

  **По теме:** [DevDocs: sqlite3_compileoption_get](https://devdocs.io/sqlite/c3ref/compileoption_get) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_compileoption_get](https://www.sqlite.org/c3ref/compileoption_get.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\compileoption_used`](../../docs/core_catalog/bindings/db.lm2#L24767)

  * CAPI3REF: Диагностика параметров компиляции библиотеки времени выполнения * * ^function sqlite3_compileoption_used() возвращает 0 или 1 *, указывая, была ли указанная опция определена * во время компиляции. ^Префикс SQLITE_ может быть опущен в имени опции *, передаваемой в sqlite3_compileoption_used(). * * ^function sqlite3_compileoption_get() позволяет перебирать * список параметров, которые были определены во время компиляции, * возвращая N-ю string параметров времени компиляции. ^Если N выходит за пределы диапазона, * sqlite3_compileoption_get() возвращает pointer NULL. ^Префикс SQLITE_ * опускается во всех string, возвращаемых function * sqlite3_compileoption_get(). * * ^Поддержка диагностических function sqlite3_compileoption_used() * и sqlite3_compileoption_get() может быть опущена путем указания опции * [SQLITE_OMIT_COMPILEOPTION_DIAGS] во время компиляции. * * См. также: function SQL [sqlite_compileoption_used()] и * [sqlite_compileoption_get()] и прагма [compile_options].

  **Форма вызова [`sqlite3_compileoption_used`](../../docs/core_catalog/bindings/db.lm2#L24767):**

  ```lm2
  db\sql\sqlite3\compileoption_used(input_zOptName)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:193582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193582)

  Источник: [sqlite3.c:193575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L193575) · [sqlite3.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L193)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_741f8af29f4db37b).

  **По теме:** [DevDocs: sqlite3_compileoption_used](https://devdocs.io/sqlite/c3ref/compileoption_get) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_compileoption_used](https://www.sqlite.org/c3ref/compileoption_get.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\config`](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_ef68998fd2592423)

  * CAPI3REF: Настройка библиотеки SQLite * * Интерфейс sqlite3_config() используется для внесения * глобальных конфигурационных изменений в SQLite с целью настройки SQLite в соответствии с * конкретными потребностями приложения. Для большинства * приложений рекомендуется использовать конфигурацию по умолчанию, поэтому в этой процедуре обычно нет необходимости. Это * предусмотрено для поддержки редких приложений с необычными потребностями. * * Интерфейс sqlite3_config() не является потокобезопасным. Приложение * должно гарантировать, что никакие другие интерфейсы SQLite не будут вызываться другими * thread во время работы sqlite3_config(). * * Первый argument sqlite3_config() — это integer, * [параметр конфигурации], которое определяет * какое свойство SQLite должно быть настроено. Последующие argument * различаются в зависимости от [опции конфигурации] * в первом argument. * * Для большинства вариантов конфигурации интерфейс sqlite3_config() * может быть вызван только перед инициализацией библиотеки с помощью * [sqlite3_initialize()] или после завершения работы с помощью [sqlite3_shutdown()]. * Исключительные параметры конфигурации, которые можно вызвать в любое время *, называются "anytime configuration options". * ^Если sqlite3_config() вызывается после [sqlite3_initialize()] и перед * [sqlite3_shutdown()] с первым argument, который не является параметром конфигурации в любое время *, то вызов sqlite3_config() * вернет SQLITE_MISUSE. * Однако обратите внимание, что ^sqlite3_config() может быть вызван как часть * реализации определяемой приложением [sqlite3_os_init()]. * * ^Если установлен параметр конфигурации, sqlite3_config() возвращает [SQLITE_OK]. * ^Если параметр неизвестен или SQLite не может установить его, * тогда эта процедура возвращает ненулевой [error code].

  **Форма вызова `sqlite3_config`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [sqlite3.c:188794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-188794)

  Источник: [sqlite3.h:1694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1694) · [sqlite3.h:1729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1729)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_ef68998fd2592423).

  **По теме:** [DevDocs: sqlite3_config](https://devdocs.io/sqlite/c3ref/config) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_config](https://www.sqlite.org/c3ref/config.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\db_config`](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_807cf0845ec7fe13)

  * CAPI3REF: Настройка подключений к базе данных * METHOD: sqlite3 * * Интерфейс sqlite3_db_config() используется для внесения * изменений конфигурации в [соединение с базой данных]. Интерфейс аналогичен * [sqlite3_config()] за исключением того, что изменения применяются к одному * [подключению к базе данных] (указанному в первом argument). * * Вторым argument sqlite3_db_config(D,V,...) является * [SQLITE_DBCONFIG_LOOKASIDE | глагол конфигурации] — integer код *, указывающий, какой аспект [соединения с базой данных] настраивается. * Последующие argument различаются в зависимости от глагола конфигурации. * * ^Вызовы sqlite3_db_config() возвращают SQLITE_OK тогда и только тогда, * если вызов считается успешным.

  **Форма вызова `sqlite3_db_config`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [sqlite3.c:189318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-189318)

  Источник: [sqlite3.h:1731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1731) · [sqlite3.h:1748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1748)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_807cf0845ec7fe13).

  **По теме:** [DevDocs: sqlite3_db_config](https://devdocs.io/sqlite/c3ref/db_config) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_db_config](https://www.sqlite.org/c3ref/db_config.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\setlk_timeout`](../../docs/core_catalog/bindings/db.lm2#L26996)

  * CAPI3REF: Установите timeout Setlk * METHOD: sqlite3 * * Эта процедура полезна только в сборках SQLITE_ENABLE_SETLK_TIMEOUT. Если * VFS поддерживает блокирующие lock, он устанавливает timeout в мс, используемое * подходящими lock, выполняемыми в базах данных режима wal с помощью * указанного handle базы данных. В сборках, отличных от SQLITE_ENABLE_SETLK_TIMEOUT, или если VFS * не поддерживает блокирующие lock, эта function неактивна. * * Передача 0 этой function полностью отключает lock блокировок. Передача * -1 в эту function требует, чтобы VFS блокировался на долгое время - * на неопределенный срок, если это возможно. Результаты передачи любого другого отрицательного значения * не определены. * * Внутренне каждый handle базы данных SQLite хранит два значения timeout - * busy-timeout (используется для баз данных в режиме отката или если VFS * не поддерживает блокирующие lock) и setlk-timeout (используется для блокирования блокировок * в базах данных в режиме wal). method sqlite3_busy_timeout() устанавливает оба значения *, эта function устанавливает только значение setlk-timeout. Таким образом, * чтобы настроить отдельные значения timeout занятости и setlk-timeout для одного * handle базы данных, вызовите sqlite3_busy_timeout(), а затем эту function. * * Всякий раз, когда количество подключений к базе данных в режиме wal падает с * 1 до 0, последнее соединение устанавливает исключительную lock базы данных, * затем проверяет точки и удаляет файл wal. При этом любое * новое соединение, пытающееся прочитать данные из базы данных, завершается * ошибкой SQLITE_BUSY. Или, если flag SQLITE_SETLK_BLOCK_ON_CONNECT * передан этому API, новое соединение блокируется до тех пор, пока не будет снята исключительная lock *.

  **Форма вызова [`sqlite3_setlk_timeout`](../../docs/core_catalog/bindings/db.lm2#L26996):**

  ```lm2
  db\sql\sqlite3\setlk_timeout(input_arg1 input_ms input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:190249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190249)

  Источник: [sqlite3.c:190246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190246) · [sqlite3.h:3093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3093)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_e62820e6929cc853).

  **По теме:** [DevDocs: sqlite3_setlk_timeout](https://devdocs.io/sqlite/c3ref/setlk_timeout) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_setlk_timeout](https://www.sqlite.org/c3ref/setlk_timeout.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

### Сведения о соединении и ресурсах

| Аргументы | Назначение и использование |
| --- | --- |
| `conn`, `db`, `handle` | Открытое соединение с базой данных, в котором выполняется операция. |
| `driver`, `pool` | Driver выбирает реализацию SQL-доступа APR; pool задаёт время жизни создаваемых объектов APR. |
| `conninfo`, `pghost`, `pgport`, `dbName`, `login`, `pwd` | Путь SQLite либо параметры подключения libpq/APR. flags и zVfs выбирают режим/VFS SQLite; ppDb получает открытое соединение. |
| `N`, `zDbName`, `op`, `zDatabase`, `zJournal`, `zWal`, `sock`, `forRead` | Таймаут, кодировка, код настройки или конкретная база/файл. Для ожидания сокета forRead/forWrite выбирают события, end_time задаёт срок. |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | В sqlite3_close arg1 — соединение, в sqlite3_busy_timeout — соединение и миллисекунды (arg1, ms). У db_config arg1 — соединение, далее op выбирает смысл следующих аргументов. |

- [`db\sql\PQconndefaults`](../../docs/core_catalog/bindings/db.lm2#L23787)

  получить информацию о вариантах подключения, известных PQconnectdb

  **Форма вызова [`PQconndefaults`](../../docs/core_catalog/bindings/db.lm2#L23787):**

  ```lm2
  db\sql\postgresql_libpq\PQconndefaults()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [fe-connect.c:2193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-2193)

  Источник: [fe-connect.c:2176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L2176) · [libpq-fe.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L345)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_9a1e18835fd02f0a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconndefaults](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQdb`](../../docs/core_catalog/bindings/db.lm2#L24248)

  function доступа для object PGconn

  **Форма вызова [`PQdb`](../../docs/core_catalog/bindings/db.lm2#L24248):**

  ```lm2
  db\sql\postgresql_libpq\PQdb(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:7478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7478)

  Источник: [fe-connect.c:7476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L7476) · [libpq-fe.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L398)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_800110ccae66107f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQdb](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgssEncInUse`](../../docs/core_catalog/bindings/db.lm2#L23947)

  Возвращайте true, если используется шифрование GSSAPI.

  **Форма вызова [`PQgssEncInUse`](../../docs/core_catalog/bindings/db.lm2#L23947):**

  ```lm2
  db\sql\postgresql_libpq\PQgssEncInUse(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [fe-secure-gssapi.c:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-gssapi.c&lang=ru#line-778) · [fe-secure.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-513)

  Источник: [fe-secure-gssapi.c:774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-secure-gssapi.c#L774) · [libpq-fe.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L440)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_22504fbe18361486).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQhost`](../../docs/core_catalog/bindings/db.lm2#L24258)

  **Форма вызова [`PQhost`](../../docs/core_catalog/bindings/db.lm2#L24258):**

  ```lm2
  db\sql\postgresql_libpq\PQhost(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:7511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7511)

  Источник: [libpq-fe.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L402)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_fa1a70c2384010a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQhost](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQhostaddr`](../../docs/core_catalog/bindings/db.lm2#L24263)

  **Форма вызова [`PQhostaddr`](../../docs/core_catalog/bindings/db.lm2#L24263):**

  ```lm2
  db\sql\postgresql_libpq\PQhostaddr(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:7534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7534)

  Источник: [libpq-fe.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L403)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_f345c1bfb592b769).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQhostaddr](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQpass`](../../docs/core_catalog/bindings/db.lm2#L24273)

  **Форма вызова [`PQpass`](../../docs/core_catalog/bindings/db.lm2#L24273):**

  ```lm2
  db\sql\postgresql_libpq\PQpass(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:7494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7494)

  Источник: [libpq-fe.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L401)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_fe7ea39cdccb8474).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQpass](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQping`](../../docs/core_catalog/bindings/db.lm2#L22268)

  PQping

  **Форма вызова [`PQping`](../../docs/core_catalog/bindings/db.lm2#L22268):**

  ```lm2
  db\sql\postgresql_libpq\PQping(input_conninfo)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-836)

  Источник: [fe-connect.c:830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L830) · [libpq-fe.h:562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L562)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_6e2d3baf67cf8618).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQping](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQport`](../../docs/core_catalog/bindings/db.lm2#L24278)

  **Форма вызова [`PQport`](../../docs/core_catalog/bindings/db.lm2#L24278):**

  ```lm2
  db\sql\postgresql_libpq\PQport(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:7547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7547)

  Источник: [libpq-fe.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L404)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_608f8b8d54740278).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQport](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQprotocolVersion`](../../docs/core_catalog/bindings/db.lm2#L24225)

  **Форма вызова [`PQprotocolVersion`](../../docs/core_catalog/bindings/db.lm2#L24225):**

  ```lm2
  db\sql\postgresql_libpq\PQprotocolVersion(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:7614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7614)

  Источник: [libpq-fe.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L411)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_1536917162c64970).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQprotocolVersion](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQserverVersion`](../../docs/core_catalog/bindings/db.lm2#L24230)

  **Форма вызова [`PQserverVersion`](../../docs/core_catalog/bindings/db.lm2#L24230):**

  ```lm2
  db\sql\postgresql_libpq\PQserverVersion(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:7634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7634)

  Источник: [libpq-fe.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L413)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_49d20a699dab8821).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQserverVersion](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetdbLogin`](../../docs/core_catalog/bindings/db.lm2#L22328)

  ---------------- PQsetdbLogin

  **Форма вызова [`PQsetdbLogin`](../../docs/core_catalog/bindings/db.lm2#L22328):**

  ```lm2
  db\sql\postgresql_libpq\PQsetdbLogin(input_pghost input_pgport input_pgoptions input_pgtty input_dbName input_login input_pwd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:2231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-2231)

  Источник: [fe-connect.c:2218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L2218) · [libpq-fe.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L334)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_07cb86e3c1e643f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetdbLogin](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsocket`](../../docs/core_catalog/bindings/db.lm2#L24238)

  В Windows значения socket являются unsigned, а недопустимое значение socket (INVALID_SOCKET) — ~0, что при сравнении равно -1 (без предупреждения compiler). В идеале мы должны возвращать unsigned значение для PQsocket() в Windows, но это приведет к тому, что return value function будет отличаться от Unix, поэтому мы просто возвращаем -1 для недопустимых socket. http://msdn.microsoft.com/en-us/library/windows/desktop/cc507522%28v=vs.85%29.aspx http://stackoverflow.com/questions/10817252/why-is-invalid-socket-defined-as-0-in-winsock2-h-c

  **Фрагмент исходного примера:**

  ```c
   * facilities.
   */
  int			sock;
  fd_set		input_mask;

  sock = PQsocket(conn);

  if (sock < 0)
          break;				/* shouldn't happen */

  FD_ZERO(&input_mask);
  FD_SET(sock, &input_mask);

  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp). Пример не запускался (NOT_RUN). Условия запуска: PostgreSQL и четыре команды NOTIFY TBL2 из второго клиента; дополнительный SQL-файл показывает вариант с rule.

  **Форма вызова [`PQsocket`](../../docs/core_catalog/bindings/db.lm2#L24238):**

  ```lm2
  db\sql\postgresql_libpq\PQsocket(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:7670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7670)

  Источник: [fe-connect.c:7660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L7660) · [libpq-fe.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L415)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_0973d5d1bdfcd4a4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsocket](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsocketPoll`](../../docs/core_catalog/bindings/db.lm2#L22504)

  Опрос socket на чтение и/или запись с дополнительным timeout

  **Форма вызова [`PQsocketPoll`](../../docs/core_catalog/bindings/db.lm2#L22504):**

  ```lm2
  db\sql\postgresql_libpq\PQsocketPoll(input_sock input_forRead input_forWrite input_end_time)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-misc.c:1285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-1285)

  Источник: [fe-misc.c:1273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-misc.c#L1273) · [libpq-fe.h:711](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L711)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_7c0046fbe1bb1c37).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsocketPoll](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQstatus`](../../docs/core_catalog/bindings/db.lm2#L24162)

  **Фрагмент исходного примера:**

  ```c

  /* Make a connection to the database */
  conn = PQconnectdb(conninfo);

  /* Check to see that the backend connection was successfully made */
  if (PQstatus(conn) != CONNECTION_OK)
  {
          fprintf(stderr, "%s", PQerrorMessage(conn));
          exit_nicely(conn);
  }

  /* Set always-secure search path, so malicious users can't take control. */
  res = PQexec(conn,
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp). Пример не запускался (NOT_RUN). Условия запуска: PostgreSQL и conninfo в argv либо переменных окружения PG*; по умолчанию dbname=postgres.

  **Форма вызова [`PQstatus`](../../docs/core_catalog/bindings/db.lm2#L24162):**

  ```lm2
  db\sql\postgresql_libpq\PQstatus(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:7581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7581)

  Источник: [libpq-fe.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L407) · [testlibpq.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_9b2050117e282cc1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQstatus](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQtty`](../../docs/core_catalog/bindings/db.lm2#L24284)

  Больше ничего не делает, но function осталась для обратной совместимости API.

  **Форма вызова [`PQtty`](../../docs/core_catalog/bindings/db.lm2#L24284):**

  ```lm2
  db\sql\postgresql_libpq\PQtty(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:7565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7565)

  Источник: [fe-connect.c:7560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-connect.c#L7560) · [libpq-fe.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L405)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_accd3a7c7c3ee010).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQtty](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQuser`](../../docs/core_catalog/bindings/db.lm2#L24289)

  **Форма вызова [`PQuser`](../../docs/core_catalog/bindings/db.lm2#L24289):**

  ```lm2
  db\sql\postgresql_libpq\PQuser(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:7486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7486)

  Источник: [libpq-fe.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L400)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_d1d4ae74e15e059b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQuser](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\dbd_check_conn`](../../docs/core_catalog/bindings/db.lm2#L21676)

  check_conn: проверить состояние подключения к базе данных.

  **Результат:** APR_SUCCESS или ошибка

  **Форма вызова [`apr_dbd_check_conn`](../../docs/core_catalog/bindings/db.lm2#L21676):**

  ```lm2
  db\sql\apr_util\dbd_check_conn(input_driver input_pool input_handle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_dbd.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-293)

  Источник: [apr_dbd.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L186) · [apr_dbd.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L193)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_ec09b7891bd18b77).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_set_dbname`](../../docs/core_catalog/bindings/db.lm2#L21694)

  apr_dbd_set_dbname: выберите имя базы данных. Может быть неактивен, если не поддерживается.

  **Результат:** 0 для кода успеха или ошибки.

  **Форма вызова [`apr_dbd_set_dbname`](../../docs/core_catalog/bindings/db.lm2#L21694):**

  ```lm2
  db\sql\apr_util\dbd_set_dbname(input_driver input_pool input_handle input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_dbd.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-300)

  Источник: [apr_dbd.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L196) · [apr_dbd.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L204)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_614a4ae39d730047).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\context_db_handle`](../../docs/core_catalog/bindings/db.lm2#L29138)

  * CAPI3REF: Соединение с базой данных для function * METHOD: sqlite3_context * * ^Интерфейс sqlite3_context_db_handle() возвращает копию * pointer на [соединение с базой данных] (первый parameter) * подпрограмм [sqlite3_create_function()] * и [sqlite3_create_function16()], которые изначально * зарегистрировали function, определенную приложением.

  **Форма вызова [`sqlite3_context_db_handle`](../../docs/core_catalog/bindings/db.lm2#L29138):**

  ```lm2
  db\sql\sqlite3\context_db_handle(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:94296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94296)

  Источник: [sqlite3.c:94286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94286) · [sqlite3.h:6320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6320)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_4e030dfc1904c4ae).

  **По теме:** [DevDocs: sqlite3_context_db_handle](https://devdocs.io/sqlite/c3ref/context_db_handle) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_context_db_handle](https://www.sqlite.org/c3ref/context_db_handle.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\create_filename`](../../docs/core_catalog/bindings/db.lm2#L24944)

  * CAPI3REF: Создание и удаление имен файлов VFS * * Эти интерфейсы предоставляются для использования реализациями [VFS shim] и * бесполезны вне этого context. * * sqlite3_create_filename(D,J,W,N,P) выделяет memory для хранения версии * имени файла базы данных D с соответствующим файлом журнала J и файла WAL W и * array P из N URI пар ключ/значение. Результатом * sqlite3_create_filename(D,J,W,N,P) является pointer на имя файла базы данных, который * можно безопасно передать таким процедурам, как: * <ul> * <li> [sqlite3_uri_parameter()], * <li> [sqlite3_uri_boolean()], * <li> [sqlite3_uri_int64()], * <li> [sqlite3_uri_key()], * <li> [sqlite3_filename_database()], * <li> [sqlite3_filename_journal()], or * <li> [sqlite3_filename_wal()]. * </ul> * . Если происходит ошибка распределения memory, sqlite3_create_filename() может * вернуть pointer NULL. memory, полученная из sqlite3_create_filename(X) *, должна быть освобождена соответствующим вызовом sqlite3_free_filename(Y). * * parameter P в sqlite3_create_filename(D,J,W,N,P) должен быть array * pointer 2*N на string. Каждая пара pointer в этом array * соответствует ключу и значению parameter запроса. parameter P может быть pointer NULL *, если N равно нулю. Ни один из pointer 2*N в array P не может быть * pointer NULL, а pointer ключей не должны быть пустыми string. * Ни один из parameter D, J или W для sqlite3_create_filename(D,J,W,N,P) не может * быть pointer NULL, хотя они могут быть пустыми string. * * Подпрограмма sqlite3_free_filename(Y) освобождает memory allocation, * ранее полученное из sqlite3_create_filename(). Вызов * sqlite3_free_filename(Y), где Y — pointer NULL, является безобидным бездействием. * * Если parameter Y для sqlite3_free_filename(Y) отличается от * pointer NULL или pointer, полученного ранее из * sqlite3_create_filename(), то могут произойти такие плохие вещи, как * повреждение heap или сбои сегментов. Значение Y не следует * использовать снова после вызова sqlite3_free_filename(Y). Это означает, * что если [sqlite3_vfs.xOpen()] method VFS был вызван с использованием Y, * то соответствующий [sqlite3_module.xClose() method также должен быть * вызван до вызова sqlite3_free_filename(Y).

  **Форма вызова [`sqlite3_create_filename`](../../docs/core_catalog/bindings/db.lm2#L24944):**

  ```lm2
  db\sql\sqlite3\create_filename(input_zDatabase input_zJournal input_zWal input_nParam input_azParam)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:193243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193243)

  Источник: [sqlite3.c:193234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L193234) · [sqlite3.h:4163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4163)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_b0e2c4b8eee4cad2).

  **По теме:** [DevDocs: sqlite3_create_filename](https://devdocs.io/sqlite/c3ref/create_filename) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_create_filename](https://www.sqlite.org/c3ref/create_filename.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\db_cacheflush`](../../docs/core_catalog/bindings/db.lm2#L28834)

  * CAPI3REF: Сбрасывать cache на диск в середине транзакции * METHOD: sqlite3 * * ^Если транзакция записи открыта в [подключении к базе данных] D, когда вызывается интерфейс * [sqlite3_db_cacheflush(D)], все грязные * страницы в пейджерном cache, которые в данный момент не используются, записываются * на диск. Грязная страница может использоваться, если курсор базы данных, созданный * активным оператором SQL, читает ее, или если это страница 1 файла базы данных * (страница 1 всегда равна "in use"). ^Интерфейс [sqlite3_db_cacheflush(D)] * очищает cache для всех схем - "main", "temp",  и * любых [присоединённых] баз данных. * * ^Если этой function необходимо получить дополнительные lock базы данных, прежде чем грязные страницы * могут быть сброшены на диск, она так и делает. ^Если эти lock невозможно получить * немедленно и настроен callback обработчика занятости, он вызывается * обычным способом. ^Если требуемая lock по-прежнему не может быть получена, то * база данных пропускается и предпринимается попытка очистить все грязные страницы, * принадлежащие следующей (если есть) базе данных. ^Если какие-либо базы данных пропускаются * из-за невозможности получения блокировок, но при этом не возникает никакой другой ошибки, эта * function возвращает SQLITE_BUSY. * * ^Если при сбросе грязных страниц на диск возникает какая-либо другая ошибка (например, * ошибка IO или нехватка memory), то обработка * прекращается и вызывающему объекту немедленно возвращается SQLite [error code]. * * ^Иначе, если ошибок не возникает, [sqlite3_db_cacheflush()] возвращает SQLITE_OK. * * ^Эта function не устанавливает error code handle базы данных или сообщение, * возвращаемое function [sqlite3_errcode()] и [sqlite3_errmsg()].

  **Форма вызова [`sqlite3_db_cacheflush`](../../docs/core_catalog/bindings/db.lm2#L28834):**

  ```lm2
  db\sql\sqlite3\db_cacheflush(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:189289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-189289)

  Источник: [sqlite3.c:189285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L189285) · [sqlite3.h:10857](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10857)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_ff01cf500b14c235).

  **По теме:** [DevDocs: sqlite3_db_cacheflush](https://devdocs.io/sqlite/c3ref/db_cacheflush) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_db_cacheflush](https://www.sqlite.org/c3ref/db_cacheflush.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\db_filename`](../../docs/core_catalog/bindings/db.lm2#L25774)

  * CAPI3REF: Возвращает имя файла для подключения к базе данных * METHOD: sqlite3 * * ^Интерфейс sqlite3_db_filename(D,N) возвращает pointer на имя файла, * связанное с базой данных N соединения D. * ^Если к базе данных * соединения D нет присоединенной базы данных N, или если база данных N является временной базой данных или базой данных в memory, то * эта function вернет либо a pointer NULL или пустая string. * * ^Строковое значение, возвращаемое этой подпрограммой, принадлежит и управляется * соединением с базой данных. ^Значение будет действительным до тех пор, пока база данных N * не будет обновлена ​​[DETACH] или пока не закроется соединение с базой данных. * * ^Имя файла, возвращаемое этой function, является результатом * xFullPathname method [VFS]. ^Другими словами, имя файла * будет абсолютным путем, даже если имя файла, * использованное для открытия базы данных, изначально было URI или относительным путем. * * Если pointer имени файла, возвращаемый этой подпрограммой, не NULL, то его * можно использовать в качестве входного parameter имени файла для следующих подпрограмм: * <ul> * <li> [sqlite3_uri_parameter()] * <li> [sqlite3_uri_boolean()] * <li> [sqlite3_uri_int64()] * <li> [sqlite3_filename_database()] * <li> [sqlite3_filename_journal()] * <li> [sqlite3_filename_wal()] * </ul>

  **Форма вызова [`sqlite3_db_filename`](../../docs/core_catalog/bindings/db.lm2#L25774):**

  ```lm2
  db\sql\sqlite3\db_filename(input_db input_zDbName)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:193409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193409)

  Источник: [sqlite3.c:193405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L193405) · [sqlite3.h:7055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7055)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_8fbf4fc0ef0a09ef).

  **По теме:** [DevDocs: sqlite3_db_filename](https://devdocs.io/sqlite/c3ref/db_filename) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_db_filename](https://www.sqlite.org/c3ref/db_filename.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\db_handle`](../../docs/core_catalog/bindings/db.lm2#L29391)

  * CAPI3REF: Найдите handle базы данных подготовленного оператора * METHOD: sqlite3_stmt * * ^Интерфейс sqlite3_db_handle возвращает handle [подключения к базе данных], * которому принадлежит [подготовленный оператор]. ^[Соединение с базой данных] *, возвращаемое sqlite3_db_handle, - это то же самое [соединение с базой данных] *, которое было первым argument * для вызова [sqlite3_prepare_v2()] (или его вариантов), который использовался для * создания оператора в первую очередь.

  **Форма вызова [`sqlite3_db_handle`](../../docs/core_catalog/bindings/db.lm2#L29391):**

  ```lm2
  db\sql\sqlite3\db_handle(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:95368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95368)

  Источник: [sqlite3.c:95362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95362) · [sqlite3.h:7020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7020)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_ee27609a8233fe47).

  **По теме:** [DevDocs: sqlite3_db_handle](https://devdocs.io/sqlite/c3ref/db_handle) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_db_handle](https://www.sqlite.org/c3ref/db_handle.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\db_mutex`](../../docs/core_catalog/bindings/db.lm2#L28927)

  * CAPI3REF: Получить mutex для соединения с базой данных * METHOD: sqlite3 * * ^Этот интерфейс возвращает pointer на object [sqlite3_mutex], который * сериализует доступ к [подключению к базе данных], указанному в argument, * когда [режим потоковой передачи] является сериализованным. * ^Если [режим thread] — «Однопоточный» или «Многопоточный», то эта * процедура возвращает pointer NULL.

  **Форма вызова [`sqlite3_db_mutex`](../../docs/core_catalog/bindings/db.lm2#L28927):**

  ```lm2
  db\sql\sqlite3\db_mutex(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:189251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-189251)

  Источник: [sqlite3.c:189248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L189248) · [sqlite3.h:8656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8656)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_8467ada5f9df7b03).

  **По теме:** [DevDocs: sqlite3_db_mutex](https://devdocs.io/sqlite/c3ref/db_mutex) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_db_mutex](https://www.sqlite.org/c3ref/db_mutex.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\db_name`](../../docs/core_catalog/bindings/db.lm2#L26910)

  * CAPI3REF: возврат имени схемы для подключения к базе данных * METHOD: sqlite3 * * ^Интерфейс sqlite3_db_name(D,N) возвращает pointer на имя схемы * для N-й базы данных при подключении к базе данных D или pointer NULL, если N * находится вне диапазона. Значение N 0 означает основной файл базы данных. N в 1 — это * схема "temp". Большие значения N соответствуют различным базам данных ATTACH-ed*. * * Пространство для хранения string, возвращаемой sqlite3_db_name(), управляется * самим SQLite. string может быть освобождена любой операцией, * изменяющей схему, включая [ATTACH] или [DETACH] или вызовами * [sqlite3_serialize()] или [sqlite3_deserialize()], даже операциями, которые * происходят в другом thread. Приложения, которым необходимо * запоминать string в течение длительного времени, должны создать собственную копию. Приложения, которые * обращаются к одному и тому же соединению с базой данных одновременно в нескольких * thread, должны защищать вызовы этого API mutex и создавать собственную * частную копию результата перед освобождением mutex.

  **Форма вызова [`sqlite3_db_name`](../../docs/core_catalog/bindings/db.lm2#L26910):**

  ```lm2
  db\sql\sqlite3\db_name(input_db input_N)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:193389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193389)

  Источник: [sqlite3.c:193385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L193385) · [sqlite3.h:7033](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7033)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_053651a828523ed2).

  **По теме:** [DevDocs: sqlite3_db_name](https://devdocs.io/sqlite/c3ref/db_name) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_db_name](https://www.sqlite.org/c3ref/db_name.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\db_readonly`](../../docs/core_catalog/bindings/db.lm2#L25758)

  * CAPI3REF: определяет, доступна ли база данных read-only * METHOD: sqlite3 * * ^Интерфейс sqlite3_db_readonly(D,N) возвращает 1, если база данных N * соединения D доступна read-only, 0, если она доступна для чтения/записи, или -1, если N не является * именем базы данных в соединении D.

  **Форма вызова [`sqlite3_db_readonly`](../../docs/core_catalog/bindings/db.lm2#L25758):**

  ```lm2
  db\sql\sqlite3\db_readonly(input_db input_zDbName)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:193425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193425)

  Источник: [sqlite3.c:193421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L193421) · [sqlite3.h:7087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7087)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_cd46868aab6f2840).

  **По теме:** [DevDocs: sqlite3_db_readonly](https://devdocs.io/sqlite/c3ref/db_readonly) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_db_readonly](https://www.sqlite.org/c3ref/db_readonly.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\db_release_memory`](../../docs/core_catalog/bindings/db.lm2#L28844)

  * CAPI3REF: Свободная memory, используемая подключением к базе данных * METHOD: sqlite3 * * ^Интерфейс sqlite3_db_release_memory(D) пытается освободить как можно больше heap * memory от подключения к базе данных D. В отличие от * интерфейса [sqlite3_release_memory()], этот интерфейс действует даже * во время компиляции [SQLITE_ENABLE_MEMORY_MANAGEMENT] опция * опущена. * * См. также: [sqlite3_release_memory()]

  **Форма вызова [`sqlite3_db_release_memory`](../../docs/core_catalog/bindings/db.lm2#L28844):**

  ```lm2
  db\sql\sqlite3\db_release_memory(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:189265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-189265)

  Источник: [sqlite3.c:189261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L189261) · [sqlite3.h:7405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7405)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_b467eea7e8963018).

  **По теме:** [DevDocs: sqlite3_db_release_memory](https://devdocs.io/sqlite/c3ref/db_release_memory) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_db_release_memory](https://www.sqlite.org/c3ref/db_release_memory.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\db_status`](../../docs/core_catalog/bindings/db.lm2#L27093)

  * CAPI3REF: Статус подключения к базе данных * METHOD: sqlite3 * * ^Этот интерфейс используется для получения информации о состоянии выполнения * об одном [подключении к базе данных]. ^Первый argument * — это object подключения к базе данных, который будет запрошен. ^Второй argument * представляет собой integer константу, взятую из набора * [опций SQLITE_DBSTATUS], которая * определяет запрашиваемый parameter. Набор * [опций SQLITE_DBSTATUS], вероятно, * будет расширяться в будущих выпусках SQLite. * * ^Текущее значение запрошенного parameter записывается в *pCur *, а максимальное мгновенное значение записывается в *pHiwtr. ^ Если * resetFlg истинно, то максимальное мгновенное значение * сбрасывается до текущего значения. * * ^Программа sqlite3_db_status() возвращает SQLITE_OK в случае успеха и * ненулевой [error code] в случае неудачи. * * ^Подпрограмма sqlite3_db_status64(D,O,C,H,R) работает точно так же *, как и подпрограмма sqlite3_db_status(D,O,C,H,R), за исключением того, что parameter C и H * являются pointer на битовые integer 64 (type: sqlite3_int64) вместо * pointer на 32-битные integer, которые позволяют * возвращать большие значения состояния. Если значение статуса превышает 2,147,483,647 , то * sqlite3_db_status() усекает значение, тогда как sqlite3_db_status64() * возвращает полное значение. * * См. также: [sqlite3_status()] и [sqlite3_stmt_status()].

  **Форма вызова [`sqlite3_db_status`](../../docs/core_catalog/bindings/db.lm2#L27093):**

  ```lm2
  db\sql\sqlite3\db_status(input_arg1 input_op input_pCur input_pHiwtr input_resetFlg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:25734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-25734)

  Источник: [sqlite3.h:9120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9120) · [sqlite3.h:9151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9151)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3a057499e65c4bea).

  **По теме:** [DevDocs: sqlite3_db_status](https://devdocs.io/sqlite/c3ref/db_status) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_db_status](https://www.sqlite.org/c3ref/db_status.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\db_status64`](../../docs/core_catalog/bindings/db.lm2#L27140)

  **Форма вызова [`sqlite3_db_status64`](../../docs/core_catalog/bindings/db.lm2#L27140):**

  ```lm2
  db\sql\sqlite3\db_status64(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:25511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-25511)

  Источник: [sqlite3.h:9152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9152) · [sqlite3.c:25512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L25512)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_0c0ccfdab8d73ac1).

  **По теме:** [DevDocs: sqlite3_db_status64](https://devdocs.io/sqlite/c3ref/db_status) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_db_status64](https://www.sqlite.org/c3ref/db_status.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\enable_shared_cache`](../../docs/core_catalog/bindings/db.lm2#L24856)

  * CAPI3REF: включить или отключить общий пейджерный cache * * ^(Эта процедура включает или отключает совместное использование cache базы данных * и structure данных схемы между [соединением с базой данных | соединения] * с одной и той же базой данных. Совместное использование включено, если argument имеет значение true *, и отключено, если argument является ложным.)^ * * Этот интерфейс опускается, если SQLite скомпилирован с * [-DSQLITE_OMIT_SHARED_CACHE]. Параметр времени компиляции [-DSQLITE_OMIT_SHARED_CACHE] * рекомендуется, поскольку * [использование режима общего cache не рекомендуется]. * * ^Общий доступ к cache включается и отключается для всего процесса. * Это изменение по сравнению с SQLite [версия 3.5.0] ([dateof:3.5.0]). * . В предыдущих версиях SQLite * общий доступ включался или отключался для каждого thread отдельно. * * ^(Режим совместного использования cache, установленный этим интерфейсом, влияет на все последующие * вызовы [sqlite3_open()], [sqlite3_open_v2()],  и [sqlite3_open16()]. * Существующие подключения к базе данных продолжают использовать режим совместного использования *, который действовал на момент их открытия.)^ * * ^(Эта подпрограмма возвращает [SQLITE_OK], если общий cache был включен или отключен * успешно. В противном случае возвращается [error code].)^ * * ^По умолчанию общий cache отключен. Рекомендуется оставить * таким. Другими словами, не используйте эту процедуру. Этот интерфейс * по-прежнему предоставляется для исторической совместимости, но его использование * не рекомендуется. Любое использование общего cache не рекомендуется. Если необходимо использовать общий cache *, рекомендуется включать общий cache только для * отдельных подключений к базе данных с использованием интерфейса [sqlite3_open_v2()] * с flag [SQLITE_OPEN_SHAREDCACHE]. * * Примечание. Этот method отключен в MacOS X 10.7 и iOS версии 5.0 * и всегда возвращает SQLITE_MISUSE. В этих системах * режим общего cache должен быть включен для каждого подключения к базе данных через * [sqlite3_open_v2()] с помощью [SQLITE_OPEN_SHAREDCACHE]. * * Этот интерфейс является потокобезопасным на процессорах, где запись * 32-битного integer является atomic. * * См. также: [Режим общего cache SQLite]

  **Форма вызова [`sqlite3_enable_shared_cache`](../../docs/core_catalog/bindings/db.lm2#L24856):**

  ```lm2
  db\sql\sqlite3\enable_shared_cache(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:72826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-72826)

  Источник: [sqlite3.c:72819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L72819) · [sqlite3.h:7343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7343)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a5f8e0423f9f73ca).

  **По теме:** [DevDocs: sqlite3_enable_shared_cache](https://devdocs.io/sqlite/c3ref/enable_shared_cache) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_enable_shared_cache](https://www.sqlite.org/c3ref/enable_shared_cache.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\filename_database`](../../docs/core_catalog/bindings/db.lm2#L30205)

  * CAPI3REF: Перевод имен файлов * * Эти процедуры доступны для [VFS|пользовательских реализаций VFS] для * перевода имен файлов между основным файлом базы данных, файлом журнала * и файлом WAL. * * Если F — это имя файла базы данных sqlite, файла журнала или файла WAL,* передаваемого ядром SQLite в VFS, то sqlite3_filename_database(F) * возвращает имя соответствующего файла базы данных. * * Если F — имя файла базы данных sqlite, файла журнала или файла WAL *, передаваемого ядром SQLite в VFS, или если F — имя файла базы данных, * полученное из [sqlite3_db_filename()], то sqlite3_filename_journal(F) * возвращает имя соответствующего файла журнала отката. * * Если F — имя файла базы данных sqlite, файла журнала или файла WAL, * которое было передано ядром SQLite в VFS, или если F — имя файла базы данных, * полученное из [sqlite3_db_filename()], то * sqlite3_filename_wal(F) возвращает имя соответствующего * WAL файла. * * Во всем вышеперечисленном, если F не является именем базы данных, журнала или имени файла WAL *, переданного в VFS из ядра SQLite, и F не является * return value из [sqlite3_db_filename()], то результат * не определен и, вероятно, является нарушением доступа к memory.

  **Форма вызова [`sqlite3_filename_database`](../../docs/core_catalog/bindings/db.lm2#L30205):**

  ```lm2
  db\sql\sqlite3\filename_database(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:193352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193352)

  Источник: [sqlite3.h:4113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4113) · [sqlite3.h:4140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4140)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3105247726da05c6).

  **По теме:** [DevDocs: sqlite3_filename_database](https://devdocs.io/sqlite/c3ref/filename_database) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_filename_database](https://www.sqlite.org/c3ref/filename_database.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\filename_journal`](../../docs/core_catalog/bindings/db.lm2#L30210)

  **Форма вызова [`sqlite3_filename_journal`](../../docs/core_catalog/bindings/db.lm2#L30210):**

  ```lm2
  db\sql\sqlite3\filename_journal(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:193356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193356)

  Источник: [sqlite3.h:4141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4141)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_7a44ff40296cf362).

  **По теме:** [DevDocs: sqlite3_filename_journal](https://devdocs.io/sqlite/c3ref/filename_database) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_filename_journal](https://www.sqlite.org/c3ref/filename_database.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\filename_wal`](../../docs/core_catalog/bindings/db.lm2#L30215)

  **Форма вызова [`sqlite3_filename_wal`](../../docs/core_catalog/bindings/db.lm2#L30215):**

  ```lm2
  db\sql\sqlite3\filename_wal(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:193366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193366)

  Источник: [sqlite3.h:4142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4142)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_81d7b9ac367ec0c9).

  **По теме:** [DevDocs: sqlite3_filename_wal](https://devdocs.io/sqlite/c3ref/filename_database) · [Википедия: Упреждающая журнализация](https://ru.wikipedia.org/wiki/%D0%A3%D0%BF%D1%80%D0%B5%D0%B6%D0%B4%D0%B0%D1%8E%D1%89%D0%B0%D1%8F_%D0%B6%D1%83%D1%80%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_filename_wal](https://www.sqlite.org/c3ref/filename_database.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\free_filename`](../../docs/core_catalog/bindings/db.lm2#L30223)

  **Форма вызова [`sqlite3_free_filename`](../../docs/core_catalog/bindings/db.lm2#L30223):**

  ```lm2
  db\sql\sqlite3\free_filename(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:193279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193279)

  Источник: [sqlite3.h:4215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4215)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_1ec15449ce437cb1).

  **По теме:** [DevDocs: sqlite3_free_filename](https://devdocs.io/sqlite/c3ref/create_filename) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_free_filename](https://www.sqlite.org/c3ref/create_filename.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\hard_heap_limit64`](../../docs/core_catalog/bindings/db.lm2#L30257)

  * Установите жесткий предел размера heap для библиотеки. argument, равный нулю *, отключает ограничение жесткой heap. Отрицательный argument — это бездействующий argument, используемый * для получения return value, не затрагивая предел жесткой heap. * * return value — это значение предела жесткой heap непосредственно перед * вызовом этого интерфейса. * * Установка ограничения жесткой heap также активирует ограничение мягкой heap * и ограничивает предел мягкой heap, чтобы он не превышал * предел жесткой heap.

  **Форма вызова [`sqlite3_hard_heap_limit64`](../../docs/core_catalog/bindings/db.lm2#L30257):**

  ```lm2
  db\sql\sqlite3\hard_heap_limit64(input_N)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:31963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-31963)

  Источник: [sqlite3.c:31951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L31951) · [sqlite3.h:7484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7484)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_96addae727b9c47b).

  **По теме:** [DevDocs: sqlite3_hard_heap_limit64](https://devdocs.io/sqlite/c3ref/hard_heap_limit64) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_hard_heap_limit64](https://www.sqlite.org/c3ref/hard_heap_limit64.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\limit`](../../docs/core_catalog/bindings/db.lm2#L26978)

  * CAPI3REF: Ограничения времени выполнения * METHOD: sqlite3 * * ^(Этот интерфейс позволяет ограничивать размер различных конструкций * на основе соединения. Первый parameter — это * [соединение с базой данных], ограничение которого должно быть установлено или запрошено. Второй parameter — это одна из [категорий ограничений], которые определяют * class конструкций с ограничением по размеру. Третий parameter — это * новое ограничение для этого build.)^ * * ^Если новый предел является отрицательным числом, предел не изменяется. * ^(Для каждой категории пределов SQLITE_LIMIT_<i>NAME</i>  существует * [limits | жесткая верхняя граница] *, установленная во время компиляции макросом препроцессора C, называемым * [limits | SQLITE_MAX_<i>NAME</i>]. * (. "_LIMIT_" в названии меняется на "_MAX_".))^ * ^Попытки увеличить предел выше его жесткой верхней границы * выполняются без уведомления. усечено до жесткой верхней границы. * * ^Независимо от того, был ли изменен лимит, интерфейс * [sqlite3_limit()] возвращает предыдущее значение лимита. * ^Следовательно, чтобы найти текущее значение предела, не меняя его, * просто вызовите этот интерфейс с третьим parameter, установленным в -1. * * Ограничения времени выполнения предназначены для использования в приложениях, которые управляют * как собственной внутренней базой данных, так и базами данных, контролируемыми * ненадежными внешними источниками. Примером приложения может быть * веб-браузер, имеющий собственные базы данных для хранения истории и * отдельные базы данных, управляемые приложениями JavaScript, загруженными * из Интернета. Внутренним базам данных могут быть * установлены большие ограничения по умолчанию. Базам данных, управляемых внешними источниками, могут * быть установлены гораздо меньшие ограничения, предназначенные для предотвращения * атак типа «отказ в обслуживании». Разработчики также могут захотеть использовать интерфейс [sqlite3_set_authorizer()] * для дальнейшего управления ненадежными SQL. Размер базы данных, * созданной ненадежным сценарием, можно ограничить с помощью * [max_page_count] [PRAGMA]. * * Новые категории ограничения времени выполнения могут быть добавлены в будущих выпусках.

  **Форма вызова [`sqlite3_limit`](../../docs/core_catalog/bindings/db.lm2#L26978):**

  ```lm2
  db\sql\sqlite3\limit(input_arg1 input_id input_newVal)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:191407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-191407)

  Источник: [sqlite3.c:191397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L191397) · [sqlite3.h:4342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4342)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_55cb1f20c8f9f1e2).

  **По теме:** [DevDocs: sqlite3_limit](https://devdocs.io/sqlite/c3ref/limit) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_limit](https://www.sqlite.org/c3ref/limit.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\soft_heap_limit`](../../docs/core_catalog/bindings/db.lm2#L24843)

  * CAPI3REF: Устаревший интерфейс мягкого ограничения heap * устарел * * Это устаревшая версия интерфейса [sqlite3_soft_heap_limit64()] *. Эта процедура предусмотрена только для исторической совместимости*. Все новые приложения должны использовать интерфейс * [sqlite3_soft_heap_limit64()], а не этот.

  **Форма вызова [`sqlite3_soft_heap_limit`](../../docs/core_catalog/bindings/db.lm2#L24843):**

  ```lm2
  db\sql\sqlite3\soft_heap_limit(input_N)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:31946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-31946)

  Источник: [sqlite3.h:7486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7486) · [sqlite3.h:7495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7495)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_51f30e3e2f6cc9a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\soft_heap_limit64`](../../docs/core_catalog/bindings/db.lm2#L30266)

  * CAPI3REF: наложить ограничение на размер heap * * Эти интерфейсы накладывают ограничения на объем memory heap, которая будет * использоваться всеми соединениями с базой данных в рамках одного процесса. * * ^Интерфейс sqlite3_soft_heap_limit64() устанавливает и/или запрашивает * мягкий предел объема heap memory, который может быть выделен SQLite. * ^SQLite стремится поддерживать использование memory heap ниже предела мягкой heap, * уменьшая количество страниц, хранящихся в страничном cache * по мере того, как использование memory heap приближается к пределу. * ^Предел мягкой heap равен "soft", потому что даже несмотря на то, что SQLite стремится оставаться * ниже предела, он скорее превысит предел, чем создаст * ошибку [SQLITE_NOMEM]. Другими словами, мягкий предел heap* носит лишь рекомендательный характер. * * ^Интерфейс sqlite3_hard_heap_limit64(N) устанавливает жесткую верхнюю границу * N byte на объем выделяемой memory. ^Интерфейс * sqlite3_hard_heap_limit64(N) аналогичен * sqlite3_soft_heap_limit64(N), за исключением того, что memory allocation прекращается * при достижении предела жесткой heap. * * ^return value как из sqlite3_soft_heap_limit64(), так и из * sqlite3_hard_heap_limit64() — это размер * ограничения heap перед вызовом или отрицательное значение в случае * ошибки. ^Если argument N отрицательный *, предел heap не изменяется. Следовательно, текущий * размер ограничений heap можно определить, вызвав * sqlite3_soft_heap_limit64(-1)  или sqlite3_hard_heap_limit(-1). * * ^Установка пределов heap на ноль отключает механизм ограничения heap. * * ^Предел мягкой heap не может превышать предел жесткой heap. * ^Если ограничение жесткой heap включено и если sqlite3_soft_heap_limit(N) * вызывается со значением N, превышающим предел жесткой heap, * предел мягкой heap устанавливается равным значению ограничения жесткой heap. * ^Мягкое ограничение heap включается автоматически всякий раз, когда включено * жесткое ограничение heap. ^Когда вызывается sqlite3_hard_heap_limit64(N) и * предел мягкой heap находится за пределами диапазона 1..N, тогда предел мягкой heap * устанавливается равным N. ^Вызов sqlite3_soft_heap_limit64(0) , когда * включен предел жесткой heap, делает предел мягкой heap равным * пределу жесткой heap. * * Пределы memory allocation также можно настроить с помощью * [PRAGMA soft_heap_limit] and [PRAGMA hard_heap_limit]. * * ^(Ограничения heap не применяются в текущей реализации *, если выполняется одно или несколько из следующих условий: * * <ul> * <li>  Значение ограничения установлено в ноль. * <li> Учет memory отключается с помощью комбинации * [sqlite3_config]([SQLITE_CONFIG_MEMSTATUS],...) опция времени запуска и * опция времени компиляции [SQLITE_DEFAULT_MEMSTATUS] * <li> Альтернативная реализация страничного cache определяется с помощью * [sqlite3_config]([SQLITE_CONFIG_PCACHE2],...). * <li> cache страниц распределяется из собственного пула memory, предоставленного * [sqlite3_config]([SQLITE_CONFIG_PAGECACHE],...) , а не из heap *). </ul>)^ * * Обстоятельства, при которых SQLite будет применять ограничения heap, * могут измениться в будущих выпусках SQLite.

  **Форма вызова [`sqlite3_soft_heap_limit64`](../../docs/core_catalog/bindings/db.lm2#L30266):**

  ```lm2
  db\sql\sqlite3\soft_heap_limit64(input_N)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:31921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-31921)

  Источник: [sqlite3.c:31910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L31910) · [sqlite3.h:7419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7419)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_f5f0c1e1305103c7).

  **По теме:** [DevDocs: sqlite3_soft_heap_limit64](https://devdocs.io/sqlite/c3ref/hard_heap_limit64) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_soft_heap_limit64](https://www.sqlite.org/c3ref/hard_heap_limit64.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\uri_boolean`](../../docs/core_catalog/bindings/db.lm2#L28473)

  **Форма вызова [`sqlite3_uri_boolean`](../../docs/core_catalog/bindings/db.lm2#L28473):**

  ```lm2
  db\sql\sqlite3\uri_boolean(input_z input_zParam input_bDefault)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:193320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193320)

  Источник: [sqlite3.h:4109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4109)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_5900abc2d7735c9b).

  **По теме:** [DevDocs: sqlite3_uri_boolean](https://devdocs.io/sqlite/c3ref/uri_boolean) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_uri_boolean](https://www.sqlite.org/c3ref/uri_boolean.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\uri_int64`](../../docs/core_catalog/bindings/db.lm2#L28487)

  **Форма вызова [`sqlite3_uri_int64`](../../docs/core_catalog/bindings/db.lm2#L28487):**

  ```lm2
  db\sql\sqlite3\uri_int64(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:193329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193329)

  Источник: [sqlite3.h:4110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4110)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_fb2baf64b4c94840).

  **По теме:** [DevDocs: sqlite3_uri_int64](https://devdocs.io/sqlite/c3ref/uri_boolean) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_uri_int64](https://www.sqlite.org/c3ref/uri_boolean.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\uri_key`](../../docs/core_catalog/bindings/db.lm2#L28499)

  **Форма вызова [`sqlite3_uri_key`](../../docs/core_catalog/bindings/db.lm2#L28499):**

  ```lm2
  db\sql\sqlite3\uri_key(input_z input_N)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:193306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193306)

  Источник: [sqlite3.h:4111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4111)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_f8e6219babec8ef6).

  **По теме:** [DevDocs: sqlite3_uri_key](https://devdocs.io/sqlite/c3ref/uri_boolean) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_uri_key](https://www.sqlite.org/c3ref/uri_boolean.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)
