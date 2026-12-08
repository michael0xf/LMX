# Диагностика и ресурсы

Диагностика и ресурсы — библиотеки Apache APR-util, libpq и SQLite.

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\sql`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SQLite | [Справка](../../docs/core_catalog/bindings/base_sqlite3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L24690) | Встраиваемые SQL-базы, подготовленные запросы, транзакции и расширения. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L21313) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libpq | [Справка](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L21951) | Подключение к PostgreSQL, выполнение SQL-запросов и чтение результатов. |

<a id="purpose-diagnostics"></a>
## Диагностика и ресурсы

Коды и сообщения ошибок читают из того объекта, где выполнялась операция. Отмена запроса, настройка ресурсов и сведения о версии дополняют диагностику, но не заменяют проверку результата самого вызова.

### Коды, сообщения и статусы

| Аргументы | Назначение и использование |
| --- | --- |
| `conn`, `db`, `handle` | Открытое соединение с базой данных, в котором выполняется операция. |
| `driver` | Driver выбирает реализацию SQL-доступа APR; pool задаёт время жизни создаваемых объектов APR. |
| `conn`, `db`, `cancelConn`, `errnum`, `errcode`, `zErrMsg` | Соединение/объект отмены и диагностика операции. errbuf с errbufsize предоставляет место для текста ошибки отмены. |
| `op`, `pCurrent`, `pHighwater`, `resetFlag`, `status`, `verbosity`, `show_context` | Код измеряемого показателя, места для текущего/пикового значения и флаг сброса пика; verbosity/show_context выбирают подробность сообщения. |

- [`db\sql\PQcancelErrorMessage`](../../docs/core_catalog/bindings/db.lm2#L24152)

  PQcancelErrorMessage

  **Форма вызова [`PQcancelErrorMessage`](../../docs/core_catalog/bindings/db.lm2#L24152):**

  ```lm2
  db\sql\postgresql_libpq\PQcancelErrorMessage(input_cancelConn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-cancel.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-325)

  Источник: [fe-cancel.c:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L318) · [libpq-fe.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L381)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_c6fb27c4eff24317).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancelErrorMessage](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQcancelStatus`](../../docs/core_catalog/bindings/db.lm2#L24132)

  PQcancelStatus

  **Форма вызова [`PQcancelStatus`](../../docs/core_catalog/bindings/db.lm2#L24132):**

  ```lm2
  db\sql\postgresql_libpq\PQcancelStatus(input_cancelConn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-cancel.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-302)

  Источник: [fe-cancel.c:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L296) · [libpq-fe.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L379)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_977960365a229020).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancelStatus](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQerrorMessage`](../../docs/core_catalog/bindings/db.lm2#L24253)

  **Фрагмент исходного примера:**

  ```c
  conn = PQconnectdb(conninfo);

  /* Check to see that the backend connection was successfully made */
  if (PQstatus(conn) != CONNECTION_OK)
  {
          fprintf(stderr, "%s", PQerrorMessage(conn));
          exit_nicely(conn);
  }

  /* Set always-secure search path, so malicious users can't take control. */
  res = PQexec(conn,
                           "SELECT pg_catalog.set_config('search_path', '', false)");
  if (PQresultStatus(res) != PGRES_TUPLES_OK)
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp). Пример не запускался (NOT_RUN). Условия запуска: PostgreSQL и conninfo в argv либо переменных окружения PG*; по умолчанию dbname=postgres.

  **Форма вызова [`PQerrorMessage`](../../docs/core_catalog/bindings/db.lm2#L24253):**

  ```lm2
  db\sql\postgresql_libpq\PQerrorMessage(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:7644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7644)

  Источник: [libpq-fe.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L414) · [testlibpq.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_54127c46fd5b2190).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQerrorMessage](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQpipelineStatus`](../../docs/core_catalog/bindings/db.lm2#L24180)

  **Форма вызова [`PQpipelineStatus`](../../docs/core_catalog/bindings/db.lm2#L24180):**

  ```lm2
  db\sql\postgresql_libpq\PQpipelineStatus(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:7688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7688)

  Источник: [libpq-fe.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L417)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_a1726c6d25f486d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQpipelineStatus](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQresStatus`](../../docs/core_catalog/bindings/db.lm2#L21979)

  **Форма вызова [`PQresStatus`](../../docs/core_catalog/bindings/db.lm2#L21979):**

  ```lm2
  db\sql\postgresql_libpq\PQresStatus(input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:3450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3450)

  Источник: [libpq-fe.h:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L583)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_531a7731b7f2a7e5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresStatus](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetErrorContextVisibility`](../../docs/core_catalog/bindings/db.lm2#L22614)

  Установите видимость CONTEXT для PQerrorMessage и PQresultErrorMessage.

  **Форма вызова [`PQsetErrorContextVisibility`](../../docs/core_catalog/bindings/db.lm2#L22614):**

  ```lm2
  db\sql\postgresql_libpq\PQsetErrorContextVisibility(input_conn input_show_context)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:7796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7796)

  Источник: [libpq-fe.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L449) · [libpq-fe.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L450)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_d6ef48a0451aaa70).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetErrorContextVisibility](https://www.postgresql.org/docs/18/libpq-control.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetErrorVerbosity`](../../docs/core_catalog/bindings/db.lm2#L22659)

  Установите уровень детализации для PQerrorMessage и PQresultErrorMessage.

  **Форма вызова [`PQsetErrorVerbosity`](../../docs/core_catalog/bindings/db.lm2#L22659):**

  ```lm2
  db\sql\postgresql_libpq\PQsetErrorVerbosity(input_conn input_verbosity)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:7784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7784)

  Источник: [libpq-fe.h:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L446) · [libpq-fe.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L447)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_07be57f94f2e4840).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetErrorVerbosity](https://www.postgresql.org/docs/18/libpq-control.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetNoticeProcessor`](../../docs/core_catalog/bindings/db.lm2#L22673)

  **Форма вызова [`PQsetNoticeProcessor`](../../docs/core_catalog/bindings/db.lm2#L22673):**

  ```lm2
  db\sql\postgresql_libpq\PQsetNoticeProcessor(input_conn input_proc input_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:7825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7825)

  Источник: [libpq-fe.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L457)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_9d0efff01db42379).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetNoticeProcessor](https://www.postgresql.org/docs/18/libpq-notice-processing.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetNoticeReceiver`](../../docs/core_catalog/bindings/db.lm2#L22688)

  Переопределить процедуры обработки уведомлений по умолчанию

  **Форма вызова [`PQsetNoticeReceiver`](../../docs/core_catalog/bindings/db.lm2#L22688):**

  ```lm2
  db\sql\postgresql_libpq\PQsetNoticeReceiver(input_conn input_proc input_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:7808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7808)

  Источник: [libpq-fe.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L453) · [libpq-fe.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L454)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_7052b33d44523309).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetNoticeReceiver](https://www.postgresql.org/docs/18/libpq-notice-processing.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\dbd_error`](../../docs/core_catalog/bindings/db.lm2#L21536)

  apr_dbd_error: получить текущее сообщение об ошибке (если есть)

  **Результат:** текущее сообщение об ошибке базы данных или сообщение об errnum (зависит от реализации, игнорируется ли errnum)

  **Форма вызова [`apr_dbd_error`](../../docs/core_catalog/bindings/db.lm2#L21536):**

  ```lm2
  db\sql\apr_util\dbd_error(input_driver input_handle input_errnum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_dbd.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-354)

  Источник: [apr_dbd.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L344) · [apr_dbd.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L352)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_3deef951a4aaabff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\errcode`](../../docs/core_catalog/bindings/db.lm2#L28995)

  * CAPI3REF: error code и сообщения * METHOD: sqlite3 * * ^Если последний вызов sqlite3_* API , связанный с * [соединением с базой данных] D, завершился неудачно, то интерфейс sqlite3_errcode(D) * возвращает числовой [код результата] или [расширенный код результата] для этого * API звонок. * ^Интерфейс sqlite3_extended_errcode() * тот же, за исключением того, что он всегда возвращает * [расширенный код результата], даже если расширенные коды результата * отключены. * * Значения, возвращаемые function sqlite3_errcode() и/или * sqlite3_extended_errcode(), могут меняться при каждом вызове API. * За исключением некоторых интерфейсов, которые гарантированно никогда * не изменят значение error code. К интерфейсам, * сохраняющим error code, относятся следующие: * * <ul> * <li> sqlite3_errcode() * <li> sqlite3_extended_errcode() * <li> sqlite3_errmsg() * <li> sqlite3_errmsg16() * <li> sqlite3_error_offset() * <li> sqlite3_db_handle() * </ul> * * ^sqlite3_errmsg() и sqlite3_errmsg16() возвращают * текст на английском языке, описывающий ошибку, в виде UTF-8  или UTF-16  соответственно, * или NULL, если сообщение об ошибке отсутствует. * (Смотрите, как SQLite обрабатывает [invalid UTF] для исключений из этого правила.) * ^(memory для хранения string сообщения об ошибке управляется внутри. * Приложению не нужно беспокоиться об освобождении результата. * Однако string ошибки может быть перезаписана или освобождена * при последующих вызовах других function интерфейса SQLite.)^ * * ^Интерфейс sqlite3_errstr(E) возвращает Текст на английском языке *, описывающий [результирующий код] E, как UTF-8,  или NULL, если E не является * кодом результата, для которого доступно текстовое сообщение об ошибке. * ^(memory для хранения string сообщения об ошибке управляется внутри * и не должна освобождаться приложением)^. * * ^Если самая последняя ошибка ссылается на определенный token во входных данных * SQL, интерфейс sqlite3_error_offset() возвращает offset в byte * начала этого token. ^offset byte, возвращаемое * sqlite3_error_offset(), предполагает, что входной SQL равен UTF-8. * ^Если самая последняя ошибка не ссылается на конкретный token во входном * SQL, то function sqlite3_error_offset() возвращает -1. * * Когда используется сериализованный [режим потоковой обработки], может * случиться так, что вторая ошибка произойдет в отдельном thread между * временем первой ошибки и вызовом этих интерфейсов. * Когда это произойдет, будет сообщено о второй ошибке, поскольку эти * интерфейсы всегда сообщают самый последний результат. Чтобы избежать * этого, каждый thread может получить эксклюзивное использование [соединения с базой данных] D *, вызвав [sqlite3_mutex_enter]([sqlite3_db_mutex](D)) перед тем, как начать * использовать D, и вызвав [sqlite3_mutex_leave]([sqlite3_db_mutex](D)) после * того, как все вызовы перечисленных здесь интерфейсов будут завершены. * * Если интерфейс выходит из строя с помощью SQLITE_MISUSE, это означает, что интерфейс * был неправильно вызван приложением. В этом случае error code и сообщение * могут быть установлены или не установлены.

  **Форма вызова [`sqlite3_errcode`](../../docs/core_catalog/bindings/db.lm2#L28995):**

  ```lm2
  db\sql\sqlite3\errcode(input_db)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:191205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-191205)

  Источник: [sqlite3.c:191201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L191201) · [sqlite3.h:4217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4217)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3a41c2c7a2bb8ef4).

  **По теме:** [DevDocs: sqlite3_errcode](https://devdocs.io/sqlite/c3ref/errcode) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_errcode](https://www.sqlite.org/c3ref/errcode.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\errmsg`](../../docs/core_catalog/bindings/db.lm2#L28783)

  * Вернуть UTF-8 encoded объяснение самой последней * ошибки на английском языке.

  **Форма вызова [`sqlite3_errmsg`](../../docs/core_catalog/bindings/db.lm2#L28783):**

  ```lm2
  db\sql\sqlite3\errmsg(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:191097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-191097)

  Источник: [sqlite3.c:191093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L191093) · [sqlite3.h:4283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4283)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_47f0e635e097b535).

  **По теме:** [DevDocs: sqlite3_errmsg](https://devdocs.io/sqlite/c3ref/errcode) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_errmsg](https://www.sqlite.org/c3ref/errcode.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\errmsg16`](../../docs/core_catalog/bindings/db.lm2#L28794)

  * Вернуть UTF-16 encoded объяснение самой последней * ошибки на английском языке.

  **Форма вызова [`sqlite3_errmsg16`](../../docs/core_catalog/bindings/db.lm2#L28794):**

  ```lm2
  db\sql\sqlite3\errmsg16(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:191163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-191163)

  Источник: [sqlite3.c:191159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L191159) · [sqlite3.h:4284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4284)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_d3234185f038b2b5).

  **По теме:** [DevDocs: sqlite3_errmsg16](https://devdocs.io/sqlite/c3ref/errcode) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_errmsg16](https://www.sqlite.org/c3ref/errcode.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\error_offset`](../../docs/core_catalog/bindings/db.lm2#L29002)

  * Возвращает offset в byte последней ошибки.

  **Форма вызова [`sqlite3_error_offset`](../../docs/core_catalog/bindings/db.lm2#L29002):**

  ```lm2
  db\sql\sqlite3\error_offset(input_db)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:191146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-191146)

  Источник: [sqlite3.c:191143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L191143) · [sqlite3.h:4286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4286)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_f81c9edd8e5ea845).

  **По теме:** [DevDocs: sqlite3_error_offset](https://devdocs.io/sqlite/c3ref/errcode) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_error_offset](https://www.sqlite.org/c3ref/errcode.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\errstr`](../../docs/core_catalog/bindings/db.lm2#L24885)

  * Возвращает string, описывающую тип ошибки, указанный в argument *. На данный момент это просто вызывает внутреннюю function sqlite3ErrStr() *.

  **Форма вызова [`sqlite3_errstr`](../../docs/core_catalog/bindings/db.lm2#L24885):**

  ```lm2
  db\sql\sqlite3\errstr(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:191250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-191250)

  Источник: [sqlite3.c:191245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L191245) · [sqlite3.h:4285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4285)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_bc0dd4055d49cc95).

  **По теме:** [DevDocs: sqlite3_errstr](https://devdocs.io/sqlite/c3ref/errcode) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_errstr](https://www.sqlite.org/c3ref/errcode.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\extended_errcode`](../../docs/core_catalog/bindings/db.lm2#L29008)

  **Форма вызова [`sqlite3_extended_errcode`](../../docs/core_catalog/bindings/db.lm2#L29008):**

  ```lm2
  db\sql\sqlite3\extended_errcode(input_db)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:191220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-191220)

  Источник: [sqlite3.h:4282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4282) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_185486f46934c531).

  **По теме:** [DevDocs: sqlite3_extended_errcode](https://devdocs.io/sqlite/c3ref/errcode) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_extended_errcode](https://www.sqlite.org/c3ref/errcode.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\set_errmsg`](../../docs/core_catalog/bindings/db.lm2#L26960)

  * CAPI3REF: установите error code и сообщение * METHOD: sqlite3 * * Установите error code handle базы данных, переданный в качестве первого argument *, в errcode, а сообщение об ошибке — в копию string с нулевым символом в конце * zErrMsg. Если zErrMsg передается NULL, то сообщение об ошибке устанавливается на * сообщение по умолчанию, связанное с предоставленным error code. Последующие * вызовы [sqlite3_errcode()] и [sqlite3_errmsg()] и им подобных будут * возвращать значения, установленные этой подпрограммой, вместо того, что было ранее * установлено самим SQLite. * * Эта function возвращает SQLITE_OK, если error code и сообщение об ошибке * успешно установлены, SQLITE_NOMEM, если происходит OOM, и SQLITE_MISUSE, если * handle базы данных равен NULL или недействителен. * * error code и сообщение, установленные этой подпрограммой, остаются в силе до тех пор, пока * они не будут изменены либо другим вызовом этой подпрограммы, либо пока они не будут * изменены самим SQLite, чтобы отразить результат некоторого * последующего вызова API. * * Эта function предназначена для использования расширениями или оболочками SQLite. Идея состоит в том, что расширение или оболочка могут использовать эту процедуру для установки сообщений об ошибках и error code и, таким образом, вести себя больше как базовая function SQLite * с точки зрения приложения.

  **Форма вызова [`sqlite3_set_errmsg`](../../docs/core_catalog/bindings/db.lm2#L26960):**

  ```lm2
  db\sql\sqlite3\set_errmsg(input_db input_errcode input_zErrMsg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:191127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-191127)

  Источник: [sqlite3.c:191120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L191120) · [sqlite3.h:4288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4288)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_203900cc7807ae42).

  **По теме:** [DevDocs: sqlite3_set_errmsg](https://devdocs.io/sqlite/c3ref/set_errmsg) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_set_errmsg](https://www.sqlite.org/c3ref/set_errmsg.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\status`](../../docs/core_catalog/bindings/db.lm2#L25171)

  * CAPI3REF: Статус выполнения SQLite * * ^Эти интерфейсы используются для получения информации о состоянии выполнения * о производительности SQLite и, при необходимости, для сброса различных * отметок высокого уровня. ^Первый argument — это integer код * конкретного parameter, который необходимо измерить. ^(Распознанные integer коды * имеют вид [parameter состояния | SQLITE_STATUS_...].)^ * ^Текущее значение parameter возвращается в *pCurrent. * ^Наивысшее записанное значение возвращается в *pHighwater. ^Если * resetFlag истинно, то наибольшее значение записи сбрасывается после записи * *pHighwater. ^(Некоторые parameter не записывают наибольшее * значение. Для этих parameter * ничего не записывается в *pHighwater, а resetFlag игнорируется.)^ * ^(Другие parameter записывают только верхнюю отметку, а не текущее * значение. Для этих последних parameter ничего не записывается в *pCurrent.)^ * * ^sqlite3_status() и Подпрограммы sqlite3_status64() возвращают * SQLITE_OK в случае успеха и ненулевой [error code] в случае неудачи. * * Если текущее значение или верхняя отметка слишком велики, чтобы * быть представлены integer 32, то значения, возвращаемые * sqlite3_status(), не определены. * * См. также: [sqlite3_db_status()]

  **Форма вызова [`sqlite3_status`](../../docs/core_catalog/bindings/db.lm2#L25171):**

  ```lm2
  db\sql\sqlite3\status(input_op input_pCurrent input_pHighwater input_resetFlag)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:25467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-25467)

  Источник: [sqlite3.h:9007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9007) · [sqlite3.h:9033](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9033)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_38a71dea6fe37e55).

  **По теме:** [DevDocs: sqlite3_status](https://devdocs.io/sqlite/c3ref/status) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_status](https://www.sqlite.org/c3ref/status.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\status64`](../../docs/core_catalog/bindings/db.lm2#L25188)

  * Информация о состоянии запроса.

  **Форма вызова [`sqlite3_status64`](../../docs/core_catalog/bindings/db.lm2#L25188):**

  ```lm2
  db\sql\sqlite3\status64(input_op input_pCurrent input_pHighwater input_resetFlag)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:25442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-25442)

  Источник: [sqlite3.c:25439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L25439) · [sqlite3.h:9034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9034)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_4bdc0b2d47500fa6).

  **По теме:** [DevDocs: sqlite3_status64](https://devdocs.io/sqlite/c3ref/status) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_status64](https://www.sqlite.org/c3ref/status.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\str_errcode`](../../docs/core_catalog/bindings/db.lm2#L29514)

  * CAPI3REF: Статус динамической string * METHOD: sqlite3_str * * Эти интерфейсы возвращают текущий статус object [sqlite3_str]. * * ^Если при построении динамической string * в sqlite3_str X возникли какие-либо ошибки, то method [sqlite3_str_errcode(X)] вернет * соответствующий error code. ^method [sqlite3_str_errcode(X)] возвращает * [SQLITE_NOMEM] после любой ошибки нехватки memory, или * [SQLITE_TOOBIG], если размер динамической string превышает * [SQLITE_MAX_LENGTH], или [SQLITE_OK], если ошибок не было. * * ^method [sqlite3_str_length(X)] возвращает текущую длину в byte * динамической string, создаваемой в object [sqlite3_str] X. * ^Длина, возвращаемая [sqlite3_str_length(X)], не включает * byte с нулевым завершением. * * ^method [sqlite3_str_value(X)] возвращает pointer на текущее * содержимое создаваемой динамической string в X. Значение *, возвращаемое [sqlite3_str_value(X)], управляется object sqlite3_str X * и может быть освобождено или изменено любым последующим method в том же * [sqlite3_str] object. Приложения не должны использовать pointer, возвращаемый * [sqlite3_str_value(X)] после любого последующего вызова method для того же * object. ^Приложения могут изменять содержимое string, возвращаемой * функцией [sqlite3_str_value(X)] при условии, что они не записывают никакие byte * за пределами диапазона от 0 до [sqlite3_str_length(X)] и не читают и * не записывают ни одного byte после любого последующего вызова method sqlite3_str.

  **Форма вызова [`sqlite3_str_errcode`](../../docs/core_catalog/bindings/db.lm2#L29514):**

  ```lm2
  db\sql\sqlite3\str_errcode(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:34107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34107)

  Источник: [sqlite3.c:34106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34106) · [sqlite3.h:8974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8974)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_64b99ade2e223050).

  **По теме:** [DevDocs: sqlite3_str_errcode](https://devdocs.io/sqlite/c3ref/str_errcode) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_str_errcode](https://www.sqlite.org/c3ref/str_errcode.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

### Отмена и завершение запроса

| Аргументы | Назначение и использование |
| --- | --- |
| `conn` | Открытое соединение с базой данных, в котором выполняется операция. |
| `conn`, `cancelConn`, `cancel`, `errbuf`, `errbufsize` | Соединение/объект отмены и диагностика операции. errbuf с errbufsize предоставляет место для текста ошибки отмены. |

- [`db\sql\PQcancel`](../../docs/core_catalog/bindings/db.lm2#L22533)

  устаревшая версия PQcancelBlocking, но безопасная для сигналов

  **Форма вызова [`PQcancel`](../../docs/core_catalog/bindings/db.lm2#L22533):**

  ```lm2
  db\sql\postgresql_libpq\PQcancel(input_cancel input_errbuf input_errbufsize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-cancel.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-548)

  Источник: [fe-cancel.c:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L527) · [libpq-fe.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L392)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_fa9c4e69f0a819e8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancel](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-DEPRECATED) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQcancelBlocking`](../../docs/core_catalog/bindings/db.lm2#L23858)

  отправить запрос на отмену блокировки

  **Форма вызова [`PQcancelBlocking`](../../docs/core_catalog/bindings/db.lm2#L23858):**

  ```lm2
  db\sql\postgresql_libpq\PQcancelBlocking(input_cancelConn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-cancel.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-190)

  Источник: [fe-cancel.c:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L183) · [libpq-fe.h:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L374)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_70eae5f8c63379e6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancelBlocking](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQcancelCreate`](../../docs/core_catalog/bindings/db.lm2#L24033)

  Создайте PGcancelConn, который будет использоваться для отмены запроса к данному PGconn.

  **Форма вызова [`PQcancelCreate`](../../docs/core_catalog/bindings/db.lm2#L24033):**

  ```lm2
  db\sql\postgresql_libpq\PQcancelCreate(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-cancel.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-68)

  Источник: [fe-cancel.c:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L58) · [libpq-fe.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L368)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_9f97df9e67db915e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancelCreate](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQcancelFinish`](../../docs/core_catalog/bindings/db.lm2#L23873)

  PQcancelFinish

  **Форма вызова [`PQcancelFinish`](../../docs/core_catalog/bindings/db.lm2#L23873):**

  ```lm2
  db\sql\postgresql_libpq\PQcancelFinish(input_cancelConn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-cancel.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-353)

  Источник: [fe-cancel.c:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L347) · [libpq-fe.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L383)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_3e0829bd7543e63f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancelFinish](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQcancelPoll`](../../docs/core_catalog/bindings/db.lm2#L23848)

  опросить неблокирующий запрос на отмену

  **Форма вызова [`PQcancelPoll`](../../docs/core_catalog/bindings/db.lm2#L23848):**

  ```lm2
  db\sql\postgresql_libpq\PQcancelPoll(input_cancelConn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-cancel.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-226)

  Источник: [fe-cancel.c:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L220) · [libpq-fe.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L377)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_8994332913ba2743).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancelPoll](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQcancelSocket`](../../docs/core_catalog/bindings/db.lm2#L24142)

  PQcancelSocket

  **Форма вызова [`PQcancelSocket`](../../docs/core_catalog/bindings/db.lm2#L24142):**

  ```lm2
  db\sql\postgresql_libpq\PQcancelSocket(input_cancelConn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-cancel.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-313)

  Источник: [fe-cancel.c:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L307) · [libpq-fe.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L380)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_4968037a8dbc9cbd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancelSocket](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQcancelStart`](../../docs/core_catalog/bindings/db.lm2#L23864)

  выдать запрос на отмену неблокирующим способом

  **Форма вызова [`PQcancelStart`](../../docs/core_catalog/bindings/db.lm2#L23864):**

  ```lm2
  db\sql\postgresql_libpq\PQcancelStart(input_cancelConn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-cancel.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-204)

  Источник: [fe-cancel.c:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L197) · [libpq-fe.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L371)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_fa5e0b3a6fa019d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancelStart](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQconsumeInput`](../../docs/core_catalog/bindings/db.lm2#L23915)

  Потребляйте все доступные входные данные из серверной части. 0 возврат: какая-то проблема. 1 возврат: нет проблем.

  **Фрагмент исходного примера:**

  ```c
          fprintf(stderr, "select() failed: %s\n", strerror(errno));
          exit_nicely(conn);
  }

  /* Now check for input */
  PQconsumeInput(conn);
  while ((notify = PQnotifies(conn)) != NULL)
  {
          fprintf(stderr,
                          "ASYNC NOTIFY of '%s' received from backend PID %d\n",
                          notify->relname, notify->be_pid);
          PQfreemem(notify);
          nnotifies++;
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp). Пример не запускался (NOT_RUN). Условия запуска: PostgreSQL и четыре команды NOTIFY TBL2 из второго клиента; дополнительный SQL-файл показывает вариант с rule.

  **Форма вызова [`PQconsumeInput`](../../docs/core_catalog/bindings/db.lm2#L23915):**

  ```lm2
  db\sql\postgresql_libpq\PQconsumeInput(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:2001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2001)

  Источник: [fe-exec.c:1995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L1995) · [libpq-fe.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L534)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_821206aeb06f01c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconsumeInput](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQflush`](../../docs/core_catalog/bindings/db.lm2#L23941)

  Принудительно записать buffer записи (или хотя бы попробовать)

  **Форма вызова [`PQflush`](../../docs/core_catalog/bindings/db.lm2#L23941):**

  ```lm2
  db\sql\postgresql_libpq\PQflush(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:4031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4031)

  Источник: [fe-exec.c:4029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L4029) · [libpq-fe.h:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L566)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_ce7407ccb78bc59e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQflush](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQfreeCancel`](../../docs/core_catalog/bindings/db.lm2#L23837)

  освободить structure отмены

  **Форма вызова [`PQfreeCancel`](../../docs/core_catalog/bindings/db.lm2#L23837):**

  ```lm2
  db\sql\postgresql_libpq\PQfreeCancel(input_cancel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-cancel.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-502)

  Источник: [fe-cancel.c:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L500) · [libpq-fe.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L389)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_36b664606c5510c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfreeCancel](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-DEPRECATED) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQrequestCancel`](../../docs/core_catalog/bindings/db.lm2#L23965)

  устаревшая версия PQcancel; не thread-safe

  **Форма вызова [`PQrequestCancel`](../../docs/core_catalog/bindings/db.lm2#L23965):**

  ```lm2
  db\sql\postgresql_libpq\PQrequestCancel(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-cancel.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-752)

  Источник: [fe-cancel.c:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L739) · [libpq-fe.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L395)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_24f9f58d02f19d73).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQrequestCancel](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-DEPRECATED) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsendFlushRequest`](../../docs/core_catalog/bindings/db.lm2#L23978)

  PQsendFlushRequest Отправьте серверу запрос на очистку buffer. Полезно в режиме конвейера, когда точка синхронизации нежелательна.

  **Форма вызова [`PQsendFlushRequest`](../../docs/core_catalog/bindings/db.lm2#L23978):**

  ```lm2
  db\sql\postgresql_libpq\PQsendFlushRequest(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:3402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3402)

  Источник: [fe-exec.c:3396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3396) · [libpq-fe.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L540)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_dc3d7031404d37d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendFlushRequest](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\interrupt`](../../docs/core_catalog/bindings/db.lm2#L28981)

  * CAPI3REF: Прерывание длительного запроса * METHOD: sqlite3 * * ^Эта function вызывает прерывание любой ожидающей операции с базой данных и * возврат ее при первой же возможности. Эта процедура обычно * вызывается в ответ на действие пользователя, например нажатие "Cancel" * или Ctrl-C, когда пользователь хочет немедленно остановить * длинную операцию запроса. * * ^Эту процедуру можно безопасно вызывать из thread, отличного от * thread, в котором в данный момент выполняется операция с базой данных. Но * небезопасно вызывать эту подпрограмму с [соединением с базой данных], которое * закрыто или может закрыться до возврата sqlite3_interrupt(). * * ^Если операция SQL почти завершена в момент вызова * sqlite3_interrupt(), то у нее может не быть возможности * быть прерванной и она может продолжать завершаться. * * ^Прерванная операция SQL вернет [SQLITE_INTERRUPT]. * ^Если прерванная операция SQL является INSERT, UPDATE,  или DELETE *, которая находится внутри явной транзакции, то вся транзакция * будет автоматически отменена. * * ^Вызов sqlite3_interrupt(D) действует до тех пор, пока не будут завершены все текущие * SQL операторы для [соединения с базой данных] D. ^Любые новые операторы SQL, * которые запускаются после вызова sqlite3_interrupt() и до того, как * счетчик выполняемых операторов достигнет нуля, прерываются, как если бы они * выполнялись до вызова sqlite3_interrupt(). ^Новые операторы SQL, * которые запускаются после того, как счетчик выполняемых операторов достигает нуля, * не затрагиваются sqlite3_interrupt(). * ^Вызов sqlite3_interrupt(D), который происходит, когда нет выполняемых * операторов SQL, является пустым и не влияет на операторы SQL, * которые запускаются после возврата вызова sqlite3_interrupt(). * * ^Интерфейс [sqlite3_is_interrupted(D)] можно использовать для определения того, * действует ли в настоящий момент прерывание для [соединения с базой данных] D. * Он возвращает 1, если в данный момент действует прерывание, или 0 в противном случае.

  **Форма вызова [`sqlite3_interrupt`](../../docs/core_catalog/bindings/db.lm2#L28981):**

  ```lm2
  db\sql\sqlite3\interrupt(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:190283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190283)

  Источник: [sqlite3.c:190280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190280) · [sqlite3.h:2915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2915)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_e23d23fe7429275d).

  **По теме:** [DevDocs: sqlite3_interrupt](https://devdocs.io/sqlite/c3ref/interrupt) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_interrupt](https://www.sqlite.org/c3ref/interrupt.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\is_interrupted`](../../docs/core_catalog/bindings/db.lm2#L28861)

  * Возвращает true или false в зависимости от того, ожидает ли прерывание * соединение с базой данных.

  **Форма вызова [`sqlite3_is_interrupted`](../../docs/core_catalog/bindings/db.lm2#L28861):**

  ```lm2
  db\sql\sqlite3\is_interrupted(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:190299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190299)

  Источник: [sqlite3.c:190295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190295) · [sqlite3.h:2955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2955)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_f89fc10dad26500b).

  **По теме:** [DevDocs: sqlite3_is_interrupted](https://devdocs.io/sqlite/c3ref/interrupt) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_is_interrupted](https://www.sqlite.org/c3ref/interrupt.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

### Память и аллокаторы

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `varargs`, `arg4`, `ptr`, `resetFlag` | У sqlite3_malloc arg1 — размер, у free — адрес, у realloc arg1/arg2 — адрес и новый размер. В printf-вариантах позиции задают формат, буфер и значения по сигнатуре метода. |

- [`db\sql\PQfreemem`](../../docs/core_catalog/bindings/db.lm2#L23827)

  Для освобождения других выделенных результатов, таких как структуры PGnotify.

  **Фрагмент исходного примера:**

  ```c
          while ((notify = PQnotifies(conn)) != NULL)
          {
                  fprintf(stderr,
                                  "ASYNC NOTIFY of '%s' received from backend PID %d\n",
                                  notify->relname, notify->be_pid);
                  PQfreemem(notify);
                  nnotifies++;
                  PQconsumeInput(conn);
          }
  }

  fprintf(stderr, "Done.\n");

  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp). Пример не запускался (NOT_RUN). Условия запуска: PostgreSQL и четыре команды NOTIFY TBL2 из второго клиента; дополнительный SQL-файл показывает вариант с rule.

  **Форма вызова [`PQfreemem`](../../docs/core_catalog/bindings/db.lm2#L23827):**

  ```lm2
  db\sql\postgresql_libpq\PQfreemem(input_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:4063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4063)

  Источник: [fe-exec.c:4056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L4056) · [libpq-fe.h:625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L625)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_0deeb3a8e58729c6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfreemem](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\free`](../../docs/core_catalog/bindings/db.lm2#L28720)

  * Свободная memory, ранее полученная с помощью sqlite3Malloc().

  **Форма вызова [`sqlite3_free`](../../docs/core_catalog/bindings/db.lm2#L28720):**

  ```lm2
  db\sql\sqlite3\free(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:32217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-32217)

  Источник: [sqlite3.c:32214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L32214) · [sqlite3.h:3338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3338)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_5fa4c9e1cc5ba41b).

  **По теме:** [DevDocs: sqlite3_free](https://devdocs.io/sqlite/c3ref/free) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_free](https://www.sqlite.org/c3ref/free.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\free_table`](../../docs/core_catalog/bindings/db.lm2#L28744)

  **Форма вызова [`sqlite3_free_table`](../../docs/core_catalog/bindings/db.lm2#L28744):**

  ```lm2
  db\sql\sqlite3\free_table(input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:158862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-158862)

  Источник: [sqlite3.h:3212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3212) · [sqlite3.c:158863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L158863)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_0008331f4a3a97e8).

  **По теме:** [DevDocs: sqlite3_free_table](https://devdocs.io/sqlite/c3ref/free_table) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_free_table](https://www.sqlite.org/c3ref/free_table.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\malloc`](../../docs/core_catalog/bindings/db.lm2#L24898)

  * CAPI3REF: Подсистема распределения memory * * Ядро SQLite использует эти три процедуры для всех собственных * потребностей внутреннего распределения memory. "Core" в предыдущем предложении * не включает реализацию [VFS] для конкретной операционной системы. * Windows VFS использует собственные malloc() и free() для некоторых операций. * * ^Процедура sqlite3_malloc() возвращает pointer на блок * memory длиной не менее N byte, где N — parameter. * ^Если sqlite3_malloc() не может получить достаточно свободной * memory, она возвращает pointer NULL. ^Если parameter N до * sqlite3_malloc() равен нулю или отрицателен, то sqlite3_malloc() возвращает * pointer NULL. * * ^Процедура sqlite3_malloc64(N) работает так же, как * sqlite3_malloc(N), за исключением того, что N является unsigned 64-битным integer вместо * signed 32-битного integer. * * ^Вызов sqlite3_free() с pointer, ранее * возвращенным sqlite3_malloc() или sqlite3_realloc(), освобождает эту memory, * чтобы ее можно было использовать повторно. ^Программа sqlite3_free() * неактивна, если она вызывается с pointer NULL. Передача pointer NULL * в sqlite3_free() безвредна. После освобождения memory * не должна ни читаться, ни записываться. Даже чтение ранее освобожденной * memory может привести к сбою сегментации или другой серьезной ошибке. * Повреждение memory, ошибка сегментации или другая серьезная ошибка * может возникнуть, если sqlite3_free() вызывается с pointer, отличным от NULL, который * не был получен из sqlite3_malloc() или sqlite3_realloc(). * * ^Интерфейс sqlite3_realloc(X,N) пытается изменить размер * предыдущего memory allocation X так, чтобы он был не менее N byte. * ^Если parameter X для sqlite3_realloc(X,N) * является pointer NULL, то его поведение идентично вызову * sqlite3_malloc(N). * ^Если parameter N для sqlite3_realloc(X,N) равен нулю или * отрицателен, то поведение точно такое же, как при вызове * sqlite3_free(X). * ^sqlite3_realloc(X,N) возвращает pointer на memory allocation * размером не менее N byte или NULL, если memory недостаточно. * ^Если M — размер предыдущего выделения, то min(N,M) byte * предыдущего выделения копируются в начало buffer, возвращаемого * sqlite3_realloc(X,N), и предыдущее выделение освобождается. * ^Если sqlite3_realloc(X,N) возвращает NULL и N положительно, то * предыдущее выделение не освобождается. * * ^Интерфейс sqlite3_realloc64(X,N) работает так же, как * sqlite3_realloc(X,N), за исключением того, что N представляет собой 64-битное integer без знака, а не 32-битное integer со знаком. * * ^Если X — это memory allocation, ранее полученное с помощью sqlite3_malloc(), * sqlite3_malloc64(), sqlite3_realloc(),  или sqlite3_realloc64(), то * sqlite3_msize(X) возвращает размер этого memory allocation в byte. * ^Значение, возвращаемое sqlite3_msize(X), может быть больше, чем количество * byte, запрошенных при выделении X. ^Если X является pointer NULL, то * sqlite3_msize(X) возвращает ноль. Если X указывает на что-то, что не * является началом memory allocation, или если он указывает на ранее * допустимое memory allocation, которое теперь освобождено, то поведение * sqlite3_msize(X) является неопределенным и, возможно, вредным. * * ^memory, возвращаемая sqlite3_malloc(), sqlite3_realloc(), * sqlite3_malloc64(),  и sqlite3_realloc64() *, всегда выравнивается как минимум по границе byte 8 или по границе byte * 4, если используется опция времени компиляции [SQLITE_4_BYTE_ALIGNED_MALLOC] *. * * argument pointer на [sqlite3_free()] и [sqlite3_realloc()] * должны быть либо NULL, либо pointer, полученными в результате предыдущего * вызова [sqlite3_malloc()] или [sqlite3_realloc()], которые * еще не были выпущены. * * Приложение не должно читать или записывать какую-либо часть * блока memory после его освобождения с помощью * [sqlite3_free()] или [sqlite3_realloc()].

  **Форма вызова [`sqlite3_malloc`](../../docs/core_catalog/bindings/db.lm2#L24898):**

  ```lm2
  db\sql\sqlite3\malloc(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:32142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-32142)

  Источник: [sqlite3.c:32137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L32137) · [sqlite3.h:3259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3259)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_05fedbb2254059fa).

  **По теме:** [DevDocs: sqlite3_malloc](https://devdocs.io/sqlite/c3ref/free) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_malloc](https://www.sqlite.org/c3ref/free.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\malloc64`](../../docs/core_catalog/bindings/db.lm2#L30556)

  **Форма вызова [`sqlite3_malloc64`](../../docs/core_catalog/bindings/db.lm2#L30556):**

  ```lm2
  db\sql\sqlite3\malloc64(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:32148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-32148)

  Источник: [sqlite3.h:3335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3335) · [sqlite3.c:32148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L32148)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_956c26367beba6a0).

  **По теме:** [DevDocs: sqlite3_malloc64](https://devdocs.io/sqlite/c3ref/free) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_malloc64](https://www.sqlite.org/c3ref/free.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\memory_alarm`](../../docs/core_catalog/bindings/db.lm2#L28513)

  **Форма вызова [`sqlite3_memory_alarm`](../../docs/core_catalog/bindings/db.lm2#L28513):**

  ```lm2
  db\sql\sqlite3\memory_alarm(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:31898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-31898)

  Источник: [sqlite3.h:6057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6057)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_4f3044ac5f1062a1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\memory_highwater`](../../docs/core_catalog/bindings/db.lm2#L24922)

  * Возвращает максимальный объем memory, который когда-либо был * извлечен с момента начала этого процесса * или с момента последнего сброса.

  **Форма вызова [`sqlite3_memory_highwater`](../../docs/core_catalog/bindings/db.lm2#L24922):**

  ```lm2
  db\sql\sqlite3\memory_highwater(input_resetFlag)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:32034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-32034)

  Источник: [sqlite3.c:32029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L32029) · [sqlite3.h:3365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3365)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_0b8d7127c8a2e91e).

  **По теме:** [DevDocs: sqlite3_memory_highwater](https://devdocs.io/sqlite/c3ref/memory_highwater) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_memory_highwater](https://www.sqlite.org/c3ref/memory_highwater.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\memory_used`](../../docs/core_catalog/bindings/db.lm2#L28684)

  * CAPI3REF: Статистика memory allocator * * SQLite предоставляет эти два интерфейса для отчетов о состоянии * процедур [sqlite3_malloc()], [sqlite3_free()], and [sqlite3_realloc()] *, которые образуют встроенную подсистему распределения memory. * * ^Процедура [sqlite3_memory_used()] возвращает количество byte * свободной memory в данный момент (выделенной, но не освобожденной). * ^Процедура [sqlite3_memory_highwater()] возвращает максимальное * значение [sqlite3_memory_used()] с момента последнего сброса верхней отметки *. ^Значения, возвращаемые [sqlite3_memory_used()] и * [sqlite3_memory_highwater()] включают любые служебные данные, * добавленные SQLite в его реализации [sqlite3_malloc()], * но не служебные данные, добавленные любыми подпрограммами базовой системной библиотеки, * которые может вызывать [sqlite3_malloc()]. * * ^Отметка верхнего уровня memory сбрасывается на текущее значение * [sqlite3_memory_used()] тогда и только тогда, когда parameter * [sqlite3_memory_highwater()] имеет значение true. ^Значение, возвращаемое * функцией [sqlite3_memory_highwater(1)] , является высшей точкой * до сброса.

  **Форма вызова [`sqlite3_memory_used`](../../docs/core_catalog/bindings/db.lm2#L28684):**

  ```lm2
  db\sql\sqlite3\memory_used()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [sqlite3.c:32023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-32023)

  Источник: [sqlite3.c:32020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L32020) · [sqlite3.h:3341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3341)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_18e4c749ed01b616).

  **По теме:** [DevDocs: sqlite3_memory_used](https://devdocs.io/sqlite/c3ref/memory_highwater) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_memory_used](https://www.sqlite.org/c3ref/memory_highwater.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\mprintf`](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_4f38b9ae2f16c987)

  * CAPI3REF: function печати форматированных string * * Эти процедуры аналогичны function семейства "printf()" * из стандартной библиотеки C. * Эти процедуры понимают большинство распространенных parameter форматирования из * стандартной библиотеки printf() * ​​плюс некоторые дополнительные нестандартные format ([%q], [%Q], [%w] и [%z]). * Подробности смотрите в документации по [встроенному printf()]. * * ^Процедуры sqlite3_mprintf() и sqlite3_vmprintf() записывают свои * результаты в memory, полученные из [sqlite3_malloc64()]. * string, возвращаемые этими двумя процедурами, должны быть * освобождены с помощью [sqlite3_free()]. ^Обе подпрограммы возвращают * pointer NULL, если [sqlite3_malloc64()] не может выделить достаточно * memory для хранения результирующей string. * * ^(Процедура sqlite3_snprintf() похожа на "snprintf()" из * стандартной библиотеки C. Результат записывается в * buffer, предоставленный в качестве второго parameter, размер которого задается * первым parameter. Обратите внимание, что порядок * первых двух parameter обратный по сравнению с snprintf().)^ Это * историческая случайность, которую невозможно исправить без нарушения * обратной совместимости. ^(Обратите также внимание, что sqlite3_snprintf() * возвращает pointer на свой buffer вместо количества * символов, фактически записанных в buffer.)^ Мы признаем, что * количество записанных символов было бы более полезным возвращаемым * значением, но теперь мы не можем изменить реализацию sqlite3_snprintf() * без нарушения совместимости. * * ^Пока размер buffer больше нуля, sqlite3_snprintf() * гарантирует, что buffer всегда заканчивается нулем. ^Первый * parameter "n" — это общий размер buffer, включая место * для нулевого терминатора. Таким образом, самая длинная string, которую можно * записать полностью, будет состоять из n-1 символов. * * ^Процедура sqlite3_vsnprintf() представляет собой версию sqlite3_snprintf() с переменным числом аргументов. * * См. также: [встроенная function printf()], [function printf() SQL]

  **Форма вызова `sqlite3_mprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [sqlite3.c:34254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34254)

  Источник: [sqlite3.h:3214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3214) · [sqlite3.h:3254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3254)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_4f38b9ae2f16c987).

  **По теме:** [DevDocs: sqlite3_mprintf](https://devdocs.io/sqlite/c3ref/mprintf) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_mprintf](https://www.sqlite.org/c3ref/mprintf.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\mutex_alloc`](../../docs/core_catalog/bindings/db.lm2#L24911)

  * CAPI3REF: mutex * * Ядро SQLite использует эти процедуры для * синхронизации thread. Хотя они предназначены для внутреннего * использования SQLite, коду, связывающемуся с SQLite, * разрешено использовать любую из этих подпрограмм. * * Исходный код SQLite содержит несколько реализаций * этих процедур mutex. Соответствующая реализация * выбирается автоматически во время компиляции. Следующие * реализации доступны в ядре SQLite: * * <ul> * <li> SQLITE_MUTEX_PTHREADS * <li> SQLITE_MUTEX_W32 * <li> SQLITE_MUTEX_NOOP * </ul> * *  Реализация SQLITE_MUTEX_NOOP представляет собой набор процедур, * которые не выполняют реальной блокировки и подходят для использования * в однопоточном приложении. Реализации SQLITE_MUTEX_PTHREADS и * SQLITE_MUTEX_W32 подходят для использования в Unix * и Windows. * * * ^Процедура sqlite3_mutex_alloc() выделяет новый * mutex и возвращает pointer на него. ^Процедура sqlite3_mutex_alloc() * возвращает NULL, если не удается выделить запрошенный * mutex. argument sqlite3_mutex_alloc() должна быть одна из следующих * integer констант: * * <ul> * <li> SQLITE_MUTEX_FAST * <li> SQLITE_MUTEX_RECURSIVE * <li> SQLITE_MUTEX_STATIC_MAIN * <li> SQLITE_MUTEX_STATIC_MEM * <li> SQLITE_MUTEX_STATIC_OPEN * <li> SQLITE_MUTEX_STATIC_PRNG * <li> SQLITE_MUTEX_STATIC_LRU * <li> SQLITE_MUTEX_STATIC_PMEM * <li> SQLITE_MUTEX_STATIC_APP1 * <li> SQLITE_MUTEX_STATIC_APP2 * <li> SQLITE_MUTEX_STATIC_APP3 * <li> SQLITE_MUTEX_STATIC_VFS1 * <li> SQLITE_MUTEX_STATIC_VFS2 * <li> SQLITE_MUTEX_STATIC_VFS3 * </ul> * * ^Первые две константы (SQLITE_MUTEX_FAST и SQLITE_MUTEX_RECURSIVE) * заставляют sqlite3_mutex_alloc() создать * новый mutex. ^Новый mutex является рекурсивным при использовании SQLITE_MUTEX_RECURSIVE *, но не обязательно так при использовании SQLITE_MUTEX_FAST. * Реализации mutex не нужно * делать различие между SQLITE_MUTEX_RECURSIVE и SQLITE_MUTEX_FAST, если она * этого не хочет. SQLite будет запрашивать рекурсивный mutex * только в тех случаях, когда он действительно необходим. Если на хост-платформе доступна более быстрая нерекурсивная реализация mutex *, подсистема mutex * может вернуть такой mutex в ответ на SQLITE_MUTEX_FAST. * * ^Другие разрешенные parameter sqlite3_mutex_alloc() (любые * кроме SQLITE_MUTEX_FAST и SQLITE_MUTEX_RECURSIVE) возвращают * pointer на уже существовавший статический mutex. ^Текущая версия SQLite * использует девять статических mutex. В будущих версиях SQLite* могут быть добавлены дополнительные статические mutex. Статические mutex * предназначены только для внутреннего использования SQLite. Приложения, использующие mutex SQLite, должны * использовать только динамические mutex, возвращаемые SQLITE_MUTEX_FAST или * SQLITE_MUTEX_RECURSIVE. * * ^Обратите внимание, что если используется один из parameter динамического mutex (SQLITE_MUTEX_FAST * или SQLITE_MUTEX_RECURSIVE), то sqlite3_mutex_alloc() * возвращает другой mutex при каждом вызове. ^Для статических * type mutex один и тот же mutex возвращается при каждом вызове, * имеющем один и тот же номер type. * * ^Процедура sqlite3_mutex_free() освобождает ранее * выделенный динамический mutex. Попытка освободить статический * mutex приводит к неопределенному поведению. * * ^Процедуры sqlite3_mutex_enter() и sqlite3_mutex_try() пытаются * войти во mutex. ^Если другой thread уже находится внутри mutex, * sqlite3_mutex_enter() заблокируется, а sqlite3_mutex_try() вернет * SQLITE_BUSY. ^Интерфейс sqlite3_mutex_try() возвращает [SQLITE_OK] * при успешном вводе. ^(mutex, созданные с использованием * SQLITE_MUTEX_RECURSIVE, могут быть введены несколько раз одним и тем же thread. * В таких случаях * mutex должен быть закрыт одинаковое количество раз, прежде чем другой thread * сможет войти в него.)^ Если один и тот же thread пытается войти в любой mutex, * кроме SQLITE_MUTEX_RECURSIVE, более одного раза, поведение не определено. * * ^(Некоторые системы (например, Windows 95) не поддерживают операцию *, реализуемую sqlite3_mutex_try(). В этих системах sqlite3_mutex_try() * всегда будет возвращать SQLITE_BUSY. В большинстве случаев ядро SQLite использует только * sqlite3_mutex_try() в качестве оптимизации, так что это * приемлемое поведение. Исключением являются сборки unix, в которых установлена опция сборки *SQLITE_ENABLE_SETLK_TIMEOUT. В этом случае требуется работающий * sqlite3_mutex_try().)^ * * ^Процедура sqlite3_mutex_leave() завершает mutex, который был * ранее введен тем же thread. Поведение * не определено, если mutex в настоящий момент не введен * вызывающим thread или в данный момент не выделен. * * ^Если argument sqlite3_mutex_enter(), sqlite3_mutex_try(), * sqlite3_mutex_leave(),  или sqlite3_mutex_free() является pointer NULL, * то любая из четырех подпрограмм ведет себя как неактивная. * * См. также: [sqlite3_mutex_held()] и [sqlite3_mutex_notheld()].

  **Форма вызова [`sqlite3_mutex_alloc`](../../docs/core_catalog/bindings/db.lm2#L24911):**

  ```lm2
  db\sql\sqlite3\mutex_alloc(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:30660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-30660)

  Источник: [sqlite3.c:30657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L30657) · [sqlite3.h:8398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8398)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_07e943bfa74782ac).

  **По теме:** [DevDocs: sqlite3_mutex_alloc](https://devdocs.io/sqlite/c3ref/mutex_alloc) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_mutex_alloc](https://www.sqlite.org/c3ref/mutex_alloc.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\mutex_free`](../../docs/core_catalog/bindings/db.lm2#L29214)

  * Освободите динамический mutex.

  **Форма вызова [`sqlite3_mutex_free`](../../docs/core_catalog/bindings/db.lm2#L29214):**

  ```lm2
  db\sql\sqlite3\mutex_free(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:30681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-30681)

  Источник: [sqlite3.c:30678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L30678) · [sqlite3.h:8508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8508)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_d944ff9d9ec14f13).

  **По теме:** [DevDocs: sqlite3_mutex_free](https://devdocs.io/sqlite/c3ref/mutex_alloc) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_mutex_free](https://www.sqlite.org/c3ref/mutex_alloc.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\realloc`](../../docs/core_catalog/bindings/db.lm2#L25202)

  * Открытый интерфейс sqlite3Realloc. Перед вызовом sqliteRealloc убедитесь, что подсистема memory * инициализирована.

  **Форма вызова [`sqlite3_realloc`](../../docs/core_catalog/bindings/db.lm2#L25202):**

  ```lm2
  db\sql\sqlite3\realloc(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:32388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-32388)

  Источник: [sqlite3.c:32384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L32384) · [sqlite3.h:3336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3336)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_5f9bd8c04dbb2111).

  **По теме:** [DevDocs: sqlite3_realloc](https://devdocs.io/sqlite/c3ref/free) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_realloc](https://www.sqlite.org/c3ref/free.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\realloc64`](../../docs/core_catalog/bindings/db.lm2#L25214)

  **Форма вызова [`sqlite3_realloc64`](../../docs/core_catalog/bindings/db.lm2#L25214):**

  ```lm2
  db\sql\sqlite3\realloc64(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:32395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-32395)

  Источник: [sqlite3.h:3337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3337) · [sqlite3.c:32395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L32395)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_26a3861a95beba40).

  **По теме:** [DevDocs: sqlite3_realloc64](https://devdocs.io/sqlite/c3ref/free) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_realloc64](https://www.sqlite.org/c3ref/free.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\release_memory`](../../docs/core_catalog/bindings/db.lm2#L24865)

  * CAPI3REF: Попытка освободить динамическую memory * * ^Интерфейс sqlite3_release_memory() пытается освободить N byte * динамической memory путем освобождения несущественных областей memory, * хранящихся в библиотеке базы данных. memory, используемая для кэширования * страниц базы данных с целью повышения производительности, является примером второстепенной memory. * ^sqlite3_release_memory() возвращает количество фактически освобожденных byte, * которое может быть больше или меньше запрошенного количества. * ^Процедура sqlite3_release_memory() неактивна и возвращает ноль, * если SQLite не скомпилирован с [SQLITE_ENABLE_MEMORY_MANAGEMENT]. * * См. также: [sqlite3_db_release_memory()]

  **Форма вызова [`sqlite3_release_memory`](../../docs/core_catalog/bindings/db.lm2#L24865):**

  ```lm2
  db\sql\sqlite3\release_memory(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:31849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-31849)

  Источник: [sqlite3.c:31844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L31844) · [sqlite3.h:7389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7389)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_6078821d134b391c).

  **По теме:** [DevDocs: sqlite3_release_memory](https://devdocs.io/sqlite/c3ref/release_memory) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_release_memory](https://www.sqlite.org/c3ref/release_memory.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\snprintf`](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_24d6f413dadf776f)

  **Форма вызова `sqlite3_snprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [sqlite3.c:34294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34294)

  Источник: [sqlite3.h:3256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3256)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_24d6f413dadf776f).

  **По теме:** [DevDocs: sqlite3_snprintf](https://devdocs.io/sqlite/c3ref/mprintf) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_snprintf](https://www.sqlite.org/c3ref/mprintf.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\str_free`](../../docs/core_catalog/bindings/db.lm2#L29548)

  * Уничтожить динамически выделяемый object sqlite3_str и все * его содержимое за один вызов.

  **Форма вызова [`sqlite3_str_free`](../../docs/core_catalog/bindings/db.lm2#L29548):**

  ```lm2
  db\sql\sqlite3\str_free(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:34150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34150)

  Источник: [sqlite3.c:34146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34146) · [sqlite3.h:8894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8894)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_67e7d477d35c9e83).

  **По теме:** [DevDocs: sqlite3_str_free](https://devdocs.io/sqlite/c3ref/str_finish) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_str_free](https://www.sqlite.org/c3ref/str_finish.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vmprintf`](../../docs/core_catalog/bindings/db.lm2#L25031)

  * Печать в memory, полученную из sqlite3_malloc(). Опустите внутренние * расширения %-конверсии.

  **Форма вызова [`sqlite3_vmprintf`](../../docs/core_catalog/bindings/db.lm2#L25031):**

  ```lm2
  db\sql\sqlite3\vmprintf(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:34230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34230)

  Источник: [sqlite3.c:34226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34226) · [sqlite3.h:3255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3255)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_7a3c58c033aa14f8).

  **По теме:** [DevDocs: sqlite3_vmprintf](https://devdocs.io/sqlite/c3ref/mprintf) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_vmprintf](https://www.sqlite.org/c3ref/mprintf.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vsnprintf`](../../docs/core_catalog/bindings/db.lm2#L25151)

  sqlite3_snprintf() работает как snprintf(), но игнорирует текущие настройки локали. Это важно для SQLite: в качестве десятичного разделителя нельзя использовать "," вместо ".", как требуют некоторые локали.

  Первые два argument sqlite3_snprintf() переставлены местами относительно стандартной snprintf(). Исправить это без нарушения совместимости уже невозможно, поэтому такой порядок сохранён.

  sqlite3_vsnprintf() — вариант с переменным числом argument.

  **Форма вызова [`sqlite3_vsnprintf`](../../docs/core_catalog/bindings/db.lm2#L25151):**

  ```lm2
  db\sql\sqlite3\vsnprintf(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:34279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34279)

  Источник: [sqlite3.c:34266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34266) · [sqlite3.h:3257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3257)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_118ed25e2588b8df).

  **По теме:** [DevDocs: sqlite3_vsnprintf](https://devdocs.io/sqlite/c3ref/mprintf) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_vsnprintf](https://www.sqlite.org/c3ref/mprintf.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

### Файловая подсистема и синхронизация

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `zDbName`, `op`, `arg4` | В sqlite3_file_control arg1 — соединение, zDbName — база, op — управляющая операция, arg4 — её данные. Mutex-методы принимают mutex в arg1; sqlite3_sleep — число миллисекунд. |

- [`db\sql\file_control`](../../docs/core_catalog/bindings/db.lm2#L26003)

  * CAPI3REF: низкоуровневый контроль файлов базы данных * METHOD: sqlite3 * KEYWORDS: {управление файлами} * * ^Интерфейс [sqlite3_file_control()] осуществляет прямой вызов * method xFileControl для object [sqlite3_io_methods], связанного * с конкретной идентифицированной базой данных по второму argument. ^Имя * базы данных — "main" для основной базы данных или "temp" для базы данных * TEMP или имя, которое появляется после ключевого слова AS для * баз данных, которые добавляются с помощью команды [ATTACH] SQL command. * ^pointer NULL может использоваться вместо "main" для ссылки на * основной файл базы данных. * ^Третий и четвертый parameter этой процедуры * передаются непосредственно во второй и третий parameter * method xFileControl. ^return value method xFileControl * становится return value этой процедуры. * * Некоторые коды операций для [sqlite3_file_control()] обрабатываются непосредственно * ядром SQLite и никогда не вызывают * method sqlite3_io_methods.xFileControl . * ^Значение [SQLITE_FCNTL_FILE_POINTER] для parameter op приводит к тому, что * pointer на базовый object [sqlite3_file] записывается в * пространство, на которое указывает 4-й parameter. * [SQLITE_FCNTL_JOURNAL_POINTER] работает аналогично, за исключением того, что он возвращает * object [sqlite3_file], связанный с файлом журнала, * вместо основной базы данных. Код операции [SQLITE_FCNTL_VFS_POINTER] * возвращает pointer на базовый object [sqlite3_vfs] для файла. * [SQLITE_FCNTL_DATA_VERSION] возвращает счетчик версии данных * из пейджера. * * ^Если второй parameter (zDbName) не соответствует имени ни одного * открытого файла базы данных, то возвращается SQLITE_ERROR. ^Этот код ошибки * не запоминается и не будет вызван с помощью [sqlite3_errcode()] * или [sqlite3_errmsg()]. Базовый method xFileControl * также может возвращать SQLITE_ERROR. Невозможно отличить * неправильный zDbName от SQLITE_ERROR, возвращаемого базовым * method xFileControl. * * См. также: [коды операций управления файлами]

  **Форма вызова [`sqlite3_file_control`](../../docs/core_catalog/bindings/db.lm2#L26003):**

  ```lm2
  db\sql\sqlite3\file_control(input_arg1 input_zDbName input_op input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:192575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192575)

  Источник: [sqlite3.c:192572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192572) · [sqlite3.h:8668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8668)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_7a475eb64559b47d).

  **По теме:** [DevDocs: sqlite3_file_control](https://devdocs.io/sqlite/c3ref/file_control) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_file_control](https://www.sqlite.org/c3ref/file_control.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\mutex_enter`](../../docs/core_catalog/bindings/db.lm2#L29208)

  * Получить mutex p. Если mutex уже есть в каком-то другом thread, заблокируйте * до тех пор, пока он не будет получен.

  **Форма вызова [`sqlite3_mutex_enter`](../../docs/core_catalog/bindings/db.lm2#L29208):**

  ```lm2
  db\sql\sqlite3\mutex_enter(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:30692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-30692)

  Источник: [sqlite3.c:30688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L30688) · [sqlite3.h:8509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8509)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_525e7e1d3ff5956c).

  **По теме:** [DevDocs: sqlite3_mutex_enter](https://devdocs.io/sqlite/c3ref/mutex_alloc) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_mutex_enter](https://www.sqlite.org/c3ref/mutex_alloc.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\mutex_held`](../../docs/core_catalog/bindings/db.lm2#L29187)

  * CAPI3REF: процедуры проверки mutex * * Процедуры sqlite3_mutex_held() и sqlite3_mutex_notheld() * предназначены для использования внутри операторов Assert(). Ядро SQLite * никогда не использует эти процедуры, за исключением случаев, когда используется метод Assert(), и приложениям * рекомендуется следовать указаниям ядра. Ядро SQLite * обеспечивает реализацию этих процедур только при его компиляции * с flag SQLITE_DEBUG. Внешние реализации mutex * необходимы для предоставления этих подпрограмм только в том случае, если SQLITE_DEBUG * определен и если NDEBUG не определен. * * Эти процедуры должны возвращать значение true, если mutex в их argument * удерживается или не удерживается вызывающим thread соответственно. * * Реализация не обязана предоставлять версии этих * подпрограмм, которые действительно работают. Если реализация не предоставляет рабочие * версии этих подпрограмм, она должна, по крайней мере, предоставлять заглушки, которые * всегда возвращают true, чтобы не возникало ложных ошибок утверждения. * * Если argument sqlite3_mutex_held() является pointer NULL, то * процедура должна вернуть 1. Это кажется нелогичным, поскольку * очевидно, что mutex не может быть удержан, если он не существует. Но * причина, по которой mutex не существует, заключается в том, что сборка * не использует mutex. И мы не хотим, чтобы метод Assert(), содержащий * вызов sqlite3_mutex_held(), завершился неудачей, поэтому ненулевой возврат * является подходящим решением. Интерфейс sqlite3_mutex_notheld() * также должен возвращать 1 при наличии pointer NULL.

  **Форма вызова [`sqlite3_mutex_held`](../../docs/core_catalog/bindings/db.lm2#L29187):**

  ```lm2
  db\sql\sqlite3\mutex_held(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:30733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-30733)

  Источник: [sqlite3.c:30726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L30726) · [sqlite3.h:8591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8591)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_33262f6be9ec88ef).

  **По теме:** [DevDocs: sqlite3_mutex_held](https://devdocs.io/sqlite/c3ref/mutex_held) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_mutex_held](https://www.sqlite.org/c3ref/mutex_held.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\mutex_leave`](../../docs/core_catalog/bindings/db.lm2#L29222)

  * Процедура sqlite3_mutex_leave() завершает mutex, который ранее был * введен тем же thread. Поведение не определено, если mutex * в настоящий момент не введен. Если в качестве argument передается pointer NULL, * эта function неактивна.

  **Форма вызова [`sqlite3_mutex_leave`](../../docs/core_catalog/bindings/db.lm2#L29222):**

  ```lm2
  db\sql\sqlite3\mutex_leave(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:30718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-30718)

  Источник: [sqlite3.c:30712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L30712) · [sqlite3.h:8511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8511)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_4c739c9ac7f9538e).

  **По теме:** [DevDocs: sqlite3_mutex_leave](https://devdocs.io/sqlite/c3ref/mutex_alloc) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_mutex_leave](https://www.sqlite.org/c3ref/mutex_alloc.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\mutex_notheld`](../../docs/core_catalog/bindings/db.lm2#L29192)

  **Форма вызова [`sqlite3_mutex_notheld`](../../docs/core_catalog/bindings/db.lm2#L29192):**

  ```lm2
  db\sql\sqlite3\mutex_notheld(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:30742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-30742)

  Источник: [sqlite3.h:8622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8622) · [sqlite3.c:30742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L30742)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_f43ff774c78bd957).

  **По теме:** [DevDocs: sqlite3_mutex_notheld](https://devdocs.io/sqlite/c3ref/mutex_held) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_mutex_notheld](https://www.sqlite.org/c3ref/mutex_held.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\mutex_try`](../../docs/core_catalog/bindings/db.lm2#L29199)

  * Получить mutex p. В случае успеха верните SQLITE_OK. В противном случае, если mutex удерживается * другим thread и его невозможно получить, верните SQLITE_BUSY.

  **Форма вызова [`sqlite3_mutex_try`](../../docs/core_catalog/bindings/db.lm2#L29199):**

  ```lm2
  db\sql\sqlite3\mutex_try(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:30703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-30703)

  Источник: [sqlite3.c:30699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L30699) · [sqlite3.h:8510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8510)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_9ef1e98e3456d537).

  **По теме:** [DevDocs: sqlite3_mutex_try](https://devdocs.io/sqlite/c3ref/mutex_alloc) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_mutex_try](https://www.sqlite.org/c3ref/mutex_alloc.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sleep`](../../docs/core_catalog/bindings/db.lm2#L24874)

  * CAPI3REF: приостановить выполнение на короткое время * * function sqlite3_sleep() заставляет текущий thread приостановить выполнение * как минимум на количество миллисекунд, указанное в ее parameter. * * Если операционная система не поддерживает запросы сна с * разрешением времени в миллисекундах, то время будет округлено до * ближайшей секунды. Возвращается количество миллисекунд сна, фактически * запрошенное у операционной системы. * * ^SQLite реализует этот интерфейс, вызывая method xSleep() * object по умолчанию [sqlite3_vfs]. Если method xSleep() * стандартного VFS реализован неправильно или не реализован * вообще, то поведение sqlite3_sleep() может отличаться от описания * в предыдущих параграфах. * * Если в sqlite3_sleep() передается отрицательный argument, результаты * зависят от VFS и операционной системы. Некоторые системы рассматривают отрицательный argument как * указание спать навсегда. Другие понимают это как «не спать* вообще». ^В версии SQLite 3.42.0  и более поздних версиях отрицательный * argument, передаваемый в sqlite3_sleep(), заменяется на ноль перед его передачей * в method xSleep VFS.

  **Форма вызова [`sqlite3_sleep`](../../docs/core_catalog/bindings/db.lm2#L24874):**

  ```lm2
  db\sql\sqlite3\sleep(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:192546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192546)

  Источник: [sqlite3.c:192543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192543) · [sqlite3.h:6840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6840)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_b45cd7caf11ab39b).

  **По теме:** [DevDocs: sqlite3_sleep](https://devdocs.io/sqlite/c3ref/sleep) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_sleep](https://www.sqlite.org/c3ref/sleep.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

### Подготовка, описание и выполнение запроса

| Аргументы | Назначение и использование |
| --- | --- |
| `handle`, `conn`, `db` | Открытое соединение с базой данных, в котором выполняется операция. |
| `driver`, `pool` | Driver выбирает реализацию SQL-доступа APR; pool задаёт время жизни создаваемых объектов APR. |
| `statement`, `sql`, `pStmt`, `zSql` | Текст SQL и подготовленный запрос. SQLite prepare получает nByte байтов, возвращает запрос через ppStmt, а pzTail указывает на оставшийся текст. |
| `res`, `args`, `nrows`, `nargs`, `result_buf`, `result_len`, `result_is_int`, `pazResult` | Аргументы запроса и места для результата: число изменённых строк, объект результата или плоская таблица SQLite с размерами. |
| `random` | Флаги подготовки, обработчик строк и его состояние; errmsg получает текст ошибки. Label именует подготовленный запрос APR, random выбирает способ доступа к строкам. |

- [`db\sql\PQdescribePortal`](../../docs/core_catalog/bindings/db.lm2#L22775)

  PQdescribePortal Получить информацию о ранее созданном портале.

  **Форма вызова [`PQdescribePortal`](../../docs/core_catalog/bindings/db.lm2#L22775):**

  ```lm2
  db\sql\postgresql_libpq\PQdescribePortal(input_conn input_portal)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:2491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2491)

  Источник: [fe-exec.c:2481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2481) · [libpq-fe.h:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L612)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_32b4f45076d1bcd4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQdescribePortal](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQfn`](../../docs/core_catalog/bindings/db.lm2#L23291)

  Интерфейс "Fast path" --- не рекомендуется для использования в приложениях.

  **Форма вызова [`PQfn`](../../docs/core_catalog/bindings/db.lm2#L23291):**

  ```lm2
  db\sql\postgresql_libpq\PQfn(input_conn input_fnid input_result_buf input_result_len input_result_is_int input_args input_nargs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:2997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2997)

  Источник: [fe-exec.c:2975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2975) · [libpq-fe.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L569)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_1ed84f44e7849762).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfn](https://www.postgresql.org/docs/18/libpq-fastpath.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsendDescribePortal`](../../docs/core_catalog/bindings/db.lm2#L22756)

  PQsendDescribePortal Отправьте команду описания портала, но не ждите ее завершения.

  **Результат:** 1 в случае успешной отправки 0 в случае ошибки (установлен conn->errorMessage)

  **Форма вызова [`PQsendDescribePortal`](../../docs/core_catalog/bindings/db.lm2#L22756):**

  ```lm2
  db\sql\postgresql_libpq\PQsendDescribePortal(input_conn input_portal)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:2521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2521)

  Источник: [fe-exec.c:2513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2513) · [libpq-fe.h:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_5769a7bbf6a50c23).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendDescribePortal](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\dbd_pbquery`](../../docs/core_catalog/bindings/db.lm2#L21763)

  apr_dbd_pbquery: запрос с использованием подготовленного оператора + двоичные аргументы

  **Результат:** 0 для кода успеха или ошибки.

  **Форма вызова [`apr_dbd_pbquery`](../../docs/core_catalog/bindings/db.lm2#L21763):**

  ```lm2
  db\sql\apr_util\dbd_pbquery(input_driver input_pool input_handle input_nrows input_statement input_args)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_dbd.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-523)

  Источник: [apr_dbd.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L466) · [apr_dbd.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L476)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_4da9dde6840d4781).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_pbselect`](../../docs/core_catalog/bindings/db.lm2#L21805)

  apr_dbd_pbselect: выберите, используя подготовленный оператор + двоичные аргументы

  **Результат:** 0 для кода успеха или ошибки.

  **Форма вызова [`apr_dbd_pbselect`](../../docs/core_catalog/bindings/db.lm2#L21805):**

  ```lm2
  db\sql\apr_util\dbd_pbselect(input_driver input_pool input_handle input_res input_statement input_random input_args)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_dbd.c:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-532)

  Источник: [apr_dbd.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L481) · [apr_dbd.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L492)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_6758ed56751e4344).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_pvbquery`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_6de3d6ed4849493a)

  apr_dbd_pvbquery: запрос с использованием подготовленного оператора + двоичные аргументы

  **Результат:** 0 для кода успеха или ошибки.

  **Форма вызова `apr_dbd_pvbquery`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [apr_dbd.c:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-541)

  Источник: [apr_dbd.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L498) · [apr_dbd.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L508)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_6de3d6ed4849493a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_pvbselect`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_c66a9a5a109a231a)

  apr_dbd_pvbselect: выберите, используя подготовленный оператор + двоичные аргументы

  **Результат:** 0 для кода успеха или ошибки.

  **Форма вызова `apr_dbd_pvbselect`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [apr_dbd.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-554)

  Источник: [apr_dbd.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L513) · [apr_dbd.h:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L524)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_c66a9a5a109a231a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_pvquery`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_6be10522cff7f7dd)

  apr_dbd_pvquery: запрос с использованием подготовленного оператора + аргументы

  **Результат:** 0 для кода успеха или ошибки.

  **Форма вызова `apr_dbd_pvquery`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [apr_dbd.c:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-496)

  Источник: [apr_dbd.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L434) · [apr_dbd.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L444)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_6be10522cff7f7dd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_pvselect`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_dad671ab628af7bd)

  apr_dbd_pvselect: выберите с помощью подготовленного оператора + аргументы

  **Результат:** 0 для кода успеха или ошибки.

  **Форма вызова `apr_dbd_pvselect`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [apr_dbd.c:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-509)

  Источник: [apr_dbd.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L449) · [apr_dbd.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L460)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_dad671ab628af7bd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_select`](../../docs/core_catalog/bindings/db.lm2#L21828)

  apr_dbd_select: выполнить запрос SQL, который возвращает набор результатов.

  **Результат:** 0 для кода успеха или ошибки.

  **Форма вызова [`apr_dbd_select`](../../docs/core_catalog/bindings/db.lm2#L21828):**

  ```lm2
  db\sql\apr_util\dbd_select(input_driver input_pool input_handle input_res input_statement input_random)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_dbd.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-314)

  Источник: [apr_dbd.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L274) · [apr_dbd.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L286)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_62a68b8865d915f3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\complete`](../../docs/core_catalog/bindings/db.lm2#L24729)

  * CAPI3REF: определить, является ли оператор SQL полным * * Эти процедуры полезны во время ввода командной строки, чтобы определить, * является ли введенный в данный момент текст полным оператором SQL или * требуется ли дополнительный ввод перед отправкой текста в * SQLite для синтаксического анализа. ^Процедуры sqlite3_complete(X) и sqlite3_complete16(X) * возвращают 1, если входная строка X представляет собой полный оператор SQL *. ^ Оператор считается * полным, если он заканчивается точкой с запятой и не является префиксом * правильно сформированного оператора CREATE TRIGGER . ^Точки с запятой, встроенные в * строковые литералы, имена идентификаторов в кавычках или комментарии, не являются * независимыми token (они являются частью token, в который они * встроены) и поэтому не считаются признаком завершения оператора. ^Пробелы * и комментарии, следующие за последней точкой с запятой, игнорируются. * * ^Процедуры sqlite3_complete(X) и sqlite3_complete16(X) возвращают 0 *, если оператор неполный. ^Если memory allocation не удалось, возвращается * SQLITE_NOMEM. * * Процедура [sqlite3_incomplete(X)] аналогична [sqlite3_complete(X)] * за исключением того, что sqlite3_incomplete(X) возвращает SQLITE_OK, если входные данные * завершены, SQLITE_EMPTY, если входные данные X полностью состоят из пробелов и/или * комментариев, SQLITE_MISUSE, если X является pointer NULL и другое ненулевое значение *, если X неполный. Ненулевой возврат из * sqlite3_incomplete(X) содержит дополнительную информацию о том, что * необходимо для завершения ввода X. См. комментарий к заголовку * реализации процедуры sqlite3_incomplete() для полного описания * ее ненулевых return value. Интерфейс sqlite3_incomplete(X)* доступен только для UTF-8 text. * * ^Ни одна из этих процедур не выполняет полный анализ операторов SQL и, таким образом, * не обнаружит синтаксически неверный SQL. Они только определяют, * правильно ли * входной текст завершает комментарии, строковые литералы и * идентификаторы в кавычках, и заканчивается ли оператор точкой с запятой. * * ^(Если SQLite не был инициализирован с помощью [sqlite3_initialize()] до * вызова sqlite3_complete16(), то sqlite3_initialize() вызывается * автоматически с помощью sqlite3_complete16(). Если эта инициализация не удалась, * тогда return value из sqlite3_complete16() будет ненулевым * независимо от того, был ли введен входной сигнал или нет. SQL завершен.)^ * * Входной сигнал X для [sqlite3_complete(X)] и [sqlite3_incomplete(X)] * должен быть строкой UTF-8  с нулевым завершением. * * Входные данные для [sqlite3_complete16()] должны быть строкой с нулевым завершением * UTF-16  в собственном byte order.

  **Форма вызова [`sqlite3_complete`](../../docs/core_catalog/bindings/db.lm2#L24729):**

  ```lm2
  db\sql\sqlite3\complete(input_sql)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:188223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-188223)

  Источник: [sqlite3.h:2957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2957) · [sqlite3.h:3005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3005)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a5057cd117b3f1fc).

  **По теме:** [DevDocs: sqlite3_complete](https://devdocs.io/sqlite/c3ref/complete) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_complete](https://www.sqlite.org/c3ref/complete.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\complete16`](../../docs/core_catalog/bindings/db.lm2#L24821)

  * Эта процедура аналогична процедуре sqlite3_complete(), описанной * выше, за исключением того, что parameter должен иметь кодировку UTF-16 , а не * UTF-8..

  **Форма вызова [`sqlite3_complete16`](../../docs/core_catalog/bindings/db.lm2#L24821):**

  ```lm2
  db\sql\sqlite3\complete16(input_sql)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:188233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-188233)

  Источник: [sqlite3.c:188228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L188228) · [sqlite3.h:3006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3006)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_45f24887f6ed43a0).

  **По теме:** [DevDocs: sqlite3_complete16](https://devdocs.io/sqlite/c3ref/complete) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_complete16](https://www.sqlite.org/c3ref/complete.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\expanded_sql`](../../docs/core_catalog/bindings/db.lm2#L29501)

  * Возвращает SQL, связанный с подготовленным оператором * с расширенными связанными parameter. Пространство для хранения возвращаемой string * получается из sqlite3_malloc(). Вызывающая сторона отвечает за * освобождение возвращаемой string, передав ее в sqlite3_free(). * * SQLITE_TRACE_SIZE_LIMIT устанавливает верхнюю границу размера расширенных * parameter.

  **Форма вызова [`sqlite3_expanded_sql`](../../docs/core_catalog/bindings/db.lm2#L29501):**

  ```lm2
  db\sql\sqlite3\expanded_sql(input_pStmt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:95505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95505)

  Источник: [sqlite3.c:95496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95496) · [sqlite3.h:4731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4731)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_feeaf216fc5af292).

  **По теме:** [DevDocs: sqlite3_expanded_sql](https://devdocs.io/sqlite/c3ref/expanded_sql) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_expanded_sql](https://www.sqlite.org/c3ref/expanded_sql.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\expired`](../../docs/core_catalog/bindings/db.lm2#L29357)

  * Возврат TRUE (не ноль) оператора, предоставленного в качестве argument, * необходимо перекомпилировать. Оператор необходимо перекомпилировать всякий раз, * когда среда выполнения изменяется таким образом, что может изменить программу, * генерируемую sqlite3_prepare(). Например, если зарегистрированы новые function или * последовательности сортировки, или если * добавлена ​​или изменена function авторизации.

  **Форма вызова [`sqlite3_expired`](../../docs/core_catalog/bindings/db.lm2#L29357):**

  ```lm2
  db\sql\sqlite3\expired(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93273)

  Источник: [sqlite3.c:93265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93265) · [sqlite3.h:6053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6053)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_9ef8928b7940590f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\get_table`](../../docs/core_catalog/bindings/db.lm2#L26214)

  * CAPI3REF: Удобные процедуры для выполнения запросов * METHOD: sqlite3 * * Это устаревший интерфейс, сохраненный для обратной совместимости. * Использование этого интерфейса не рекомендуется. * * Определение: Таблица результатов — это structure данных в memory, созданная интерфейсом * [sqlite3_get_table()]. В таблице результатов * записаны полные результаты одного или нескольких запросов. * * Таблица концептуально состоит из ряда строк и столбцов. Но * эти числа не являются частью самой таблицы результатов. Эти * числа получаются отдельно. Пусть N — количество строк *, а M — количество столбцов. * * Таблица результатов представляет собой array pointer на строки UTF-8  с нулевым завершением. * В array (N+1)*M элементов. Первые pointer M указывают * на строки с нулевым завершением, содержащие имена столбцов. * Остальные record указывают на результаты запроса. Значения NULL * приводят к pointer NULL. Все остальные значения находятся в строковом представлении UTF-8 , завершающемся нулем *, возвращаемом function [sqlite3_column_text()]. * * Таблица результатов может состоять из одного или нескольких выделений memory. * Небезопасно передавать таблицу результатов непосредственно в [sqlite3_free()]. * Таблица результатов должна быть освобождена с помощью [sqlite3_free_table()]. * * ^(В качестве примера format таблицы результатов предположим, что результат запроса * выглядит следующим образом: * * * Имя | Возраст * ----------------------- * Алиса | 43 * Боб | 28 * Синди | 21 * * * Имеется два столбца (M==2) и три строки (N==3). Таким образом, * таблица результатов содержит record 8. Предположим, что таблица результатов хранится * в array с именем azResult. Затем azResult содержит следующее содержимое: * * * azResult[0] = "Name"; * azResult[1] = "Age"; * azResult[2] = "Alice"; * azResult[3] = "43"; * azResult[4] = "Bob"; * azResult[5] = "28"; * azResult[6] = "Cindy"; * azResult[7] = "21"; * )^ * * ^function sqlite3_get_table() оценивает один или несколько * операторов SQL, разделенных точкой с запятой, в завершающейся нулем строке UTF-8 *  своего 2-го parameter и возвращает таблицу результатов в pointer *, указанный в ее 3-м parameter. * * После того, как приложение завершило работу с результатом sqlite3_get_table(), * оно должно передать pointer таблицы результатов в sqlite3_free_table(), чтобы * освободить выделенную memory. Из-за того, что * [sqlite3_malloc()] происходит внутри sqlite3_get_table(), вызывающая * function не должна пытаться вызвать [sqlite3_free()] напрямую. Только * [sqlite3_free_table()] может правильно и безопасно освободить memory. * * Интерфейс sqlite3_get_table() реализован как оболочка вокруг * [sqlite3_exec()]. Подпрограмма sqlite3_get_table() не имеет доступа * к каким-либо внутренним structure данных SQLite. Он использует только общедоступный * интерфейс, определенный здесь. Как следствие, ошибки, * возникающие на уровне-оболочке * вне внутреннего вызова [sqlite3_exec()], не * отражаются в последующих вызовах [sqlite3_errcode()] или * [sqlite3_errmsg()].

  **Форма вызова [`sqlite3_get_table`](../../docs/core_catalog/bindings/db.lm2#L26214):**

  ```lm2
  db\sql\sqlite3\get_table(input_db input_zSql input_pazResult input_pnRow input_pnColumn input_pzErrmsg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:158793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-158793)

  Источник: [sqlite3.h:3131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3131) · [sqlite3.h:3204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3204)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_5e720f9210298225).

  **По теме:** [DevDocs: sqlite3_get_table](https://devdocs.io/sqlite/c3ref/free_table) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_get_table](https://www.sqlite.org/c3ref/free_table.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\incomplete`](../../docs/core_catalog/bindings/db.lm2#L24742)

  * Возвращает ноль, если заданная string SQL завершена - если все комментарии, * строковые и BLOB-литералы, а также идентификаторы в кавычках закрыты, и * если вся string заканчивается на ";" и, возможно, на ";END;", если * string является оператором CREATE TRIGGER . Ненулевой возврат указывает * на то, что string пуста или неполная. bit return value * указывают, чего не хватает и что необходимо для закрытия оператора. * * Для операторов CREATE TRIGGER  требуется специальная обработка. * Всякий раз, когда встречаются ключевые слова CREATE TRIGGER , оператор * должен заканчиваться на ";END;". * * Пусть код возврата будет значением R. R разбит на различные * подполя по границам byte: * * R = 0xwwwww00xxyyzz * * Другими словами, zz — это младший byte, yy — следующий * самый значимый byte, xx — третий byte, wwwwwwww — старшие * четыре byte return value. * * zz == SQLITE_OK Ввод завершен * zz == SQLITE_ERROR Ввод неполный * zz == SQLITE_EMPTY Ввод содержит только пробелы * zz == SQLITE_MISUSE Ввод представляет собой pointer NULL * zz != 0 Могут быть новые значения для zz добавлено в будущем * * yy == 0x01 Требуется точка с запятой в конце * yy == 0x02 Требуется "END" и точка с запятой * yy == 0x03 Требуется точка с запятой, "END" и точка с запятой * yy != 0 В будущем могут быть добавлены новые значения для yy * * xx == '\'' Неполная string или литерал blob * xx == '"' Неполный идентификатор в кавычках * xx == '`' Неполный идентификатор в кавычках в стиле MySQL * xx == ']' Неполный идентификатор в кавычках в стиле SQLServer * xx == '-' Неполный комментарий в стиле SQL * xx == '/' Неполный комментарий в стиле C * xx != 0 В будущем могут быть добавлены новые значения xx * * wwwwwwww Интерпретировать как integer со знаком, число * несовпадающих "(". Отрицательное значение означает, что * больше ")" и "(". * * ((R>>24)&0xff)!=0 Могут быть добавлены новые варианты использования 4-го byte * в будущем * * Эта реализация использует конечный автомат с состояниями 8: * * (0) NOTHING Мы еще не видели символа без пробелов. * * (1) START At начало или конец оператора SQL Эта подпрограмма * возвращает 1, если она заканчивается в состоянии START, и 0, если она заканчивается в любом другом состоянии. * * (2) NORMAL Мы находимся в середине оператора, который заканчивается одной точкой с запятой *. * * (3) EXPLAIN Ключевое слово EXPLAIN встречается в начале * оператора. * * (4) CREATE Ключевое слово CREATE встречается в начале оператора *, возможно, перед ним стоит EXPLAIN и/или за которым следует * TEMP или TEMPORARY * * (5) TRIGGER . Мы находимся в середине определения триггера, которое должно * заканчиваться точкой с запятой, ключевым словом END и еще одной точкой с запятой. * * (6) SEMI Мы видели первую точку с запятой в ";END;", которая встречается * в конце определения триггера. * * (7) END Мы видели ";END" в ";END;", которая появляется в конце * определения триггера. * * Переходы между состояниями выше определяются извлеченными token * из ввода значимы следующие token: * * (0) tkSEMI A точка с запятой. * (1) tkWS Whitespace. * (2) tkOTHER Любой другой token SQL. * (3) tkEXPLAIN Ключевое слово "explain". * (4) tkCREATE Ключевое слово "create". * (5) tkTEMP Ключевое слово "temp" или "temporary". * (6) tkTRIGGER Ключевое слово "trigger". * (7) tkEND The Ключевое слово "end" * * Пробелы никогда не вызывают смену состояний и всегда игнорируются * Это означает, что string SQL, содержащая все пробелы, недействительна. * * Если мы компилируем с SQLITE_OMIT_TRIGGER, все вычисления, необходимые * для распознавания конца триггера, могут быть опущены. Все, что нам нужно *, это найти точку с запятой, которая не является частью string или комментария.

  **Форма вызова [`sqlite3_incomplete`](../../docs/core_catalog/bindings/db.lm2#L24742):**

  ```lm2
  db\sql\sqlite3\incomplete(input_sql)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:188025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-188025)

  Источник: [sqlite3.c:187932](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L187932) · [sqlite3.h:3007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3007)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_bf38139f7645ccb5).

  **По теме:** [DevDocs: sqlite3_incomplete](https://devdocs.io/sqlite/c3ref/complete) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_incomplete](https://www.sqlite.org/c3ref/complete.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\normalized_sql`](../../docs/core_catalog/bindings/db.lm2#L29414)

  * Возвращает нормализованный SQL, связанный с подготовленным оператором.

  **Форма вызова [`sqlite3_normalized_sql`](../../docs/core_catalog/bindings/db.lm2#L29414):**

  ```lm2
  db\sql\sqlite3\normalized_sql(input_pStmt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:95525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95525)

  Источник: [sqlite3.c:95522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95522) · [sqlite3.h:4733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4733)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_9915dad03d3c7fbb).

  **По теме:** [DevDocs: sqlite3_normalized_sql](https://devdocs.io/sqlite/c3ref/expanded_sql) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_normalized_sql](https://www.sqlite.org/c3ref/expanded_sql.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sql`](../../docs/core_catalog/bindings/db.lm2#L29424)

  * CAPI3REF: Получение оператора SQL * METHOD: sqlite3_stmt * * ^Интерфейс sqlite3_sql(P) возвращает pointer на копию текста UTF-8 * SQL , использованного для создания [подготовленного оператора] P, если P был * создан [sqlite3_prepare_v2()], [sqlite3_prepare_v3()], * [sqlite3_prepare16_v2()],  или [sqlite3_prepare16_v3()]. * ^Интерфейс sqlite3_expanded_sql(P) возвращает pointer на string UTF-8 * , содержащую текст SQL подготовленного оператора P с расширенными * [связанными parameter]. * ^Интерфейс sqlite3_normalized_sql(P) возвращает pointer на string UTF-8 * , содержащую нормализованный текст SQL подготовленного оператора P. Семантика *, используемая для нормализации оператора SQL, не указана и может * быть изменена. Как минимум, буквальные значения будут заменены подходящими * заполнителями. * * ^(Например, если подготовленный оператор создан с использованием текста SQL * "SELECT $abc,:xyz" и parameter if $abc is bound to integer 2345 * and parameter :xyz is unbound, then sqlite3_sql() will return * the original string, "SELECT $abc,:xyz" but sqlite3_expanded_sql() * will return "SELECT 2345,NULL".)^ * * ^Интерфейс sqlite3_expanded_sql() возвращает NULL, если для хранения результата недостаточно * memory, или если результат превысит * максимальную длину string, определенную parameter [SQLITE_LIMIT_LENGTH]. * * ^Опция времени компиляции [SQLITE_TRACE_SIZE_LIMIT] ограничивает * размер связанных расширений parameter ^Опция времени компиляции [SQLITE_OMIT_TRACE] заставляет sqlite3_expanded_sql() всегда возвращать NULL. sqlite3_sql(P) и sqlite3_normalized_sql(P) * управляются SQLite и автоматически освобождаются, когда подготовленный * оператор завершается * ^string, возвращаемая sqlite3_expanded_sql(P), с другой стороны, * получается из [sqlite3_malloc()] и должна быть освобождена приложением * путем ее передачи. [sqlite3_free()]. * * ^Интерфейс sqlite3_normalized_sql() доступен только в том случае, если * определена опция времени компиляции [SQLITE_ENABLE_NORMALIZE].

  **Форма вызова [`sqlite3_sql`](../../docs/core_catalog/bindings/db.lm2#L29424):**

  ```lm2
  db\sql\sqlite3\sql(input_pStmt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:95491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95491)

  Источник: [sqlite3.c:95488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95488) · [sqlite3.h:4689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4689)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_63ca093592dff3fb).

  **По теме:** [DevDocs: sqlite3_sql](https://devdocs.io/sqlite/c3ref/expanded_sql) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_sql](https://www.sqlite.org/c3ref/expanded_sql.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

### Строковые буферы, кодировки и вывод

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `encoding`, `s`, `N`, `arg2`, `arg3`, `zIn`, `zFormat` | Строка или builder и формат/шаблон. В sqlite3_str_append arg1 — builder, zIn — добавляемые байты, N — их число; glob/like получают шаблон и сравниваемую строку. |
| `res`, `fout`, `fp`, `fillAlign`, `fieldSep`, `printHeader`, `quiet`, `colWidth` | Результат запроса, выходной файловый поток и настройки табличного вывода: разделитель, заголовок и ширина столбцов. |

- [`db\sql\PQdisplayTuples`](../../docs/core_catalog/bindings/db.lm2#L23713)

  очень старые процедуры печати

  **Форма вызова [`PQdisplayTuples`](../../docs/core_catalog/bindings/db.lm2#L23713):**

  ```lm2
  db\sql\postgresql_libpq\PQdisplayTuples(input_res input_fp input_fillAlign input_fieldSep input_printHeader input_quiet)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-print.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=ru#line-605)

  Источник: [libpq-fe.h:668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L668) · [libpq-fe.h:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L671)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_edd8067cef09edd5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQdsplen`](../../docs/core_catalog/bindings/db.lm2#L22431)

  Определить длину отображения многобайтовой кодировки char в *s

  **Форма вызова [`PQdsplen`](../../docs/core_catalog/bindings/db.lm2#L22431):**

  ```lm2
  db\sql\postgresql_libpq\PQdsplen(input_s input_encoding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-misc.c:1420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-1420)

  Источник: [fe-misc.c:1415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-misc.c#L1415) · [libpq-fe.h:724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L724)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_05556c4ba271a7d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQenv2encoding`](../../docs/core_catalog/bindings/db.lm2#L23757)

  Получить идентификатор кодировки из переменной среды PGCLIENTENCODING.

  **Форма вызова [`PQenv2encoding`](../../docs/core_catalog/bindings/db.lm2#L23757):**

  ```lm2
  db\sql\postgresql_libpq\PQenv2encoding()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [fe-misc.c:1429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-1429)

  Источник: [fe-misc.c:1425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-misc.c#L1425) · [libpq-fe.h:727](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L727)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_420d04f9146dce18).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQmblen`](../../docs/core_catalog/bindings/db.lm2#L22438)

  Определить длину многобайтового кода char в *s

  **Форма вызова [`PQmblen`](../../docs/core_catalog/bindings/db.lm2#L22438):**

  ```lm2
  db\sql\postgresql_libpq\PQmblen(input_s input_encoding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-misc.c:1399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-1399)

  Источник: [fe-misc.c:1393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-misc.c#L1393) · [libpq-fe.h:718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L718)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_167abcbd36f69441).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQmblenBounded`](../../docs/core_catalog/bindings/db.lm2#L22445)

  То же, но не более расстояния до конца string s.

  **Форма вызова [`PQmblenBounded`](../../docs/core_catalog/bindings/db.lm2#L22445):**

  ```lm2
  db\sql\postgresql_libpq\PQmblenBounded(input_s input_encoding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-misc.c:1410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-1410)

  Источник: [fe-misc.c:1404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-misc.c#L1404) · [libpq-fe.h:721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L721)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_4f8444466ea33269).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQprint`](../../docs/core_catalog/bindings/db.lm2#L22518)

  === в fe-print.c ===

  **Форма вызова [`PQprint`](../../docs/core_catalog/bindings/db.lm2#L22518):**

  ```lm2
  db\sql\postgresql_libpq\PQprint(input_fout input_res input_po)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-print.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=ru#line-69)

  Источник: [fe-print.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-print.c#L55) · [libpq-fe.h:662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L662)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_2014a73354f65f9c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQprint](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQprintTuples`](../../docs/core_catalog/bindings/db.lm2#L23730)

  **Форма вызова [`PQprintTuples`](../../docs/core_catalog/bindings/db.lm2#L23730):**

  ```lm2
  db\sql\postgresql_libpq\PQprintTuples(input_res input_fout input_PrintAttNames input_TerseOutput input_colWidth)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-print.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=ru#line-702)

  Источник: [libpq-fe.h:678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L678) · [fe-print.c:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-print.c#L704)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_de477fb6bc7fe76f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\pg_char_to_encoding`](../../docs/core_catalog/bindings/db.lm2#L22294)

  === в encnames.c ===

  **Форма вызова [`pg_char_to_encoding`](../../docs/core_catalog/bindings/db.lm2#L22294):**

  ```lm2
  db\sql\postgresql_libpq\pg_char_to_encoding(input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [encnames.c:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Fcommon%2Fencnames.c&lang=ru#line-552)

  Источник: [encnames.c:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/common/encnames.c#L546) · [libpq-fe.h:819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L819)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_b00b64568a124534).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\pg_encoding_to_char`](../../docs/core_catalog/bindings/db.lm2#L22367)

  **Форма вызова [`pg_encoding_to_char`](../../docs/core_catalog/bindings/db.lm2#L22367):**

  ```lm2
  db\sql\postgresql_libpq\pg_encoding_to_char(input_encoding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [encnames.c:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Fcommon%2Fencnames.c&lang=ru#line-590)

  Источник: [libpq-fe.h:822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L822)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_8efc0e1eb3dfa629).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\pg_valid_server_encoding_id`](../../docs/core_catalog/bindings/db.lm2#L22358)

  **Форма вызова [`pg_valid_server_encoding_id`](../../docs/core_catalog/bindings/db.lm2#L22358):**

  ```lm2
  db\sql\postgresql_libpq\pg_valid_server_encoding_id(input_encoding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [encnames.c:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Fcommon%2Fencnames.c&lang=ru#line-516)

  Источник: [libpq-fe.h:823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L823)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_3db551cead9666fa).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\str_append`](../../docs/core_catalog/bindings/db.lm2#L28330)

  * Добавить N byte текста из z в object StrAccum. При необходимости увеличьте * размер memory allocation для StrAccum.

  **Форма вызова [`sqlite3_str_append`](../../docs/core_catalog/bindings/db.lm2#L28330):**

  ```lm2
  db\sql\sqlite3\str_append(input_arg1 input_zIn input_N)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:34029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34029)

  Источник: [sqlite3.c:34025](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34025) · [sqlite3.h:8968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8968)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_ad943f5f079f01b0).

  **По теме:** [DevDocs: sqlite3_str_append](https://devdocs.io/sqlite/c3ref/str_append) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_str_append](https://www.sqlite.org/c3ref/str_append.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\str_appendall`](../../docs/core_catalog/bindings/db.lm2#L28315)

  * Добавить полный текст string с нулевым завершением z[] к string p.

  **Форма вызова [`sqlite3_str_appendall`](../../docs/core_catalog/bindings/db.lm2#L28315):**

  ```lm2
  db\sql\sqlite3\str_appendall(input_arg1 input_zIn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:34060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34060)

  Источник: [sqlite3.c:34057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34057) · [sqlite3.h:8969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8969)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_1dc886e4920d8459).

  **По теме:** [DevDocs: sqlite3_str_appendall](https://devdocs.io/sqlite/c3ref/str_append) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_str_appendall](https://www.sqlite.org/c3ref/str_append.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\str_appendchar`](../../docs/core_catalog/bindings/db.lm2#L28369)

  * Добавить N копий символа c в заданный строковый buffer.

  **Форма вызова [`sqlite3_str_appendchar`](../../docs/core_catalog/bindings/db.lm2#L28369):**

  ```lm2
  db\sql\sqlite3\str_appendchar(input_arg1 input_N input_C)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:33993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-33993)

  Источник: [sqlite3.c:33990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L33990) · [sqlite3.h:8970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8970)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_9cd9a5b19e181814).

  **По теме:** [DevDocs: sqlite3_str_appendchar](https://devdocs.io/sqlite/c3ref/str_append) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_str_appendchar](https://www.sqlite.org/c3ref/str_append.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\str_appendf`](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_06b177fcd89cf251)

  * CAPI3REF: добавление содержимого в динамическую string * METHOD: sqlite3_str * * Эти интерфейсы добавляют или удаляют содержимое object sqlite3_str, * ранее полученного из [sqlite3_str_new()]. * * ^Интерфейсы [sqlite3_str_appendf(X,F,...)] и * [sqlite3_str_vappendf(X,F,V)] используют [встроенную функцию printf] * SQLite для добавления форматированного текста в конец * [sqlite3_str] object X. * * ^method [sqlite3_str_append(X,S,N)] добавляет ровно N byte из string S * в конец object [sqlite3_str] X. N должно быть неотрицательным. * S должен содержать не менее N ненулевых byte содержимого. Чтобы добавить * string с нулевым завершением целиком, используйте вместо этого method [sqlite3_str_appendall()] *. * * ^method [sqlite3_str_appendall(X,S)] добавляет полное содержимое * string S с нулевым завершением в конец object [sqlite3_str] X. * * ^method [sqlite3_str_appendchar(X,N,C)] добавляет N копий * однобайтового символа C в конец object [sqlite3_str] X. * ^Этот method можно использовать, например, для добавления отступов пробелов. * * ^method [sqlite3_str_reset(X)] сбрасывает строящуюся string * внутри object [sqlite3_str] X до нулевого byte в длине. * * ^method [sqlite3_str_truncate(X,N)] изменяет длину создаваемой * string на N byte или меньше. Эта процедура неактивна, если * N отрицательно или если размер string уже равен N byte или меньше. * * Эти method не возвращают код результата. ^Если возникает ошибка, этот факт * записывается в object [sqlite3_str] и может быть восстановлен * последующим вызовом [sqlite3_str_errcode(X)].

  **Форма вызова `sqlite3_str_appendf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [sqlite3.c:34390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34390)

  Источник: [sqlite3.h:8930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8930) · [sqlite3.h:8966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8966)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_06b177fcd89cf251).

  **По теме:** [DevDocs: sqlite3_str_appendf](https://devdocs.io/sqlite/c3ref/str_append) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_str_appendf](https://www.sqlite.org/c3ref/str_append.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\str_finish`](../../docs/core_catalog/bindings/db.lm2#L29533)

  * CAPI3REF: Завершение динамической string * DESTRUCTOR: sqlite3_str * * ^Интерфейс [sqlite3_str_finish(X)] уничтожает object sqlite3_str X * и возвращает pointer на buffer memory, полученный из [sqlite3_malloc64()] *, который содержит построенную string. Вызывающее приложение должно * передать возвращаемое значение в [sqlite3_free()], чтобы избежать утечки memory. * ^Интерфейс [sqlite3_str_finish(X)] может вернуть pointer NULL, если при построении string * были обнаружены какие-либо ошибки. ^Интерфейс * [sqlite3_str_finish(X)] также может возвращать pointer NULL, если длина string * в object [sqlite3_str] X равна нулю. * * ^Интерфейс [sqlite3_str_free(X)] уничтожает как object sqlite3_str * X, так и содержащееся в нем строковое содержимое. Вызов sqlite3_str_free(X) * эквивалентен вызову [sqlite3_free](sqlite3_str_finish(X)).

  **Форма вызова [`sqlite3_str_finish`](../../docs/core_catalog/bindings/db.lm2#L29533):**

  ```lm2
  db\sql\sqlite3\str_finish(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:34095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34095)

  Источник: [sqlite3.c:34093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34093) · [sqlite3.h:8876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8876)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_dbb08f54fc5762e7).

  **По теме:** [DevDocs: sqlite3_str_finish](https://devdocs.io/sqlite/c3ref/str_finish) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_str_finish](https://www.sqlite.org/c3ref/str_finish.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\str_length`](../../docs/core_catalog/bindings/db.lm2#L29520)

  Вернуть текущую длину p в byte

  **Форма вызова [`sqlite3_str_length`](../../docs/core_catalog/bindings/db.lm2#L29520):**

  ```lm2
  db\sql\sqlite3\str_length(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:34112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34112)

  Источник: [sqlite3.c:34111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34111) · [sqlite3.h:9004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9004)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3608b178d2c569a1).

  **По теме:** [DevDocs: sqlite3_str_length](https://devdocs.io/sqlite/c3ref/str_errcode) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_str_length](https://www.sqlite.org/c3ref/str_errcode.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\str_new`](../../docs/core_catalog/bindings/db.lm2#L28941)

  * CAPI3REF: Создание нового object динамической string * CONSTRUCTOR: sqlite3_str * * ^Интерфейс [sqlite3_str_new(D)] выделяет и инициализирует * новый object [sqlite3_str]. Чтобы избежать утечек memory, object, возвращаемый * [sqlite3_str_new()], должен быть освобожден последующим вызовом * [sqlite3_str_finish(X)]. * * ^Интерфейс [sqlite3_str_new(D)] всегда возвращает pointer на * действительный object [sqlite3_str], хотя в случае ошибки нехватки memory * возвращаемый object может быть специальным синглтоном, который * молча отклоняет новый текст, всегда возвращает SQLITE_NOMEM из * [sqlite3_str_errcode()], всегда возвращает 0 для * [sqlite3_str_length()] и всегда возвращать NULL из * [sqlite3_str_finish(X)]. Всегда безопасно использовать значение *, возвращаемое [sqlite3_str_new(D)] в качестве parameter sqlite3_str * для любого другого method [sqlite3_str]. * * parameter D для [sqlite3_str_new(D)] может быть NULL. Если parameter * D в [sqlite3_str_new(D)] не равен NULL, то максимальная * длина string, содержащейся в object [sqlite3_str], будет * равна значению, установленному для [sqlite3_limit](D,[SQLITE_LIMIT_LENGTH]) вместо * для [SQLITE_MAX_LENGTH].

  **Форма вызова [`sqlite3_str_new`](../../docs/core_catalog/bindings/db.lm2#L28941):**

  ```lm2
  db\sql\sqlite3\str_new(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:34182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34182)

  Источник: [sqlite3.c:34181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34181) · [sqlite3.h:8849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8849)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_7f65c1ee63409164).

  **По теме:** [DevDocs: sqlite3_str_new](https://devdocs.io/sqlite/c3ref/str_new) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_str_new](https://www.sqlite.org/c3ref/str_new.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\str_truncate`](../../docs/core_catalog/bindings/db.lm2#L28355)

  Усеките текст string, чтобы его размер не превышал N byte.

  **Форма вызова [`sqlite3_str_truncate`](../../docs/core_catalog/bindings/db.lm2#L28355):**

  ```lm2
  db\sql\sqlite3\str_truncate(input_arg1 input_N)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:34117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34117)

  Источник: [sqlite3.c:34116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34116) · [sqlite3.h:8972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8972)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_ee1d2526dd9feec2).

  **По теме:** [DevDocs: sqlite3_str_truncate](https://devdocs.io/sqlite/c3ref/str_append) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_str_truncate](https://www.sqlite.org/c3ref/str_append.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\str_vappendf`](../../docs/core_catalog/bindings/db.lm2#L28343)

  **Форма вызова [`sqlite3_str_vappendf`](../../docs/core_catalog/bindings/db.lm2#L28343):**

  ```lm2
  db\sql\sqlite3\str_vappendf(input_arg1 input_zFormat input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:32937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-32937)

  Источник: [sqlite3.h:8967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8967) · [sqlite3.c:32938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L32938)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_641e25bec56e7658).

  **По теме:** [DevDocs: sqlite3_str_vappendf](https://devdocs.io/sqlite/c3ref/str_append) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_str_vappendf](https://www.sqlite.org/c3ref/str_append.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\strglob`](../../docs/core_catalog/bindings/db.lm2#L24754)

  * CAPI3REF: подстановка string.

  **Форма вызова [`sqlite3_strglob`](../../docs/core_catalog/bindings/db.lm2#L24754):**

  ```lm2
  db\sql\sqlite3\strglob(input_zGlob input_zStr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:135138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-135138)

  Источник: [sqlite3.c:135134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L135134) · [sqlite3.h:9980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9980)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_20ad0f89442680c7).

  **По теме:** [DevDocs: sqlite3_strglob](https://devdocs.io/sqlite/c3ref/strglob) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_strglob](https://www.sqlite.org/c3ref/strglob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\stricmp`](../../docs/core_catalog/bindings/db.lm2#L24703)

  * CAPI3REF: сравнение string * * ^API [sqlite3_stricmp()] и [sqlite3_strnicmp()] позволяют приложениям * и расширениям сравнивать содержимое двух buffer, содержащих string UTF-8 * , независимо от регистра, используя то же определение "case * independence", которое SQLite использует внутри себя при сравнении. идентификаторы.

  **Форма вызова [`sqlite3_stricmp`](../../docs/core_catalog/bindings/db.lm2#L24703):**

  ```lm2
  db\sql\sqlite3\stricmp(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:37250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-37250)

  Источник: [sqlite3.c:37240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L37240) · [sqlite3.h:9969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9969)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3e40f2f0ada8ddf6).

  **По теме:** [DevDocs: sqlite3_stricmp](https://devdocs.io/sqlite/c3ref/stricmp) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_stricmp](https://www.sqlite.org/c3ref/stricmp.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\strlike`](../../docs/core_catalog/bindings/db.lm2#L24973)

  * CAPI3REF: соответствие string LIKE.

  **Форма вызова [`sqlite3_strlike`](../../docs/core_catalog/bindings/db.lm2#L24973):**

  ```lm2
  db\sql\sqlite3\strlike(input_zGlob input_zStr input_cEsc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:135152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-135152)

  Источник: [sqlite3.c:135148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L135148) · [sqlite3.h:9997](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9997)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_ea04d06b8b29dfa3).

  **По теме:** [DevDocs: sqlite3_strlike](https://devdocs.io/sqlite/c3ref/strlike) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_strlike](https://www.sqlite.org/c3ref/strlike.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\strnicmp`](../../docs/core_catalog/bindings/db.lm2#L24958)

  **Форма вызова [`sqlite3_strnicmp`](../../docs/core_catalog/bindings/db.lm2#L24958):**

  ```lm2
  db\sql\sqlite3\strnicmp(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:37277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-37277)

  Источник: [sqlite3.h:9978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9978) · [sqlite3.c:37277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L37277)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_2841b43ff93c2bf7).

  **По теме:** [DevDocs: sqlite3_strnicmp](https://devdocs.io/sqlite/c3ref/stricmp) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_strnicmp](https://www.sqlite.org/c3ref/stricmp.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

<a id="example-capi_167abcbd36f69441"></a>
#### Шаблон вызова: `db\sql\PQmblen`

Измерение длины знака евро в байтах UTF-8 в начале корректной строки.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        const_char_ptr: s
        int: encoding
        return: int
        run:
            return: db\sql\PQmblen(s encoding)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `s` | A readable NUL-terminated UTF-8 string beginning with bytes E2 82 AC for U+20AC. |
| `encoding` | `6` — The pinned PostgreSQL encoding identifier PG_UTF8. |

Условия этого примера:

- Supply a valid complete UTF-8 character. PQmblen is a length helper, not a complete string validator.
- The helper borrows the input string and retains no pointer.

Проверка ожидает нативный результат: `3`.

[Пример LMX](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lm2#L53) · [Проверка LMX](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lm2#L67)

Статус исполнения проверок: `NOT_RUN`.

### Обработчики, пользовательские данные и tracing

| Аргументы | Назначение и использование |
| --- | --- |
| `conn`, `db` | Открытое соединение с базой данных, в котором выполняется операция. |
| `proc`, `data`, `hook`, `xPreUpdate`, `xProfile`, `xAuth`, `xTrace`, `xCallback` | Обработчик события и его пользовательское состояние. Callback получает сведения об обновлении, авторизации, tracing или разблокировке согласно выбранному hook. |
| `arg1`, `arg3`, `arg2`, `arg4`, `N`, `flags`, `uMask`, `debug_port` | В hook-операциях SQLite arg1 — соединение, последующие позиции — callback и его состояние. Маска flags/uMask выбирает события; N задаёт интервал progress-handler. |

- [`db\sql\PQdefaultAuthDataHook`](../../docs/core_catalog/bindings/db.lm2#L22381)

  **Форма вызова [`PQdefaultAuthDataHook`](../../docs/core_catalog/bindings/db.lm2#L22381):**

  ```lm2
  db\sql\postgresql_libpq\PQdefaultAuthDataHook(input_type input_conn input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-auth.c:1603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=ru#line-1603)

  Источник: [libpq-fe.h:817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L817)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_fa7bfa6a51611c31).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQinstanceData`](../../docs/core_catalog/bindings/db.lm2#L23510)

  Получает данные instance PGconn для предоставленной процедуры.

  **Форма вызова [`PQinstanceData`](../../docs/core_catalog/bindings/db.lm2#L23510):**

  ```lm2
  db\sql\postgresql_libpq\PQinstanceData(input_conn input_proc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [libpq-events.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=ru#line-121)

  Источник: [libpq-events.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.c#L117) · [libpq-events.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_93f307338fee5218).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQinstanceData](https://www.postgresql.org/docs/18/libpq-events.html#LIBPQ-EVENTS-FUNCS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQnotifies`](../../docs/core_catalog/bindings/db.lm2#L24043)

  LISTEN/NOTIFY поддержка

  **Фрагмент исходного примера:**

  ```c
          exit_nicely(conn);
  }

  /* Now check for input */
  PQconsumeInput(conn);
  while ((notify = PQnotifies(conn)) != NULL)
  {
          fprintf(stderr,
                          "ASYNC NOTIFY of '%s' received from backend PID %d\n",
                          notify->relname, notify->be_pid);
          PQfreemem(notify);
          nnotifies++;
          PQconsumeInput(conn);
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp). Пример не запускался (NOT_RUN). Условия запуска: PostgreSQL и четыре команды NOTIFY TBL2 из второго клиента; дополнительный SQL-файл показывает вариант с rule.

  **Форма вызова [`PQnotifies`](../../docs/core_catalog/bindings/db.lm2#L24043):**

  ```lm2
  db\sql\postgresql_libpq\PQnotifies(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:2684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2684)

  Источник: [fe-exec.c:2670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2670) · [libpq-fe.h:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L543)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_1c54b57dc0028e9e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQnotifies](https://www.postgresql.org/docs/18/libpq-notify.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQregisterEventProc`](../../docs/core_catalog/bindings/db.lm2#L22631)

  Регистрирует процесс события с данным PGconn.

  **Форма вызова [`PQregisterEventProc`](../../docs/core_catalog/bindings/db.lm2#L22631):**

  ```lm2
  db\sql\postgresql_libpq\PQregisterEventProc(input_conn input_proc input_name input_passThrough)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [libpq-events.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=ru#line-40)

  Источник: [libpq-events.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.c#L21) · [libpq-events.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_a6ab7031e747b0a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQregisterEventProc](https://www.postgresql.org/docs/18/libpq-events.html#LIBPQ-EVENTS-FUNCS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetAuthDataHook`](../../docs/core_catalog/bindings/db.lm2#L22138)

  **Форма вызова [`PQsetAuthDataHook`](../../docs/core_catalog/bindings/db.lm2#L22138):**

  ```lm2
  db\sql\postgresql_libpq\PQsetAuthDataHook(input_hook)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-auth.c:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=ru#line-1597)

  Источник: [libpq-fe.h:815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L815)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_4862c38c91fee26c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetAuthDataHook](https://www.postgresql.org/docs/18/libpq-oauth.html#LIBPQ-OAUTH-AUTHDATA-HOOKS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetInstanceData`](../../docs/core_catalog/bindings/db.lm2#L22646)

  Устанавливает данные instance PGconn для предоставленной процедуры в data.

  **Форма вызова [`PQsetInstanceData`](../../docs/core_catalog/bindings/db.lm2#L22646):**

  ```lm2
  db\sql\postgresql_libpq\PQsetInstanceData(input_conn input_proc input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [libpq-events.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=ru#line-98)

  Источник: [libpq-events.c:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.c#L93) · [libpq-events.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_dae8f0e0d686e8d4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetInstanceData](https://www.postgresql.org/docs/18/libpq-events.html#LIBPQ-EVENTS-FUNCS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetTraceFlags`](../../docs/core_catalog/bindings/db.lm2#L23172)

  редактировать части некоторых сообщений для тестирования фреймворков

  **Форма вызова [`PQsetTraceFlags`](../../docs/core_catalog/bindings/db.lm2#L23172):**

  ```lm2
  db\sql\postgresql_libpq\PQsetTraceFlags(input_conn input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-trace.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-trace.c&lang=ru#line-64)

  Источник: [fe-trace.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-trace.c#L62) · [libpq-fe.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L479)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_1c5cd23286110e49).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetTraceFlags](https://www.postgresql.org/docs/18/libpq-control.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQtrace`](../../docs/core_catalog/bindings/db.lm2#L23318)

  === в fe-trace.c ===

  **Форма вызова [`PQtrace`](../../docs/core_catalog/bindings/db.lm2#L23318):**

  ```lm2
  db\sql\postgresql_libpq\PQtrace(input_conn input_debug_port)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-trace.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-trace.c&lang=ru#line-35)

  Источник: [fe-trace.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-trace.c#L33) · [libpq-fe.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L472)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_9c441e6a6aa680d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQtrace](https://www.postgresql.org/docs/18/libpq-control.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQuntrace`](../../docs/core_catalog/bindings/db.lm2#L24085)

  Отключить отслеживание

  **Форма вызова [`PQuntrace`](../../docs/core_catalog/bindings/db.lm2#L24085):**

  ```lm2
  db\sql\postgresql_libpq\PQuntrace(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-trace.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-trace.c&lang=ru#line-49)

  Источник: [fe-trace.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-trace.c#L47) · [libpq-fe.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L474)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_b020f1a8a3c32deb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQuntrace](https://www.postgresql.org/docs/18/libpq-control.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\get_auxdata`](../../docs/core_catalog/bindings/db.lm2#L26660)

  * CAPI3REF: Вспомогательные данные function. * METHOD: sqlite3_context * * Эти function могут использоваться (неагрегированными) function SQL для * связывания вспомогательных данных со значениями argument. Если одно и то же значение argument * передается при многократном вызове одной и той же function SQL во время * выполнения запроса, при некоторых обстоятельствах связанные вспомогательные данные * могут быть сохранены. Примером того, где это может быть полезно, является * function сопоставления регулярных выражений. Скомпилированная версия регулярного * выражения может храниться как вспомогательные данные, связанные со string * шаблона. Тогда, пока string шаблона остается той же, * скомпилированное регулярное выражение можно будет повторно использовать * при нескольких вызовах одной и той же function. * * ^Интерфейс sqlite3_get_auxdata(C,N) возвращает pointer на вспомогательные * данные, связанные с function sqlite3_set_auxdata(C,N,P,X) со значением * N-го argument function, определяемой приложением. ^N равно нулю * для крайнего левого argument function. ^Если нет вспомогательных данных, * связанных с argument function, интерфейс sqlite3_get_auxdata(C,N) * возвращает pointer NULL. * * ^Интерфейс sqlite3_set_auxdata(C,N,P,X) сохраняет P в качестве вспомогательных данных для * N-го argument определяемой приложением function. ^Последующие * вызовы sqlite3_get_auxdata(C,N) возвращают P из самого последнего * sqlite3_set_auxdata(C,N,P,X) вызова, если вспомогательные данные все еще действительны, или * NULL, если вспомогательные данные были удалены. * ^После каждого вызова sqlite3_set_auxdata(C,N,P,X), где X не является NULL, * SQLite будет вызывать function-деструктор X с parameter P ровно * один раз, когда вспомогательные данные будут отброшены. * SQLite может удалить вспомогательные данные в любое время, включая: <ul> * <li> ^(при изменении соответствующего parameter function)^, или * <li> ^ (когда [sqlite3_reset()] или [sqlite3_finalize()] вызывается для оператора * SQL)^, или * <li> ^(когда sqlite3_set_auxdata() снова вызывается с тем же * parameter)^ или * <li> ^(во время исходного вызова sqlite3_set_auxdata(), когда возникает ошибка распределения memory *.)^ * <li> ^(во время исходного вызова sqlite3_set_auxdata(), если function * оценивается во время планирования запроса, а не во время его выполнения, * как иногда случается с [SQLITE_ENABLE_STAT4].)^ </ul> * * Обратите особое внимание на два последних пункта. Деструктор X в * sqlite3_set_auxdata(C,N,P,X) может быть вызван немедленно, еще до того, как интерфейс * sqlite3_set_auxdata() вернется. Следовательно, sqlite3_set_auxdata() * следует вызывать ближе к концу реализации function, а реализация * function не должна использовать P после * вызова sqlite3_set_auxdata(). Кроме того, вызов * sqlite3_get_auxdata(), который происходит сразу после соответствующего вызова * sqlite3_set_auxdata(), может по-прежнему возвращать NULL, если во время вызова sqlite3_set_auxdata() возникло состояние нехватки memory * или если function * оценивается во время планирования запроса, а не во время * выполнения запроса. * * ^(На практике вспомогательные данные сохраняются между вызовами function для * parameter function, которые являются константами времени компиляции, включая литеральные * значения и [parameter] и выражения, составленные из них.)^ * * Значение parameter N для этих интерфейсов должно быть неотрицательным. * Будущие усовершенствования могут использовать отрицательные значения N для определения новых * видов поведения кэширования function. * * Эти процедуры должны вызываться из того же thread, * в котором выполняется function SQL. * * См. также: [sqlite3_get_clientdata()] и [sqlite3_set_clientdata()].

  **Форма вызова [`sqlite3_get_auxdata`](../../docs/core_catalog/bindings/db.lm2#L26660):**

  ```lm2
  db\sql\sqlite3\get_auxdata(input_arg1 input_N)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:94480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94480)

  Источник: [sqlite3.c:94470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94470) · [sqlite3.h:6332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6332)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_c787e9bf28572eb1).

  **По теме:** [DevDocs: sqlite3_get_auxdata](https://devdocs.io/sqlite/c3ref/get_auxdata) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_get_auxdata](https://www.sqlite.org/c3ref/get_auxdata.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\get_clientdata`](../../docs/core_catalog/bindings/db.lm2#L25712)

  * CAPI3REF: Данные клиента подключения к базе данных * METHOD: sqlite3 * * Эти function используются для связывания одного или нескольких именованных pointer * с [соединением с базой данных]. * Вызов sqlite3_set_clientdata(D,N,P,X) приводит к присоединению pointer P * к [подключению к базе данных] D с использованием имени N. Последующие * вызовы sqlite3_get_clientdata(D,N) вернут копию pointer P * или pointer NULL, если ранее не было вызовов * sqlite3_set_clientdata() с теми же значениями D и N. * Имена сравниваются с использованием strcmp() и поэтому чувствительны к регистру. * Он возвращает 0 в случае успеха и SQLITE_NOMEM в случае неудачи выделения. * * Если P и X оба не NULL, то деструктор X вызывается с * argument P в первом из следующих случаев: * <ul> * <li>  Во время вызова * sqlite3_set_clientdata() возникает ошибка нехватки memory. * <li> Последующий вызов sqlite3_set_clientdata(D,N,P,X) создается * с одинаковыми parameter D и N. * <li> Соединение с базой данных закрывается. SQLite не дает никаких гарантий * относительно порядка вызова деструкторов, а только то, что все * деструкторы будут вызваны ровно один раз в определенный момент * процесса закрытия соединения с базой данных. * </ul> * * SQLite не делает ничего с данными клиента, кроме вызова * деструкторов данных клиента в соответствующее время. Предполагаемое * использование клиентских данных — предоставить механизм для библиотек-оболочек * для хранения дополнительной информации о соединении с базой данных SQLite. * * Не существует ограничений (кроме доступной memory) на количество различных * pointer данных клиента (с разными именами), которые могут быть присоединены к * одному соединению с базой данных. Однако текущая реализация * хранит содержимое в связанном списке. Производительность вставки и извлечения * будет пропорциональна количеству записей. Вариант использования при проектировании и * вариант использования, для которого оптимизирована реализация, заключается в том, * что приложение будет хранить только небольшое количество имен клиентских данных, * обычно только одно или два. Этот интерфейс * не предназначен для использования в качестве обобщенного хранилища ключей/значений для тысяч или миллионов ключей. Это * подойдет для этого, но производительность может разочаровать. * * Невозможно перечислить pointer данных клиента, * связанные с соединением с базой данных. parameter N можно рассматривать * как secret key, так что только код, знающий secret key, может * получить доступ к связанным данным. * * Предупреждение безопасности: эти интерфейсы не должны быть доступны в скриптовых * языках или в других обстоятельствах, когда злоумышленник * может их вызвать. Любой агент, который может вызывать эти интерфейсы *, вероятно, также может взять на себя управление процессом. * * Данные клиента подключения к базе данных доступны только для SQLite * версии 3.44.0 ([dateof:3.44.0])  и более поздних версий. * * См. также: [sqlite3_set_auxdata()] и [sqlite3_get_auxdata()].

  **Форма вызова [`sqlite3_get_clientdata`](../../docs/core_catalog/bindings/db.lm2#L25712):**

  ```lm2
  db\sql\sqlite3\get_clientdata(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:192272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192272)

  Источник: [sqlite3.c:192269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192269) · [sqlite3.h:6402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6402)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_bee6be10fc6ea36e).

  **По теме:** [DevDocs: sqlite3_get_clientdata](https://devdocs.io/sqlite/c3ref/get_clientdata) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_get_clientdata](https://www.sqlite.org/c3ref/get_clientdata.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\preupdate_hook`](../../docs/core_catalog/bindings/db.lm2#L27528)

  * CAPI3REF: Привязка перед обновлением. * METHOD: sqlite3 * * ^Эти интерфейсы доступны только в том случае, если SQLite скомпилирован с использованием * [SQLITE_ENABLE_PREUPDATE_HOOK] parameter времени компиляции. * * ^Интерфейс [sqlite3_preupdate_hook()] регистрирует callback, * которая вызывается перед каждой операцией [INSERT], [UPDATE],  и [DELETE] * в таблице базы данных. * ^ Одновременно в одном * [соединении с базой данных] может быть зарегистрировано не более одного хука предварительного обновления; каждый вызов [sqlite3_preupdate_hook()] переопределяет * предыдущую настройку. * ^Хук предварительного обновления отключается вызовом [sqlite3_preupdate_hook()] * с pointer NULL в качестве второго parameter. * ^Третий parameter в [sqlite3_preupdate_hook()] передается как * первый parameter для callback. * * ^Хук предварительного обновления срабатывает только при изменении реальных таблиц базы данных; ловушка предварительного обновления * не вызывается для изменений в [виртуальных таблицах] или * системных таблицах, таких как sqlite_sequence или sqlite_stat1. * * ^Второй parameter callback предварительного обновления — это pointer на * [соединение с базой данных], которое зарегистрировало ловушку предварительного обновления. * ^Третий parameter callback перед обновлением — это одна из констант * [SQLITE_INSERT], [SQLITE_DELETE], or [SQLITE_UPDATE] для определения типа * операции обновления, которая должна произойти. * ^(Четвертый parameter callback перед обновлением — это имя * базы данных в изменяемом соединении с базой данных. Это * будет "main" для основной базы данных или "temp" для таблиц TEMP или * имя, указанное после ключевого слова AS в операторе [ATTACH] для присоединенных * баз данных.)^ * ^Пятый parameter callback перед обновлением — это имя * таблицы, которая модифицируется. * * Для операции UPDATE или DELETE с [таблицей идентификаторов строк] шестой * parameter, передаваемый callback предварительного обновления, является начальным [rowid] * строки, которая изменяется или удаляется. Для операции INSERT над таблицей строк * или любой операции над таблицей WITHOUT ROWID  значение шестого * parameter не определено. Для INSERT или UPDATE в таблице rowid * седьмой parameter — это последнее значение rowid вставляемой * или обновляемой строки. Значение седьмого parameter, передаваемого в callback, * не определено для операций с таблицами WITHOUT ROWID  или для операций * DELETE с таблицами rowid. * * ^function sqlite3_preupdate_hook(D,C,P) возвращает argument P из * предыдущего вызова того же [соединения с базой данных] D или NULL для * первого вызова D. * * Интерфейсы [sqlite3_preupdate_old()], [sqlite3_preupdate_new()], * [sqlite3_preupdate_count()],  и [sqlite3_preupdate_depth()] * предоставляют дополнительную информацию о событии предварительного обновления. Эти процедуры * могут быть вызваны только из callback перед обновлением. Вызов любой из * этих подпрограмм вне callback предварительного обновления или с pointer * [соединение с базой данных], отличным от pointer, * предоставленного callback предварительного обновления, приводит к неопределенному и, возможно, нежелательному * поведению. * * ^Интерфейс [sqlite3_preupdate_count(D)] возвращает количество столбцов * в строке, которая вставляется, обновляется или удаляется. * * ^Интерфейс [sqlite3_preupdate_old(D,N,P)] записывает в P pointer на * a [protected sqlite3_value], который содержит значение N-го столбца * строки таблицы перед ее обновлением. parameter N должен находиться в диапазоне от 0 * до числа столбцов на единицу меньше, иначе поведение будет * неопределенным. Это должно использоваться только в callback перед обновлением SQLITE_UPDATE и SQLITE_DELETE *; если он используется callback SQLITE_INSERT, то поведение * не определено. [sqlite3_value], на который P указывает *, будет уничтожен при возврате callback предварительного обновления. * * ^Интерфейс [sqlite3_preupdate_new(D,N,P)] записывает в P pointer на * a [protected sqlite3_value], который содержит значение N-го столбца * строки таблицы после ее обновления. parameter N должен находиться в диапазоне от 0 * до числа столбцов на единицу меньше, иначе поведение будет * неопределенным. Это должно использоваться только в callback предварительного обновления SQLITE_INSERT и SQLITE_UPDATE *; если он используется callback SQLITE_DELETE, то поведение * не определено. [sqlite3_value], на который P указывает *, будет уничтожен при возврате callback предварительного обновления. * * ^Интерфейс [sqlite3_preupdate_depth(D)] возвращает 0, если callback * предварительного обновления был вызван в результате прямой * операции вставки, обновления или удаления; или 1 для вставок, обновлений или удалений, вызываемых триггерами * верхнего уровня; или 2 для изменений, возникающих в результате триггеров, вызываемых триггерами * верхнего уровня; и так далее. * * Когда [sqlite3_blob_write()] API  используется для обновления столбца больших двоичных объектов, * ловушка предварительного обновления вызывается с помощью SQLITE_DELETE, поскольку * новые значения еще недоступны. В этом случае, когда * callback, выполненный с помощью op==SQLITE_DELETE, на самом деле является записью с использованием * sqlite3_blob_write() API, , [sqlite3_preupdate_blobwrite()] возвращает * index записываемого столбца. В других случаях, когда * ловушка предварительного обновления вызывается по какой-либо другой причине, включая * обычный DELETE, sqlite3_preupdate_blobwrite() , возвращается -1. * * См. также: [sqlite3_update_hook()]

  **Форма вызова [`sqlite3_preupdate_hook`](../../docs/core_catalog/bindings/db.lm2#L27528):**

  ```lm2
  db\sql\sqlite3\preupdate_hook(input_db input_xPreUpdate input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:190799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190799)

  Источник: [sqlite3.h:10890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10890) · [sqlite3.h:10987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10987)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_57b3f46da3dc78fe).

  **По теме:** [DevDocs: sqlite3_preupdate_hook](https://devdocs.io/sqlite/c3ref/preupdate_blobwrite) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_preupdate_hook](https://www.sqlite.org/c3ref/preupdate_blobwrite.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\profile`](../../docs/core_catalog/bindings/db.lm2#L27543)

  **Форма вызова [`sqlite3_profile`](../../docs/core_catalog/bindings/db.lm2#L27543):**

  ```lm2
  db\sql\sqlite3\profile(input_arg1 input_xProfile input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:190693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190693)

  Источник: [sqlite3.h:3611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3611) · [sqlite3.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_145a7bd014926cf6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\progress_handler`](../../docs/core_catalog/bindings/db.lm2#L27160)

  * CAPI3REF: callback хода выполнения запроса * METHOD: sqlite3 * * ^Интерфейс sqlite3_progress_handler(D,N,X,P) вызывает периодический вызов * callback X во время длительных вызовов * [sqlite3_step()] и [sqlite3_prepare()] и аналогично * для соединения с базой данных D. An Пример использования этого * интерфейса — обновление GUI во время большого запроса. * * ^parameter P передается в качестве единственного parameter * callback X. ^parameter N — это приблизительное количество * [инструкций виртуальной машины], которые оцениваются между последовательными * вызовами callback X. ^Если N меньше единицы, то обработчик прогресса * отключается. * * ^Одновременно для каждого * [соединения с базой данных] может быть определен только один обработчик прогресса; установка нового обработчика прогресса отменяет * старый. ^Установка parameter X на NULL отключает обработчик выполнения. * ^Обработчик прогресса также отключается, если установить для N значение меньше *, чем 1. * * ^Если callback хода выполнения возвращает ненулевое значение, операция * прерывается. Эту function можно использовать для реализации кнопки * "Cancel" в диалоговом окне хода выполнения GUI. * * callback обработчика прогресса не должен делать ничего, что могло бы изменить * соединение с базой данных, которое вызвало обработчик прогресса. * Обратите внимание, что [sqlite3_prepare_v2()] и [sqlite3_step()] изменяют * свои подключения к базе данных в соответствии со значением "modify" в этом параграфе. * * callback обработчика прогресса первоначально будет вызываться только * из механизма байт-кода. Его по-прежнему можно вызвать во время [sqlite3_prepare()] * и тому подобного, поскольку эти процедуры могут вызвать повторный анализ схемы, * который включает в себя запуск механизма байт-кода. Однако, начиная с * версии SQLite 3.41.0, , callback обработчика хода выполнения также может * вызываться непосредственно из [sqlite3_prepare()] при анализе и * генерации кода для сложных запросов.

  **Форма вызова [`sqlite3_progress_handler`](../../docs/core_catalog/bindings/db.lm2#L27160):**

  ```lm2
  db\sql\sqlite3\progress_handler(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:190196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190196)

  Источник: [sqlite3.c:190191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190191) · [sqlite3.h:3709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3709)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_1dcf9b2523cf7046).

  **По теме:** [DevDocs: sqlite3_progress_handler](https://devdocs.io/sqlite/c3ref/progress_handler) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_progress_handler](https://www.sqlite.org/c3ref/progress_handler.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\rtree_geometry_callback`](../../docs/core_catalog/bindings/db.lm2#L26373)

  * Зарегистрируйте callback геометрии с именем zGeom, который можно использовать как часть * запроса геометрии R-Tree следующим образом: * * SELECT ... FROM <rtree> WHERE <rtree col> MATCH $zGeom(... params ...)

  **Форма вызова [`sqlite3_rtree_geometry_callback`](../../docs/core_catalog/bindings/db.lm2#L26373):**

  ```lm2
  db\sql\sqlite3\rtree_geometry_callback(input_db input_zGeom input_xGeom input_pContext)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:226027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-226027)

  Источник: [sqlite3.h:11503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11503) · [sqlite3.h:11509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11509)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_e38ac8e358bae14f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\set_authorizer`](../../docs/core_catalog/bindings/db.lm2#L27576)

  * CAPI3REF: callback авторизации во время компиляции * METHOD: sqlite3 * KEYWORDS: {callback авторизатора} * * ^Эта процедура регистрирует callback авторизатора с определенным * [соединением с базой данных], указанным в первом argument. * ^callback авторизатора вызывается при компиляции операторов SQL * с помощью [sqlite3_prepare()] или его вариантов [sqlite3_prepare_v2()], * [sqlite3_prepare_v3()], [sqlite3_prepare16()], [sqlite3_prepare16_v2()], * and [sqlite3_prepare16_v3()]. ^ На различных * этапах процесса компиляции, когда создается логика * для выполнения различных действий, вызывается callback авторизатора, * чтобы проверить, разрешены ли эти действия. ^callback авторизатора должен * вернуть [SQLITE_OK] для разрешения действия, [SQLITE_IGNORE] для запрета * конкретного действия, но разрешения * компиляции оператора SQL или [SQLITE_DENY] для того, чтобы весь оператор SQL был * отклонен с ошибкой. ^Если callback авторизатора возвращает * любое значение, кроме [SQLITE_IGNORE], [SQLITE_OK], or [SQLITE_DENY] *, то [sqlite3_prepare_v2()] или эквивалентный вызов, который вызвал * авторизатор завершится с ошибкой и выдаст сообщение об ошибке. * * Когда callback возвращает [SQLITE_OK], это означает, что запрошенная операция * одобрена. ^Когда callback возвращает [SQLITE_DENY], * [sqlite3_prepare_v2()] или эквивалентный вызов, который запустил * авторизатор, завершится неудачей с сообщением об ошибке, объясняющим, что * доступ запрещен. * * ^Первый parameter callback авторизатора является копией третьего * parameter интерфейса sqlite3_set_authorizer(). ^Второй parameter * callback — integer [SQLITE_READ | код действия], который указывает * конкретное действие, которое необходимо авторизовать. ^parameter с третьего по шестой * callback представляют собой либо pointer NULL, либо строки с нулевым завершением *, которые содержат дополнительные сведения о действии, которое необходимо авторизовать. * Приложения всегда должны быть готовы встретить pointer NULL в любом * из parameter с третьего по шестой callback авторизации. * * ^Если код действия — [SQLITE_READ] * и callback возвращает [SQLITE_IGNORE], то оператор * [prepared оператор] создается для замены * значения NULL вместо столбца таблицы, который * был бы прочитан, если бы был возвращен [SQLITE_OK]. Возврат [SQLITE_IGNORE] * может использоваться для запрета недоверенному пользователю доступа к отдельным * столбцам таблицы. * ^Когда на таблицу ссылается [SELECT], но значения столбцов * не извлекаются из этой таблицы (например, в запросе типа * "SELECT count(*) FROM tab"), тогда callback авторизатора [SQLITE_READ] * вызывается один раз для этой таблицы с именем столбца, которое представляет собой пустую строку. * ^Если код действия — [SQLITE_DELETE] и callback возвращает * [SQLITE_IGNORE], то операция [DELETE] продолжается, но * [оптимизация усечения] отключена и все строки удаляются по отдельности. * * Авторизатор используется, когда [sqlite3_prepare | подготовка] * операторы SQL из ненадежного источника, чтобы гарантировать, что операторы SQL * не пытаются получить доступ к данным, которые им не разрешено видеть, или что они не * пытаются выполнить вредоносные операторы, которые повреждают базу данных. Например, * приложение может позволить пользователю вводить произвольные * запросы SQL для оценки базой данных. Но приложение * не хочет, чтобы пользователь мог вносить * произвольные изменения в базу данных. Затем можно будет установить авторизатор, пока * введенный пользователем SQL будет [sqlite3_prepare | подготовлено], которое * запрещает все, кроме утверждений [SELECT]. * * Приложения, которым необходимо обрабатывать SQL из ненадежных источников, * могут также рассмотреть возможность снижения ограничений ресурсов с помощью [sqlite3_limit()] * и ограничения размера базы данных с помощью [max_page_count] [PRAGMA] *  в дополнение к использованию авторизатора. * * ^(При соединении с базой данных * одновременно может быть только один авторизатор. Каждый вызов sqlite3_set_authorizer переопределяет * предыдущий вызов.)^ ^Отключите авторизатор, установив callback NULL. * Авторизатор отключен по умолчанию. * * <h3>Ограничения и предостережения</h3><ul> * * <li>callback авторизатора не должен делать ничего, что могло бы изменить * соединение с базой данных, которое вызвало callback авторизатора. * Обратите внимание, что [sqlite3_prepare_v2()] и [sqlite3_step()] изменяют * свои подключения к базе данных в соответствии со значением "modify" в этом параграфе. * * <li>^Когда [sqlite3_prepare_v2()] используется для подготовки оператора, оператор * может быть повторно подготовлен во время [sqlite3_step()] из-за изменения * схемы. Следовательно, приложение должно гарантировать, что * правильный callback авторизатора остается на месте во время [sqlite3_step()]. * * <li>^callback авторизатора вызывается только во время * [sqlite3_prepare()] или его вариантов. Авторизация * не выполняется во время оценки оператора в [sqlite3_step()], если * как указано в предыдущем абзаце, sqlite3_step() вызывает * sqlite3_prepare_v2() для повторной подготовки оператора после изменения схемы. * * callback <li>Authorizer для выражений * [сгенерированного столбца] вызываются при анализе схемы (и, в частности, * когда анализируется [CREATE TABLE] statement, содержащий сгенерированный столбец), * а не когда сгенерированный столбец используется в операторе DML. * Это сделано намеренно, поскольку одна из целей генерируемых столбцов * состоит в том, чтобы дать разработчикам схемы возможность предоставлять закрытый доступ * к привилегированным столбцам и/или function. * * </ul>

  **Форма вызова [`sqlite3_set_authorizer`](../../docs/core_catalog/bindings/db.lm2#L27576):**

  ```lm2
  db\sql\sqlite3\set_authorizer(input_arg1 input_xAuth input_pUserData)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:126569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-126569)

  Источник: [sqlite3.c:126524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L126524) · [sqlite3.h:3390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3390)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a63dd1bfb65d2ed0).

  **По теме:** [DevDocs: sqlite3_set_authorizer](https://devdocs.io/sqlite/c3ref/set_authorizer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_set_authorizer](https://www.sqlite.org/c3ref/set_authorizer.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\set_auxdata`](../../docs/core_catalog/bindings/db.lm2#L26725)

  * Установите pointer вспомогательных данных и function удаления для argument iArg * для пользовательской function, определенной pCtx. Любое предыдущее значение * удаляется путем вызова function удаления, указанной при его установке. * * Крайний левый argument — 0. * * Недокументированное поведение: если iArg отрицательно, сделайте данные доступными * для всех function в текущем подготовленном операторе, используя iArg в качестве * кода доступа.

  **Форма вызова [`sqlite3_set_auxdata`](../../docs/core_catalog/bindings/db.lm2#L26725):**

  ```lm2
  db\sql\sqlite3\set_auxdata(input_arg1 input_N input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:94511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94511)

  Источник: [sqlite3.c:94500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94500) · [sqlite3.h:6400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6400)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_11a921a8d8fe752e).

  **По теме:** [DevDocs: sqlite3_set_auxdata](https://devdocs.io/sqlite/c3ref/get_auxdata) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_set_auxdata](https://www.sqlite.org/c3ref/get_auxdata.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\set_clientdata`](../../docs/core_catalog/bindings/db.lm2#L26153)

  **Форма вызова [`sqlite3_set_clientdata`](../../docs/core_catalog/bindings/db.lm2#L26153):**

  ```lm2
  db\sql\sqlite3\set_clientdata(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:192295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192295)

  Источник: [sqlite3.h:6461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6461) · [sqlite3.c:192296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192296)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_56147eb3200577f2).

  **По теме:** [DevDocs: sqlite3_set_clientdata](https://devdocs.io/sqlite/c3ref/get_clientdata) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_set_clientdata](https://www.sqlite.org/c3ref/get_clientdata.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\trace`](../../docs/core_catalog/bindings/db.lm2#L27595)

  * CAPI3REF: Устаревшие function трассировки и профилирования * устарели * * Эти процедуры устарели. Используйте интерфейс [sqlite3_trace_v2()] * вместо описанных здесь процедур. * * Эти процедуры регистрируют callback, которые можно использовать для * отслеживания и профилирования выполнения операторов SQL. * * ^callback, зарегистрированная sqlite3_trace(), вызывается * в разное время, когда оператор SQL запускается с помощью [sqlite3_step()]. * ^callback sqlite3_trace() вызывается с помощью UTF-8 рендеринга текста * SQL, когда оператор впервые начинает выполняться. * ^(Дополнительные callback sqlite3_trace() могут выполняться * при входе в каждую запускаемую подпрограмму. callback для триггеров * содержат комментарий UTF-8 SQL , идентифицирующий триггер.)^ * * Опция времени компиляции [SQLITE_TRACE_SIZE_LIMIT] может использоваться для ограничения * длины расширения [связанного parameter] в выходных данных sqlite3_trace(). * * ^callback, зарегистрированная sqlite3_profile(), вызывается * по завершении каждого оператора SQL. ^callback профиля содержит * исходный текст оператора и оценку времени на настенных часах * того, сколько времени потребовалось для выполнения этого оператора. ^Время callback профиля * измеряется в наносекундах, однако текущая реализация * поддерживает только миллисекундное разрешение, поэтому шесть младших * цифр времени не имеют смысла. Будущие версии SQLite * могут обеспечить более высокое разрешение callback профилировщика. Вызов * либо [sqlite3_trace()] или [sqlite3_trace_v2()] отменит * callback профиля.

  **Форма вызова [`sqlite3_trace`](../../docs/core_catalog/bindings/db.lm2#L27595):**

  ```lm2
  db\sql\sqlite3\trace(input_arg1 input_xTrace input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:190642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190642)

  Источник: [sqlite3.c:190633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190633) · [sqlite3.h:3577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3577)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_2f75708a205ba65e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\trace_v2`](../../docs/core_catalog/bindings/db.lm2#L28389)

  * CAPI3REF: SQL Trace Hook * METHOD: sqlite3 * * ^Интерфейс sqlite3_trace_v2(D,M,X,P) регистрирует callback трассировки * function X для [соединения с базой данных] D, используя mask свойства M * и pointer context P. ^Если callback X равен * NULL или mask M равна нулю, тогда отслеживание отключено. argument * M должен представлять собой побитовую комбинацию * нуля или более констант [SQLITE_TRACE] в формате OR. * * ^Каждый вызов sqlite3_trace(D,X,P) или sqlite3_trace_v2(D,M,X,P) * переопределяет (отменяет) все предыдущие вызовы sqlite3_trace(D,X,P) или * sqlite3_trace_v2(D,M,X,P) для [соединения с базой данных] D. Каждое * соединение с базой данных может иметь наиболее один callback трассировки. * * ^callback X вызывается всякий раз, когда происходит любое из событий, * идентифицируемых mask M. ^integer значение, возвращаемое callback, в настоящее время * игнорируется, хотя это может измениться в будущих выпусках. Реализации callback * должны возвращать ноль для обеспечения совместимости в будущем. * * ^callback трассировки вызывается с четырьмя argument: callback(T,C,P,X). * ^argument T — это одна из констант [SQLITE_TRACE] *, указывающая, почему был вызван callback. * ^argument C — это копия pointer context. * argument P и X являются pointer, значения которых зависят от T. * * Интерфейс sqlite3_trace_v2() предназначен для замены устаревших * интерфейсов [sqlite3_trace()] и [sqlite3_profile()], оба из которых * устарели.

  **Форма вызова [`sqlite3_trace_v2`](../../docs/core_catalog/bindings/db.lm2#L28389):**

  ```lm2
  db\sql\sqlite3\trace_v2(input_arg1 input_uMask input_xCallback input_pCtx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:190663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190663)

  Источник: [sqlite3.h:3671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3671) · [sqlite3.h:3702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3702)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_81c77d997f16dfd1).

  **По теме:** [DevDocs: sqlite3_trace_v2](https://devdocs.io/sqlite/c3ref/trace_v2) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_trace_v2](https://www.sqlite.org/c3ref/trace_v2.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\unlock_notify`](../../docs/core_catalog/bindings/db.lm2#L27613)

  * CAPI3REF: уведомление о разблокировке * METHOD: sqlite3 * * ^При работе в режиме общего cache операция базы данных может завершиться * ошибкой [SQLITE_LOCKED], если необходимые lock общего cache или * отдельные таблицы в общем cache не могут быть получены. См. * [Режим общего cache SQLite] для описания lock общего cache. * ^Этот API может использоваться для регистрации callback, который SQLite будет вызывать *, когда соединение, в данный момент удерживающее требуемую lock, освобождает ее. * ^Этот API доступен только в том случае, если библиотека была скомпилирована с определенным * [SQLITE_ENABLE_UNLOCK_NOTIFY] символом C-препроцессора. * * См. также: [Использование function уведомления о разблокировке SQLite]. * * ^lock общего cache снимаются, когда соединение с базой данных завершает * свою текущую транзакцию, либо фиксируя ее, либо откатывая ее. * * ^Когда соединению (известному как заблокированное соединение) не удается * получить lock общего cache и SQLITE_LOCKED возвращается вызывающему объекту, идентификатор * соединения с базой данных (блокирующего соединения), которое * заблокировало требуемый ресурс, сохраняется внутри системы. ^После того, как * приложение получает ошибку SQLITE_LOCKED, оно может вызвать * method sqlite3_unlock_notify() с handle заблокированного соединения в качестве * первого argument для регистрации callback, который будет вызван * при завершении текущей транзакции блокирующего соединения. ^callback * вызывается из вызова [sqlite3_step] или [sqlite3_close] *, который завершает транзакцию блокирующего соединения. * * ^(Если sqlite3_unlock_notify() вызывается в многопоточном приложении, * существует вероятность того, что блокирующее соединение уже * завершит свою транзакцию к моменту вызова sqlite3_unlock_notify(). * Если это происходит, то указанный callback вызывается немедленно * из вызова sqlite3_unlock_notify().)^ * * ^Если заблокированное соединение пытается получить lock записи в * таблице общего cache, и более чем одно другое соединение в настоящее время удерживает * lock чтения в той же таблице, тогда SQLite произвольно выбирает одно из * других соединений для использования в качестве блокирующего соединения. * * ^(Может быть не более одного callback разблокировки-уведомления, зарегистрированного * заблокированным соединением. Если sqlite3_unlock_notify() вызывается, когда * заблокированное соединение уже имеет зарегистрированный callback разблокировки-уведомления, * тогда новый callback заменяет старый.)^ ^Если sqlite3_unlock_notify() вызывается * с pointer NULL в качестве второго argument, тогда любой существующий callback * разблокировки-уведомления является отменен. ^callback * unlock-notify заблокированного соединения также можно отменить, закрыв * заблокированное соединение с помощью [sqlite3_close()]. * * callback разблокировки-уведомления не является реентерабельным. Если приложение вызывает * любые function sqlite3_xxx API  из callback разблокировки-уведомления, * результатом может стать сбой или взаимоблокировка. * * ^Если не обнаружена взаимоблокировка (см. ниже), sqlite3_unlock_notify() всегда * возвращает SQLITE_OK. * * Подробности вызова callback * * Когда зарегистрирован callback разблокировки-уведомления, приложение предоставляет * одиночный pointer void*, который передается callback при его вызове. * Однако signature callback позволяет SQLite * передавать ей array pointer context void*. Первый argument, передаваемый * callback разблокировки-уведомления, представляет собой pointer на array pointer void*, * а второй — количество записей в array. * * Когда транзакция блокирующего соединения завершается, может быть * более одного заблокированного соединения, зарегистрированного для callback разблокировки-уведомления *. ^Если в двух или более таких заблокированных соединениях указана * одна и та же callback, то вместо многократного вызова callback * она вызывается один раз с набором pointer context void*, * заданных заблокированными соединениями, объединенными в array. * Это дает приложению возможность определять приоритетность любых действий, * связанных с набором разблокированных подключений к базе данных. * * Обнаружение тупиковой ситуации * * Предполагая, что после регистрации callback разблокировки-уведомления * база данных ожидает выполнения callback, прежде чем предпринимать * дальнейшие действия (разумное предположение), то использование этого API может * привести к взаимоблокировке приложения. Например, если соединение X ожидает * завершения транзакции соединения Y, и аналогично соединение * Y ожидает транзакции соединения X, то ни одно соединение * не будет продолжено, и система может оставаться в тупике на неопределенный срок. * * Чтобы избежать этого сценария, sqlite3_unlock_notify() выполняет * обнаружение взаимоблокировки. ^Если данный вызов sqlite3_unlock_notify() приведет * систему в состояние взаимоблокировки, то возвращается SQLITE_LOCKED и никакой callback * разблокировки-уведомления не регистрируется. Говорят, что система находится * в состоянии взаимоблокировки, если соединение A зарегистрировалось для callback с уведомлением о разблокировке * при завершении транзакции соединения B, а соединение * B само зарегистрировалось для callback с уведомлением о разблокировке * при завершении транзакции соединения * A. ^Также обнаруживается непрямая взаимоблокировка, поэтому * система также считается заблокированной, если соединение B * зарегистрировано для callback разблокировки-уведомления о завершении транзакции соединения * C, где соединение C ожидает соединения A. ^Допускается любое * количество уровней косвенности. * * Исключение "DROP TABLE" * * Когда вызов [sqlite3_step()] возвращает SQLITE_LOCKED, почти * всегда уместно вызвать sqlite3_unlock_notify(). Однако есть * одно исключение. При выполнении оператора "DROP TABLE" или "DROP INDEX" * SQLite проверяет, есть ли какие-либо выполняемые в данный момент операторы SELECT *, принадлежащие тому же соединению. Если они есть, * возвращается SQLITE_LOCKED. В этом случае "blocking connection" отсутствует, поэтому вызов * sqlite3_unlock_notify() приводит к немедленному * вызову callback разблокировки-уведомления. Если приложение затем повторно попытается выполнить запрос "DROP TABLE" * или "DROP INDEX", результатом может стать бесконечный цикл. * * Одним из способов решения этой проблемы является проверка расширенного error code, * возвращаемого вызовом sqlite3_step(). ^(При наличии блокирующего соединения * расширенный error code устанавливается на SQLITE_LOCKED_SHAREDCACHE. В противном случае, * в специальном случае "DROP TABLE/INDEX", расширенный error code равен * SQLITE_LOCKED.)^

  **Форма вызова [`sqlite3_unlock_notify`](../../docs/core_catalog/bindings/db.lm2#L27613):**

  ```lm2
  db\sql\sqlite3\unlock_notify(input_pBlocked input_xNotify input_pNotifyArg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:193775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193775)

  Источник: [sqlite3.h:9847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9847) · [sqlite3.h:9962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9962)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_fd4a7633271393c9).

  **По теме:** [DevDocs: sqlite3_unlock_notify](https://devdocs.io/sqlite/c3ref/unlock_notify) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_unlock_notify](https://www.sqlite.org/c3ref/unlock_notify.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\update_hook`](../../docs/core_catalog/bindings/db.lm2#L27632)

  * CAPI3REF: callback для уведомлений об изменении данных * METHOD: sqlite3 * * ^Интерфейс sqlite3_update_hook() регистрирует callback * с [соединением с базой данных], идентифицируемую первым argument *, которая будет вызываться всякий раз, когда строка обновляется, вставляется или удаляется в * [таблицу идентификаторов строк]. * ^Любой callback, установленный предыдущим вызовом этой function * для того же соединения с базой данных, переопределяется. * * ^Второй argument — это pointer на function, которая будет вызываться при * обновлении, вставке или удалении строки в таблице rowid. * ^Хук обновления отключается путем вызова sqlite3_update_hook() * с pointer NULL в качестве второго parameter. * ^Первый argument callback является копией третьего argument * function sqlite3_update_hook(). * ^Второй argument callback — один из [SQLITE_INSERT], [SQLITE_DELETE], * или [SQLITE_UPDATE] в зависимости от операции, вызвавшей * вызов callback. * ^Третий и четвертый argument callback содержат pointer на * базу данных и имя таблицы, содержащей затронутую строку. * ^Последний parameter callback — это [rowid] строки. * ^В случае обновления это [rowid] после обновления. * * ^(Хук обновления не вызывается при * изменении внутренних системных таблиц (т.е. sqlite_sequence).)^ * ^Хук обновления не вызывается при изменении [WITHOUT ROWID] tables. * * ^В текущей реализации перехватчик обновления * не вызывается при удалении конфликтующих строк из-за * [ON CONFLICT | ON CONFLICT REPLACE] clause. ^Кроме того, перехватчик обновления * не вызывается при удалении строк с помощью [оптимизации усечения]. * Исключения, определенные в этом параграфе, могут измениться в будущих * версиях SQLite. * * Вызывается ли перехватчик обновления до или после * соответствующего изменения, в настоящее время не указано и может отличаться * в зависимости от type изменения. Не полагайтесь на порядок вызова * перехватчика в отношении конечного результата операции, которая * запускает перехватчик. * * Реализация перехватчика обновления не должна делать ничего, что могло бы изменить * соединение с базой данных, вызвавшее перехватчик обновления. Любые действия * по изменению соединения с базой данных должны быть отложены до * завершения вызова [sqlite3_step()], который инициировал перехват обновления. * Обратите внимание, что [sqlite3_prepare_v2()] и [sqlite3_step()] изменяют * свои подключения к базе данных в соответствии со значением "modify" в этом параграфе. * * ^function sqlite3_update_hook(D,C,P) * возвращает argument P из предыдущего вызова * в том же [подключении к базе данных] D или NULL для * первого вызова в D. * * См. также интерфейсы [sqlite3_commit_hook()], [sqlite3_rollback_hook()], *  и [sqlite3_preupdate_hook()].

  **Форма вызова [`sqlite3_update_hook`](../../docs/core_catalog/bindings/db.lm2#L27632):**

  ```lm2
  db\sql\sqlite3\update_hook(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:190748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190748)

  Источник: [sqlite3.h:7280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7280) · [sqlite3.h:7337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7337)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_91317f692dd5b388).

  **По теме:** [DevDocs: sqlite3_update_hook](https://devdocs.io/sqlite/c3ref/update_hook) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_update_hook](https://www.sqlite.org/c3ref/update_hook.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\user_data`](../../docs/core_catalog/bindings/db.lm2#L29124)

  * CAPI3REF: Пользовательские данные для function * METHOD: sqlite3_context * * ^Интерфейс sqlite3_user_data() возвращает копию * pointer, который был parameter pUserData (5-й parameter) * подпрограмм [sqlite3_create_function()] * и [sqlite3_create_function16()], которые первоначально * зарегистрировали определенное приложение function. * * Эта подпрограмма должна вызываться из того же thread, * в котором выполняется function, определяемая приложением.

  **Форма вызова [`sqlite3_user_data`](../../docs/core_catalog/bindings/db.lm2#L29124):**

  ```lm2
  db\sql\sqlite3\user_data(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:94278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94278)

  Источник: [sqlite3.c:94274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94274) · [sqlite3.h:6305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6305)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_0f5215826561f752).

  **По теме:** [DevDocs: sqlite3_user_data](https://devdocs.io/sqlite/c3ref/user_data) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_user_data](https://www.sqlite.org/c3ref/user_data.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

### Протокол, pipeline и режим обмена

| Аргументы | Назначение и использование |
| --- | --- |
| `conn` | Открытое соединение с базой данных, в котором выполняется операция. |
| `conn`, `res`, `field_num`, `buffer`, `nbytes`, `arg` | Соединение и режим обмена; buffer/nbytes передают порцию COPY. res/field_num выбирают поле результата для сведений о его исходной таблице. |

- [`db\sql\PQendcopy`](../../docs/core_catalog/bindings/db.lm2#L23923)

  PQendcopy После завершения части передачи данных при копировании приложение должно вызвать эту процедуру, чтобы завершить командный протокол.

  **Результат:** 0 в случае успеха 1 в случае неудачи

  **Форма вызова [`PQendcopy`](../../docs/core_catalog/bindings/db.lm2#L23923):**

  ```lm2
  db\sql\postgresql_libpq\PQendcopy(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:2966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2966)

  Источник: [fe-exec.c:2953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2953) · [libpq-fe.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L556)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_a9b3bd3df47a365c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQendcopy](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-DEPRECATED) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQenterPipelineMode`](../../docs/core_catalog/bindings/db.lm2#L23929)

  Подпрограммы для управления режимом конвейера

  **Форма вызова [`PQenterPipelineMode`](../../docs/core_catalog/bindings/db.lm2#L23929):**

  ```lm2
  db\sql\postgresql_libpq\PQenterPipelineMode(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:3073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3073)

  Источник: [fe-exec.c:3053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3053) · [libpq-fe.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L536)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_ffdc75db7ebfe1a4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQenterPipelineMode](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQexitPipelineMode`](../../docs/core_catalog/bindings/db.lm2#L23935)

  PQexitPipelineMode Завершить режим конвейера и вернуться в обычный командный режим.

  **Форма вызова [`PQexitPipelineMode`](../../docs/core_catalog/bindings/db.lm2#L23935):**

  ```lm2
  db\sql\postgresql_libpq\PQexitPipelineMode(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:3104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3104)

  Источник: [fe-exec.c:3093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3093) · [libpq-fe.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L538)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_70379624e079ade6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQexitPipelineMode](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQftable`](../../docs/core_catalog/bindings/db.lm2#L23574)

  **Форма вызова [`PQftable`](../../docs/core_catalog/bindings/db.lm2#L23574):**

  ```lm2
  db\sql\postgresql_libpq\PQftable(input_res input_field_num)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:3717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3717)

  Источник: [libpq-fe.h:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L594)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_ab2114117f8cbff1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQftable](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQftablecol`](../../docs/core_catalog/bindings/db.lm2#L23609)

  **Форма вызова [`PQftablecol`](../../docs/core_catalog/bindings/db.lm2#L23609):**

  ```lm2
  db\sql\postgresql_libpq\PQftablecol(input_res input_field_num)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:3728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3728)

  Источник: [libpq-fe.h:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L595)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_2c16cd2c65ad2d13).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQftablecol](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQfullProtocolVersion`](../../docs/core_catalog/bindings/db.lm2#L24214)

  **Форма вызова [`PQfullProtocolVersion`](../../docs/core_catalog/bindings/db.lm2#L24214):**

  ```lm2
  db\sql\postgresql_libpq\PQfullProtocolVersion(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:7624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7624)

  Источник: [libpq-fe.h:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L412)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_020b185303706717).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfullProtocolVersion](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQisnonblocking`](../../docs/core_catalog/bindings/db.lm2#L24220)

  вернуть статус блокировки соединения с базой данных true == неблокируется, false == блокируется

  **Форма вызова [`PQisnonblocking`](../../docs/core_catalog/bindings/db.lm2#L24220):**

  ```lm2
  db\sql\postgresql_libpq\PQisnonblocking(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:4014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4014)

  Источник: [fe-exec.c:4009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L4009) · [libpq-fe.h:560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L560)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_a8465bd2557f87b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQisnonblocking](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQpipelineSync`](../../docs/core_catalog/bindings/db.lm2#L23959)

  PQpipelineSync Отправьте сообщение синхронизации как часть конвейера и сбросьте его на сервер.

  **Форма вызова [`PQpipelineSync`](../../docs/core_catalog/bindings/db.lm2#L23959):**

  ```lm2
  db\sql\postgresql_libpq\PQpipelineSync(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:3303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3303)

  Источник: [fe-exec.c:3298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3298) · [libpq-fe.h:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L539)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_6eba9f66de093279).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQpipelineSync](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQputnbytes`](../../docs/core_catalog/bindings/db.lm2#L22972)

  PQputnbytes — аналогично PQputline, но buffer не обязательно должен заканчиваться нулем. Возвращает 0, если OK, EOF , если нет.

  **Форма вызова [`PQputnbytes`](../../docs/core_catalog/bindings/db.lm2#L22972):**

  ```lm2
  db\sql\postgresql_libpq\PQputnbytes(input_conn input_buffer input_nbytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:2945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2945)

  Источник: [fe-exec.c:2940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2940) · [libpq-fe.h:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L555)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_bb0dc4c26c535b9a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQputnbytes](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-DEPRECATED) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsendPipelineSync`](../../docs/core_catalog/bindings/db.lm2#L23984)

  PQsendPipelineSync Отправка сообщения синхронизации как часть конвейера без сброса на сервер.

  **Форма вызова [`PQsendPipelineSync`](../../docs/core_catalog/bindings/db.lm2#L23984):**

  ```lm2
  db\sql\postgresql_libpq\PQsendPipelineSync(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:3313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3313)

  Источник: [fe-exec.c:3308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3308) · [libpq-fe.h:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L541)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_500ec2cf085a9f76).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendPipelineSync](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetnonblocking`](../../docs/core_catalog/bindings/db.lm2#L23118)

  Установить блокирующее/неблокирующее соединение с серверной частью

  **Форма вызова [`PQsetnonblocking`](../../docs/core_catalog/bindings/db.lm2#L23118):**

  ```lm2
  db\sql\postgresql_libpq\PQsetnonblocking(input_conn input_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:3975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3975)

  Источник: [fe-exec.c:3968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3968) · [libpq-fe.h:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L558)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_e2ff0b29dce9a641).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetnonblocking](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

### Сериализация, файлы и состояние транзакции

| Аргументы | Назначение и использование |
| --- | --- |
| `db` | Открытое соединение с базой данных, в котором выполняется операция. |
| `db`, `zSchema`, `type`, `zValue`, `mFlags`, `pData`, `szDb`, `szBuf` | Схема базы и её байтовое представление. szDb — размер образа, szBuf — ёмкость буфера, piSize получает размер сериализации; mFlags задаёт режим использования памяти. |

- [`db\sql\autovacuum_pages`](../../docs/core_catalog/bindings/db.lm2#L27457)

  * CAPI3REF: callback суммы сжатия автоочистки * METHOD: sqlite3 * * ^Интерфейс sqlite3_autovacuum_pages(D,C,P,X) регистрирует callback * C, которая вызывается перед каждой автоматической очисткой * файла базы данных. ^callback передается копия общего pointer данных (P), * имя схемы подключенной базы данных, которая автоматически очищается, * размер файла базы данных в страницах, количество свободных страниц * и количество byte на странице соответственно. callback должен * возвращать количество свободных страниц, которые должны быть удалены при * автоочистке. ^Если callback возвращает ноль, автоочистка не происходит. * ^Если return value больше или равно количеству * свободных страниц, происходит полная автоочистка. * * ^Если существует несколько файлов базы данных с кодом ATTACH, которые * изменяются в рамках фиксации транзакции, то callback автоочистки страниц * вызывается отдельно для каждого файла. * * callback не является реентерабельным. callback * не должна пытаться вызвать какой-либо другой интерфейс SQLite. В противном случае могут произойти плохие * вещи, включая ошибки сегментации и повреждение * файлов базы данных. callback должна быть простой function, которая * выполняет некоторые арифметические действия над входными parameter и возвращает результат. * * ^parameter X для sqlite3_autovacuum_pages(D,C,P,X) является необязательным * деструктором для parameter P. ^Если X не NULL, то X(P) * вызывается всякий раз, когда закрывается соединение с базой данных или когда callback * перезаписывается другим вызовом sqlite3_autovacuum_pages(). * * ^Для каждого подключения к базе данных предусмотрен только один callback страниц автоочистки. * ^Каждый вызов интерфейса sqlite3_autovacuum_pages() отменяет все * предыдущие вызовы для этого соединения с базой данных. ^Если argument callback * (C) для sqlite3_autovacuum_pages(D,C,P,X) является pointer NULL, * тогда callback шагов автоочистки отменяется. return value * из sqlite3_autovacuum_pages() обычно равно SQLITE_OK, но может * быть другим error code, если что-то пойдет не так. Текущая * реализация будет возвращать только SQLITE_OK или SQLITE_MISUSE, но другие * коды возврата могут быть добавлены в будущих выпусках. * * Если callback автоочистки страниц не указан (обычный случай) или * для callback указан pointer NULL, * тогда по умолчанию выполняется очистка всех свободных страниц. Другими словами, поведение по умолчанию такое же, как если бы callback * была примерно такой: * * * unsigned int demonstration_autovac_pages_callback( * void *pClientData, * const char *zSchema, * unsigned int nDbPage, * unsigned int nFreePage, * unsigned int nBytePerPage * ){ * return nFreePage; * } *

  **Форма вызова [`sqlite3_autovacuum_pages`](../../docs/core_catalog/bindings/db.lm2#L27457):**

  ```lm2
  db\sql\sqlite3\autovacuum_pages(input_db input_arg2 input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:190825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190825)

  Источник: [sqlite3.h:7214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7214) · [sqlite3.h:7272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7272)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_7a0bd18455d85d0d).

  **По теме:** [DevDocs: sqlite3_autovacuum_pages](https://devdocs.io/sqlite/c3ref/autovacuum_pages) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_autovacuum_pages](https://www.sqlite.org/c3ref/autovacuum_pages.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\database_file_object`](../../docs/core_catalog/bindings/db.lm2#L24716)

  * CAPI3REF: файл базы данных, соответствующий журналу * * ^Если X — имя файла журнала отката или режима WAL, который * передается в method xOpen [sqlite3_vfs], то * sqlite3_database_file_object(X) возвращает pointer на [sqlite3_file] * object, представляющий основной файл базы данных. * * Эта процедура предназначена для использования только в пользовательских реализациях * [VFS]. Это не универсальный интерфейс. * argument sqlite3_file_object(X) должен быть pointer имени файла, * который был передан в [sqlite3_vfs].xOpen method, где parameter flags для xOpen содержит один из bit * [SQLITE_OPEN_MAIN_JOURNAL] или [SQLITE_OPEN_WAL]. Любое другое использование * этой процедуры приводит к неопределенному и, возможно, нежелательному * поведению.

  **Форма вызова [`sqlite3_database_file_object`](../../docs/core_catalog/bindings/db.lm2#L24716):**

  ```lm2
  db\sql\sqlite3\database_file_object(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:64111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-64111)

  Источник: [sqlite3.c:64106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L64106) · [sqlite3.h:4144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4144)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3b728c6261415403).

  **По теме:** [DevDocs: sqlite3_database_file_object](https://devdocs.io/sqlite/c3ref/database_file_object) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_database_file_object](https://www.sqlite.org/c3ref/database_file_object.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\deserialize`](../../docs/core_catalog/bindings/db.lm2#L26332)

  * CAPI3REF: Десериализация базы данных * * Интерфейс sqlite3_deserialize(D,S,P,N,M,F) заставляет * [соединение с базой данных] D отключиться от базы данных S, а затем * повторно открыть S как базу данных в memory на основе сериализации, * содержащейся в P. Если S является pointer NULL, * используется основная база данных. Сериализованная база данных P имеет размер N byte. M — это размер * buffer P, который может быть больше N. Если M больше * N и bit SQLITE_DESERIALIZE_READONLY не установлен в F, то * SQLite разрешено добавлять содержимое в базу данных в memory * частями размером со страницу, если общий размер не превышает M byte. * * parameter M должен быть больше или равен N. В идеале M * должен иметь значение N+(512×K)+20, где K определяет, как * должно быть доступно дополнительное пространство для хранения нового контента по мере роста * базы данных. K может быть 0, если база данных доступна read-only. * * Если содержимое базы данных в P искажено вредоносным образом, * возможно, что SQLite может попытаться прочитать несколько больше, чем N byte * из P. Если достоверность содержимого базы данных P сомнительна, * тогда приложениям рекомендуется выделить около 20 дополнительных byte в * конце buffer P, чтобы избежать ошибки memory. * * Если bit SQLITE_DESERIALIZE_FREEONCLOSE установлен в F, то SQLite * вызовет sqlite3_free() в buffer сериализации, когда соединение с базой данных * закроется. Если bit SQLITE_DESERIALIZE_RESIZEABLE установлен, то * SQLite попытается увеличить размер buffer с помощью sqlite3_realloc64() * если записи в базу данных приводят к увеличению размера buffer более чем на M byte. * * Приложения не должны изменять buffer P или делать его недействительным до * закрытия соединения с базой данных D. * * Интерфейс sqlite3_deserialize() завершится сбоем с SQLITE_BUSY, если * база данных в данный момент находится в транзакции чтения или участвует в операции резервного * резервного копирования. * * Десериализация в базу данных TEMP невозможна. Если argument * S для sqlite3_deserialize(D,S,P,N,M,F) равен "temp", то function * возвращает SQLITE_ERROR. * * Десериализованная база данных не должна находиться в [режиме WAL]. Если база данных * находится в режиме WAL, то любая попытка использовать файл базы данных приведет * к ошибке [SQLITE_CANTOPEN]. Приложение может установить * [номера версий format файла] (byte 18 и 19) входной базы данных P * на 0x01 перед вызовом sqlite3_deserialize(D,S,P,N,M,F), чтобы принудительно перевести * файл базы данных в режим отката и обойти это ограничение. * * Если sqlite3_deserialize(D,S,P,N,M,F) по какой-либо причине завершается сбоем и если bit * SQLITE_DESERIALIZE_FREEONCLOSE установлен в argument F, то * [sqlite3_free()] вызывается для argument P перед возвратом. * * Этот интерфейс опускается, если SQLite скомпилирован с опцией * [SQLITE_OMIT_DESERIALIZE].

  **Форма вызова [`sqlite3_deserialize`](../../docs/core_catalog/bindings/db.lm2#L26332):**

  ```lm2
  db\sql\sqlite3\deserialize(input_db input_zSchema input_pData input_szDb input_szBuf input_mFlags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:55460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-55460)

  Источник: [sqlite3.h:11285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11285) · [sqlite3.h:11340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11340)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_255be25652faa9ad).

  **По теме:** [DevDocs: sqlite3_deserialize](https://devdocs.io/sqlite/c3ref/deserialize) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_deserialize](https://www.sqlite.org/c3ref/deserialize.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\serialize`](../../docs/core_catalog/bindings/db.lm2#L26289)

  * CAPI3REF: Сериализация базы данных * * Интерфейс sqlite3_serialize(D,S,P,F) возвращает pointer на * memory, которая является сериализацией базы данных S в * [соединение с базой данных] D. Если S является pointer NULL, используется основная база данных. * Если P не является pointer NULL, то в *P записывается размер базы данных в byte*. * * Для обычного файла базы данных на диске сериализация представляет собой просто * копию дискового файла. Для базы данных в memory или базы данных "TEMP" * сериализация представляет собой ту же самую последовательность byte, которая была бы записана * на диск, если бы эта база данных была скопирована на диск. * * Обычный случай: sqlite3_serialize() копирует сериализацию * базы данных в memory, полученную из [sqlite3_malloc64()] и возвращает * pointer на эту memory. Вызывающая сторона несет ответственность за освобождение возвращаемого * значения во избежание утечки memory. Однако, если argument F * содержит bit SQLITE_SERIALIZE_NOCOPY, то выделение memory * не производится, и function sqlite3_serialize() вернет pointer * на представление непрерывной memory базы данных, которое SQLite * в настоящее время использует для этой базы данных, или NULL, если такого непрерывного * представления memory базы данных не существует. Непрерывное * представление базы данных в memory обычно существует только в том случае, если * был предварительный вызов [sqlite3_deserialize(D,S,...)] с теми же * значениями D и S. * Размер базы данных записывается в *P, даже если bit * SQLITE_SERIALIZE_NOCOPY установлен, но непрерывной копии * базы данных не существует. * * После вызова, если bit SQLITE_SERIALIZE_NOCOPY был установлен, * возвращаемое содержимое buffer останется доступным и неизмененным * до следующей операции записи в соединении или до тех пор, пока * соединение не будет закрыто, и приложения не должны * изменять buffer. Если bit был сброшен, SQLite * не сможет получить доступ к возвращенному buffer после вызова. * * Вызов sqlite3_serialize(D,S,P,F) может вернуть NULL, даже если bit * SQLITE_SERIALIZE_NOCOPY опущен в argument F, если * произошла ошибка выделения memory. * * Этот интерфейс опускается, если SQLite скомпилирован с опцией * [SQLITE_OMIT_DESERIALIZE].

  **Форма вызова [`sqlite3_serialize`](../../docs/core_catalog/bindings/db.lm2#L26289):**

  ```lm2
  db\sql\sqlite3\serialize(input_db input_zSchema input_piSize input_mFlags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:55369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-55369)

  Источник: [sqlite3.h:11218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11218) · [sqlite3.h:11262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11262)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_21963b4fe6f427d7).

  **По теме:** [DevDocs: sqlite3_serialize](https://devdocs.io/sqlite/c3ref/serialize) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_serialize](https://www.sqlite.org/c3ref/serialize.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\txn_state`](../../docs/core_catalog/bindings/db.lm2#L25743)

  * CAPI3REF: определение состояния транзакции базы данных * METHOD: sqlite3 * * ^Интерфейс sqlite3_txn_state(D,S) возвращает текущее * [состояние транзакции] схемы S в соединении с базой данных D. ^Если S равно NULL, * тогда возвращается самое высокое состояние транзакции любой схемы в соединении с базой данных D *. Состояния транзакции (в порядке от низшего к высшему): * <ol> * <li value="0"> SQLITE_TXN_NONE * <li value="1"> SQLITE_TXN_READ * <li value="2"> SQLITE_TXN_WRITE * </ol> * ^Если argument S для sqlite3_txn_state(D,S) не является * именем допустимой схемы, то возвращается -1.

  **Форма вызова [`sqlite3_txn_state`](../../docs/core_catalog/bindings/db.lm2#L25743):**

  ```lm2
  db\sql\sqlite3\txn_state(input_arg1 input_zSchema)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:189700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-189700)

  Источник: [sqlite3.c:189696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L189696) · [sqlite3.h:7097](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7097)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_bb556cbb09b13990).

  **По теме:** [DevDocs: sqlite3_txn_state](https://devdocs.io/sqlite/c3ref/txn_state) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_txn_state](https://www.sqlite.org/c3ref/txn_state.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\win32_set_directory`](../../docs/core_catalog/bindings/db.lm2#L28591)

  * CAPI3REF: Специальный интерфейс Win32 * * Эти интерфейсы доступны только в Windows. Интерфейс * [sqlite3_win32_set_directory] используется для установки значения, * связанного * с переменной [sqlite3_temp_directory] или [sqlite3_data_directory], на * zValue, в зависимости от значения parameter type. parameter zValue * должен быть NULL, чтобы предыдущее значение было освобождено через [sqlite3_free]; * значение, отличное от NULL, будет скопировано в memory, полученную из [sqlite3_malloc] * перед использованием. Интерфейс [sqlite3_win32_set_directory] возвращает * [SQLITE_OK] для обозначения успеха, [SQLITE_ERROR], если type не поддерживается, * или [SQLITE_NOMEM], если memory не удалось выделить. Значение переменной * [sqlite3_data_directory] предназначено для замены * текущего каталога на подплатформах Win32, где эта концепция * отсутствует, например. WinRT и UWP. Интерфейсы [sqlite3_win32_set_directory8] и * [sqlite3_win32_set_directory16] ведут себя точно так же, как интерфейс * sqlite3_win32_set_directory, за исключением того, что строковый parameter должен быть * UTF-8 или UTF-16,  соответственно.

  **Форма вызова [`sqlite3_win32_set_directory`](../../docs/core_catalog/bindings/db.lm2#L28591):**

  ```lm2
  db\sql\sqlite3\win32_set_directory(input_type input_zValue)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:50669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-50669)

  Источник: [sqlite3.h:6961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6961) · [sqlite3.h:6980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6980)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_da662ed5374069b1).

  **По теме:** [DevDocs: sqlite3_win32_set_directory](https://devdocs.io/sqlite/c3ref/win32_set_directory) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_win32_set_directory](https://www.sqlite.org/c3ref/win32_set_directory.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\win32_set_directory16`](../../docs/core_catalog/bindings/db.lm2#L28575)

  **Форма вызова [`sqlite3_win32_set_directory16`](../../docs/core_catalog/bindings/db.lm2#L28575):**

  ```lm2
  db\sql\sqlite3\win32_set_directory16(input_type input_zValue)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:50647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-50647)

  Источник: [sqlite3.h:6985](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6985) · [sqlite3.c:50648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L50648)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_ce2543d7f21944af).

  **По теме:** [DevDocs: sqlite3_win32_set_directory16](https://devdocs.io/sqlite/c3ref/win32_set_directory) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_win32_set_directory16](https://www.sqlite.org/c3ref/win32_set_directory.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\win32_set_directory8`](../../docs/core_catalog/bindings/db.lm2#L28563)

  **Форма вызова [`sqlite3_win32_set_directory8`](../../docs/core_catalog/bindings/db.lm2#L28563):**

  ```lm2
  db\sql\sqlite3\win32_set_directory8(input_type input_zValue)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:50603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-50603)

  Источник: [sqlite3.h:6984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6984) · [sqlite3.c:50604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L50604)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_244c77aa1bf150a4).

  **По теме:** [DevDocs: sqlite3_win32_set_directory8](https://devdocs.io/sqlite/c3ref/win32_set_directory) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_win32_set_directory8](https://www.sqlite.org/c3ref/win32_set_directory.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

### Пароли и инициализация TLS

| Аргументы | Назначение и использование |
| --- | --- |
| `conn` | Открытое соединение с базой данных, в котором выполняется операция. |
| `user`, `passwd`, `conn`, `algorithm`, `do_init` | Пользователь, пароль и алгоритм для подготовки пароля PostgreSQL. do_init у PQinitSSL выбирает инициализацию TLS библиотекой. |

- [`db\sql\PQchangePassword`](../../docs/core_catalog/bindings/db.lm2#L22894)

  PQchangePassword — экспортированная процедура смены пароля.

  **Форма вызова [`PQchangePassword`](../../docs/core_catalog/bindings/db.lm2#L22894):**

  ```lm2
  db\sql\postgresql_libpq\PQchangePassword(input_conn input_user input_passwd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-auth.c:1533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=ru#line-1533)

  Источник: [fe-auth.c:1507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-auth.c#L1507) · [libpq-fe.h:812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L812)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_e10be9994d432cd9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQchangePassword](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQencryptPassword`](../../docs/core_catalog/bindings/db.lm2#L22306)

  PQencryptPassword — экспортированная процедура шифрования пароля с помощью MD5.

  **Форма вызова [`PQencryptPassword`](../../docs/core_catalog/bindings/db.lm2#L22306):**

  ```lm2
  db\sql\postgresql_libpq\PQencryptPassword(input_passwd input_user)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-auth.c:1365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=ru#line-1365)

  Источник: [fe-auth.c:1356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-auth.c#L1356) · [libpq-fe.h:810](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L810)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_5023225378f32410).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQencryptPassword](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQencryptPasswordConn`](../../docs/core_catalog/bindings/db.lm2#L22911)

  PQencryptPasswordConn — экспортированная процедура шифрования пароля.

  **Форма вызова [`PQencryptPasswordConn`](../../docs/core_catalog/bindings/db.lm2#L22911):**

  ```lm2
  db\sql\postgresql_libpq\PQencryptPasswordConn(input_conn input_passwd input_user input_algorithm)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-auth.c:1408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=ru#line-1408)

  Источник: [fe-auth.c:1383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-auth.c#L1383) · [libpq-fe.h:811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L811)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_1d7460c4d5ff70c6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQencryptPasswordConn](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQinitSSL`](../../docs/core_catalog/bindings/db.lm2#L22338)

  Сообщите libpq, нужно ли инициализировать OpenSSL.

  **Форма вызова [`PQinitSSL`](../../docs/core_catalog/bindings/db.lm2#L22338):**

  ```lm2
  db\sql\postgresql_libpq\PQinitSSL(input_do_init)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-secure.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-117)

  Источник: [fe-secure.c:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-secure.c#L110) · [libpq-fe.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L434)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_6c1fe25e5e449290).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQinitSSL](https://www.postgresql.org/docs/18/libpq-ssl.html#LIBPQ-SSL-INITIALIZE) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

### Версия, инициализация и возможности

| Аргументы | Назначение и использование |
| --- | --- |
| `conn`, `handle` | Открытое соединение с базой данных, в котором выполняется операция. |
| `driver`, `pool` | Driver выбирает реализацию SQL-доступа APR; pool задаёт время жизни создаваемых объектов APR. |
| `arg1`, `arg2`, `arg3`, `op`, `N`, `P`, `zPassPhrase`, `iErrCode` | Параметры конкретной служебной операции: sqlite3_randomness получает число байтов N и буфер P; keyword_check — текст и длину; log — код ошибки и формат. |

- [`db\sql\PQbackendPID`](../../docs/core_catalog/bindings/db.lm2#L24189)

  **Форма вызова [`PQbackendPID`](../../docs/core_catalog/bindings/db.lm2#L24189):**

  ```lm2
  db\sql\postgresql_libpq\PQbackendPID(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:7680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7680)

  Источник: [libpq-fe.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L416)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_5107febc49b524a0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQbackendPID](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQisthreadsafe`](../../docs/core_catalog/bindings/db.lm2#L23763)

  libpq является thread-safe?

  **Форма вызова [`PQisthreadsafe`](../../docs/core_catalog/bindings/db.lm2#L23763):**

  ```lm2
  db\sql\postgresql_libpq\PQisthreadsafe()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [fe-exec.c:4023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4023)

  Источник: [fe-exec.c:4021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L4021) · [libpq-fe.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L561)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_552ba7505e6ffeff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQisthreadsafe](https://www.postgresql.org/docs/18/libpq-threading.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQlibVersion`](../../docs/core_catalog/bindings/db.lm2#L23769)

  Получите используемую версию библиотеки libpq.

  **Форма вызова [`PQlibVersion`](../../docs/core_catalog/bindings/db.lm2#L23769):**

  ```lm2
  db\sql\postgresql_libpq\PQlibVersion()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [fe-misc.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-65)

  Источник: [fe-misc.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-misc.c#L61) · [libpq-fe.h:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L708)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_51a6709113661bd7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQlibVersion](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQregisterThreadLock`](../../docs/core_catalog/bindings/db.lm2#L23817)

  **Форма вызова [`PQregisterThreadLock`](../../docs/core_catalog/bindings/db.lm2#L23817):**

  ```lm2
  db\sql\postgresql_libpq\PQregisterThreadLock(input_newhandler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:8302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-8302)

  Источник: [libpq-fe.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L470)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_972d55051d9c385c).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\dbd_get_driver`](../../docs/core_catalog/bindings/db.lm2#L21418)

  apr_dbd_get_driver: получить структуру драйвера для имени.

  **Результат:** APR_SUCCESS для успеха APR_ENOTIMPL для отсутствия драйвера (когда DSO не включен) APR_EDSOOPEN, если файл драйвера DSO не открывается APR_ESYMNOTFOUND, если файл драйвера не содержит драйвера

  **Форма вызова [`apr_dbd_get_driver`](../../docs/core_catalog/bindings/db.lm2#L21418):**

  ```lm2
  db\sql\apr_util\dbd_get_driver(input_pool input_name input_driver)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_dbd.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-155)

  Источник: [apr_dbd.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L95) · [apr_dbd.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_7b3340a9777762f7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_get_name`](../../docs/core_catalog/bindings/db.lm2#L21456)

  apr_dbd_get_name: получить имя записи из набора результатов.

  **Результат:** имя записи или NULL, если столбец выходит за пределы.

  **Форма вызова [`apr_dbd_get_name`](../../docs/core_catalog/bindings/db.lm2#L21456):**

  ```lm2
  db\sql\apr_util\dbd_get_name(input_driver input_res input_col)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_dbd.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-348)

  Источник: [apr_dbd.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L333) · [apr_dbd.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L340)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_68a6a19f0d5a349b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_init`](../../docs/core_catalog/bindings/db.lm2#L21881)

  apr_dbd_init: выполнить однократную инициализацию. Звоните только один раз.

  **Форма вызова [`apr_dbd_init`](../../docs/core_catalog/bindings/db.lm2#L21881):**

  ```lm2
  db\sql\apr_util\dbd_init(input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_dbd.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-90)

  Источник: [apr_dbd.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L89) · [apr_dbd.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_b5a20d7783e3a70d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_name`](../../docs/core_catalog/bindings/db.lm2#L21893)

  apr_dbd_name: узнать имя драйвера

  **Результат:** - имя

  **Форма вызова [`apr_dbd_name`](../../docs/core_catalog/bindings/db.lm2#L21893):**

  ```lm2
  db\sql\apr_util\dbd_name(input_driver)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_dbd.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-282)

  Источник: [apr_dbd.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L170) · [apr_dbd.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_ecdcc3ba5f672b2d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_native_handle`](../../docs/core_catalog/bindings/db.lm2#L21519)

  apr_dbd_native_handle: получить собственный handle базовой базы данных.

  **Результат:** - родная ручка

  **Форма вызова [`apr_dbd_native_handle`](../../docs/core_catalog/bindings/db.lm2#L21519):**

  ```lm2
  db\sql\apr_util\dbd_native_handle(input_driver input_handle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_dbd.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-287)

  Источник: [apr_dbd.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L177) · [apr_dbd.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L183)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_3913aa85c9090c39).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\activate_cerod`](../../docs/core_catalog/bindings/db.lm2#L24776)

  * Укажите ключ активации для базы данных CEROD. Если * не активировано, ни одна из процедур CEROD не будет работать.

  **Форма вызова [`sqlite3_activate_cerod`](../../docs/core_catalog/bindings/db.lm2#L24776):**

  ```lm2
  db\sql\sqlite3\activate_cerod(input_zPassPhrase)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sqlite3.h:6831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6831) · [sqlite3.h:6835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6835)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_26bc3456e01e54cb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\global_recover`](../../docs/core_catalog/bindings/db.lm2#L28618)

  * Эта function сейчас является анахронизмом. Раньше он использовался для восстановления после сбоя * malloc(), но теперь SQLite делает это автоматически.

  **Форма вызова [`sqlite3_global_recover`](../../docs/core_catalog/bindings/db.lm2#L28618):**

  ```lm2
  db\sql\sqlite3\global_recover()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [sqlite3.c:192343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192343)

  Источник: [sqlite3.c:192339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192339) · [sqlite3.h:6055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6055)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_185bb9f6d8abe17a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\initialize`](../../docs/core_catalog/bindings/db.lm2#L28627)

  * CAPI3REF: Инициализация библиотеки SQLite * * ^Процедура sqlite3_initialize() инициализирует * библиотеку SQLite. ^Процедура sqlite3_shutdown() * освобождает все ресурсы, выделенные sqlite3_initialize(). * Эти процедуры предназначены для облегчения инициализации и * завершения процессов во встроенных системах. Приложениям для рабочих станций, использующим * SQLite, обычно не требуется вызывать ни одну из этих процедур. * * Вызов sqlite3_initialize() является вызовом "effective", если это * первый раз, когда sqlite3_initialize() вызывается в течение жизни * процесса, или если это первый раз, когда sqlite3_initialize() вызывается * после вызова sqlite3_shutdown(). ^(Только эффективный вызов * sqlite3_initialize() выполняет какую-либо инициализацию. Все остальные вызовы * безвредны и не выполняют никаких операций.)^ * * Вызов sqlite3_shutdown() является вызовом "effective", если это первый * вызов sqlite3_shutdown() с момента последнего вызова sqlite3_initialize(). ^(Только * эффективный вызов sqlite3_shutdown() производит деинициализацию. * Все остальные допустимые вызовы sqlite3_shutdown() являются безвредными и не выполняют никаких операций.)^ * * Интерфейс sqlite3_initialize() является потокобезопасным, а sqlite3_shutdown() * - нет. Интерфейс sqlite3_shutdown() должен вызываться * только из одного thread. Все открытые [соединения с базой данных] должны быть закрыты, а все * другие ресурсы SQLite должны быть освобождены перед вызовом * sqlite3_shutdown(). * * Помимо прочего, ^sqlite3_initialize() вызовет * sqlite3_os_init(). Аналогично, ^sqlite3_shutdown() * вызовет sqlite3_os_end(). * * ^Подпрограмма sqlite3_initialize() возвращает [SQLITE_OK] в случае успеха. * ^Если по какой-то причине sqlite3_initialize() не может инициализировать * библиотеку (возможно, она не может выделить необходимый ресурс, * например, mutex), она возвращает [error code], отличный от [SQLITE_OK]. * * ^Процедура sqlite3_initialize() вызывается внутри многих других * интерфейсов SQLite, поэтому приложению обычно не требуется * напрямую вызывать sqlite3_initialize(). Например, [sqlite3_open()] * вызывает sqlite3_initialize(), поэтому библиотека SQLite будет автоматически * инициализирована при вызове [sqlite3_open()], если она еще не была инициализирована *. ^Однако, если SQLite скомпилирован с опцией времени компиляции [SQLITE_OMIT_AUTOINIT] *, то автоматические вызовы sqlite3_initialize() * опускаются, и приложение должно напрямую вызывать sqlite3_initialize() перед использованием любого другого интерфейса SQLite. Для максимальной переносимости * рекомендуется, чтобы приложения всегда вызывали sqlite3_initialize() * непосредственно перед использованием любого другого интерфейса SQLite. Это может потребоваться в будущих выпусках * SQLite. Другими словами, поведение, * проявляемое при компиляции SQLite с [SQLITE_OMIT_AUTOINIT], может стать * поведением по умолчанию в некоторых будущих выпусках SQLite. * * Процедура sqlite3_os_init() выполняет * инициализацию библиотеки SQLite, специфичную для операционной системы. Процедура sqlite3_os_end() * отменяет эффект sqlite3_os_init(). Типичные задачи, * выполняемые этими процедурами, включают выделение или освобождение * статических ресурсов, инициализацию глобальных переменных, * настройку модуля по умолчанию [sqlite3_vfs] или настройку * конфигурации по умолчанию с помощью [sqlite3_config()]. * * Приложение никогда не должно вызывать sqlite3_os_init() * или sqlite3_os_end() напрямую. Приложение должно вызывать только * sqlite3_initialize() и sqlite3_shutdown(). Интерфейс sqlite3_os_init() * автоматически вызывается sqlite3_initialize(), а * sqlite3_os_end() вызывается sqlite3_shutdown(). Соответствующие * реализации для sqlite3_os_init() и sqlite3_os_end() * встроены в SQLite, когда он компилируется для Unix, Windows или OS/2. * Когда [пользовательские сборки | создано для других платформ] * (с использованием опции [SQLITE_OS_OTHER=1] compile-time *) приложение должно предоставить подходящую реализацию для * sqlite3_os_init() и sqlite3_os_end(). Предоставленная приложением * реализация sqlite3_os_init() или sqlite3_os_end() * должна возвращать [SQLITE_OK] в случае успеха и некоторый другой [error code] в случае * неудачи.

  **Форма вызова [`sqlite3_initialize`](../../docs/core_catalog/bindings/db.lm2#L28627):**

  ```lm2
  db\sql\sqlite3\initialize()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [sqlite3.c:188711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-188711)

  Источник: [sqlite3.h:1614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1614) · [sqlite3.h:1689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1689)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_48d7b0e6e0f41b55).

  **По теме:** [DevDocs: sqlite3_initialize](https://devdocs.io/sqlite/c3ref/initialize) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_initialize](https://www.sqlite.org/c3ref/initialize.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\keyword_check`](../../docs/core_catalog/bindings/db.lm2#L24985)

  **Форма вызова [`sqlite3_keyword_check`](../../docs/core_catalog/bindings/db.lm2#L24985):**

  ```lm2
  db\sql\sqlite3\keyword_check(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:187122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-187122)

  Источник: [sqlite3.h:8829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8829) · [sqlite3.c:187122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L187122)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_64d03244817062dc).

  **По теме:** [DevDocs: sqlite3_keyword_check](https://devdocs.io/sqlite/c3ref/keyword_check) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_keyword_check](https://www.sqlite.org/c3ref/keyword_check.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\keyword_count`](../../docs/core_catalog/bindings/db.lm2#L28635)

  * Проверка ключевых слов CAPI3REF: SQL  * * Эти процедуры обеспечивают доступ к набору ключевых слов языка SQL *, распознаваемых SQLite. Приложения могут использовать эти процедуры, чтобы определить * необходимость экранирования определенного идентификатора (например, * путем заключения в кавычки double), чтобы не запутать анализатор. * * Интерфейс sqlite3_keyword_count() возвращает количество различных * ключевых слов, понятных SQLite. * * Интерфейс sqlite3_keyword_name(N,Z,L) находит N-е ключевое слово на основе 0 и * делает *Z pointer на это ключевое слово, выраженное как UTF8, и записывает количество * byte в ключевом слове в *L. string, на которую указывает *Z, не заканчивается * нулем. Подпрограмма sqlite3_keyword_name(N,Z,L) возвращает * SQLITE_OK, если N находится в заданных пределах, и SQLITE_ERROR, если нет. Если Z * или L являются NULL или недопустимыми pointer, то вызовы * sqlite3_keyword_name(N,Z,L) приводят к неопределенному поведению. * * Интерфейс sqlite3_keyword_check(Z,L) проверяет, является ли * L-байтовый идентификатор UTF8, на который указывает Z, ключевым словом, возвращая ненулевое *, если оно есть, и ноль, если нет. * * parser, используемый SQLite, прощает ошибки. Часто можно использовать * ключевое слово в качестве идентификатора, если такое использование * не приводит к неоднозначности синтаксического анализа. Например, оператор * "CREATE TABLE BEGIN(REPLACE,PRAGMA,END);" принимается SQLite и * создает новую таблицу с именем "BEGIN" с тремя столбцами с именами * "REPLACE", "PRAGMA",  и "END". Тем не менее, рекомендуется * избегать использования ключевых слов в качестве идентификаторов. Общие методы, используемые для предотвращения конфликтов имен ключевых слов, включают: * <ul> * <li>  Поместите все имена идентификаторов в кавычки double. Это официальный * SQL способ экранирования имен идентификаторов. * <li> Поместите имена идентификаторов внутри [...]. Это не стандартный SQL, * но это то, что делает сервер SQL, и поэтому многие программисты * используют этот метод. * <li> Начинайте каждый идентификатор с буквы "Z", поскольку никакие ключевые слова SQL не начинаются * с "Z". * <li> . Включите цифру где-нибудь в каждом имени идентификатора. * </ul> * * Обратите внимание, что количество ключевых слов, распознаваемых SQLite, может зависеть * от параметров времени компиляции. Например, "VACUUM" не является ключевым словом, если * SQLite скомпилирован с опцией [-DSQLITE_OMIT_VACUUM]. Кроме того, * в будущие выпуски SQLite могут быть добавлены новые ключевые слова.

  **Форма вызова [`sqlite3_keyword_count`](../../docs/core_catalog/bindings/db.lm2#L28635):**

  ```lm2
  db\sql\sqlite3\keyword_count()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [sqlite3.c:187121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-187121)

  Источник: [sqlite3.h:8780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8780) · [sqlite3.h:8827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8827)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_7ade3f57c6a7b376).

  **По теме:** [DevDocs: sqlite3_keyword_count](https://devdocs.io/sqlite/c3ref/keyword_check) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_keyword_count](https://www.sqlite.org/c3ref/keyword_check.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\keyword_name`](../../docs/core_catalog/bindings/db.lm2#L25058)

  **Форма вызова [`sqlite3_keyword_name`](../../docs/core_catalog/bindings/db.lm2#L25058):**

  ```lm2
  db\sql\sqlite3\keyword_name(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:187114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-187114)

  Источник: [sqlite3.h:8828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8828) · [sqlite3.c:187114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L187114)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_b196f5b13addebd0).

  **По теме:** [DevDocs: sqlite3_keyword_name](https://devdocs.io/sqlite/c3ref/keyword_check) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_keyword_name](https://www.sqlite.org/c3ref/keyword_check.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\libversion`](../../docs/core_catalog/bindings/db.lm2#L28602)

  реализация-OF: R-53536-42575 function sqlite3_libversion() возвращает * pointer на строковую константу sqlite3_version[].

  **Форма вызова [`sqlite3_libversion`](../../docs/core_catalog/bindings/db.lm2#L28602):**

  ```lm2
  db\sql\sqlite3\libversion()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [sqlite3.c:188449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-188449)

  Источник: [sqlite3.c:188446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L188446) · [sqlite3.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_ddd759b981d420d6).

  **По теме:** [DevDocs: sqlite3_libversion](https://devdocs.io/sqlite/c3ref/libversion) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_libversion](https://www.sqlite.org/c3ref/libversion.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\libversion_number`](../../docs/core_catalog/bindings/db.lm2#L28642)

  реализация-OF: R-35210-63508 function sqlite3_libversion_number() * возвращает integer, равное SQLITE_VERSION_NUMBER.

  **Пример LMX:**

  ```lm2
  db\sql\sqlite3\libversion_number()
  ```

  Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 3054001. Пример не запускался (NOT_RUN).

  **Форма вызова [`sqlite3_libversion_number`](../../docs/core_catalog/bindings/db.lm2#L28642):**

  ```lm2
  db\sql\sqlite3\libversion_number()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [sqlite3.c:188462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-188462)

  Источник: [sqlite3.c:188459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L188459) · [sqlite3.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L191)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_606884d65faa1050).

  **По теме:** [DevDocs: sqlite3_libversion_number](https://devdocs.io/sqlite/c3ref/libversion) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_libversion_number](https://www.sqlite.org/c3ref/libversion.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\log`](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_fa80c4e4839a61cb)

  * CAPI3REF: Интерфейс регистрации ошибок * * ^Интерфейс [sqlite3_log()] записывает сообщение в [журнал ошибок] *, установленный опцией [SQLITE_CONFIG_LOG] для [sqlite3_config()]. * ^Если ведение журнала включено, string zFormat и последующие argument * используются с [sqlite3_snprintf()] для генерации окончательной выходной string. * * Интерфейс sqlite3_log() предназначен для использования такими расширениями, как * виртуальные таблицы, function сортировки и function SQL. Хотя * нет ничего, что могло бы помешать приложению вызвать sqlite3_log(), это * считается дурным тоном. * * string zFormat не должна быть NULL. * * Чтобы избежать взаимоблокировок и других проблем с потоками, процедура sqlite3_log() * не будет использовать динамически выделяемую memory. Сообщение журнала хранится в * buffer фиксированной длины в stack. Если сообщение журнала длиннее * нескольких сотен символов, оно будет усечено до длины * buffer.

  **Форма вызова `sqlite3_log`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [sqlite3.c:34349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34349)

  Источник: [sqlite3.h:10020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10020) · [sqlite3.h:10041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10041)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_fa80c4e4839a61cb).

  **По теме:** [DevDocs: sqlite3_log](https://devdocs.io/sqlite/c3ref/log) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_log](https://www.sqlite.org/c3ref/log.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\msize`](../../docs/core_catalog/bindings/db.lm2#L28711)

  **Форма вызова [`sqlite3_msize`](../../docs/core_catalog/bindings/db.lm2#L28711):**

  ```lm2
  db\sql\sqlite3\msize(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:32208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-32208)

  Источник: [sqlite3.h:3339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3339) · [sqlite3.c:32208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L32208)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_e6a958b8348191a0).

  **По теме:** [DevDocs: sqlite3_msize](https://devdocs.io/sqlite/c3ref/free) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_msize](https://www.sqlite.org/c3ref/free.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\os_end`](../../docs/core_catalog/bindings/db.lm2#L28649)

  * Завершение работы интерфейса операционной системы. * * Некоторым операционным системам может потребоваться выполнить некоторую очистку в этой процедуре, * чтобы освободить динамически выделенные object. Но не в юниксе. * Эта процедура неактивна для unix.

  **Форма вызова [`sqlite3_os_end`](../../docs/core_catalog/bindings/db.lm2#L28649):**

  ```lm2
  db\sql\sqlite3\os_end()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C — варианты исходников:** [sqlite3.c:40642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-40642) · [sqlite3.c:49235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-49235) · [sqlite3.c:54609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-54609)

  Источник: [sqlite3.c:49228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L49228) · [sqlite3.h:1692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1692)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_ce974760397ae970).

  **По теме:** [DevDocs: sqlite3_os_end](https://devdocs.io/sqlite/c3ref/initialize) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_os_end](https://www.sqlite.org/c3ref/initialize.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\os_init`](../../docs/core_catalog/bindings/db.lm2#L28654)

  **Форма вызова [`sqlite3_os_init`](../../docs/core_catalog/bindings/db.lm2#L28654):**

  ```lm2
  db\sql\sqlite3\os_init()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C — варианты исходников:** [sqlite3.c:40639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-40639) · [sqlite3.c:49105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-49105) · [sqlite3.c:54482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-54482)

  Источник: [sqlite3.h:1691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1691)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_d87f4e49e3926c30).

  **По теме:** [DevDocs: sqlite3_os_init](https://devdocs.io/sqlite/c3ref/initialize) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_os_init](https://www.sqlite.org/c3ref/initialize.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\preupdate_count`](../../docs/core_catalog/bindings/db.lm2#L28876)

  * Эта function вызывается из callback перед обновлением, чтобы получить * количество столбцов в обновляемой, удаляемой или вставляемой строке.

  **Форма вызова [`sqlite3_preupdate_count`](../../docs/core_catalog/bindings/db.lm2#L28876):**

  ```lm2
  db\sql\sqlite3\preupdate_count(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:95667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95667)

  Источник: [sqlite3.c:95663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95663) · [sqlite3.h:11001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11001)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_506c032abb7f761c).

  **По теме:** [DevDocs: sqlite3_preupdate_count](https://devdocs.io/sqlite/c3ref/preupdate_blobwrite) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_preupdate_count](https://www.sqlite.org/c3ref/preupdate_blobwrite.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\preupdate_depth`](../../docs/core_catalog/bindings/db.lm2#L28886)

  * Эта function предназначена для вызова только из callback * перед обновлением. Он возвращает ноль, если изменение, вызвавшее callback, было * выполнено немедленно оператором пользователя SQL. Или, если изменение было сделано * программой-триггером, оно возвращает количество программ-триггеров, * находящихся в настоящее время в stack (1 для триггера верхнего уровня, 2 для триггера, запущенного * триггером верхнего уровня и т. д.). * * Для целей предыдущего абзаца триггером считается внешний ключ CASCADE, SET NULL * or SET DEFAULT action.

  **Форма вызова [`sqlite3_preupdate_depth`](../../docs/core_catalog/bindings/db.lm2#L28886):**

  ```lm2
  db\sql\sqlite3\preupdate_depth(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:95690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95690)

  Источник: [sqlite3.c:95679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95679) · [sqlite3.h:11002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11002)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_f6fce9a960dab316).

  **По теме:** [DevDocs: sqlite3_preupdate_depth](https://devdocs.io/sqlite/c3ref/preupdate_blobwrite) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_preupdate_depth](https://www.sqlite.org/c3ref/preupdate_blobwrite.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\preupdate_new`](../../docs/core_catalog/bindings/db.lm2#L27111)

  * Эта function вызывается из callback перед обновлением для получения * field строки, которая в данный момент обновляется или вставляется.

  **Форма вызова [`sqlite3_preupdate_new`](../../docs/core_catalog/bindings/db.lm2#L27111):**

  ```lm2
  db\sql\sqlite3\preupdate_new(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:95722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95722)

  Источник: [sqlite3.c:95718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95718) · [sqlite3.h:11003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11003)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_82bcf2d104be1615).

  **По теме:** [DevDocs: sqlite3_preupdate_new](https://devdocs.io/sqlite/c3ref/preupdate_blobwrite) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_preupdate_new](https://www.sqlite.org/c3ref/preupdate_blobwrite.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\preupdate_old`](../../docs/core_catalog/bindings/db.lm2#L27122)

  * Эта function вызывается из callback перед обновлением для получения * field строки, которая в данный момент обновляется или удаляется.

  **Форма вызова [`sqlite3_preupdate_old`](../../docs/core_catalog/bindings/db.lm2#L27122):**

  ```lm2
  db\sql\sqlite3\preupdate_old(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:95562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95562)

  Источник: [sqlite3.c:95558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95558) · [sqlite3.h:11000](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11000)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_5732b4aad6daf597).

  **По теме:** [DevDocs: sqlite3_preupdate_old](https://devdocs.io/sqlite/c3ref/preupdate_blobwrite) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_preupdate_old](https://www.sqlite.org/c3ref/preupdate_blobwrite.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\randomness`](../../docs/core_catalog/bindings/db.lm2#L25093)

  * CAPI3REF: Генератор псевдослучайных чисел * * SQLite содержит высококачественный генератор псевдослучайных чисел (PRNG), используемый для * выбора случайных чисел [ROWID | ROWID] при вставке новых record в таблицу, которая * уже использует максимально возможный размер [ROWID]. PRNG также используется для * встроенных function Random() и Randomblob() SQL. Этот интерфейс позволяет * приложениям получать доступ к тому же PRNG для других целей. * * ^Вызов этой процедуры сохраняет N byte случайных данных в buffer P. * ^parameter P может быть pointer NULL. * * ^Если эта подпрограмма ранее не вызывалась или если предыдущий * вызов имел N меньше единицы или pointer NULL для P, то PRNG * заполняется с использованием случайности, полученной из method xRandomness * object по умолчанию [sqlite3_vfs]. * ^Если предыдущий вызов этой подпрограммы имел N, равный 1 или более, и * не-NULL P, тогда псевдослучайность генерируется * внутренне и без обращения к [sqlite3_vfs] xRandomness * method.

  **Форма вызова [`sqlite3_randomness`](../../docs/core_catalog/bindings/db.lm2#L25093):**

  ```lm2
  db\sql\sqlite3\randomness(input_N input_P)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:35861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-35861)

  Источник: [sqlite3.c:35858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L35858) · [sqlite3.h:3367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L3367)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_94e8ae985ba712ca).

  **По теме:** [DevDocs: sqlite3_randomness](https://devdocs.io/sqlite/c3ref/randomness) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_randomness](https://www.sqlite.org/c3ref/randomness.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\shutdown`](../../docs/core_catalog/bindings/db.lm2#L28663)

  * Отменить эффекты sqlite3_initialize(). Не следует вызывать, * если имеются незавершенные соединения с базой данных или выделение memory, или * пока какая-либо часть SQLite используется в любом thread. Эта процедура * не является потокобезопасной. Но безопасно вызывать эту процедуру *, когда SQLite уже выключен. Если SQLite уже закрыт * при вызове этой подпрограммы, то эта подпрограмма является безвредной и неактивной.

  **Форма вызова [`sqlite3_shutdown`](../../docs/core_catalog/bindings/db.lm2#L28663):**

  ```lm2
  db\sql\sqlite3\shutdown()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [sqlite3.c:188740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-188740)

  Источник: [sqlite3.c:188732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L188732) · [sqlite3.h:1690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L1690)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a241bc744d048a90).

  **По теме:** [DevDocs: sqlite3_shutdown](https://devdocs.io/sqlite/c3ref/initialize) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_shutdown](https://www.sqlite.org/c3ref/initialize.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sourceid`](../../docs/core_catalog/bindings/db.lm2#L28608)

  Вернуть идентификатор источника для этой библиотеки

  **Форма вызова [`sqlite3_sourceid`](../../docs/core_catalog/bindings/db.lm2#L28608):**

  ```lm2
  db\sql\sqlite3\sourceid()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [sqlite3.c:271129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-271129)

  Источник: [sqlite3.c:271128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L271128) · [sqlite3.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L190)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_d1f41cb0d76adb67).

  **По теме:** [DevDocs: sqlite3_sourceid](https://devdocs.io/sqlite/c3ref/libversion) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_sourceid](https://www.sqlite.org/c3ref/libversion.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\system_errno`](../../docs/core_catalog/bindings/db.lm2#L28895)

  * CAPI3REF: код системной ошибки низкого уровня * METHOD: sqlite3 * * ^Попытка вернуть error code базовой операционной системы или номер ошибки, * которая вызвала самую последнюю ошибку ввода-вывода или не удалось открыть файл. * return value зависит от OS. Например, в системах unix, после того как * [sqlite3_open_v2()] возвращает [SQLITE_CANTOPEN], этот интерфейс можно * вызвать, чтобы вернуть базовый "errno", вызвавший проблему, * например, ENOSPC, EAUTH, EISDIR,  и т. д.

  **Форма вызова [`sqlite3_system_errno`](../../docs/core_catalog/bindings/db.lm2#L28895):**

  ```lm2
  db\sql\sqlite3\system_errno(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:191235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-191235)

  Источник: [sqlite3.h:11007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11007) · [sqlite3.h:11018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11018)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_be40c48c9e581b5c).

  **По теме:** [DevDocs: sqlite3_system_errno](https://devdocs.io/sqlite/c3ref/system_errno) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_system_errno](https://www.sqlite.org/c3ref/system_errno.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\test_control`](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_3621e8f42a778bb4)

  * CAPI3REF: Интерфейс тестирования * * ^Интерфейс sqlite3_test_control() используется для считывания внутреннего * состояния SQLite и внесения ошибок в SQLite для * целей тестирования. ^Первый parameter — это код операции, определяющий * количество, значение и действие всех последующих parameter. * * Этот интерфейс не предназначен для использования приложениями. Он существует исключительно * для проверки корректности работы библиотеки SQLite. В зависимости * от того, как скомпилирована библиотека SQLite, этот интерфейс может отсутствовать. * * Детали кодов операций, их значения, принимаемые ими parameter и то, что они делают, могут быть изменены без предварительного уведомления. * В отличие от большей части SQLite API, эта function не гарантирует * постоянную работу от одной версии к другой.

  **Форма вызова `sqlite3_test_control`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [sqlite3.c:192628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192628)

  Источник: [sqlite3.h:8711](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8711) · [sqlite3.h:8728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8728)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3621e8f42a778bb4).

  **По теме:** [DevDocs: sqlite3_test_control](https://devdocs.io/sqlite/c3ref/test_control) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_test_control](https://www.sqlite.org/c3ref/test_control.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\thread_cleanup`](../../docs/core_catalog/bindings/db.lm2#L28701)

  * Это удобная процедура, которая гарантирует, что все данные, * специфичные для этого thread, будут освобождены. * * SQLite больше не использует данные, специфичные для thread, поэтому эта процедура теперь * неактивна. Он сохранен для исторической совместимости.

  **Форма вызова [`sqlite3_thread_cleanup`](../../docs/core_catalog/bindings/db.lm2#L28701):**

  ```lm2
  db\sql\sqlite3\thread_cleanup()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [sqlite3.c:192423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192423)

  Источник: [sqlite3.c:192416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192416) · [sqlite3.h:6056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6056)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_7e5d7b46288fb594).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\threadsafe`](../../docs/core_catalog/bindings/db.lm2#L28672)

  * CAPI3REF: проверка, является ли библиотека thread-safe * * ^function sqlite3_threadsafe() возвращает ноль тогда и только тогда, когда * SQLite был скомпилирован с кодом mutex, опущенным из-за * [SQLITE_THREADSAFE] параметра времени компиляции, установленного в 0. * * SQLite можно скомпилировать как с mutex, так и без них. Если * макрос препроцессора C [SQLITE_THREADSAFE] равен 1 или 2, mutex * включены и SQLite является thread-safe. Если макрос * [SQLITE_THREADSAFE] равен 0, * mutex опускаются. Без mutex небезопасно * использовать SQLite одновременно из более чем одного thread. * * Включение mutex приводит к измеримому снижению производительности. * Поэтому, если скорость имеет первостепенное значение, имеет смысл отключить * mutex. Но для максимальной безопасности следует включить mutex. * ^По умолчанию mutex включены. * * Этот интерфейс может использоваться приложением, чтобы убедиться, что * версия SQLite, с которой оно ссылается, была скомпилирована с * желаемыми настройками макроса [SQLITE_THREADSAFE]. * * Этот интерфейс сообщает только о настройке mutex * во время компиляции flag [SQLITE_THREADSAFE]. Если SQLite скомпилирован с * SQLITE_THREADSAFE=1 or =2, то mutex включены по умолчанию, но * могут быть полностью или частично отключены с помощью вызова [sqlite3_config()] * с помощью глаголов [SQLITE_CONFIG_SINGLETHREAD], [SQLITE_CONFIG_MULTITHREAD], * or [SQLITE_CONFIG_SERIALIZED]. ^(return value function * sqlite3_threadsafe() показывает только настройку * thread-safe во время компиляции, а не какие-либо изменения этой настройки во время выполнения, сделанные * sqlite3_config(). Другими словами, return value из sqlite3_threadsafe() * не изменяется при вызовах sqlite3_config().)^ * * Дополнительную информацию см. в документации по режиму потоковой обработки.

  **Форма вызова [`sqlite3_threadsafe`](../../docs/core_catalog/bindings/db.lm2#L28672):**

  ```lm2
  db\sql\sqlite3\threadsafe()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [sqlite3.c:188468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-188468)

  Источник: [sqlite3.c:188464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L188464) · [sqlite3.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L223)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a59156859c2773f6).

  **По теме:** [DevDocs: sqlite3_threadsafe](https://devdocs.io/sqlite/c3ref/threadsafe) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_threadsafe](https://www.sqlite.org/c3ref/threadsafe.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

<a id="example-capi_606884d65faa1050"></a>
#### Пример: `db\sql\libversion_number`

Чтение точного номера версии SQLite.

```lm2
Examples:
    usage:
        return: int
        run:
            return: db\sql\libversion_number()
```

С этими начальными значениями вызов в CODE:

```lm2
C99Help_base_sqlite3\Examples\usage\run()
```

Проверка ожидает нативный результат: `3054001`.

[Пример LMX](../../docs/core_catalog/bindings/base_sqlite3.help.lm2#L45) · [Проверка LMX](../../docs/core_catalog/bindings/base_sqlite3.help.lm2#L57)

Статус исполнения проверок: `NOT_RUN`.
