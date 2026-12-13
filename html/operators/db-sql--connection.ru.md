# Соединения и параметры

Соединения и параметры — библиотеки Apache APR-util, libpq и SQLite.

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\sql`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SQLite | [Справка](../../docs/core_catalog/bindings/base_sqlite3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L24937) | Встраиваемые SQL-базы, подготовленные запросы, транзакции и расширения. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L21527) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libpq | [Справка](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L22182) | Подключение к PostgreSQL, выполнение SQL-запросов и чтение результатов. |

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

- [`db\sql\PQclosePortal`](../../docs/core_catalog/bindings/db.lm2#L23003)

  PQclosePortal Закрыть ранее созданный портал.

  **Форма вызова [`PQclosePortal`](../../docs/core_catalog/bindings/db.lm2#L23003):**

  ```lm2
  db\sql\postgresql_libpq\PQclosePortal(input_conn input_portal)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это то же самое, что и PQclosePrepared, но для порталов.  Обратите внимание, что на данный момент libpq на самом деле не предоставляет клиенту порталы; но это можно использовать с порталом, созданным командой SQL DECLARE CURSOR .

  </details>

  **Реализация C:** [fe-exec.c:2556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2556)

  Источник: [fe-exec.c:2547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2547) · [libpq-fe.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-618) · [Адаптер LMX: db.lm2:22995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22995)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_a0999f2735e6cf5f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQclosePortal](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQconnectPoll`](../../docs/core_catalog/bindings/db.lm2#L24127)

  ---------------- PQconnectPoll

  **Форма вызова [`PQconnectPoll`](../../docs/core_catalog/bindings/db.lm2#L24127):**

  ```lm2
  db\sql\postgresql_libpq\PQconnectPoll(input_conn)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Опрос асинхронного соединения.

  Возвращает PostgresPollingStatusType.
  Прежде чем вызывать эту function, используйте select(2), чтобы определить, когда поступили данные.

  Вы должны вызвать PQfinish независимо от того, завершится неудачно или нет.

  Эта function и PQconnectStart предназначены для обеспечения возможности установления соединений без блокировки выполнения вашей программы при удаленном вводе-выводе. Однако есть ряд предостережений:

  o Если вы вызываете PQtrace, убедитесь, что object stream, в который вы отслеживаете, не блокируется.
  o Если вы не укажете адрес IP для удаленного хоста (т. е. вместо этого вы укажете имя хоста), то PQconnectStart заблокируется при getaddrinfo.  Все будет в порядке, если вы используете socket Unix (т. е. не указывая ни имени хоста, ни адреса хоста).
  o Если ваш сервер хочет использовать аутентификацию Kerberos, вы должны указать как имя хоста, так и адрес хоста, иначе эта function может заблокироваться при gethostname.

  ----------------

  </details>

  **Реализация C:** [fe-connect.c:2908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-2908)

  Источник: [fe-connect.c:2880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-2880) · [libpq-fe.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-328) · [Адаптер LMX: db.lm2:24121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24121)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_40aedac9b316bbf2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconnectPoll](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQconnectStart`](../../docs/core_catalog/bindings/db.lm2#L22521)

  Асинхронный (неблокирующий)

  **Форма вызова [`PQconnectStart`](../../docs/core_catalog/bindings/db.lm2#L22521):**

  ```lm2
  db\sql\postgresql_libpq\PQconnectStart(input_conninfo)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PQconnectStart

  Начинает установку соединения с серверной частью postgres через мастера почты, используя информацию о соединении в string.

  См. комментарий к PQconnectdb для определения format string.

  Возвращает PGconn*.  Если возвращается NULL, произошла ошибка malloc, и вам не следует пытаться продолжить это соединение.  Если field состояния возвращаемого соединения — CONNECTION_BAD, произошла ошибка. В этом случае вам следует вызвать PQfinish для получения результата (возможно, сначала проверив сообщение об ошибке).  В этом случае другие field structure могут оказаться недействительными.  Если field статуса отличается от CONNECTION_BAD, то этот этап пройден успешно — вызовите PQconnectPoll, используя select(2), чтобы узнать, когда это необходимо.

  См. PQconnectPoll для получения дополнительной информации.

  </details>

  **Реализация C:** [fe-connect.c:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-948)

  Источник: [fe-connect.c:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-928) · [libpq-fe.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-324) · [Адаптер LMX: db.lm2:22514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22514)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_eef84ccdc21c5c80).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconnectStart](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQconnectdb`](../../docs/core_catalog/bindings/db.lm2#L22528)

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

  Передайте строку подключения к PostgreSQL в аргументах или переменных окружения PG*. По умолчанию выбрана база postgres. Лицензия примера — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

  **Форма вызова [`PQconnectdb`](../../docs/core_catalog/bindings/db.lm2#L22528):**

  ```lm2
  db\sql\postgresql_libpq\PQconnectdb(input_conninfo)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PQconnectdb

  устанавливает соединение с серверной частью postgres через мастера почты, используя информацию о соединении в string.

  string conninfo представляет собой список разделенных пробелами

  опция = значение

  определения или URI (подробную информацию см. в документации). Значение может быть одним значением, не содержащим пробелов, или string в одинарных кавычках. Если в любом месте значения должна появиться одиночная кавычка, ее необходимо экранировать обратной косой чертой, например \'

  Возвращает PGconn*, который необходим для всех последующих вызовов libpq, или NULL, если memory allocation не удалось.
  Если field состояния возвращаемого соединения — CONNECTION_BAD, то некоторые field могут быть обнулены вместо допустимых значений.

  Вам следует вызвать PQfinish (если conn не NULL) независимо от того, был ли этот вызов успешным.

  </details>

  **Реализация C:** [fe-connect.c:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-820)

  Источник: [fe-connect.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-796) · [libpq-fe.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-330) · [Адаптер LMX: db.lm2:22514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22514)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_2ddfc3605fd1818d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconnectdb](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQconnectionNeedsPassword`](../../docs/core_catalog/bindings/db.lm2#L24436)

  **Форма вызова [`PQconnectionNeedsPassword`](../../docs/core_catalog/bindings/db.lm2#L24436):**

  ```lm2
  db\sql\postgresql_libpq\PQconnectionNeedsPassword(input_conn)
  ```

  **Реализация C:** [fe-connect.c:7697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7697)

  Источник: [libpq-fe.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-418) · [Адаптер LMX: db.lm2:24421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24421)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_c3a619e8250a7eeb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconnectionNeedsPassword](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQconnectionUsedGSSAPI`](../../docs/core_catalog/bindings/db.lm2#L24441)

  **Форма вызова [`PQconnectionUsedGSSAPI`](../../docs/core_catalog/bindings/db.lm2#L24441):**

  ```lm2
  db\sql\postgresql_libpq\PQconnectionUsedGSSAPI(input_conn)
  ```

  **Реализация C:** [fe-connect.c:7723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7723)

  Источник: [libpq-fe.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-420) · [Адаптер LMX: db.lm2:24421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24421)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_3567d8859dfc4107).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconnectionUsedGSSAPI](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQconnectionUsedPassword`](../../docs/core_catalog/bindings/db.lm2#L24446)

  **Форма вызова [`PQconnectionUsedPassword`](../../docs/core_catalog/bindings/db.lm2#L24446):**

  ```lm2
  db\sql\postgresql_libpq\PQconnectionUsedPassword(input_conn)
  ```

  **Реализация C:** [fe-connect.c:7712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7712)

  Источник: [libpq-fe.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-419) · [Адаптер LMX: db.lm2:24421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24421)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_fd90d2e5a36024f0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconnectionUsedPassword](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQdefaultSSLKeyPassHook_OpenSSL`](../../docs/core_catalog/bindings/db.lm2#L23733)

  Это обработчик по умолчанию, возвращающий пароль сертификата клиента из conn->sslpassword. Приложения могут установить его явно, если они хотят запретить openssl когда-либо запрашивать стандартный ввод.

  **Форма вызова [`PQdefaultSSLKeyPassHook_OpenSSL`](../../docs/core_catalog/bindings/db.lm2#L23733):**

  ```lm2
  db\sql\postgresql_libpq\PQdefaultSSLKeyPassHook_OpenSSL(input_buf input_size input_conn)
  ```

  **Реализация C — варианты исходников:** [fe-secure-openssl.c:1936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=ru#line-1936) · [fe-secure.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-497)

  Источник: [fe-secure-openssl.c:1930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=ru#line-1930) · [libpq-fe.h:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-831) · [Адаптер LMX: db.lm2:23722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23722)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_1848d80ca12651af).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQfinish`](../../docs/core_catalog/bindings/db.lm2#L24310)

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

  Передайте строку подключения к PostgreSQL в аргументах или переменных окружения PG*. По умолчанию выбрана база postgres. Лицензия примера — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

  **Форма вызова [`PQfinish`](../../docs/core_catalog/bindings/db.lm2#L24310):**

  ```lm2
  db\sql\postgresql_libpq\PQfinish(input_conn)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PQfinish: правильно закройте соединение с серверной частью. Также освобождается structure данных PGconn, поэтому ее нельзя использовать повторно после этого.

  </details>

  **Реализация C:** [fe-connect.c:5307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-5307)

  Источник: [fe-connect.c:5302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-5302) · [libpq-fe.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-342) · [Адаптер LMX: db.lm2:24305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24305)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_135fd64ce24116bc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfinish](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQinitOpenSSL`](../../docs/core_catalog/bindings/db.lm2#L22585)

  Более подробный способ сообщить libpq, нужно ли ему инициализировать OpenSSL.

  **Форма вызова [`PQinitOpenSSL`](../../docs/core_catalog/bindings/db.lm2#L22585):**

  ```lm2
  db\sql\postgresql_libpq\PQinitOpenSSL(input_do_ssl input_do_crypto)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Экспортированная function, позволяющая приложению сообщать нам, что OpenSSL уже инициализирован.  Поскольку OpenSSL 1.1.0 it больше не требуется для явной инициализации libssl и libcrypto, это не является операцией.  Эта function остается для обратной совместимости с API.

  </details>

  **Реализация C:** [fe-secure.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-129)

  Источник: [fe-secure.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-122) · [libpq-fe.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-437) · [Адаптер LMX: db.lm2:22579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22579)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_9a93daf5c6108986).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQinitOpenSSL](https://www.postgresql.org/docs/18/libpq-ssl.html#LIBPQ-SSL-INITIALIZE) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQreset`](../../docs/core_catalog/bindings/db.lm2#L24316)

  Синхронный (блокирующий)

  **Форма вызова [`PQreset`](../../docs/core_catalog/bindings/db.lm2#L24316):**

  ```lm2
  db\sql\postgresql_libpq\PQreset(input_conn)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PQreset: сбрасывает соединение с серверной частью, закрыв существующее соединение и создав новое.

  </details>

  **Реализация C:** [fe-connect.c:5321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-5321)

  Источник: [fe-connect.c:5316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-5316) · [libpq-fe.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-365) · [Адаптер LMX: db.lm2:24305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24305)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_2a5e68a16c1c201c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQreset](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQresetPoll`](../../docs/core_catalog/bindings/db.lm2#L24133)

  PQresetPoll: сбрасывает соединение с серверной частью, закрывает существующее соединение и создает новое.

  **Форма вызова [`PQresetPoll`](../../docs/core_catalog/bindings/db.lm2#L24133):**

  ```lm2
  db\sql\postgresql_libpq\PQresetPoll(input_conn)
  ```

  **Реализация C:** [fe-connect.c:5373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-5373)

  Источник: [fe-connect.c:5367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-5367) · [libpq-fe.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-363) · [Адаптер LMX: db.lm2:24121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24121)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_c1e3bbf5e177a551).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresetPoll](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQresetStart`](../../docs/core_catalog/bindings/db.lm2#L24208)

  Асинхронный (неблокирующий)

  **Форма вызова [`PQresetStart`](../../docs/core_catalog/bindings/db.lm2#L24208):**

  ```lm2
  db\sql\postgresql_libpq\PQresetStart(input_conn)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PQresetStart:
  сбрасывает соединение с серверной частью, закрывает существующее соединение и устанавливает новое. Возвращает 1 в случае успеха, 0 в случае неудачи.

  </details>

  **Реализация C:** [fe-connect.c:5354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-5354)

  Источник: [fe-connect.c:5347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-5347) · [libpq-fe.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-361) · [Адаптер LMX: db.lm2:24146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24146)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_fb6b9afa7f627f9e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresetStart](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsendClosePortal`](../../docs/core_catalog/bindings/db.lm2#L22983)

  PQsendClosePortal Отправьте команду закрытия портала, но не ждите ее завершения.

  **Результат:** 1 в случае успешной отправки 0 в случае ошибки (установлен conn->errorMessage)

  **Форма вызова [`PQsendClosePortal`](../../docs/core_catalog/bindings/db.lm2#L22983):**

  ```lm2
  db\sql\postgresql_libpq\PQsendClosePortal(input_conn input_portal)
  ```

  <a id="worked-capi_1574e6bb85dda079"></a>
  **Пример на LMX · `PQsendClosePortal`**

  Сверим ответ `PQsendClosePortal` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := db\sql\postgresql_libpq\PQsendClosePortal(conn portal)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [fe-exec.c:2586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2586)

  Источник: [fe-exec.c:2578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2578) · [libpq-fe.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-620) · [Адаптер LMX: db.lm2:22974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22974)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_1574e6bb85dda079).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendClosePortal](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetSSLKeyPassHook_OpenSSL`](../../docs/core_catalog/bindings/db.lm2#L22486)

  **Форма вызова [`PQsetSSLKeyPassHook_OpenSSL`](../../docs/core_catalog/bindings/db.lm2#L22486):**

  ```lm2
  db\sql\postgresql_libpq\PQsetSSLKeyPassHook_OpenSSL(input_hook)
  ```

  **Реализация C — варианты исходников:** [fe-secure-openssl.c:1960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=ru#line-1960) · [fe-secure.c:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-491)

  Источник: [libpq-fe.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-830) · [Адаптер LMX: db.lm2:22481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22481)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_841abab3e29dbefb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetSSLKeyPassHook_OpenSSL](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\dbd_close`](../../docs/core_catalog/bindings/db.lm2#L21738)

  apr_dbd_close: закрыть соединение с серверной частью.

  **Результат:** APR_SUCCESS для статуса успеха или ошибки.

  **Форма вызова [`apr_dbd_close`](../../docs/core_catalog/bindings/db.lm2#L21738):**

  ```lm2
  db\sql\apr_util\dbd_close(input_driver input_handle)
  ```

  **Реализация C:** [apr_dbd.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-276)

  Источник: [apr_dbd.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-159) · [Адаптер LMX: db.lm2:21729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21729) · [apr_dbd.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-165) · [Адаптер LMX: db.lm2:21729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21729)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_a0419a6ef21d4ade).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_open`](../../docs/core_catalog/bindings/db.lm2#L21872)

  apr_dbd_open: открыть соединение с серверной частью.

  **Результат:** APR_SUCCESS для успеха APR_EGENERAL, если драйвер существует, но соединение не удалось

  **Форма вызова [`apr_dbd_open`](../../docs/core_catalog/bindings/db.lm2#L21872):**

  ```lm2
  db\sql\apr_util\dbd_open(input_driver input_pool input_params input_handle)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: apr_dbd_open_ex

  </details>

  **Реализация C:** [apr_dbd.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-235)

  Источник: [apr_dbd.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-145) · [Адаптер LMX: db.lm2:21859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21859) · [apr_dbd.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-155) · [Адаптер LMX: db.lm2:21859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21859)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_1dc9920e6c348060).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_open_ex`](../../docs/core_catalog/bindings/db.lm2#L21854)

  apr_dbd_open_ex: открыть соединение с серверной частью.

  **Результат:** APR_SUCCESS для успеха APR_EGENERAL, если драйвер существует, но соединение не удалось

  **Форма вызова [`apr_dbd_open_ex`](../../docs/core_catalog/bindings/db.lm2#L21854):**

  ```lm2
  db\sql\apr_util\dbd_open_ex(input_driver input_pool input_params input_handle input_error)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PostgreSQL: параметры передаются непосредственно в function PQconnectdb() (более подробную информацию о синтаксисе см. в документации PostgreSQL). SQLite2: параметры разделяются на двоеточие: первая часть используется как имя файла, а вторая часть преобразуется в integer и используется как файловый режим. SQLite3: параметры передаются непосредственно в function sqlite3_open() как имя файла, который нужно открыть (более подробную информацию можно найти в документации по SQLite3).

  Oracle: параметры могут иметь ключи "user", "pass", "dbname"  и "server", за каждым из которых следует знак равенства и значение. Такие пары ключ/значение могут быть разделены пробелом, CR, LF, tab, точкой с запятой, вертикальной чертой или запятой. MySQL: параметры могут иметь ключи "host", "port", "user", "pass",
  "dbname", "sock", "flags" "fldsz", "group"  и "reconnect", за каждым из которых следует знак равенства и значение.

  Такие пары ключ/значение могут быть разделены пробелом, CR, LF, tab, точкой с запятой, вертикальной чертой или запятой. На данный момент "flags" может распознавать только CLIENT_FOUND_ROWS (подробности см. в руководстве MySQL). Значение, связанное с "fldsz", определяет максимальный объем memory (в byte) для каждого field в наборе результатов подготовленных операторов.

  По умолчанию это значение 1 MB. . Значение, связанное с "group", определяет, какую группу из файла конфигурации использовать (см. параметр MYSQL_READ_DEFAULT_GROUP function mysql_options() в руководстве MySQL). По умолчанию для параметра Reconnect установлено значение 1 (т. е. true).

  </details>

  **Реализация C:** [apr_dbd.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-213)

  Источник: [apr_dbd.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-108) · [Адаптер LMX: db.lm2:21839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21839) · [apr_dbd.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-140) · [Адаптер LMX: db.lm2:21839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21839)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_75d9368837832de1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\close`](../../docs/core_catalog/bindings/db.lm2#L29099)

  Закрытие соединения с базой данных

  **Форма вызова [`sqlite3_close`](../../docs/core_catalog/bindings/db.lm2#L29099):**

  ```lm2
  db\sql\sqlite3\close(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Closing A Database Connection

  The sqlite3_close() and sqlite3_close_v2() routines are destructors for the sqlite3 object. Calls to sqlite3_close() and sqlite3_close_v2() return `SQLITE_OK` if the sqlite3 object is successfully destroyed and all associated resources are deallocated.

  Ideally, applications should finalize (`sqlite3_finalize`) all prepared statements, close (`sqlite3_blob_close`) all BLOB handles, and finish (`sqlite3_backup_finish`) all `sqlite3_backup` objects associated with the sqlite3 object prior to attempting to close the object. If the database connection is associated with unfinalized prepared statements, BLOB handlers, and/or unfinished sqlite3_backup objects then sqlite3_close() will leave the database connection open and return `SQLITE_BUSY`.

  If sqlite3_close_v2() is called with unfinalized prepared statements, unclosed BLOB handlers, and/or unfinished sqlite3_backups, it returns `SQLITE_OK` regardless, but instead of deallocating the database connection immediately, it marks the database connection as an unusable "zombie" and makes arrangements to automatically deallocate the database connection after all prepared statements are finalized, all BLOB handles are closed, and all backups have finished.

  The sqlite3_close_v2() interface is intended for use with host languages that are garbage collected, and where the order in which destructors are called is arbitrary.

  If an sqlite3 object is destroyed while a transaction is open, the transaction is automatically rolled back.

  The C parameter to sqlite3_close(C) and sqlite3_close_v2(C) must be either a NULL pointer or an sqlite3 object pointer obtained from `sqlite3_open()`, `sqlite3_open16()`, or `sqlite3_open_v2()`, and not previously closed. Calling sqlite3_close() or sqlite3_close_v2() with a NULL pointer argument is a harmless no-op.

  Two variations on the public interface for closing a database
  * connection. The sqlite3_close() version returns SQLITE_BUSY and
  * leaves the connection open if there are unfinalized prepared
  * statements or unfinished sqlite3_backups.  The sqlite3_close_v2()
  * version forces the connection to become a zombie if there are
  * unclosed resources, and arranges for deallocation when the last
  * prepare statement or sqlite3_backup closes.

  </details>

  **Реализация C:** [sqlite3.c:189735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-189735)

  Источник: [sqlite3.c:189726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-189726) · [sqlite3.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-318) · [Адаптер LMX: db.lm2:29079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29079)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_cb59b44b1ad13b08).

  **По теме:** [DevDocs: sqlite3_close](https://devdocs.io/sqlite/c3ref/close) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_close](https://www.sqlite.org/c3ref/close.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\close_v2`](../../docs/core_catalog/bindings/db.lm2#L29105)

  **Форма вызова [`sqlite3_close_v2`](../../docs/core_catalog/bindings/db.lm2#L29105):**

  ```lm2
  db\sql\sqlite3\close_v2(input_arg1)
  ```

  **Реализация C:** [sqlite3.c:189736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-189736)

  Источник: [sqlite3.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-357) · [Адаптер LMX: db.lm2:29079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29079) · [sqlite3.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-262) · [Адаптер LMX: db.lm2:29079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29079)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_f934fefe31fd494d).

  **По теме:** [DevDocs: sqlite3_close_v2](https://devdocs.io/sqlite/c3ref/close) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_close_v2](https://www.sqlite.org/c3ref/close.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\open`](../../docs/core_catalog/bindings/db.lm2#L25224)

  Открытие нового подключения к базе данных

  **Форма вызова [`sqlite3_open`](../../docs/core_catalog/bindings/db.lm2#L25224):**

  ```lm2
  db\sql\sqlite3\open(input_filename input_ppDb)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Opening A New Database Connection

  These routines open an SQLite database file as specified by the filename argument. The filename argument is interpreted as UTF-8 for sqlite3_open() and sqlite3_open_v2() and as UTF-16 in the native byte order for sqlite3_open16(). A database connection handle is usually returned in *ppDb, even if an error occurs.

  The only exception is that if SQLite is unable to allocate memory to hold the sqlite3 object, a NULL will be written into *ppDb instead of a pointer to the sqlite3 object. If the database is opened (and/or created) successfully, then `SQLITE_OK` is returned. Otherwise an error code is returned.

  The `sqlite3_errmsg()` or `sqlite3_errmsg16()` routines can be used to obtain an English language description of the error following a failure of any of the sqlite3_open() routines.

  The default encoding will be UTF-8 for databases created using sqlite3_open() or sqlite3_open_v2(). The default encoding for databases created using sqlite3_open16() will be UTF-16 in the native byte order.

  Whether or not an error occurs when it is opened, resources associated with the database connection handle should be released by passing it to `sqlite3_close()` when it is no longer required.

  The sqlite3_open_v2() interface works like sqlite3_open() except that it accepts two additional parameters for additional control over the new database connection. The flags parameter to sqlite3_open_v2() must include, at a minimum, one of the following three flag combinations:

  #### `SQLITE_OPEN_READONLY`

  The database is opened in read-only mode. If the database does not already exist, an error is returned.

  #### `SQLITE_OPEN_READWRITE`

  The database is opened for reading and writing if possible, or reading only if the file is write protected by the operating system. In either case the database must already exist, otherwise an error is returned. For historical reasons, if opening in read-write mode fails due to OS-level permissions, an attempt is made to open it in read-only mode. `sqlite3_db_readonly()` can be used to determine whether the database is actually read-write.

  #### `SQLITE_OPEN_READWRITE` | `SQLITE_OPEN_CREATE`

  The database is opened for reading and writing, and is created if it does not already exist. This is the behavior that is always used for sqlite3_open() and sqlite3_open16().

  In addition to the required flags, the following optional flags are also supported:

  #### `SQLITE_OPEN_URI`

  The filename can be interpreted as a URI if this flag is set.

  #### `SQLITE_OPEN_MEMORY`

  The database will be opened as an in-memory database. The database is named by the "filename" argument for the purposes of cache-sharing, if shared cache mode is enabled, but the "filename" is otherwise ignored.

  #### `SQLITE_OPEN_NOMUTEX`

  The new database connection will use the "multi-thread" threading mode. This means that separate threads are allowed to use SQLite at the same time, as long as each thread is using a different database connection.

  #### `SQLITE_OPEN_FULLMUTEX`

  The new database connection will use the "serialized" threading mode. This means the multiple threads can safely attempt to use the same database connection at the same time. (Mutexes will block any actual concurrency, but in this mode there is no harm in trying.)

  #### `SQLITE_OPEN_SHAREDCACHE`

  The database is opened with shared cache enabled, overriding the default shared cache setting provided by `sqlite3_enable_shared_cache()`. The use of shared cache mode is discouraged and hence shared cache capabilities may be omitted from many builds of SQLite. In such cases, this option is a no-op.

  #### `SQLITE_OPEN_PRIVATECACHE`

  The database is opened with shared cache disabled, overriding the default shared cache setting provided by `sqlite3_enable_shared_cache()`.

  #### `SQLITE_OPEN_EXRESCODE`

  The database connection comes up in "extended result code mode". In other words, the database behaves as if sqlite3_extended_result_codes(db,1) were called on the database connection as soon as the connection is created. In addition to setting the extended result code mode, this flag also causes `sqlite3_open_v2()` to return an extended result code.

  #### `SQLITE_OPEN_NOFOLLOW`

  The database filename is not allowed to contain a symbolic link

  If the 3rd parameter to sqlite3_open_v2() is not one of the required combinations shown above optionally combined with other SQLITE_OPEN_* bits (`SQLITE_OPEN_READONLY`) then the behavior is undefined. Historic versions of SQLite have silently ignored surplus bits in the flags parameter to sqlite3_open_v2(), however that behavior might not be carried through into future versions of SQLite and so applications should not rely upon it. Note in particular that the SQLITE_OPEN_EXCLUSIVE flag is a no-op for sqlite3_open_v2().

  The SQLITE_OPEN_EXCLUSIVE does *not* cause the open to fail if the database already exists. The SQLITE_OPEN_EXCLUSIVE flag is intended for use by the VFS interface (`sqlite3_vfs`) only, and not by sqlite3_open_v2().

  The fourth parameter to sqlite3_open_v2() is the name of the `sqlite3_vfs` object that defines the operating system interface that the new database connection should use. If the fourth parameter is a NULL pointer then the default `sqlite3_vfs` object is used.

  If the filename is ":memory:", then a private, temporary in-memory database is created for the connection. This in-memory database will vanish when the database connection is closed. Future versions of SQLite might make use of additional special filenames that begin with the ":" character. It is recommended that when a database filename actually does begin with a ":" character you should prefix the filename with a pathname such as "./" to avoid ambiguity.

  If the filename is an empty string, then a private, temporary on-disk database will be created. This private database will be automatically deleted as soon as the database connection is closed.

  #### URI Filenames

  If URI filename interpretation is enabled, and the filename argument begins with "file:", then the filename is interpreted as a URI. URI filename interpretation is enabled if the `SQLITE_OPEN_URI` flag is set in the third argument to sqlite3_open_v2(), or if it has been enabled globally using the `SQLITE_CONFIG_URI` option with the `sqlite3_config()` method or by the `SQLITE_USE_URI` compile-time option. URI filename interpretation is turned off by default, but future releases of SQLite might enable URI filename interpretation by default. See "URI filenames" for additional information.

  URI filenames are parsed according to RFC 3986. If the URI contains an authority, then it must be either an empty string or the string "localhost". If the authority is not an empty string or "localhost", an error is returned to the caller. The fragment component of a URI, if present, is ignored.

  SQLite uses the path component of the URI as the name of the disk file which contains the database. If the path begins with a '/' character, then it is interpreted as an absolute path. If the path does not begin with a '/' (meaning that the authority section is omitted from the URI) then the path is interpreted as a relative path. On windows, the first component of an absolute path is a drive specification (e.g. "C:").

  The query component of a URI may contain parameters that are interpreted either by SQLite itself, or by a custom VFS implementation (`VFS`). SQLite and its built-in VFSes interpret the following query parameters:

  -  vfs : The "vfs" parameter may be used to specify the name of a VFS object that provides the operating system interface that should be used to access the database file on disk. If this option is set to an empty string the default VFS object is used. Specifying an unknown VFS is an error. If sqlite3_open_v2() is used and the vfs option is present, then the VFS specified by the option takes precedence over the value passed as the fourth parameter to sqlite3_open_v2().

  -  mode : The mode parameter may be set to either "ro", "rw", "rwc", or "memory". Attempting to set it to any other value is an error. If "ro" is specified, then the database is opened for read-only access, just as if the `SQLITE_OPEN_READONLY` flag had been set in the third argument to sqlite3_open_v2(). If the mode option is set to "rw", then the database is opened for read-write (but not create) access, as if SQLITE_OPEN_READWRITE (but not SQLITE_OPEN_CREATE) had been set. Value "rwc" is equivalent to setting both SQLITE_OPEN_READWRITE and SQLITE_OPEN_CREATE. If the mode option is set to "memory" then a pure in-memory database that never reads or writes from disk is used. It is an error to specify a value for the mode parameter that is less restrictive than that specified by the flags passed in the third parameter to sqlite3_open_v2().

  -  cache : The cache parameter may be set to either "shared" or "private". Setting it to "shared" is equivalent to setting the SQLITE_OPEN_SHAREDCACHE bit in the flags argument passed to sqlite3_open_v2(). Setting the cache parameter to "private" is equivalent to setting the SQLITE_OPEN_PRIVATECACHE bit. If sqlite3_open_v2() is used and the "cache" parameter is present in a URI filename, its value overrides any behavior requested by setting SQLITE_OPEN_PRIVATECACHE or SQLITE_OPEN_SHAREDCACHE flag.

  -  psow : The psow parameter indicates whether or not the powersafe overwrite property does or does not apply to the storage media on which the database file resides.

  -  nolock : The nolock parameter is a boolean query parameter which if set disables file locking in rollback journal modes. This is useful for accessing a database on a filesystem that does not support locking. Caution: Database corruption might result if two or more processes write to the same database and any one of those processes uses nolock=1.

  -  immutable : The immutable parameter is a boolean query parameter that indicates that the database file is stored on read-only media. When immutable is set, SQLite assumes that the database file cannot be changed, even by a process with higher privilege, and so the database is opened read-only and all locking and change detection is disabled. Caution: Setting the immutable property on a database file that does in fact change can result in incorrect query results and/or `SQLITE_CORRUPT` errors.

  See also: `SQLITE_IOCAP_IMMUTABLE`.

  Specifying an unknown parameter in the query component of a URI is not an error. Future versions of SQLite might understand additional query parameters. See "query parameters with special meaning to SQLite" for additional information.

  #### URI filename examples

  <table border="1" align=center cellpadding=5> <tr><th> URI filenames <th> Results <tr><td> file:data.db <td> Open the file "data.db" in the current directory. <tr><td> file:/home/fred/data.db file:///home/fred/data.db file://localhost/home/fred/data.db <td> Open the database file "/home/fred/data.db". <tr><td> file://darkstar/home/fred/data.db <td> An error. "darkstar" is not a recognized authority. <tr><td style="white-space:nowrap"> file:///C:/Documents%20and%20Settings/fred/Desktop/data.db <td> Windows only: Open the file "data.db" on fred's desktop on drive C:. Note that the %20 escaping in this example is not strictly necessary - space characters can be used literally in URI filenames. <tr><td> file:data.db?mode=ro&cache=private <td> Open file "data.db" in the current directory for read-only access. Regardless of whether or not shared-cache mode is enabled by default, use a private cache. <tr><td> file:/home/fred/data.db?vfs=unix-dotfile <td> Open file "/home/fred/data.db". Use the special VFS "unix-dotfile" that uses dot-files in place of posix advisory locking. <tr><td> file:data.db?mode=readonly <td> An error. "readonly" is not a valid option for the "mode" parameter. Use "ro" instead: "file:data.db?mode=ro". </table>

  URI hexadecimal escape sequences (%HH) are supported within the path and query components of a URI. A hexadecimal escape sequence consists of a percent sign - "%" - followed by exactly two hexadecimal digits specifying an octet value. Before the path or query components of a URI filename are interpreted, they are encoded using UTF-8 and all hexadecimal escape sequences replaced by a single byte containing the corresponding octet. If this process generates an invalid UTF-8 encoding, the results are undefined.

  Note to Windows users: The encoding used for the filename argument of sqlite3_open() and sqlite3_open_v2() must be UTF-8, not whatever codepage is currently defined. Filenames containing international characters must be converted to UTF-8 prior to passing them into sqlite3_open() or sqlite3_open_v2().

  Note to Windows Runtime users: The temporary directory must be set prior to calling sqlite3_open() or sqlite3_open_v2(). Otherwise, various features that require the use of temporary files may fail.

  See also: `sqlite3_temp_directory`

  Open a new database handle.

  </details>

  **Реализация C:** [sqlite3.c:192104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192104)

  Источник: [sqlite3.c:192101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192101) · [sqlite3.h:3750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-3750) · [Адаптер LMX: db.lm2:25212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25212)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_b1344ff538ee4437).

  **По теме:** [DevDocs: sqlite3_open](https://devdocs.io/sqlite/c3ref/open) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_open](https://www.sqlite.org/c3ref/open.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\open16`](../../docs/core_catalog/bindings/db.lm2#L25266)

  * Откройте новый handle базы данных.

  **Форма вызова [`sqlite3_open16`](../../docs/core_catalog/bindings/db.lm2#L25266):**

  ```lm2
  db\sql\sqlite3\open16(input_filename input_ppDb)
  ```

  **Реализация C:** [sqlite3.c:192124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192124)

  Источник: [sqlite3.c:192121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192121) · [sqlite3.h:4032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4032) · [Адаптер LMX: db.lm2:25258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25258)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_f3f4e2577c4c258b).

  **По теме:** [DevDocs: sqlite3_open16](https://devdocs.io/sqlite/c3ref/open) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_open16](https://www.sqlite.org/c3ref/open.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\open_v2`](../../docs/core_catalog/bindings/db.lm2#L25240)

  **Форма вызова [`sqlite3_open_v2`](../../docs/core_catalog/bindings/db.lm2#L25240):**

  ```lm2
  db\sql\sqlite3\open_v2(input_filename input_ppDb input_flags input_zVfs)
  ```

  **Реализация C:** [sqlite3.c:192111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192111)

  Источник: [sqlite3.h:4036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4036) · [Адаптер LMX: db.lm2:25229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25229) · [sqlite3.c:4358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-4358)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_bfa0ea99e1c243fe).

  **По теме:** [DevDocs: sqlite3_open_v2](https://devdocs.io/sqlite/c3ref/open) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_open_v2](https://www.sqlite.org/c3ref/open.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

### Параметры соединения и доступа

| Аргументы | Назначение и использование |
| --- | --- |
| `conn` | Открытое соединение с базой данных, в котором выполняется операция. |
| `conninfo`, `connOptions`, `flags` | Путь SQLite либо параметры подключения libpq/APR. flags и zVfs выбирают режим/VFS SQLite; ppDb получает открытое соединение. |
| `ms`, `varargs`, `encoding`, `op`, `N` | Таймаут, кодировка, код настройки или конкретная база/файл. Для ожидания сокета forRead/forWrite выбирают события, end_time задаёт срок. |
| `arg1`, `arg2`, `arg3` | В sqlite3_close arg1 — соединение, в sqlite3_busy_timeout — соединение и миллисекунды (arg1, ms). У db_config arg1 — соединение, далее op выбирает смысл следующих аргументов. |

- [`db\sql\PQclientEncoding`](../../docs/core_catalog/bindings/db.lm2#L24431)

  **Форма вызова [`PQclientEncoding`](../../docs/core_catalog/bindings/db.lm2#L24431):**

  ```lm2
  db\sql\postgresql_libpq\PQclientEncoding(input_conn)
  ```

  **Реализация C:** [fe-connect.c:7734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7734)

  Источник: [libpq-fe.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-421) · [Адаптер LMX: db.lm2:24421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24421)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_8dde6bdd53981b7c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQclientEncoding](https://www.postgresql.org/docs/18/libpq-control.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQconninfo`](../../docs/core_catalog/bindings/db.lm2#L24301)

  вернуть параметры подключения, используемые при реальном соединении

  **Форма вызова [`PQconninfo`](../../docs/core_catalog/bindings/db.lm2#L24301):**

  ```lm2
  db\sql\postgresql_libpq\PQconninfo(input_conn)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вернуть параметры подключения, используемые для подключения

  </details>

  **Реализация C:** [fe-connect.c:7421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7421)

  Источник: [fe-connect.c:7417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7417) · [libpq-fe.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-351) · [Адаптер LMX: db.lm2:24295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24295)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_6cf3398d17f83664).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconninfo](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQconninfoFree`](../../docs/core_catalog/bindings/db.lm2#L24358)

  освободить structure данных, возвращаемую PQconndefaults() или PQconninfoParse()

  **Форма вызова [`PQconninfoFree`](../../docs/core_catalog/bindings/db.lm2#L24358):**

  ```lm2
  db\sql\postgresql_libpq\PQconninfoFree(input_connOptions)
  ```

  **Реализация C:** [fe-connect.c:7465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7465)

  Источник: [libpq-fe.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-354) · [Адаптер LMX: db.lm2:24353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24353) · [libpq-fe.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-355) · [Адаптер LMX: db.lm2:24353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24353)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_52121c86e83cf04b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconninfoFree](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQconninfoParse`](../../docs/core_catalog/bindings/db.lm2#L22693)

  проанализировать параметры подключения так же, как PQconnectdb

  **Форма вызова [`PQconninfoParse`](../../docs/core_catalog/bindings/db.lm2#L22693):**

  ```lm2
  db\sql\postgresql_libpq\PQconninfoParse(input_conninfo input_errmsg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PQconninfoParse

  Разберите string, например, PQconnectdb(), и верните результирующий array параметров подключения.  NULL возвращается в случае сбоя.
  Результат содержит только параметры, указанные непосредственно в string, а не возможные значения по умолчанию.

  Если errmsg не NULL, *errmsg устанавливается в NULL в случае успеха или в string malloc в случае неудачи (используйте PQfreemem, чтобы освободить ее).  В условиях нехватки memory как *errmsg, так и результат может быть NULL.

  примечание: возвращаемый array распределяется динамически и должен быть освобожден, когда он больше не нужен, с помощью PQconninfoFree().

  </details>

  **Реализация C:** [fe-connect.c:6181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-6181)

  Источник: [fe-connect.c:6165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-6165) · [libpq-fe.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-348) · [Адаптер LMX: db.lm2:22684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22684)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_40dd27759e00f603).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconninfoParse](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

  <a id="scenario-more_data_libpq_conninfo"></a>
  **Проверить параметры PostgreSQL без соединения**

  Разберём строку параметров PostgreSQL без подключения к серверу. PQconninfoParse выдаёт массив именованных параметров, завершающийся элементом с пустым keyword.

  ```lm3
  include: "../bindings/db.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/postgresql_postgresql_libpq.lm2"

  LibpqConninfo:
      return: int
      run:
          @char: error := 0
          @db\sql\postgresql_libpq\PQconninfoOption: options := db\sql\PQconninfoParse("host=localhost dbname=example user=reader", @error)
          int:
              databaseFound := 0
              userFound := 0
          Standard\assert(options != 0 && error = 0)
          @db\sql\postgresql_libpq\PQconninfoOption: option := options
          while: option\keyword != 0
              if: Standard\strcmp(option\keyword, "dbname") = 0
                  databaseFound := option\val != 0 && Standard\strcmp(option\val, "example") = 0
              if: Standard\strcmp(option\keyword, "user") = 0
                  userFound := option\val != 0 && Standard\strcmp(option\val, "reader") = 0
              option := LibpqNative\nextOption(option)
          Standard\assert(databaseFound && userFound)
          db\sql\PQconninfoFree(options)
          options := db\sql\PQconninfoParse("unknown_example_option=1", @error)
          Standard\assert(options = 0 && error != 0)
          db\sql\PQfreemem(error)
          Standard\puts("PostgreSQL settings: database example, user reader; invalid option rejected")
          return: 0
  ```

  Проверим имя базы example и пользователя reader. Неизвестный параметр отвергается; строка ошибки и массив параметров освобождаются разными функциями libpq.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_libpq_conninfo.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_libpq_conninfo.lm3&lang=ru&ref=main#line-1)

- [`db\sql\PQisBusy`](../../docs/core_catalog/bindings/db.lm2#L24190)

  Подпрограммы для управления асинхронным запросом

  **Форма вызова [`PQisBusy`](../../docs/core_catalog/bindings/db.lm2#L24190):**

  ```lm2
  db\sql\postgresql_libpq\PQisBusy(input_conn)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PQisBusy Возвращает true, если PQgetResult блокирует ожидание ввода.

  </details>

  **Реализация C:** [fe-exec.c:2048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2048)

  Источник: [fe-exec.c:2042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2042) · [libpq-fe.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-532) · [Адаптер LMX: db.lm2:24146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24146)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_eb9f0e6c4b851751).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQisBusy](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQoptions`](../../docs/core_catalog/bindings/db.lm2#L24505)

  **Форма вызова [`PQoptions`](../../docs/core_catalog/bindings/db.lm2#L24505):**

  ```lm2
  db\sql\postgresql_libpq\PQoptions(input_conn)
  ```

  **Реализация C:** [fe-connect.c:7573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7573)

  Источник: [libpq-fe.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-406) · [Адаптер LMX: db.lm2:24479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24479)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_659cd3481e2a06ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQoptions](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetClientEncoding`](../../docs/core_catalog/bindings/db.lm2#L22946)

  **Форма вызова [`PQsetClientEncoding`](../../docs/core_catalog/bindings/db.lm2#L22946):**

  ```lm2
  db\sql\postgresql_libpq\PQsetClientEncoding(input_conn input_encoding)
  ```

  **Реализация C:** [fe-connect.c:7742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7742)

  Источник: [libpq-fe.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-422) · [Адаптер LMX: db.lm2:22939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22939)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_c0ec5f7560a1f09c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetClientEncoding](https://www.postgresql.org/docs/18/libpq-control.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsslAttribute`](../../docs/core_catalog/bindings/db.lm2#L22935)

  **Форма вызова [`PQsslAttribute`](../../docs/core_catalog/bindings/db.lm2#L22935):**

  ```lm2
  db\sql\postgresql_libpq\PQsslAttribute(input_conn input_attribute_name)
  ```

  **Реализация C — варианты исходников:** [fe-secure-openssl.c:1703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=ru#line-1703) · [fe-secure.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-464)

  Источник: [libpq-fe.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-427) · [Адаптер LMX: db.lm2:22928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22928)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_e13bce1f165db1d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsslAttribute](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsslAttributeNames`](../../docs/core_catalog/bindings/db.lm2#L24142)

  **Форма вызова [`PQsslAttributeNames`](../../docs/core_catalog/bindings/db.lm2#L24142):**

  ```lm2
  db\sql\postgresql_libpq\PQsslAttributeNames(input_conn)
  ```

  **Реализация C — варианты исходников:** [fe-secure-openssl.c:1676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=ru#line-1676) · [fe-secure.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-470)

  Источник: [libpq-fe.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-428) · [Адаптер LMX: db.lm2:24137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24137)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_168a90da81afb603).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsslAttributeNames](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsslInUse`](../../docs/core_catalog/bindings/db.lm2#L24233)

  SSL информационные function

  **Форма вызова [`PQsslInUse`](../../docs/core_catalog/bindings/db.lm2#L24233):**

  ```lm2
  db\sql\postgresql_libpq\PQsslInUse(input_conn)
  ```

  **Реализация C:** [fe-secure.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-103)

  Источник: [libpq-fe.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-424) · [Адаптер LMX: db.lm2:24146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24146) · [libpq-fe.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-425) · [Адаптер LMX: db.lm2:24146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24146)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_6437f8275ec19391).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsslInUse](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsslStruct`](../../docs/core_catalog/bindings/db.lm2#L23099)

  **Форма вызова [`PQsslStruct`](../../docs/core_catalog/bindings/db.lm2#L23099):**

  ```lm2
  db\sql\postgresql_libpq\PQsslStruct(input_conn input_struct_name)
  ```

  **Реализация C — варианты исходников:** [fe-secure-openssl.c:1666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=ru#line-1666) · [fe-secure.c:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-458)

  Источник: [libpq-fe.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-426) · [Адаптер LMX: db.lm2:23092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23092)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_ebbc602c948bdeef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsslStruct](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\busy_handler`](../../docs/core_catalog/bindings/db.lm2#L27734)

  зарегистрировать callback для обработки ошибок SQLITE_BUSY

  **Форма вызова [`sqlite3_busy_handler`](../../docs/core_catalog/bindings/db.lm2#L27734):**

  ```lm2
  db\sql\sqlite3\busy_handler(input_arg1 input_arg2 input_arg3)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Register A Callback To Handle SQLITE_BUSY Errors

  The sqlite3_busy_handler(D,X,P) routine sets a callback function X that might be invoked with argument P whenever an attempt is made to access a database table associated with database connection D when another thread or process has the table locked. The sqlite3_busy_handler() interface is used to implement `sqlite3_busy_timeout()` and PRAGMA busy_timeout.

  If the busy callback is NULL, then `SQLITE_BUSY` is returned immediately upon encountering the lock. If the busy callback is not NULL, then the callback might be invoked with two arguments.

  The first argument to the busy handler is a copy of the void* pointer which is the third argument to sqlite3_busy_handler(). The second argument to the busy handler callback is the number of times that the busy handler has been invoked previously for the same locking event. If the busy callback returns 0, then no additional attempts are made to access the database and `SQLITE_BUSY` is returned to the application. If the callback returns non-zero, then another attempt is made to access the database and the cycle repeats.

  The presence of a busy handler does not guarantee that it will be invoked when there is lock contention. If SQLite determines that invoking the busy handler could result in a deadlock, it will go ahead and return `SQLITE_BUSY` to the application instead of invoking the busy handler. Consider a scenario where one process is holding a read lock that it is trying to promote to a reserved lock and a second process is holding a reserved lock that it is trying to promote to an exclusive lock.

  The first process cannot proceed because it is blocked by the second and the second process cannot proceed because it is blocked by the first. If both processes invoke the busy handlers, neither will make any progress. Therefore, SQLite returns `SQLITE_BUSY` for the first process, hoping that this will induce the first process to release its read lock and allow the second process to proceed.

  The default busy callback is NULL.

  There can only be a single busy handler defined for each database connection. Setting a new busy handler clears any previously set handler. Note that calling `sqlite3_busy_timeout()` or evaluating PRAGMA busy_timeout=N will change the busy handler and thus clear any previously set busy handler.

  The busy callback should not take any actions which modify the database connection that invoked the busy handler. In other words, the busy handler is not reentrant. Any such actions result in undefined behavior.

  A busy handler must not close the database connection or prepared statement that invoked the busy handler.

  This routine sets the busy callback for an Sqlite database to the
  * given callback function with the given argument.

  </details>

  **Реализация C:** [sqlite3.c:190170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190170)

  Источник: [sqlite3.c:190166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190166) · [sqlite3.h:3009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-3009) · [Адаптер LMX: db.lm2:27721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27721)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_fe74d2bb7cd96f4d).

  **По теме:** [DevDocs: sqlite3_busy_handler](https://devdocs.io/sqlite/c3ref/busy_handler) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_busy_handler](https://www.sqlite.org/c3ref/busy_handler.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\busy_timeout`](../../docs/core_catalog/bindings/db.lm2#L27123)

  Установить timeout занятости

  **Форма вызова [`sqlite3_busy_timeout`](../../docs/core_catalog/bindings/db.lm2#L27123):**

  ```lm2
  db\sql\sqlite3\busy_timeout(input_arg1 input_ms)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Set A Busy Timeout

  This routine sets a busy handler (`sqlite3_busy_handler`) that sleeps for a specified amount of time when a table is locked. The handler will sleep multiple times until at least "ms" milliseconds of sleeping have accumulated. After at least "ms" milliseconds of sleeping, the handler returns 0 which causes `sqlite3_step()` to return `SQLITE_BUSY`.

  Calling this routine with an argument less than or equal to zero turns off all busy handlers.

  There can only be a single busy handler for a particular database connection at any given moment. If another busy handler was defined (using `sqlite3_busy_handler()`) prior to calling this routine, that other busy handler is cleared.

  See also: PRAGMA busy_timeout

  This routine installs a default busy handler that waits for the
  * specified number of milliseconds before returning 0.

  </details>

  **Реализация C:** [sqlite3.c:190227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190227)

  Источник: [sqlite3.c:190223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190223) · [sqlite3.h:3070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-3070) · [Адаптер LMX: db.lm2:27111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27111)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_38df05db6916d7dd).

  **По теме:** [DevDocs: sqlite3_busy_timeout](https://devdocs.io/sqlite/c3ref/busy_timeout) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_busy_timeout](https://www.sqlite.org/c3ref/busy_timeout.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\compileoption_get`](../../docs/core_catalog/bindings/db.lm2#L25058)

  * Возвращает N-ю string параметра времени компиляции. Если N выходит за пределы диапазона, * верните pointer NULL.

  **Форма вызова [`sqlite3_compileoption_get`](../../docs/core_catalog/bindings/db.lm2#L25058):**

  ```lm2
  db\sql\sqlite3\compileoption_get(input_N)
  ```

  <a id="worked-capi_5ef40bfcfae99a6b"></a>
  **Пример на LMX · `sqlite3_compileoption_get`**

  Сохраним адрес, возвращённый `compileoption_get`, и проверим его перед обращением к данным.

  ```lm2
  const: @char: address := db\sql\sqlite3\compileoption_get(N)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [sqlite3.c:193615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193615)

  Источник: [sqlite3.c:193611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193611) · [sqlite3.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-217) · [Адаптер LMX: db.lm2:25052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25052)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_5ef40bfcfae99a6b).

  **По теме:** [DevDocs: sqlite3_compileoption_get](https://devdocs.io/sqlite/c3ref/compileoption_get) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_compileoption_get](https://www.sqlite.org/c3ref/compileoption_get.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\compileoption_used`](../../docs/core_catalog/bindings/db.lm2#L25013)

  Диагностика параметров компиляции библиотеки времени выполнения

  **Форма вызова [`sqlite3_compileoption_used`](../../docs/core_catalog/bindings/db.lm2#L25013):**

  ```lm2
  db\sql\sqlite3\compileoption_used(input_zOptName)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Run-Time Library Compilation Options Diagnostics

  The sqlite3_compileoption_used() function returns 0 or 1 indicating whether the specified option was defined at compile time. The SQLITE_ prefix may be omitted from the option name passed to sqlite3_compileoption_used().

  The sqlite3_compileoption_get() function allows iterating over the list of options that were defined at compile time by returning the N-th compile time option string. If N is out of range, sqlite3_compileoption_get() returns a NULL pointer. The SQLITE_ prefix is omitted from any strings returned by sqlite3_compileoption_get().

  Support for the diagnostic functions sqlite3_compileoption_used() and sqlite3_compileoption_get() may be omitted by specifying the `SQLITE_OMIT_COMPILEOPTION_DIAGS` option at compile time.

  See also: SQL functions sqlite_compileoption_used() and sqlite_compileoption_get() and the compile_options pragma.

  Given the name of a compile-time option, return true if that option
  * was used and false if not.
  *
  * The name can optionally begin with "SQLITE_" but the "SQLITE_" prefix
  * is not required for a match.

  </details>

  **Реализация C:** [sqlite3.c:193582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193582)

  Источник: [sqlite3.c:193575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193575) · [sqlite3.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-193) · [Адаптер LMX: db.lm2:25004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25004)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_741f8af29f4db37b).

  **По теме:** [DevDocs: sqlite3_compileoption_used](https://devdocs.io/sqlite/c3ref/compileoption_get) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_compileoption_used](https://www.sqlite.org/c3ref/compileoption_get.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\config`](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_ef68998fd2592423)

  Настройка библиотеки SQLite

  **Форма вызова `sqlite3_config`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Configuring The SQLite Library

  The sqlite3_config() interface is used to make global configuration changes to SQLite in order to tune SQLite to the specific needs of the application. The default configuration is recommended for most applications and so this routine is usually not necessary. It is provided to support rare applications with unusual needs.

  The sqlite3_config() interface is not threadsafe. The application must ensure that no other SQLite interfaces are invoked by other threads while sqlite3_config() is running.

  The first argument to sqlite3_config() is an integer configuration option that determines what property of SQLite is to be configured. Subsequent arguments vary depending on the configuration option in the first argument.

  For most configuration options, the sqlite3_config() interface may only be invoked prior to library initialization using `sqlite3_initialize()` or after shutdown by `sqlite3_shutdown()`. The exceptional configuration options that may be invoked at any time are called "anytime configuration options". If sqlite3_config() is called after `sqlite3_initialize()` and before `sqlite3_shutdown()` with a first argument that is not an anytime configuration option, then the sqlite3_config() call will return SQLITE_MISUSE. Note, however, that sqlite3_config() can be called as part of the implementation of an application-defined `sqlite3_os_init()`.

  When a configuration option is set, sqlite3_config() returns `SQLITE_OK`. If the option is unknown or SQLite is unable to set the option then this routine returns a non-zero error code.

  </details>

  **Реализация C:** [sqlite3.c:188794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-188794)

  Источник: [sqlite3.h:1694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-1694) · [Описание LMX: base_sqlite3.lmx:147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_sqlite3.lmx&lang=ru#line-147) · [sqlite3.h:1729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-1729) · [Описание LMX: base_sqlite3.lmx:147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_sqlite3.lmx&lang=ru#line-147)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_ef68998fd2592423).

  **По теме:** [DevDocs: sqlite3_config](https://devdocs.io/sqlite/c3ref/config) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_config](https://www.sqlite.org/c3ref/config.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\db_config`](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_807cf0845ec7fe13)

  Настройка подключений к базе данных

  **Форма вызова `sqlite3_db_config`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Configure database connections

  The sqlite3_db_config() interface is used to make configuration changes to a database connection. The interface is similar to `sqlite3_config()` except that the changes apply to a single database connection (specified in the first argument).

  The second argument to sqlite3_db_config(D,V,...) is the configuration verb (`SQLITE_DBCONFIG_LOOKASIDE`) - an integer code that indicates what aspect of the database connection is being configured. Subsequent arguments vary depending on the configuration verb.

  Calls to sqlite3_db_config() return SQLITE_OK if and only if the call is considered successful.

  </details>

  **Реализация C:** [sqlite3.c:189318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-189318)

  Источник: [sqlite3.h:1731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-1731) · [Описание LMX: base_sqlite3.lmx:162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_sqlite3.lmx&lang=ru#line-162) · [sqlite3.h:1748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-1748) · [Описание LMX: base_sqlite3.lmx:162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_sqlite3.lmx&lang=ru#line-162)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_807cf0845ec7fe13).

  **По теме:** [DevDocs: sqlite3_db_config](https://devdocs.io/sqlite/c3ref/db_config) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_db_config](https://www.sqlite.org/c3ref/db_config.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\setlk_timeout`](../../docs/core_catalog/bindings/db.lm2#L27240)

  Установите timeout Setlk

  **Форма вызова [`sqlite3_setlk_timeout`](../../docs/core_catalog/bindings/db.lm2#L27240):**

  ```lm2
  db\sql\sqlite3\setlk_timeout(input_arg1 input_ms input_flags)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Set the Setlk Timeout

  This routine is only useful in SQLITE_ENABLE_SETLK_TIMEOUT builds. If the VFS supports blocking locks, it sets the timeout in ms used by eligible locks taken on wal mode databases by the specified database handle. In non-SQLITE_ENABLE_SETLK_TIMEOUT builds, or if the VFS does not support blocking locks, this function is a no-op.

  Passing 0 to this function disables blocking locks altogether. Passing -1 to this function requests that the VFS blocks for a long time - indefinitely if possible. The results of passing any other negative value are undefined.

  Internally, each SQLite database handle stores two timeout values - the busy-timeout (used for rollback mode databases, or if the VFS does not support blocking locks) and the setlk-timeout (used for blocking locks on wal-mode databases). The sqlite3_busy_timeout() method sets both values, this function sets only the setlk-timeout value. Therefore, to configure separate busy-timeout and setlk-timeout values for a single database handle, call sqlite3_busy_timeout() followed by this function.

  Whenever the number of connections to a wal mode database falls from 1 to 0, the last connection takes an exclusive lock on the database, then checkpoints and deletes the wal file. While it is doing this, any new connection that tries to read from the database fails with an SQLITE_BUSY error. Or, if the SQLITE_SETLK_BLOCK_ON_CONNECT flag is passed to this API, the new connection blocks until the exclusive lock has been released.

  Set the setlk timeout value.

  </details>

  **Реализация C:** [sqlite3.c:190249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190249)

  Источник: [sqlite3.c:190246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190246) · [sqlite3.h:3093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-3093) · [Адаптер LMX: db.lm2:27227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27227)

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

- [`db\sql\PQconndefaults`](../../docs/core_catalog/bindings/db.lm2#L24019)

  получить информацию о вариантах подключения, известных PQconnectdb

  **Форма вызова [`PQconndefaults`](../../docs/core_catalog/bindings/db.lm2#L24019):**

  ```lm2
  db\sql\postgresql_libpq\PQconndefaults()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PQconndefaults

  Создайте array параметров подключения по умолчанию, который идентифицирует все доступные параметры и показывает все значения по умолчанию, доступные из среды и т. д. В случае ошибки (например, нехватки memory) возвращается NULL.

  Используя эту function, приложение может определить все возможные параметры и их текущие значения по умолчанию.

  примечание: начиная с PostgreSQL 7.0, возвращаемый array распределяется динамически и должен быть освобожден, когда он больше не нужен, с помощью PQconninfoFree().  (Ранее
  версии возвращаемый array был статическим, но это не является thread-safe.) Приложения до 7.0, использующие эту function, будут видеть небольшую утечку memory, пока они не будут обновлены для вызова PQconninfoFree.

  </details>

  **Реализация C:** [fe-connect.c:2193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-2193)

  Источник: [fe-connect.c:2176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-2176) · [libpq-fe.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-345) · [Адаптер LMX: db.lm2:24013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24013)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_9a1e18835fd02f0a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconndefaults](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQdb`](../../docs/core_catalog/bindings/db.lm2#L24485)

  function доступа для object PGconn

  **Форма вызова [`PQdb`](../../docs/core_catalog/bindings/db.lm2#L24485):**

  ```lm2
  db\sql\postgresql_libpq\PQdb(input_conn)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  =========== function доступа для PGconn =========

  </details>

  **Реализация C:** [fe-connect.c:7478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7478)

  Источник: [fe-connect.c:7476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7476) · [libpq-fe.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-398) · [Адаптер LMX: db.lm2:24479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24479)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_800110ccae66107f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQdb](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgssEncInUse`](../../docs/core_catalog/bindings/db.lm2#L24184)

  Возвращайте true, если используется шифрование GSSAPI.

  **Форма вызова [`PQgssEncInUse`](../../docs/core_catalog/bindings/db.lm2#L24184):**

  ```lm2
  db\sql\postgresql_libpq\PQgssEncInUse(input_conn)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращайте true, если используется шифрование GSSAPI.

  </details>

  **Реализация C — варианты исходников:** [fe-secure-gssapi.c:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-gssapi.c&lang=ru#line-778) · [fe-secure.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-513)

  Источник: [fe-secure-gssapi.c:774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-gssapi.c&lang=ru#line-774) · [libpq-fe.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-440) · [Адаптер LMX: db.lm2:24146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24146)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_22504fbe18361486).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQhost`](../../docs/core_catalog/bindings/db.lm2#L24495)

  **Форма вызова [`PQhost`](../../docs/core_catalog/bindings/db.lm2#L24495):**

  ```lm2
  db\sql\postgresql_libpq\PQhost(input_conn)
  ```

  **Реализация C:** [fe-connect.c:7511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7511)

  Источник: [libpq-fe.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-402) · [Адаптер LMX: db.lm2:24479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24479)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_fa1a70c2384010a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQhost](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQhostaddr`](../../docs/core_catalog/bindings/db.lm2#L24500)

  **Форма вызова [`PQhostaddr`](../../docs/core_catalog/bindings/db.lm2#L24500):**

  ```lm2
  db\sql\postgresql_libpq\PQhostaddr(input_conn)
  ```

  **Реализация C:** [fe-connect.c:7534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7534)

  Источник: [libpq-fe.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-403) · [Адаптер LMX: db.lm2:24479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24479)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_f345c1bfb592b769).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQhostaddr](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQpass`](../../docs/core_catalog/bindings/db.lm2#L24510)

  **Форма вызова [`PQpass`](../../docs/core_catalog/bindings/db.lm2#L24510):**

  ```lm2
  db\sql\postgresql_libpq\PQpass(input_conn)
  ```

  **Реализация C:** [fe-connect.c:7494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7494)

  Источник: [libpq-fe.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-401) · [Адаптер LMX: db.lm2:24479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24479)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_fe7ea39cdccb8474).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQpass](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQping`](../../docs/core_catalog/bindings/db.lm2#L22510)

  PQping

  **Форма вызова [`PQping`](../../docs/core_catalog/bindings/db.lm2#L22510):**

  ```lm2
  db\sql\postgresql_libpq\PQping(input_conninfo)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  проверить статус сервера, принимая parameter, идентичные PQconnectdb

  </details>

  **Реализация C:** [fe-connect.c:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-836)

  Источник: [fe-connect.c:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-830) · [libpq-fe.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-562) · [Адаптер LMX: db.lm2:22503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22503)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_6e2d3baf67cf8618).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQping](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQport`](../../docs/core_catalog/bindings/db.lm2#L24515)

  **Форма вызова [`PQport`](../../docs/core_catalog/bindings/db.lm2#L24515):**

  ```lm2
  db\sql\postgresql_libpq\PQport(input_conn)
  ```

  **Реализация C:** [fe-connect.c:7547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7547)

  Источник: [libpq-fe.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-404) · [Адаптер LMX: db.lm2:24479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24479)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_608f8b8d54740278).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQport](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQprotocolVersion`](../../docs/core_catalog/bindings/db.lm2#L24462)

  **Форма вызова [`PQprotocolVersion`](../../docs/core_catalog/bindings/db.lm2#L24462):**

  ```lm2
  db\sql\postgresql_libpq\PQprotocolVersion(input_conn)
  ```

  **Реализация C:** [fe-connect.c:7614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7614)

  Источник: [libpq-fe.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-411) · [Адаптер LMX: db.lm2:24421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24421)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_1536917162c64970).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQprotocolVersion](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQserverVersion`](../../docs/core_catalog/bindings/db.lm2#L24467)

  **Форма вызова [`PQserverVersion`](../../docs/core_catalog/bindings/db.lm2#L24467):**

  ```lm2
  db\sql\postgresql_libpq\PQserverVersion(input_conn)
  ```

  **Реализация C:** [fe-connect.c:7634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7634)

  Источник: [libpq-fe.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-413) · [Адаптер LMX: db.lm2:24421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24421)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_49d20a699dab8821).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQserverVersion](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetdbLogin`](../../docs/core_catalog/bindings/db.lm2#L22565)

  ---------------- PQsetdbLogin

  **Форма вызова [`PQsetdbLogin`](../../docs/core_catalog/bindings/db.lm2#L22565):**

  ```lm2
  db\sql\postgresql_libpq\PQsetdbLogin(input_pghost input_pgport input_pgoptions input_pgtty input_dbName input_login input_pwd)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устанавливает соединение с серверной частью postgres через мастера почты на указанном хосте и порту.

  возвращает PGconn*, который необходим для всех последующих вызовов libpq.

  если field состояния возвращаемого соединения — CONNECTION_BAD, то, скорее всего, будет полезен только errorMessage.
  ----------------

  </details>

  **Реализация C:** [fe-connect.c:2231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-2231)

  Источник: [fe-connect.c:2218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-2218) · [libpq-fe.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-334) · [Адаптер LMX: db.lm2:22553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22553)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_07cb86e3c1e643f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetdbLogin](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsocket`](../../docs/core_catalog/bindings/db.lm2#L24475)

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

  Отправьте четыре уведомления `NOTIFY TBL2` из второго клиента PostgreSQL. Соседний SQL-файл показывает вариант с правилом. Лицензия примера — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

  **Форма вызова [`PQsocket`](../../docs/core_catalog/bindings/db.lm2#L24475):**

  ```lm2
  db\sql\postgresql_libpq\PQsocket(input_conn)
  ```

  **Реализация C:** [fe-connect.c:7670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7670)

  Источник: [fe-connect.c:7660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7660) · [libpq-fe.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-415) · [Адаптер LMX: db.lm2:24421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24421)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_0973d5d1bdfcd4a4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsocket](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsocketPoll`](../../docs/core_catalog/bindings/db.lm2#L22738)

  Опрос socket на чтение и/или запись с дополнительным timeout

  **Форма вызова [`PQsocketPoll`](../../docs/core_catalog/bindings/db.lm2#L22738):**

  ```lm2
  db\sql\postgresql_libpq\PQsocketPoll(input_sock input_forRead input_forWrite input_end_time)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Проверьте file descriptor на наличие данных чтения и/или записи, возможно, ожидание.
  Если ни forRead, ни forWrite не установлены, немедленно верните условие timeout (без ожидания).  Верните >0, если условие выполнено, 0, если произошел timeout, -1, если произошла ошибка или прерывание.

  timeout задается значением end_time, которое представляет собой число int64 микросекунд с начала эпохи Unix (то есть time_t, умноженное на 1 миллион).
  timeout бесконечен, если end_time равен -1.  timeout происходит немедленно (без блокировки), если end_time равен 0 (или действительно в любое время до этого момента).

  </details>

  **Реализация C:** [fe-misc.c:1285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-1285)

  Источник: [fe-misc.c:1273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-1273) · [libpq-fe.h:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-711) · [Адаптер LMX: db.lm2:22727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22727)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_7c0046fbe1bb1c37).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsocketPoll](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQstatus`](../../docs/core_catalog/bindings/db.lm2#L24399)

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

  Передайте строку подключения к PostgreSQL в аргументах или переменных окружения PG*. По умолчанию выбрана база postgres. Лицензия примера — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

  **Форма вызова [`PQstatus`](../../docs/core_catalog/bindings/db.lm2#L24399):**

  ```lm2
  db\sql\postgresql_libpq\PQstatus(input_conn)
  ```

  **Реализация C:** [fe-connect.c:7581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7581)

  Источник: [libpq-fe.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-407) · [Адаптер LMX: db.lm2:24394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24394) · [testlibpq.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq.c&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_9b2050117e282cc1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQstatus](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQtty`](../../docs/core_catalog/bindings/db.lm2#L24521)

  Больше ничего не делает, но function осталась для обратной совместимости API.

  **Форма вызова [`PQtty`](../../docs/core_catalog/bindings/db.lm2#L24521):**

  ```lm2
  db\sql\postgresql_libpq\PQtty(input_conn)
  ```

  **Реализация C:** [fe-connect.c:7565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7565)

  Источник: [fe-connect.c:7560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7560) · [libpq-fe.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-405) · [Адаптер LMX: db.lm2:24479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24479)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_accd3a7c7c3ee010).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQtty](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQuser`](../../docs/core_catalog/bindings/db.lm2#L24526)

  **Форма вызова [`PQuser`](../../docs/core_catalog/bindings/db.lm2#L24526):**

  ```lm2
  db\sql\postgresql_libpq\PQuser(input_conn)
  ```

  **Реализация C:** [fe-connect.c:7486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7486)

  Источник: [libpq-fe.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-400) · [Адаптер LMX: db.lm2:24479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24479)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_d1d4ae74e15e059b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQuser](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\dbd_check_conn`](../../docs/core_catalog/bindings/db.lm2#L21908)

  check_conn: проверить состояние подключения к базе данных.

  **Результат:** APR_SUCCESS или ошибка

  **Форма вызова [`apr_dbd_check_conn`](../../docs/core_catalog/bindings/db.lm2#L21908):**

  ```lm2
  db\sql\apr_util\dbd_check_conn(input_driver input_pool input_handle)
  ```

  **Реализация C:** [apr_dbd.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-293)

  Источник: [apr_dbd.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-186) · [Адаптер LMX: db.lm2:21897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21897) · [apr_dbd.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-193) · [Адаптер LMX: db.lm2:21897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21897)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_ec09b7891bd18b77).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_set_dbname`](../../docs/core_catalog/bindings/db.lm2#L21926)

  apr_dbd_set_dbname: выберите имя базы данных. Может быть неактивен, если не поддерживается.

  **Результат:** 0 для кода успеха или ошибки.

  **Форма вызова [`apr_dbd_set_dbname`](../../docs/core_catalog/bindings/db.lm2#L21926):**

  ```lm2
  db\sql\apr_util\dbd_set_dbname(input_driver input_pool input_handle input_name)
  ```

  **Реализация C:** [apr_dbd.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-300)

  Источник: [apr_dbd.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-196) · [Адаптер LMX: db.lm2:21913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21913) · [apr_dbd.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-204) · [Адаптер LMX: db.lm2:21913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21913)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_614a4ae39d730047).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\context_db_handle`](../../docs/core_catalog/bindings/db.lm2#L29419)

  Соединение с базой данных для function

  **Форма вызова [`sqlite3_context_db_handle`](../../docs/core_catalog/bindings/db.lm2#L29419):**

  ```lm2
  db\sql\sqlite3\context_db_handle(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Database Connection For Functions

  The sqlite3_context_db_handle() interface returns a copy of the pointer to the database connection (the 1st parameter) of the `sqlite3_create_function()` and `sqlite3_create_function16()` routines that originally registered the application defined function.

  Extract the user data from a sqlite3_context structure and return a
  * pointer to it.
  *
  * IMPLEMENTATION-OF: R-46798-50301 The sqlite3_context_db_handle() interface
  * returns a copy of the pointer to the database connection (the 1st
  * parameter) of the sqlite3_create_function() and
  * sqlite3_create_function16() routines that originally registered the
  * application defined function.

  </details>

  **Реализация C:** [sqlite3.c:94296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94296)

  Источник: [sqlite3.c:94286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94286) · [sqlite3.h:6320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6320) · [Адаптер LMX: db.lm2:29409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29409)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_4e030dfc1904c4ae).

  **По теме:** [DevDocs: sqlite3_context_db_handle](https://devdocs.io/sqlite/c3ref/context_db_handle) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_context_db_handle](https://www.sqlite.org/c3ref/context_db_handle.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\create_filename`](../../docs/core_catalog/bindings/db.lm2#L25168)

  Создание и удаление имен файлов VFS

  **Форма вызова [`sqlite3_create_filename`](../../docs/core_catalog/bindings/db.lm2#L25168):**

  ```lm2
  db\sql\sqlite3\create_filename(input_zDatabase input_zJournal input_zWal input_nParam input_azParam)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Create and Destroy VFS Filenames

  These interfaces are provided for use by VFS shim implementations and are not useful outside of that context.

  The sqlite3_create_filename(D,J,W,N,P) allocates memory to hold a version of database filename D with corresponding journal file J and WAL file W and an array P of N URI Key/Value pairs. The result from sqlite3_create_filename(D,J,W,N,P) is a pointer to a database filename that is safe to pass to routines like:

  -  `sqlite3_uri_parameter()`,
  -  `sqlite3_uri_boolean()`,
  -  `sqlite3_uri_int64()`,
  -  `sqlite3_uri_key()`,
  -  `sqlite3_filename_database()`,
  -  `sqlite3_filename_journal()`, or
  -  `sqlite3_filename_wal()`.

  If a memory allocation error occurs, sqlite3_create_filename() might return a NULL pointer. The memory obtained from sqlite3_create_filename(X) must be released by a corresponding call to sqlite3_free_filename(Y).

  The P parameter in sqlite3_create_filename(D,J,W,N,P) should be an array of 2*N pointers to strings. Each pair of pointers in this array corresponds to a key and value for a query parameter. The P parameter may be a NULL pointer if N is zero. None of the 2*N pointers in the P array may be NULL pointers and key pointers should not be empty strings. None of the D, J, or W parameters to sqlite3_create_filename(D,J,W,N,P) may be NULL pointers, though they can be empty strings.

  The sqlite3_free_filename(Y) routine releases a memory allocation previously obtained from sqlite3_create_filename(). Invoking sqlite3_free_filename(Y) where Y is a NULL pointer is a harmless no-op.

  If the Y parameter to sqlite3_free_filename(Y) is anything other than a NULL pointer or a pointer previously acquired from sqlite3_create_filename(), then bad things such as heap corruption or segfaults may occur. The value Y should not be used again after sqlite3_free_filename(Y) has been called. This means that if the sqlite3_vfs.xOpen() method of a VFS has been called using Y, then the corresponding [sqlite3_module.xClose() method should also be invoked prior to calling sqlite3_free_filename(Y).

  Allocate memory to hold names for a database, journal file, WAL file,
  * and query parameters.  The pointer returned is valid for use by
  * sqlite3_filename_database() and sqlite3_uri_parameter() and related
  * functions.
  *
  * Memory layout must be compatible with that generated by the pager
  * and expected by sqlite3_uri_parameter() and databaseName().

  </details>

  **Реализация C:** [sqlite3.c:193243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193243)

  Источник: [sqlite3.c:193234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193234) · [sqlite3.h:4163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4163) · [Адаптер LMX: db.lm2:25153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25153)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_b0e2c4b8eee4cad2).

  **По теме:** [DevDocs: sqlite3_create_filename](https://devdocs.io/sqlite/c3ref/create_filename) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_create_filename](https://www.sqlite.org/c3ref/create_filename.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\db_cacheflush`](../../docs/core_catalog/bindings/db.lm2#L29115)

  Сбрасывать cache на диск в середине транзакции

  **Форма вызова [`sqlite3_db_cacheflush`](../../docs/core_catalog/bindings/db.lm2#L29115):**

  ```lm2
  db\sql\sqlite3\db_cacheflush(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Flush caches to disk mid-transaction

  If a write-transaction is open on database connection D when the sqlite3_db_cacheflush(D) interface is invoked, any dirty pages in the pager-cache that are not currently in use are written out to disk. A dirty page may be in use if a database cursor created by an active SQL statement is reading from it, or if it is page 1 of a database file (page 1 is always "in use"). The sqlite3_db_cacheflush(D) interface flushes caches for all schemas - "main", "temp", and any attached databases.

  If this function needs to obtain extra database locks before dirty pages can be flushed to disk, it does so. If those locks cannot be obtained immediately and there is a busy-handler callback configured, it is invoked in the usual manner. If the required lock still cannot be obtained, then the database is skipped and an attempt made to flush any dirty pages belonging to the next (if any) database. If any databases are skipped because locks cannot be obtained, but no other error occurs, this function returns SQLITE_BUSY.

  If any other error occurs while flushing dirty pages to disk (for example an IO error or out-of-memory condition), then processing is abandoned and an SQLite error code is returned to the caller immediately.

  Otherwise, if no error occurs, `sqlite3_db_cacheflush()` returns SQLITE_OK.

  This function does not set the database handle error code or message returned by the `sqlite3_errcode()` and `sqlite3_errmsg()` functions.

  Flush any dirty pages in the pager-cache for any attached database
  * to disk.

  </details>

  **Реализация C:** [sqlite3.c:189289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-189289)

  Источник: [sqlite3.c:189285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-189285) · [sqlite3.h:10857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-10857) · [Адаптер LMX: db.lm2:29079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29079)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_ff01cf500b14c235).

  **По теме:** [DevDocs: sqlite3_db_cacheflush](https://devdocs.io/sqlite/c3ref/db_cacheflush) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_db_cacheflush](https://www.sqlite.org/c3ref/db_cacheflush.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\db_filename`](../../docs/core_catalog/bindings/db.lm2#L25990)

  Возвращает имя файла для подключения к базе данных

  **Форма вызова [`sqlite3_db_filename`](../../docs/core_catalog/bindings/db.lm2#L25990):**

  ```lm2
  db\sql\sqlite3\db_filename(input_db input_zDbName)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Return The Filename For A Database Connection

  The sqlite3_db_filename(D,N) interface returns a pointer to the filename associated with database N of connection D. If there is no attached database N on the database connection D, or if database N is a temporary or in-memory database, then this function will return either a NULL pointer or an empty string.

  The string value returned by this routine is owned and managed by the database connection. The value will be valid until the database N is DETACH-ed or until the database connection closes.

  The filename returned by this function is the output of the xFullPathname method of the VFS. In other words, the filename will be an absolute pathname, even if the filename used to open the database originally was a URI or relative pathname.

  If the filename pointer returned by this routine is not NULL, then it can be used as the filename input parameter to these routines:

  -  `sqlite3_uri_parameter()`
  -  `sqlite3_uri_boolean()`
  -  `sqlite3_uri_int64()`
  -  `sqlite3_filename_database()`
  -  `sqlite3_filename_journal()`
  -  `sqlite3_filename_wal()`

  Return the filename of the database associated with a database
  * connection.

  </details>

  **Реализация C:** [sqlite3.c:193409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193409)

  Источник: [sqlite3.c:193405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193405) · [sqlite3.h:7055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-7055) · [Адаптер LMX: db.lm2:25978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25978)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_8fbf4fc0ef0a09ef).

  **По теме:** [DevDocs: sqlite3_db_filename](https://devdocs.io/sqlite/c3ref/db_filename) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_db_filename](https://www.sqlite.org/c3ref/db_filename.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\db_handle`](../../docs/core_catalog/bindings/db.lm2#L29672)

  Найдите handle базы данных подготовленного оператора

  **Форма вызова [`sqlite3_db_handle`](../../docs/core_catalog/bindings/db.lm2#L29672):**

  ```lm2
  db\sql\sqlite3\db_handle(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Find The Database Handle Of A Prepared Statement

  The sqlite3_db_handle interface returns the database connection handle to which a prepared statement belongs. The database connection returned by sqlite3_db_handle is the same database connection that was the first argument to the `sqlite3_prepare_v2()` call (or its variants) that was used to create the statement in the first place.

  Return the sqlite3* database handle to which the prepared statement given
  * in the argument belongs.  This is the same database handle that was
  * the first argument to the sqlite3_prepare() that was used to create
  * the statement in the first place.

  </details>

  **Реализация C:** [sqlite3.c:95368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95368)

  Источник: [sqlite3.c:95362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95362) · [sqlite3.h:7020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-7020) · [Адаптер LMX: db.lm2:29662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29662)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_ee27609a8233fe47).

  **По теме:** [DevDocs: sqlite3_db_handle](https://devdocs.io/sqlite/c3ref/db_handle) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_db_handle](https://www.sqlite.org/c3ref/db_handle.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\db_mutex`](../../docs/core_catalog/bindings/db.lm2#L29208)

  Получить mutex для соединения с базой данных

  **Форма вызова [`sqlite3_db_mutex`](../../docs/core_catalog/bindings/db.lm2#L29208):**

  ```lm2
  db\sql\sqlite3\db_mutex(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Retrieve the mutex for a database connection

  This interface returns a pointer to the `sqlite3_mutex` object that serializes access to the database connection given in the argument when the threading mode is Serialized. If the threading mode is Single-thread or Multi-thread then this routine returns a NULL pointer.

  Return the mutex associated with a database connection.

  </details>

  **Реализация C:** [sqlite3.c:189251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-189251)

  Источник: [sqlite3.c:189248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-189248) · [sqlite3.h:8656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8656) · [Адаптер LMX: db.lm2:29199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29199)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_8467ada5f9df7b03).

  **По теме:** [DevDocs: sqlite3_db_mutex](https://devdocs.io/sqlite/c3ref/db_mutex) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_db_mutex](https://www.sqlite.org/c3ref/db_mutex.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\db_name`](../../docs/core_catalog/bindings/db.lm2#L27155)

  возврат имени схемы для подключения к базе данных

  **Форма вызова [`sqlite3_db_name`](../../docs/core_catalog/bindings/db.lm2#L27155):**

  ```lm2
  db\sql\sqlite3\db_name(input_db input_N)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Return The Schema Name For A Database Connection

  The sqlite3_db_name(D,N) interface returns a pointer to the schema name for the N-th database on database connection D, or a NULL pointer if N is out of range. An N value of 0 means the main database file. An N of 1 is the "temp" schema. Larger values of N correspond to various ATTACH-ed databases.

  Space to hold the string that is returned by sqlite3_db_name() is managed by SQLite itself. The string might be deallocated by any operation that changes the schema, including ATTACH or DETACH or calls to `sqlite3_serialize()` or `sqlite3_deserialize()`, even operations that occur on a different thread. Applications that need to remember the string long-term should make their own copy. Applications that are accessing the same database connection simultaneously on multiple threads should mutex-protect calls to this API and should make their own private copy of the result prior to releasing the mutex.

  Return the name of the N-th database schema.  Return NULL if N is out
  * of range.

  </details>

  **Реализация C:** [sqlite3.c:193389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193389)

  Источник: [sqlite3.c:193385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193385) · [sqlite3.h:7033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-7033) · [Адаптер LMX: db.lm2:27143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27143)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_053651a828523ed2).

  **По теме:** [DevDocs: sqlite3_db_name](https://devdocs.io/sqlite/c3ref/db_name) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_db_name](https://www.sqlite.org/c3ref/db_name.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\db_readonly`](../../docs/core_catalog/bindings/db.lm2#L25974)

  определяет, доступна ли база данных read-only

  **Форма вызова [`sqlite3_db_readonly`](../../docs/core_catalog/bindings/db.lm2#L25974):**

  ```lm2
  db\sql\sqlite3\db_readonly(input_db input_zDbName)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Determine if a database is read-only

  The sqlite3_db_readonly(D,N) interface returns 1 if the database N of connection D is read-only, 0 if it is read/write, or -1 if N is not the name of a database on connection D.

  Return 1 if database is read-only or 0 if read/write.  Return -1 if
  * no such database exists.

  </details>

  **Реализация C:** [sqlite3.c:193425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193425)

  Источник: [sqlite3.c:193421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193421) · [sqlite3.h:7087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-7087) · [Адаптер LMX: db.lm2:25963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25963)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_cd46868aab6f2840).

  **По теме:** [DevDocs: sqlite3_db_readonly](https://devdocs.io/sqlite/c3ref/db_readonly) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_db_readonly](https://www.sqlite.org/c3ref/db_readonly.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\db_release_memory`](../../docs/core_catalog/bindings/db.lm2#L29125)

  Свободная memory, используемая подключением к базе данных

  **Форма вызова [`sqlite3_db_release_memory`](../../docs/core_catalog/bindings/db.lm2#L29125):**

  ```lm2
  db\sql\sqlite3\db_release_memory(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Free Memory Used By A Database Connection

  The sqlite3_db_release_memory(D) interface attempts to free as much heap memory as possible from database connection D. Unlike the `sqlite3_release_memory()` interface, this interface is in effect even when the `SQLITE_ENABLE_MEMORY_MANAGEMENT` compile-time option is omitted.

  See also: `sqlite3_release_memory()`

  Free up as much memory as we can from the given database
  * connection.

  </details>

  **Реализация C:** [sqlite3.c:189265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-189265)

  Источник: [sqlite3.c:189261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-189261) · [sqlite3.h:7405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-7405) · [Адаптер LMX: db.lm2:29079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29079)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_b467eea7e8963018).

  **По теме:** [DevDocs: sqlite3_db_release_memory](https://devdocs.io/sqlite/c3ref/db_release_memory) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_db_release_memory](https://www.sqlite.org/c3ref/db_release_memory.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\db_status`](../../docs/core_catalog/bindings/db.lm2#L27342)

  Статус подключения к базе данных

  **Форма вызова [`sqlite3_db_status`](../../docs/core_catalog/bindings/db.lm2#L27342):**

  ```lm2
  db\sql\sqlite3\db_status(input_arg1 input_op input_pCur input_pHiwtr input_resetFlg)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Database Connection Status

  This interface is used to retrieve runtime status information about a single database connection. The first argument is the database connection object to be interrogated. The second argument is an integer constant, taken from the set of SQLITE_DBSTATUS options, that determines the parameter to interrogate. The set of SQLITE_DBSTATUS options is likely to grow in future releases of SQLite.

  The current value of the requested parameter is written into *pCur and the highest instantaneous value is written into *pHiwtr. If the resetFlg is true, then the highest instantaneous value is reset back down to the current value.

  The sqlite3_db_status() routine returns SQLITE_OK on success and a non-zero error code on failure.

  The sqlite3_db_status64(D,O,C,H,R) routine works exactly the same way as sqlite3_db_status(D,O,C,H,R) routine except that the C and H parameters are pointer to 64-bit integers (type: sqlite3_int64) instead of pointers to 32-bit integers, which allows larger status values to be returned. If a status value exceeds 2,147,483,647 then sqlite3_db_status() will truncate the value whereas sqlite3_db_status64() will return the full value.

  See also: `sqlite3_status()` and `sqlite3_stmt_status()`.

  </details>

  **Реализация C:** [sqlite3.c:25734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-25734)

  Источник: [sqlite3.h:9120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-9120) · [Адаптер LMX: db.lm2:27327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27327) · [sqlite3.h:9151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-9151) · [Адаптер LMX: db.lm2:27327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27327)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3a057499e65c4bea).

  **По теме:** [DevDocs: sqlite3_db_status](https://devdocs.io/sqlite/c3ref/db_status) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_db_status](https://www.sqlite.org/c3ref/db_status.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\db_status64`](../../docs/core_catalog/bindings/db.lm2#L27388)

  **Форма вызова [`sqlite3_db_status64`](../../docs/core_catalog/bindings/db.lm2#L27388):**

  ```lm2
  db\sql\sqlite3\db_status64(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Реализация C:** [sqlite3.c:25511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-25511)

  Источник: [sqlite3.h:9152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-9152) · [Адаптер LMX: db.lm2:27376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27376) · [sqlite3.c:25512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-25512)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_0c0ccfdab8d73ac1).

  **По теме:** [DevDocs: sqlite3_db_status64](https://devdocs.io/sqlite/c3ref/db_status) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_db_status64](https://www.sqlite.org/c3ref/db_status.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\enable_shared_cache`](../../docs/core_catalog/bindings/db.lm2#L25082)

  включить или отключить общий пейджерный cache

  **Форма вызова [`sqlite3_enable_shared_cache`](../../docs/core_catalog/bindings/db.lm2#L25082):**

  ```lm2
  db\sql\sqlite3\enable_shared_cache(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Enable Or Disable Shared Pager Cache

  This routine enables or disables the sharing of the database cache and schema data structures between connections (`database connection`) to the same database. Sharing is enabled if the argument is true and disabled if the argument is false.

  This interface is omitted if SQLite is compiled with [-DSQLITE_OMIT_SHARED_CACHE]. The [-DSQLITE_OMIT_SHARED_CACHE] compile-time option is recommended because the use of shared cache mode is discouraged.

  Cache sharing is enabled and disabled for an entire process. This is a change as of SQLite version 3.5.0 (dateof:3.5.0). In prior versions of SQLite, sharing was enabled or disabled for each thread separately.

  The cache sharing mode set by this interface effects all subsequent calls to `sqlite3_open()`, `sqlite3_open_v2()`, and `sqlite3_open16()`. Existing database connections continue to use the sharing mode that was in effect at the time they were opened.

  This routine returns `SQLITE_OK` if shared cache was enabled or disabled successfully. An error code is returned otherwise.

  Shared cache is disabled by default. It is recommended that it stay that way. In other words, do not use this routine. This interface continues to be provided for historical compatibility, but its use is discouraged. Any use of shared cache is discouraged. If shared cache must be used, it is recommended that shared cache only be enabled for individual database connections using the `sqlite3_open_v2()` interface with the `SQLITE_OPEN_SHAREDCACHE` flag.

  Note: This method is disabled on MacOS X 10.7 and iOS version 5.0 and will always return SQLITE_MISUSE. On those systems, shared cache mode should be enabled per-database connection via `sqlite3_open_v2()` with `SQLITE_OPEN_SHAREDCACHE`.

  This interface is threadsafe on processors where writing a 32-bit integer is atomic.

  See Also: SQLite Shared-Cache Mode

  Enable or disable the shared pager and schema features.
  *
  * This routine has no effect on existing database connections.
  * The shared cache setting effects only future calls to
  * sqlite3_open(), sqlite3_open16(), or sqlite3_open_v2().

  </details>

  **Реализация C:** [sqlite3.c:72826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-72826)

  Источник: [sqlite3.c:72819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-72819) · [sqlite3.h:7343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-7343) · [Адаптер LMX: db.lm2:25073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25073)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a5f8e0423f9f73ca).

  **По теме:** [DevDocs: sqlite3_enable_shared_cache](https://devdocs.io/sqlite/c3ref/enable_shared_cache) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_enable_shared_cache](https://www.sqlite.org/c3ref/enable_shared_cache.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\filename_database`](../../docs/core_catalog/bindings/db.lm2#L30579)

  Перевод имен файлов

  **Форма вызова [`sqlite3_filename_database`](../../docs/core_catalog/bindings/db.lm2#L30579):**

  ```lm2
  db\sql\sqlite3\filename_database(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Translate filenames

  These routines are available to custom VFS implementations (`VFS`) for translating filenames between the main database file, the journal file, and the WAL file.

  If F is the name of an sqlite database file, journal file, or WAL file passed by the SQLite core into the VFS, then sqlite3_filename_database(F) returns the name of the corresponding database file.

  If F is the name of an sqlite database file, journal file, or WAL file passed by the SQLite core into the VFS, or if F is a database filename obtained from `sqlite3_db_filename()`, then sqlite3_filename_journal(F) returns the name of the corresponding rollback journal file.

  If F is the name of an sqlite database file, journal file, or WAL file that was passed by the SQLite core into the VFS, or if F is a database filename obtained from `sqlite3_db_filename()`, then sqlite3_filename_wal(F) returns the name of the corresponding WAL file.

  In all of the above, if F is not the name of a database, journal or WAL filename passed into the VFS from the SQLite core and F is not the return value from `sqlite3_db_filename()`, then the result is undefined and is likely a memory access violation.

  </details>

  **Реализация C:** [sqlite3.c:193352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193352)

  Источник: [sqlite3.h:4113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4113) · [Адаптер LMX: db.lm2:30570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-30570) · [sqlite3.h:4140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4140) · [Адаптер LMX: db.lm2:30570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-30570)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3105247726da05c6).

  **По теме:** [DevDocs: sqlite3_filename_database](https://devdocs.io/sqlite/c3ref/filename_database) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_filename_database](https://www.sqlite.org/c3ref/filename_database.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\filename_journal`](../../docs/core_catalog/bindings/db.lm2#L30585)

  **Форма вызова [`sqlite3_filename_journal`](../../docs/core_catalog/bindings/db.lm2#L30585):**

  ```lm2
  db\sql\sqlite3\filename_journal(input_arg1)
  ```

  **Реализация C:** [sqlite3.c:193356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193356)

  Источник: [sqlite3.h:4141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4141) · [Адаптер LMX: db.lm2:30570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-30570)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_7a44ff40296cf362).

  **По теме:** [DevDocs: sqlite3_filename_journal](https://devdocs.io/sqlite/c3ref/filename_database) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_filename_journal](https://www.sqlite.org/c3ref/filename_database.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\filename_wal`](../../docs/core_catalog/bindings/db.lm2#L30591)

  **Форма вызова [`sqlite3_filename_wal`](../../docs/core_catalog/bindings/db.lm2#L30591):**

  ```lm2
  db\sql\sqlite3\filename_wal(input_arg1)
  ```

  <a id="worked-capi_81d7b9ac367ec0c9"></a>
  **Пример на LMX · `sqlite3_filename_wal`**

  Сохраним адрес, возвращённый `filename_wal`, и проверим его перед обращением к данным.

  ```lm2
  const: @char: address := db\sql\sqlite3\filename_wal(inputSqlite3Filename1)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [sqlite3.c:193366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193366)

  Источник: [sqlite3.h:4142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4142) · [Адаптер LMX: db.lm2:30570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-30570)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_81d7b9ac367ec0c9).

  **По теме:** [DevDocs: sqlite3_filename_wal](https://devdocs.io/sqlite/c3ref/filename_database) · [Википедия: Упреждающая журнализация](https://ru.wikipedia.org/wiki/%D0%A3%D0%BF%D1%80%D0%B5%D0%B6%D0%B4%D0%B0%D1%8E%D1%89%D0%B0%D1%8F_%D0%B6%D1%83%D1%80%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_filename_wal](https://www.sqlite.org/c3ref/filename_database.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\free_filename`](../../docs/core_catalog/bindings/db.lm2#L30600)

  **Форма вызова [`sqlite3_free_filename`](../../docs/core_catalog/bindings/db.lm2#L30600):**

  ```lm2
  db\sql\sqlite3\free_filename(input_arg1)
  ```

  **Реализация C:** [sqlite3.c:193279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193279)

  Источник: [sqlite3.h:4215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4215) · [Адаптер LMX: db.lm2:30595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-30595)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_1ec15449ce437cb1).

  **По теме:** [DevDocs: sqlite3_free_filename](https://devdocs.io/sqlite/c3ref/create_filename) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_free_filename](https://www.sqlite.org/c3ref/create_filename.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\hard_heap_limit64`](../../docs/core_catalog/bindings/db.lm2#L30638)

  * Установите жесткий предел размера heap для библиотеки. argument, равный нулю *, отключает ограничение жесткой heap. Отрицательный argument — это бездействующий argument, используемый * для получения return value, не затрагивая предел жесткой heap. * * return value — это значение предела жесткой heap непосредственно перед * вызовом этого интерфейса. * * Установка ограничения жесткой heap также активирует ограничение мягкой heap * и ограничивает предел мягкой heap, чтобы он не превышал * предел жесткой heap.

  **Форма вызова [`sqlite3_hard_heap_limit64`](../../docs/core_catalog/bindings/db.lm2#L30638):**

  ```lm2
  db\sql\sqlite3\hard_heap_limit64(input_N)
  ```

  **Реализация C:** [sqlite3.c:31963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-31963)

  Источник: [sqlite3.c:31951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-31951) · [sqlite3.h:7484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-7484) · [Адаптер LMX: db.lm2:30629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-30629)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_96addae727b9c47b).

  **По теме:** [DevDocs: sqlite3_hard_heap_limit64](https://devdocs.io/sqlite/c3ref/hard_heap_limit64) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_hard_heap_limit64](https://www.sqlite.org/c3ref/hard_heap_limit64.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\limit`](../../docs/core_catalog/bindings/db.lm2#L27223)

  Ограничения времени выполнения

  **Форма вызова [`sqlite3_limit`](../../docs/core_catalog/bindings/db.lm2#L27223):**

  ```lm2
  db\sql\sqlite3\limit(input_arg1 input_id input_newVal)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Run-time Limits

  This interface allows the size of various constructs to be limited on a connection by connection basis. The first parameter is the database connection whose limit is to be set or queried. The second parameter is one of the limit categories that define a class of constructs to be size limited. The third parameter is the new limit for that construct.

  If the new limit is a negative number, the limit is unchanged. For each limit category SQLITE_LIMIT_<i>NAME</i> there is a hard upper bound (`limits`) set at compile-time by a C preprocessor macro called SQLITE_MAX_<i>NAME</i> (`limits`). (The "_LIMIT_" in the name is changed to "_MAX_".) Attempts to increase a limit above its hard upper bound are silently truncated to the hard upper bound.

  Regardless of whether or not the limit was changed, the `sqlite3_limit()` interface returns the prior value of the limit. Hence, to find the current value of a limit without changing it, simply invoke this interface with the third parameter set to -1.

  Run-time limits are intended for use in applications that manage both their own internal database and also databases that are controlled by untrusted external sources. An example application might be a web browser that has its own databases for storing history and separate databases controlled by JavaScript applications downloaded off the Internet. The internal databases can be given the large, default limits.

  Databases managed by external sources can be given much smaller limits designed to prevent a denial of service attack. Developers might also want to use the `sqlite3_set_authorizer()` interface to further control untrusted SQL. The size of the database created by an untrusted script can be contained using the max_page_count PRAGMA.

  New run-time limit categories may be added in future releases.

  Change the value of a limit.  Report the old value.
  * If an invalid limit index is supplied, report -1.
  * Make no changes but still report the old value if the
  * new limit is negative.
  *
  * A new lower limit does not shrink existing constructs.
  * It merely prevents new constructs that exceed the limit
  * from forming.

  </details>

  **Реализация C:** [sqlite3.c:191407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-191407)

  Источник: [sqlite3.c:191397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-191397) · [sqlite3.h:4342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4342) · [Адаптер LMX: db.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27211)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_55cb1f20c8f9f1e2).

  **По теме:** [DevDocs: sqlite3_limit](https://devdocs.io/sqlite/c3ref/limit) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_limit](https://www.sqlite.org/c3ref/limit.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\soft_heap_limit`](../../docs/core_catalog/bindings/db.lm2#L25069)

  Устаревший интерфейс мягкого ограничения heap устарел

  **Форма вызова [`sqlite3_soft_heap_limit`](../../docs/core_catalog/bindings/db.lm2#L25069):**

  ```lm2
  db\sql\sqlite3\soft_heap_limit(input_N)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Deprecated Soft Heap Limit Interface DEPRECATED

  This is a deprecated version of the `sqlite3_soft_heap_limit64()` interface. This routine is provided for historical compatibility only. All new applications should use the `sqlite3_soft_heap_limit64()` interface rather than this one.

  </details>

  **Реализация C:** [sqlite3.c:31946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-31946)

  Источник: [sqlite3.h:7486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-7486) · [Адаптер LMX: db.lm2:25062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25062) · [sqlite3.h:7495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-7495) · [Адаптер LMX: db.lm2:25062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25062)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_51f30e3e2f6cc9a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\soft_heap_limit64`](../../docs/core_catalog/bindings/db.lm2#L30647)

  наложить ограничение на размер heap

  **Форма вызова [`sqlite3_soft_heap_limit64`](../../docs/core_catalog/bindings/db.lm2#L30647):**

  ```lm2
  db\sql\sqlite3\soft_heap_limit64(input_N)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Impose A Limit On Heap Size

  These interfaces impose limits on the amount of heap memory that will be used by all database connections within a single process.

  The sqlite3_soft_heap_limit64() interface sets and/or queries the soft limit on the amount of heap memory that may be allocated by SQLite. SQLite strives to keep heap memory utilization below the soft heap limit by reducing the number of pages held in the page cache as heap memory usages approaches the limit. The soft heap limit is "soft" because even though SQLite strives to stay below the limit, it will exceed the limit rather than generate an `SQLITE_NOMEM` error. In other words, the soft heap limit is advisory only.

  The sqlite3_hard_heap_limit64(N) interface sets a hard upper bound of N bytes on the amount of memory that will be allocated. The sqlite3_hard_heap_limit64(N) interface is similar to sqlite3_soft_heap_limit64(N) except that memory allocations will fail when the hard heap limit is reached.

  The return value from both sqlite3_soft_heap_limit64() and sqlite3_hard_heap_limit64() is the size of the heap limit prior to the call, or negative in the case of an error. If the argument N is negative then no change is made to the heap limit. Hence, the current size of heap limits can be determined by invoking sqlite3_soft_heap_limit64(-1) or sqlite3_hard_heap_limit(-1).

  Setting the heap limits to zero disables the heap limiter mechanism.

  The soft heap limit may not be greater than the hard heap limit. If the hard heap limit is enabled and if sqlite3_soft_heap_limit(N) is invoked with a value of N that is greater than the hard heap limit, the soft heap limit is set to the value of the hard heap limit. The soft heap limit is automatically enabled whenever the hard heap limit is enabled. When sqlite3_hard_heap_limit64(N) is invoked and the soft heap limit is outside the range of 1..N, then the soft heap limit is set to N. Invoking sqlite3_soft_heap_limit64(0) when the hard heap limit is enabled makes the soft heap limit equal to the hard heap limit.

  The memory allocation limits can also be adjusted using PRAGMA soft_heap_limit and PRAGMA hard_heap_limit.

  The heap limits are not enforced in the current implementation if one or more of following conditions are true:

  -  The limit value is set to zero.
  -  Memory accounting is disabled using a combination of the `sqlite3_config`(`SQLITE_CONFIG_MEMSTATUS`,...) start-time option and the `SQLITE_DEFAULT_MEMSTATUS` compile-time option.
  -  An alternative page cache implementation is specified using `sqlite3_config`(`SQLITE_CONFIG_PCACHE2`,...).
  -  The page cache allocates from its own memory pool supplied by `sqlite3_config`(`SQLITE_CONFIG_PAGECACHE`,...) rather than from the heap.

  The circumstances under which SQLite will enforce the heap limits may change in future releases of SQLite.

  Set the soft heap-size limit for the library.  An argument of
  * zero disables the limit.  A negative argument is a no-op used to
  * obtain the return value.
  *
  * The return value is the value of the heap limit just before this
  * interface was called.
  *
  * If the hard heap limit is enabled, then the soft heap limit cannot
  * be disabled nor raised above the hard heap limit.

  </details>

  **Реализация C:** [sqlite3.c:31921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-31921)

  Источник: [sqlite3.c:31910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-31910) · [sqlite3.h:7419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-7419) · [Адаптер LMX: db.lm2:30629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-30629)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_f5f0c1e1305103c7).

  **По теме:** [DevDocs: sqlite3_soft_heap_limit64](https://devdocs.io/sqlite/c3ref/hard_heap_limit64) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_soft_heap_limit64](https://www.sqlite.org/c3ref/hard_heap_limit64.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\uri_boolean`](../../docs/core_catalog/bindings/db.lm2#L28745)

  **Форма вызова [`sqlite3_uri_boolean`](../../docs/core_catalog/bindings/db.lm2#L28745):**

  ```lm2
  db\sql\sqlite3\uri_boolean(input_z input_zParam input_bDefault)
  ```

  **Реализация C:** [sqlite3.c:193320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193320)

  Источник: [sqlite3.h:4109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4109) · [Адаптер LMX: db.lm2:28735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28735)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_5900abc2d7735c9b).

  **По теме:** [DevDocs: sqlite3_uri_boolean](https://devdocs.io/sqlite/c3ref/uri_boolean) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_uri_boolean](https://www.sqlite.org/c3ref/uri_boolean.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\uri_int64`](../../docs/core_catalog/bindings/db.lm2#L28761)

  **Форма вызова [`sqlite3_uri_int64`](../../docs/core_catalog/bindings/db.lm2#L28761):**

  ```lm2
  db\sql\sqlite3\uri_int64(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [sqlite3.c:193329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193329)

  Источник: [sqlite3.h:4110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4110) · [Адаптер LMX: db.lm2:28750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28750)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_fb2baf64b4c94840).

  **По теме:** [DevDocs: sqlite3_uri_int64](https://devdocs.io/sqlite/c3ref/uri_boolean) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_uri_int64](https://www.sqlite.org/c3ref/uri_boolean.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\uri_key`](../../docs/core_catalog/bindings/db.lm2#L28774)

  **Форма вызова [`sqlite3_uri_key`](../../docs/core_catalog/bindings/db.lm2#L28774):**

  ```lm2
  db\sql\sqlite3\uri_key(input_z input_N)
  ```

  **Реализация C:** [sqlite3.c:193306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193306)

  Источник: [sqlite3.h:4111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4111) · [Адаптер LMX: db.lm2:28766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28766)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_f8e6219babec8ef6).

  **По теме:** [DevDocs: sqlite3_uri_key](https://devdocs.io/sqlite/c3ref/uri_boolean) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_uri_key](https://www.sqlite.org/c3ref/uri_boolean.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)
