# Диагностика и ресурсы

Диагностика и ресурсы — библиотеки Apache APR-util, libpq и SQLite.

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\sql`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SQLite | [Справка](../../docs/core_catalog/bindings/base_sqlite3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L24937) | Встраиваемые SQL-базы, подготовленные запросы, транзакции и расширения. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L21527) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libpq | [Справка](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L22182) | Подключение к PostgreSQL, выполнение SQL-запросов и чтение результатов. |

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

- [`db\sql\PQcancelErrorMessage`](../../docs/core_catalog/bindings/db.lm2#L24389)

  PQcancelErrorMessage

  **Форма вызова [`PQcancelErrorMessage`](../../docs/core_catalog/bindings/db.lm2#L24389):**

  ```lm2
  db\sql\postgresql_libpq\PQcancelErrorMessage(input_cancelConn)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает сообщение об ошибке, сгенерированное последней операцией отмены соединения.

  </details>

  **Реализация C:** [fe-cancel.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-325)

  Источник: [fe-cancel.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-318) · [libpq-fe.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-381) · [Адаптер LMX: db.lm2:24383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24383)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_c6fb27c4eff24317).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancelErrorMessage](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQcancelStatus`](../../docs/core_catalog/bindings/db.lm2#L24369)

  PQcancelStatus

  **Форма вызова [`PQcancelStatus`](../../docs/core_catalog/bindings/db.lm2#L24369):**

  ```lm2
  db\sql\postgresql_libpq\PQcancelStatus(input_cancelConn)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите статус отмены соединения.

  </details>

  **Реализация C:** [fe-cancel.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-302)

  Источник: [fe-cancel.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-296) · [libpq-fe.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-379) · [Адаптер LMX: db.lm2:24363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24363)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_977960365a229020).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancelStatus](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQerrorMessage`](../../docs/core_catalog/bindings/db.lm2#L24490)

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

  Передайте строку подключения к PostgreSQL в аргументах или переменных окружения PG*. По умолчанию выбрана база postgres. Лицензия примера — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

  **Форма вызова [`PQerrorMessage`](../../docs/core_catalog/bindings/db.lm2#L24490):**

  ```lm2
  db\sql\postgresql_libpq\PQerrorMessage(input_conn)
  ```

  **Реализация C:** [fe-connect.c:7644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7644)

  Источник: [libpq-fe.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-414) · [Адаптер LMX: db.lm2:24479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24479) · [testlibpq.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_54127c46fd5b2190).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQerrorMessage](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQpipelineStatus`](../../docs/core_catalog/bindings/db.lm2#L24417)

  **Форма вызова [`PQpipelineStatus`](../../docs/core_catalog/bindings/db.lm2#L24417):**

  ```lm2
  db\sql\postgresql_libpq\PQpipelineStatus(input_conn)
  ```

  **Реализация C:** [fe-connect.c:7688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7688)

  Источник: [libpq-fe.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-417) · [Адаптер LMX: db.lm2:24412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24412)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_a1726c6d25f486d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQpipelineStatus](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQresStatus`](../../docs/core_catalog/bindings/db.lm2#L22214)

  **Форма вызова [`PQresStatus`](../../docs/core_catalog/bindings/db.lm2#L22214):**

  ```lm2
  db\sql\postgresql_libpq\PQresStatus(input_status)
  ```

  **Реализация C:** [fe-exec.c:3450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3450)

  Источник: [libpq-fe.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-583) · [Адаптер LMX: db.lm2:22209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22209)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_531a7731b7f2a7e5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresStatus](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetErrorContextVisibility`](../../docs/core_catalog/bindings/db.lm2#L22849)

  Установите видимость CONTEXT для PQerrorMessage и PQresultErrorMessage.

  **Форма вызова [`PQsetErrorContextVisibility`](../../docs/core_catalog/bindings/db.lm2#L22849):**

  ```lm2
  db\sql\postgresql_libpq\PQsetErrorContextVisibility(input_conn input_show_context)
  ```

  **Реализация C:** [fe-connect.c:7796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7796)

  Источник: [libpq-fe.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-449) · [Адаптер LMX: db.lm2:22841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22841) · [libpq-fe.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-450) · [Адаптер LMX: db.lm2:22841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22841)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_d6ef48a0451aaa70).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetErrorContextVisibility](https://www.postgresql.org/docs/18/libpq-control.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetErrorVerbosity`](../../docs/core_catalog/bindings/db.lm2#L22894)

  Установите уровень детализации для PQerrorMessage и PQresultErrorMessage.

  **Форма вызова [`PQsetErrorVerbosity`](../../docs/core_catalog/bindings/db.lm2#L22894):**

  ```lm2
  db\sql\postgresql_libpq\PQsetErrorVerbosity(input_conn input_verbosity)
  ```

  **Реализация C:** [fe-connect.c:7784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7784)

  Источник: [libpq-fe.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-446) · [Адаптер LMX: db.lm2:22886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22886) · [libpq-fe.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-447) · [Адаптер LMX: db.lm2:22886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22886)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_07be57f94f2e4840).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetErrorVerbosity](https://www.postgresql.org/docs/18/libpq-control.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetNoticeProcessor`](../../docs/core_catalog/bindings/db.lm2#L22908)

  **Форма вызова [`PQsetNoticeProcessor`](../../docs/core_catalog/bindings/db.lm2#L22908):**

  ```lm2
  db\sql\postgresql_libpq\PQsetNoticeProcessor(input_conn input_proc input_arg)
  ```

  **Реализация C:** [fe-connect.c:7825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7825)

  Источник: [libpq-fe.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-457) · [Адаптер LMX: db.lm2:22899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22899)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_9d0efff01db42379).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetNoticeProcessor](https://www.postgresql.org/docs/18/libpq-notice-processing.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetNoticeReceiver`](../../docs/core_catalog/bindings/db.lm2#L22923)

  Переопределить процедуры обработки уведомлений по умолчанию

  **Форма вызова [`PQsetNoticeReceiver`](../../docs/core_catalog/bindings/db.lm2#L22923):**

  ```lm2
  db\sql\postgresql_libpq\PQsetNoticeReceiver(input_conn input_proc input_arg)
  ```

  **Реализация C:** [fe-connect.c:7808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7808)

  Источник: [libpq-fe.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-453) · [Адаптер LMX: db.lm2:22913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22913) · [libpq-fe.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-454) · [Адаптер LMX: db.lm2:22913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22913)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_7052b33d44523309).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetNoticeReceiver](https://www.postgresql.org/docs/18/libpq-notice-processing.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\dbd_error`](../../docs/core_catalog/bindings/db.lm2#L21768)

  apr_dbd_error: получить текущее сообщение об ошибке (если есть)

  **Результат:** текущее сообщение об ошибке базы данных или сообщение об errnum (зависит от реализации, игнорируется ли errnum)

  **Форма вызова [`apr_dbd_error`](../../docs/core_catalog/bindings/db.lm2#L21768):**

  ```lm2
  db\sql\apr_util\dbd_error(input_driver input_handle input_errnum)
  ```

  **Реализация C:** [apr_dbd.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-354)

  Источник: [apr_dbd.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-344) · [Адаптер LMX: db.lm2:21756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21756) · [apr_dbd.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-352) · [Адаптер LMX: db.lm2:21756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21756)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_3deef951a4aaabff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\errcode`](../../docs/core_catalog/bindings/db.lm2#L29276)

  error code и сообщения

  **Форма вызова [`sqlite3_errcode`](../../docs/core_catalog/bindings/db.lm2#L29276):**

  ```lm2
  db\sql\sqlite3\errcode(input_db)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Error Codes And Messages

  If the most recent sqlite3_* API call associated with database connection D failed, then the sqlite3_errcode(D) interface returns the numeric result code or extended result code for that API call. The sqlite3_extended_errcode() interface is the same except that it always returns the extended result code even when extended result codes are disabled.

  The values returned by sqlite3_errcode() and/or sqlite3_extended_errcode() might change with each API call. Except, there are some interfaces that are guaranteed to never change the value of the error code. The error-code preserving interfaces include the following:

  -  sqlite3_errcode()
  -  sqlite3_extended_errcode()
  -  sqlite3_errmsg()
  -  sqlite3_errmsg16()
  -  sqlite3_error_offset()
  -  sqlite3_db_handle()

  The sqlite3_errmsg() and sqlite3_errmsg16() return English-language text that describes the error, as either UTF-8 or UTF-16 respectively, or NULL if no error message is available. (See how SQLite handles invalid UTF for exceptions to this rule.) Memory to hold the error message string is managed internally. The application does not need to worry about freeing the result. However, the error string might be overwritten or deallocated by subsequent calls to other SQLite interface functions.

  The sqlite3_errstr(E) interface returns the English-language text that describes the result code E, as UTF-8, or NULL if E is not a result code for which a text error message is available. Memory to hold the error message string is managed internally and must not be freed by the application.

  If the most recent error references a specific token in the input SQL, the sqlite3_error_offset() interface returns the byte offset of the start of that token. The byte offset returned by sqlite3_error_offset() assumes that the input SQL is UTF-8. If the most recent error does not reference a specific token in the input SQL, then the sqlite3_error_offset() function returns -1.

  When the serialized threading mode is in use, it might be the case that a second error occurs on a separate thread in between the time of the first error and the call to these interfaces. When that happens, the second error will be reported since these interfaces always report the most recent result. To avoid this, each thread can obtain exclusive use of the database connection D by invoking `sqlite3_mutex_enter`(`sqlite3_db_mutex`(D)) before beginning to use D and invoking `sqlite3_mutex_leave`(`sqlite3_db_mutex`(D)) after all calls to the interfaces listed here are completed.

  If an interface fails with SQLITE_MISUSE, that means the interface was invoked incorrectly by the application. In that case, the error code and message may or may not be set.

  Return the most recent error code generated by an SQLite routine. If NULL is
  * passed to this function, we assume a malloc() failed during sqlite3_open().

  </details>

  **Реализация C:** [sqlite3.c:191205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-191205)

  Источник: [sqlite3.c:191201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-191201) · [sqlite3.h:4217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4217) · [Адаптер LMX: db.lm2:29266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29266)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3a41c2c7a2bb8ef4).

  **По теме:** [DevDocs: sqlite3_errcode](https://devdocs.io/sqlite/c3ref/errcode) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_errcode](https://www.sqlite.org/c3ref/errcode.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\errmsg`](../../docs/core_catalog/bindings/db.lm2#L29064)

  * Вернуть UTF-8 encoded объяснение самой последней * ошибки на английском языке.

  **Форма вызова [`sqlite3_errmsg`](../../docs/core_catalog/bindings/db.lm2#L29064):**

  ```lm2
  db\sql\sqlite3\errmsg(input_arg1)
  ```

  **Реализация C:** [sqlite3.c:191097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-191097)

  Источник: [sqlite3.c:191093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-191093) · [sqlite3.h:4283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4283) · [Адаптер LMX: db.lm2:29057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29057)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_47f0e635e097b535).

  **По теме:** [DevDocs: sqlite3_errmsg](https://devdocs.io/sqlite/c3ref/errcode) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_errmsg](https://www.sqlite.org/c3ref/errcode.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\errmsg16`](../../docs/core_catalog/bindings/db.lm2#L29075)

  * Вернуть UTF-16 encoded объяснение самой последней * ошибки на английском языке.

  **Форма вызова [`sqlite3_errmsg16`](../../docs/core_catalog/bindings/db.lm2#L29075):**

  ```lm2
  db\sql\sqlite3\errmsg16(input_arg1)
  ```

  **Реализация C:** [sqlite3.c:191163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-191163)

  Источник: [sqlite3.c:191159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-191159) · [sqlite3.h:4284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4284) · [Адаптер LMX: db.lm2:29068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29068)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_d3234185f038b2b5).

  **По теме:** [DevDocs: sqlite3_errmsg16](https://devdocs.io/sqlite/c3ref/errcode) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_errmsg16](https://www.sqlite.org/c3ref/errcode.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\error_offset`](../../docs/core_catalog/bindings/db.lm2#L29283)

  * Возвращает offset в byte последней ошибки.

  **Форма вызова [`sqlite3_error_offset`](../../docs/core_catalog/bindings/db.lm2#L29283):**

  ```lm2
  db\sql\sqlite3\error_offset(input_db)
  ```

  **Реализация C:** [sqlite3.c:191146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-191146)

  Источник: [sqlite3.c:191143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-191143) · [sqlite3.h:4286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4286) · [Адаптер LMX: db.lm2:29266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29266)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_f81c9edd8e5ea845).

  **По теме:** [DevDocs: sqlite3_error_offset](https://devdocs.io/sqlite/c3ref/errcode) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_error_offset](https://www.sqlite.org/c3ref/errcode.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\errstr`](../../docs/core_catalog/bindings/db.lm2#L25111)

  * Возвращает string, описывающую тип ошибки, указанный в argument *. На данный момент это просто вызывает внутреннюю function sqlite3ErrStr() *.

  **Форма вызова [`sqlite3_errstr`](../../docs/core_catalog/bindings/db.lm2#L25111):**

  ```lm2
  db\sql\sqlite3\errstr(input_arg1)
  ```

  <a id="worked-capi_bc0dd4055d49cc95"></a>
  **Пример на LMX · `sqlite3_errstr`**

  Сохраним адрес, возвращённый `errstr`, и проверим его перед обращением к данным.

  ```lm2
  const: @char: address := db\sql\sqlite3\errstr(inputInt1)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [sqlite3.c:191250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-191250)

  Источник: [sqlite3.c:191245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-191245) · [sqlite3.h:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4285) · [Адаптер LMX: db.lm2:25104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25104)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_bc0dd4055d49cc95).

  **По теме:** [DevDocs: sqlite3_errstr](https://devdocs.io/sqlite/c3ref/errcode) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_errstr](https://www.sqlite.org/c3ref/errcode.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\extended_errcode`](../../docs/core_catalog/bindings/db.lm2#L29289)

  **Форма вызова [`sqlite3_extended_errcode`](../../docs/core_catalog/bindings/db.lm2#L29289):**

  ```lm2
  db\sql\sqlite3\extended_errcode(input_db)
  ```

  **Реализация C:** [sqlite3.c:191220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-191220)

  Источник: [sqlite3.h:4282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4282) · [Адаптер LMX: db.lm2:29266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29266) · [sqlite3.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-262) · [Адаптер LMX: db.lm2:29266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29266)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_185486f46934c531).

  **По теме:** [DevDocs: sqlite3_extended_errcode](https://devdocs.io/sqlite/c3ref/errcode) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_extended_errcode](https://www.sqlite.org/c3ref/errcode.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\set_errmsg`](../../docs/core_catalog/bindings/db.lm2#L27206)

  установите error code и сообщение

  **Форма вызова [`sqlite3_set_errmsg`](../../docs/core_catalog/bindings/db.lm2#L27206):**

  ```lm2
  db\sql\sqlite3\set_errmsg(input_db input_errcode input_zErrMsg)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Set Error Code And Message

  Set the error code of the database handle passed as the first argument to errcode, and the error message to a copy of nul-terminated string zErrMsg. If zErrMsg is passed NULL, then the error message is set to the default message associated with the supplied error code. Subsequent calls to `sqlite3_errcode()` and `sqlite3_errmsg()` and similar will return the values set by this routine in place of what was previously set by SQLite itself.

  This function returns SQLITE_OK if the error code and error message are successfully set, SQLITE_NOMEM if an OOM occurs, and SQLITE_MISUSE if the database handle is NULL or invalid.

  The error code and message set by this routine remains in effect until they are changed, either by another call to this routine or until they are changed to by SQLite itself to reflect the result of some subsquent API call.

  This function is intended for use by SQLite extensions or wrappers. The idea is that an extension or wrapper can use this routine to set error messages and error codes and thus behave more like a core SQLite feature from the point of view of an application.

  Set the error code and error message associated with the database handle.
  *
  * This routine is intended to be called by outside extensions (ex: the
  * Session extension). Internal logic should invoke sqlite3Error() or
  * sqlite3ErrorWithMsg() directly.

  </details>

  **Реализация C:** [sqlite3.c:191127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-191127)

  Источник: [sqlite3.c:191120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-191120) · [sqlite3.h:4288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4288) · [Адаптер LMX: db.lm2:27192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27192)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_203900cc7807ae42).

  **По теме:** [DevDocs: sqlite3_set_errmsg](https://devdocs.io/sqlite/c3ref/set_errmsg) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_set_errmsg](https://www.sqlite.org/c3ref/set_errmsg.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\status`](../../docs/core_catalog/bindings/db.lm2#L25392)

  Статус выполнения SQLite

  **Форма вызова [`sqlite3_status`](../../docs/core_catalog/bindings/db.lm2#L25392):**

  ```lm2
  db\sql\sqlite3\status(input_op input_pCurrent input_pHighwater input_resetFlag)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  SQLite Runtime Status

  These interfaces are used to retrieve runtime status information about the performance of SQLite, and optionally to reset various highwater marks. The first argument is an integer code for the specific parameter to measure. Recognized integer codes are of the form SQLITE_STATUS_... (`status parameters`). The current value of the parameter is returned into *pCurrent. The highest recorded value is returned in *pHighwater. If the resetFlag is true, then the highest record value is reset after

  pHighwater is written. Some parameters do not record the highest value. For those parameters nothing is written into *pHighwater and the resetFlag is ignored. Other parameters record only the highwater mark and not the current value. For these latter parameters nothing is written into *pCurrent.

  The sqlite3_status() and sqlite3_status64() routines return SQLITE_OK on success and a non-zero error code on failure.

  If either the current value or the highwater mark is too large to be represented by a 32-bit integer, then the values returned by sqlite3_status() are undefined.

  See also: `sqlite3_db_status()`

  </details>

  **Реализация C:** [sqlite3.c:25467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-25467)

  Источник: [sqlite3.h:9007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-9007) · [Адаптер LMX: db.lm2:25378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25378) · [sqlite3.h:9033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-9033) · [Адаптер LMX: db.lm2:25378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25378)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_38a71dea6fe37e55).

  **По теме:** [DevDocs: sqlite3_status](https://devdocs.io/sqlite/c3ref/status) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_status](https://www.sqlite.org/c3ref/status.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\status64`](../../docs/core_catalog/bindings/db.lm2#L25408)

  * Информация о состоянии запроса.

  **Форма вызова [`sqlite3_status64`](../../docs/core_catalog/bindings/db.lm2#L25408):**

  ```lm2
  db\sql\sqlite3\status64(input_op input_pCurrent input_pHighwater input_resetFlag)
  ```

  **Реализация C:** [sqlite3.c:25442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-25442)

  Источник: [sqlite3.c:25439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-25439) · [sqlite3.h:9034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-9034) · [Адаптер LMX: db.lm2:25397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25397)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_4bdc0b2d47500fa6).

  **По теме:** [DevDocs: sqlite3_status64](https://devdocs.io/sqlite/c3ref/status) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_status64](https://www.sqlite.org/c3ref/status.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\str_errcode`](../../docs/core_catalog/bindings/db.lm2#L29795)

  Статус динамической string

  **Форма вызова [`sqlite3_str_errcode`](../../docs/core_catalog/bindings/db.lm2#L29795):**

  ```lm2
  db\sql\sqlite3\str_errcode(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Status Of A Dynamic String

  These interfaces return the current status of an `sqlite3_str` object.

  If any prior errors have occurred while constructing the dynamic string in sqlite3_str X, then the sqlite3_str_errcode(X) method will return an appropriate error code. The sqlite3_str_errcode(X) method returns `SQLITE_NOMEM` following any out-of-memory error, or `SQLITE_TOOBIG` if the size of the dynamic string exceeds `SQLITE_MAX_LENGTH`, or `SQLITE_OK` if there have been no errors.

  The sqlite3_str_length(X) method returns the current length, in bytes, of the dynamic string under construction in `sqlite3_str` object X. The length returned by sqlite3_str_length(X) does not include the zero-termination byte.

  The sqlite3_str_value(X) method returns a pointer to the current content of the dynamic string under construction in X. The value returned by sqlite3_str_value(X) is managed by the sqlite3_str object X and might be freed or altered by any subsequent method on the same `sqlite3_str` object. Applications must not use the pointer returned by sqlite3_str_value(X) after any subsequent method call on the same object. Applications may change the content of the string returned by sqlite3_str_value(X) as long as they do not write into any bytes outside the range of 0 to sqlite3_str_length(X) and do not read or write any byte after any subsequent sqlite3_str method call.

  Return any error code associated with p

  </details>

  **Реализация C:** [sqlite3.c:34107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34107)

  Источник: [sqlite3.c:34106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34106) · [sqlite3.h:8974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8974) · [Адаптер LMX: db.lm2:29787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29787)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_64b99ade2e223050).

  **По теме:** [DevDocs: sqlite3_str_errcode](https://devdocs.io/sqlite/c3ref/str_errcode) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_str_errcode](https://www.sqlite.org/c3ref/str_errcode.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

### Отмена и завершение запроса

| Аргументы | Назначение и использование |
| --- | --- |
| `conn` | Открытое соединение с базой данных, в котором выполняется операция. |
| `conn`, `cancelConn`, `cancel`, `errbuf`, `errbufsize` | Соединение/объект отмены и диагностика операции. errbuf с errbufsize предоставляет место для текста ошибки отмены. |

- [`db\sql\PQcancel`](../../docs/core_catalog/bindings/db.lm2#L22768)

  устаревшая версия PQcancelBlocking, но безопасная для сигналов

  **Форма вызова [`PQcancel`](../../docs/core_catalog/bindings/db.lm2#L22768):**

  ```lm2
  db\sql\postgresql_libpq\PQcancel(input_cancel input_errbuf input_errbufsize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PQcancel: старый, незашифрованный, но безопасный способ запроса отмены запроса.

  return value — true, если запрос на отмену был успешно отправлен, и false — в противном случае (в этом случае доступно сообщение об ошибке).

  Примечание: успешная отправка не является гарантией того, что на бэкэнде будет какой-либо эффект.  Приложение должно считать результат операции как обычно.

  В случае сбоя сообщение об ошибке сохраняется в файле *errbuf, который должен иметь размер errbufsize (рекомендуемый размер — 256 byte).  *errbuf не изменяется при успешном завершении.

  Внимание: мы хотим, чтобы эту процедуру можно было безопасно вызывать из обработчика сигнала (например, приложение может захотеть вызвать ее в обработчике SIGINT).
  Это означает, что мы не можем использовать какую-либо подпрограмму библиотеки C, которая может быть нереентерабельной.
  malloc/free часто не являются реентерабельными, и все, что может их вызвать, столь же опасно.  По этой причине мы избегаем здесь sprintf.  Создание сообщений об ошибках с помощью strcpy/strcat утомительно, но должно быть вполне безопасно.
  Мы также сохраняем/восстанавливаем errno, если поддержка обработчика сигнала не поддерживается.

  </details>

  **Реализация C:** [fe-cancel.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-548)

  Источник: [fe-cancel.c:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-527) · [libpq-fe.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-392) · [Адаптер LMX: db.lm2:22758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22758)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_fa9c4e69f0a819e8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancel](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-DEPRECATED) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQcancelBlocking`](../../docs/core_catalog/bindings/db.lm2#L24095)

  отправить запрос на отмену блокировки

  **Форма вызова [`PQcancelBlocking`](../../docs/core_catalog/bindings/db.lm2#L24095):**

  ```lm2
  db\sql\postgresql_libpq\PQcancelBlocking(input_cancelConn)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PQcancelBlocking

  Отправьте запрос на отмену в режиме блокировки.
  Возвращает 1 в случае успеха, 0 в противном случае.

  </details>

  **Реализация C:** [fe-cancel.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-190)

  Источник: [fe-cancel.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-183) · [libpq-fe.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-374) · [Адаптер LMX: db.lm2:24089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24089)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_70eae5f8c63379e6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancelBlocking](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQcancelCreate`](../../docs/core_catalog/bindings/db.lm2#L24270)

  Создайте PGcancelConn, который будет использоваться для отмены запроса к данному PGconn.

  **Форма вызова [`PQcancelCreate`](../../docs/core_catalog/bindings/db.lm2#L24270):**

  ```lm2
  db\sql\postgresql_libpq\PQcancelCreate(input_conn)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PQcancelCreate

  Создайте и верните PGcancelConn, который можно использовать для безопасной отмены запроса по данному соединению.

  Для этого необходимо либо следовать неблокирующему потоку через PQcancelStart() и PQcancelPoll(), либо блокировать PQcancelBlocking().

  </details>

  **Реализация C:** [fe-cancel.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-68)

  Источник: [fe-cancel.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-58) · [libpq-fe.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-368) · [Адаптер LMX: db.lm2:24264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24264)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_9f97df9e67db915e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancelCreate](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQcancelFinish`](../../docs/core_catalog/bindings/db.lm2#L24110)

  PQcancelFinish

  **Форма вызова [`PQcancelFinish`](../../docs/core_catalog/bindings/db.lm2#L24110):**

  ```lm2
  db\sql\postgresql_libpq\PQcancelFinish(input_cancelConn)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Закрывает и освобождает отмену соединения.

  </details>

  **Реализация C:** [fe-cancel.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-353)

  Источник: [fe-cancel.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-347) · [libpq-fe.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-383) · [Адаптер LMX: db.lm2:24105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24105)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_3e0829bd7543e63f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancelFinish](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQcancelPoll`](../../docs/core_catalog/bindings/db.lm2#L24085)

  опросить неблокирующий запрос на отмену

  **Форма вызова [`PQcancelPoll`](../../docs/core_catalog/bindings/db.lm2#L24085):**

  ```lm2
  db\sql\postgresql_libpq\PQcancelPoll(input_cancelConn)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PQcancelPoll

  Опрос отмены соединения. Подробности использования см. в PQconnectPoll.

  </details>

  **Реализация C:** [fe-cancel.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-226)

  Источник: [fe-cancel.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-220) · [libpq-fe.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-377) · [Адаптер LMX: db.lm2:24079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24079)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_8994332913ba2743).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancelPoll](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQcancelSocket`](../../docs/core_catalog/bindings/db.lm2#L24379)

  PQcancelSocket

  **Форма вызова [`PQcancelSocket`](../../docs/core_catalog/bindings/db.lm2#L24379):**

  ```lm2
  db\sql\postgresql_libpq\PQcancelSocket(input_cancelConn)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите socket отмены соединения.

  </details>

  **Реализация C:** [fe-cancel.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-313)

  Источник: [fe-cancel.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-307) · [libpq-fe.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-380) · [Адаптер LMX: db.lm2:24373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24373)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_4968037a8dbc9cbd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancelSocket](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQcancelStart`](../../docs/core_catalog/bindings/db.lm2#L24101)

  выдать запрос на отмену неблокирующим способом

  **Форма вызова [`PQcancelStart`](../../docs/core_catalog/bindings/db.lm2#L24101):**

  ```lm2
  db\sql\postgresql_libpq\PQcancelStart(input_cancelConn)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PQcancelStart

  Начинает отправку запроса на отмену в неблокирующем режиме. Возвращает 1 в случае успеха, 0 в противном случае.

  </details>

  **Реализация C:** [fe-cancel.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-204)

  Источник: [fe-cancel.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-197) · [libpq-fe.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-371) · [Адаптер LMX: db.lm2:24089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24089)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_fa5e0b3a6fa019d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancelStart](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQconsumeInput`](../../docs/core_catalog/bindings/db.lm2#L24152)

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

  Отправьте четыре уведомления `NOTIFY TBL2` из второго клиента PostgreSQL. Соседний SQL-файл показывает вариант с правилом. Лицензия примера — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

  **Форма вызова [`PQconsumeInput`](../../docs/core_catalog/bindings/db.lm2#L24152):**

  ```lm2
  db\sql\postgresql_libpq\PQconsumeInput(input_conn)
  ```

  **Реализация C:** [fe-exec.c:2001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2001)

  Источник: [fe-exec.c:1995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1995) · [libpq-fe.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-534) · [Адаптер LMX: db.lm2:24146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24146)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_821206aeb06f01c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconsumeInput](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQflush`](../../docs/core_catalog/bindings/db.lm2#L24178)

  Принудительно записать buffer записи (или хотя бы попробовать)

  **Форма вызова [`PQflush`](../../docs/core_catalog/bindings/db.lm2#L24178):**

  ```lm2
  db\sql\postgresql_libpq\PQflush(input_conn)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  попробуйте принудительно удалить данные, это действительно полезно только для неблокирующих пользователей

  </details>

  **Реализация C:** [fe-exec.c:4031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4031)

  Источник: [fe-exec.c:4029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4029) · [libpq-fe.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-566) · [Адаптер LMX: db.lm2:24146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24146)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_ce7407ccb78bc59e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQflush](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQfreeCancel`](../../docs/core_catalog/bindings/db.lm2#L24074)

  освободить structure отмены

  **Форма вызова [`PQfreeCancel`](../../docs/core_catalog/bindings/db.lm2#L24074):**

  ```lm2
  db\sql\postgresql_libpq\PQfreeCancel(input_cancel)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PQfreeCancel: освободить structure отмены

  </details>

  **Реализация C:** [fe-cancel.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-502)

  Источник: [fe-cancel.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-500) · [libpq-fe.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-389) · [Адаптер LMX: db.lm2:24069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24069)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_36b664606c5510c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfreeCancel](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-DEPRECATED) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQrequestCancel`](../../docs/core_catalog/bindings/db.lm2#L24202)

  устаревшая версия PQcancel; не thread-safe

  **Форма вызова [`PQrequestCancel`](../../docs/core_catalog/bindings/db.lm2#L24202):**

  ```lm2
  db\sql\postgresql_libpq\PQrequestCancel(input_conn)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PQrequestCancel: старая, не thread-safe function для запроса отмены запроса.

  Возвращает true, если можно отправить запрос на отмену, и false, если нет.

  В случае сбоя сообщение об ошибке сохраняется в conn->errorMessage; это означает, что это нельзя использовать, когда с object соединения могут выполняться другие активные операции.

  Примечание: сообщения об ошибках будут обрезаны при текущем размере buffer сообщений об ошибках, поскольку мы не смеем пытаться расширить conn->errorMessage!

  </details>

  **Реализация C:** [fe-cancel.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-752)

  Источник: [fe-cancel.c:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-739) · [libpq-fe.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-395) · [Адаптер LMX: db.lm2:24146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24146)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_24f9f58d02f19d73).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQrequestCancel](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-DEPRECATED) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsendFlushRequest`](../../docs/core_catalog/bindings/db.lm2#L24215)

  PQsendFlushRequest Отправьте серверу запрос на очистку buffer. Полезно в режиме конвейера, когда точка синхронизации нежелательна.

  **Форма вызова [`PQsendFlushRequest`](../../docs/core_catalog/bindings/db.lm2#L24215):**

  ```lm2
  db\sql\postgresql_libpq\PQsendFlushRequest(input_conn)
  ```

  **Реализация C:** [fe-exec.c:3402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3402)

  Источник: [fe-exec.c:3396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3396) · [libpq-fe.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-540) · [Адаптер LMX: db.lm2:24146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24146)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_dc3d7031404d37d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendFlushRequest](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\interrupt`](../../docs/core_catalog/bindings/db.lm2#L29262)

  Прерывание длительного запроса

  **Форма вызова [`sqlite3_interrupt`](../../docs/core_catalog/bindings/db.lm2#L29262):**

  ```lm2
  db\sql\sqlite3\interrupt(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Interrupt A Long-Running Query

  This function causes any pending database operation to abort and return at its earliest opportunity. This routine is typically called in response to a user action such as pressing "Cancel" or Ctrl-C where the user wants a long query operation to halt immediately.

  It is safe to call this routine from a thread different from the thread that is currently running the database operation. But it is not safe to call this routine with a database connection that is closed or might close before sqlite3_interrupt() returns.

  If an SQL operation is very nearly finished at the time when sqlite3_interrupt() is called, then it might not have an opportunity to be interrupted and might continue to completion.

  An SQL operation that is interrupted will return `SQLITE_INTERRUPT`. If the interrupted SQL operation is an INSERT, UPDATE, or DELETE that is inside an explicit transaction, then the entire transaction will be rolled back automatically.

  The sqlite3_interrupt(D) call is in effect until all currently running SQL statements on database connection D complete. Any new SQL statements that are started after the sqlite3_interrupt() call and before the running statement count reaches zero are interrupted as if they had been running prior to the sqlite3_interrupt() call. New SQL statements that are started after the running statement count reaches zero are not effected by the sqlite3_interrupt(). A call to sqlite3_interrupt(D) that occurs when there are no running SQL statements is a no-op and has no effect on SQL statements that are started after the sqlite3_interrupt() call returns.

  The sqlite3_is_interrupted(D) interface can be used to determine whether or not an interrupt is currently in effect for database connection D. It returns 1 if an interrupt is currently in effect, or 0 otherwise.

  Cause any pending operation to stop at its earliest opportunity.

  </details>

  **Реализация C:** [sqlite3.c:190283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190283)

  Источник: [sqlite3.c:190280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190280) · [sqlite3.h:2915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-2915) · [Адаптер LMX: db.lm2:29254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29254)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_e23d23fe7429275d).

  **По теме:** [DevDocs: sqlite3_interrupt](https://devdocs.io/sqlite/c3ref/interrupt) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_interrupt](https://www.sqlite.org/c3ref/interrupt.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\is_interrupted`](../../docs/core_catalog/bindings/db.lm2#L29142)

  * Возвращает true или false в зависимости от того, ожидает ли прерывание * соединение с базой данных.

  **Форма вызова [`sqlite3_is_interrupted`](../../docs/core_catalog/bindings/db.lm2#L29142):**

  ```lm2
  db\sql\sqlite3\is_interrupted(input_arg1)
  ```

  <a id="worked-capi_f89fc10dad26500b"></a>
  **Пример на LMX · `sqlite3_is_interrupted`**

  Сверим ответ `is_interrupted` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := db\sql\sqlite3\is_interrupted(inputSqlite31)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [sqlite3.c:190299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190299)

  Источник: [sqlite3.c:190295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190295) · [sqlite3.h:2955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-2955) · [Адаптер LMX: db.lm2:29079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29079)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_f89fc10dad26500b).

  **По теме:** [DevDocs: sqlite3_is_interrupted](https://devdocs.io/sqlite/c3ref/interrupt) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_is_interrupted](https://www.sqlite.org/c3ref/interrupt.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

### Память и аллокаторы

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `varargs`, `arg4`, `ptr`, `resetFlag` | У sqlite3_malloc arg1 — размер, у free — адрес, у realloc arg1/arg2 — адрес и новый размер. В printf-вариантах позиции задают формат, буфер и значения по сигнатуре метода. |

- [`db\sql\PQfreemem`](../../docs/core_catalog/bindings/db.lm2#L24064)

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

  Отправьте четыре уведомления `NOTIFY TBL2` из второго клиента PostgreSQL. Соседний SQL-файл показывает вариант с правилом. Лицензия примера — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

  **Форма вызова [`PQfreemem`](../../docs/core_catalog/bindings/db.lm2#L24064):**

  ```lm2
  db\sql\postgresql_libpq\PQfreemem(input_ptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PQfreemem — безопасно освобождает выделенную memory

  Требуется в основном для Win32, кроме многопоточного DLL (/MD in VC6) Используется для освобождения memory из PQescapeBytea()/PQunescapeBytea().

  </details>

  **Реализация C:** [fe-exec.c:4063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4063)

  Источник: [fe-exec.c:4056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4056) · [libpq-fe.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-625) · [Адаптер LMX: db.lm2:24059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24059)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_0deeb3a8e58729c6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfreemem](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\free`](../../docs/core_catalog/bindings/db.lm2#L29001)

  * Свободная memory, ранее полученная с помощью sqlite3Malloc().

  **Форма вызова [`sqlite3_free`](../../docs/core_catalog/bindings/db.lm2#L29001):**

  ```lm2
  db\sql\sqlite3\free(input_arg1)
  ```

  **Реализация C:** [sqlite3.c:32217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-32217)

  Источник: [sqlite3.c:32214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-32214) · [sqlite3.h:3338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-3338) · [Адаптер LMX: db.lm2:28996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28996)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_5fa4c9e1cc5ba41b).

  **По теме:** [DevDocs: sqlite3_free](https://devdocs.io/sqlite/c3ref/free) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_free](https://www.sqlite.org/c3ref/free.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\free_table`](../../docs/core_catalog/bindings/db.lm2#L29025)

  **Форма вызова [`sqlite3_free_table`](../../docs/core_catalog/bindings/db.lm2#L29025):**

  ```lm2
  db\sql\sqlite3\free_table(input_result)
  ```

  **Реализация C:** [sqlite3.c:158862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-158862)

  Источник: [sqlite3.h:3212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-3212) · [Адаптер LMX: db.lm2:29021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29021) · [sqlite3.c:158863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-158863)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_0008331f4a3a97e8).

  **По теме:** [DevDocs: sqlite3_free_table](https://devdocs.io/sqlite/c3ref/free_table) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_free_table](https://www.sqlite.org/c3ref/free_table.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\malloc`](../../docs/core_catalog/bindings/db.lm2#L25124)

  Подсистема распределения memory

  **Форма вызова [`sqlite3_malloc`](../../docs/core_catalog/bindings/db.lm2#L25124):**

  ```lm2
  db\sql\sqlite3\malloc(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Memory Allocation Subsystem

  The SQLite core uses these three routines for all of its own internal memory allocation needs. "Core" in the previous sentence does not include operating-system specific VFS implementation. The Windows VFS uses native malloc() and free() for some operations.

  The sqlite3_malloc() routine returns a pointer to a block of memory at least N bytes in length, where N is the parameter. If sqlite3_malloc() is unable to obtain sufficient free memory, it returns a NULL pointer. If the parameter N to sqlite3_malloc() is zero or negative then sqlite3_malloc() returns a NULL pointer.

  The sqlite3_malloc64(N) routine works just like sqlite3_malloc(N) except that N is an unsigned 64-bit integer instead of a signed 32-bit integer.

  Calling sqlite3_free() with a pointer previously returned by sqlite3_malloc() or sqlite3_realloc() releases that memory so that it might be reused. The sqlite3_free() routine is a no-op if it is called with a NULL pointer. Passing a NULL pointer to sqlite3_free() is harmless. After being freed, memory should neither be read nor written. Even reading previously freed memory might result in a segmentation fault or other severe error. Memory corruption, a segmentation fault, or other severe error might result if sqlite3_free() is called with a non-NULL pointer that was not obtained from sqlite3_malloc() or sqlite3_realloc().

  The sqlite3_realloc(X,N) interface attempts to resize a prior memory allocation X to be at least N bytes. If the X parameter to sqlite3_realloc(X,N) is a NULL pointer then its behavior is identical to calling sqlite3_malloc(N). If the N parameter to sqlite3_realloc(X,N) is zero or negative then the behavior is exactly the same as calling sqlite3_free(X). sqlite3_realloc(X,N) returns a pointer to a memory allocation of at least N bytes in size or NULL if insufficient memory is available.

  If M is the size of the prior allocation, then min(N,M) bytes of the prior allocation are copied into the beginning of the buffer returned by sqlite3_realloc(X,N) and the prior allocation is freed. If sqlite3_realloc(X,N) returns NULL and N is positive, then the prior allocation is not freed.

  The sqlite3_realloc64(X,N) interface works the same as sqlite3_realloc(X,N) except that N is a 64-bit unsigned integer instead of a 32-bit signed integer.

  If X is a memory allocation previously obtained from sqlite3_malloc(), sqlite3_malloc64(), sqlite3_realloc(), or sqlite3_realloc64(), then sqlite3_msize(X) returns the size of that memory allocation in bytes. The value returned by sqlite3_msize(X) might be larger than the number of bytes requested when X was allocated. If X is a NULL pointer then sqlite3_msize(X) returns zero. If X points to something that is not the beginning of memory allocation, or if it points to a formerly valid memory allocation that has now been freed, then the behavior of sqlite3_msize(X) is undefined and possibly harmful.

  The memory returned by sqlite3_malloc(), sqlite3_realloc(), sqlite3_malloc64(), and sqlite3_realloc64() is always aligned to at least an 8 byte boundary, or to a 4 byte boundary if the `SQLITE_4_BYTE_ALIGNED_MALLOC` compile-time option is used.

  The pointer arguments to `sqlite3_free()` and `sqlite3_realloc()` must be either NULL or else pointers obtained from a prior invocation of `sqlite3_malloc()` or `sqlite3_realloc()` that have not yet been released.

  The application must not read or write any part of a block of memory after it has been released using `sqlite3_free()` or `sqlite3_realloc()`.

  This version of the memory allocation is for use by the application.
  * First make sure the memory subsystem is initialized, then do the
  * allocation.

  </details>

  **Реализация C:** [sqlite3.c:32142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-32142)

  Источник: [sqlite3.c:32137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-32137) · [sqlite3.h:3259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-3259) · [Адаптер LMX: db.lm2:25115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25115)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_05fedbb2254059fa).

  **По теме:** [DevDocs: sqlite3_malloc](https://devdocs.io/sqlite/c3ref/free) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_malloc](https://www.sqlite.org/c3ref/free.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\malloc64`](../../docs/core_catalog/bindings/db.lm2#L31005)

  **Форма вызова [`sqlite3_malloc64`](../../docs/core_catalog/bindings/db.lm2#L31005):**

  ```lm2
  db\sql\sqlite3\malloc64(input_arg1)
  ```

  **Реализация C:** [sqlite3.c:32148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-32148)

  Источник: [sqlite3.h:3335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-3335) · [Адаптер LMX: db.lm2:31000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-31000) · [sqlite3.c:32148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-32148)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_956c26367beba6a0).

  **По теме:** [DevDocs: sqlite3_malloc64](https://devdocs.io/sqlite/c3ref/free) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_malloc64](https://www.sqlite.org/c3ref/free.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\memory_alarm`](../../docs/core_catalog/bindings/db.lm2#L28789)

  **Форма вызова [`sqlite3_memory_alarm`](../../docs/core_catalog/bindings/db.lm2#L28789):**

  ```lm2
  db\sql\sqlite3\memory_alarm(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [sqlite3.c:31898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-31898)

  Источник: [sqlite3.h:6057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6057) · [Адаптер LMX: db.lm2:28779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28779)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_4f3044ac5f1062a1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\memory_highwater`](../../docs/core_catalog/bindings/db.lm2#L25148)

  * Возвращает максимальный объем memory, который когда-либо был * извлечен с момента начала этого процесса * или с момента последнего сброса.

  **Форма вызова [`sqlite3_memory_highwater`](../../docs/core_catalog/bindings/db.lm2#L25148):**

  ```lm2
  db\sql\sqlite3\memory_highwater(input_resetFlag)
  ```

  <a id="worked-capi_0b8d7127c8a2e91e"></a>
  **Пример на LMX · `sqlite3_memory_highwater`**

  Соберём входные данные для `memory_highwater` в одном описании метода.

  ```lm2
  ReadMemoryHighwater:
      int: resetFlag
      return: db\sql\sqlite3\sqlite3_int64
      run:
          return: db\sql\sqlite3\memory_highwater(resetFlag)
  ```

  При вызове `run` получим значение типа `sqlite3_int64`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [sqlite3.c:32034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-32034)

  Источник: [sqlite3.c:32029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-32029) · [sqlite3.h:3365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-3365) · [Адаптер LMX: db.lm2:25141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25141)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_0b8d7127c8a2e91e).

  **По теме:** [DevDocs: sqlite3_memory_highwater](https://devdocs.io/sqlite/c3ref/memory_highwater) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_memory_highwater](https://www.sqlite.org/c3ref/memory_highwater.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\memory_used`](../../docs/core_catalog/bindings/db.lm2#L28965)

  Статистика memory allocator

  **Форма вызова [`sqlite3_memory_used`](../../docs/core_catalog/bindings/db.lm2#L28965):**

  ```lm2
  db\sql\sqlite3\memory_used()
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Memory Allocator Statistics

  SQLite provides these two interfaces for reporting on the status of the `sqlite3_malloc()`, `sqlite3_free()`, and `sqlite3_realloc()` routines, which form the built-in memory allocation subsystem.

  The `sqlite3_memory_used()` routine returns the number of bytes of memory currently outstanding (malloced but not freed). The `sqlite3_memory_highwater()` routine returns the maximum value of `sqlite3_memory_used()` since the high-water mark was last reset. The values returned by `sqlite3_memory_used()` and `sqlite3_memory_highwater()` include any overhead added by SQLite in its implementation of `sqlite3_malloc()`, but not overhead added by any underlying system library routines that `sqlite3_malloc()` may call.

  The memory high-water mark is reset to the current value of `sqlite3_memory_used()` if and only if the parameter to `sqlite3_memory_highwater()` is true. The value returned by sqlite3_memory_highwater(1) is the high-water mark prior to the reset.

  Return the amount of memory currently checked out.

  </details>

  **Реализация C:** [sqlite3.c:32023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-32023)

  Источник: [sqlite3.c:32020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-32020) · [sqlite3.h:3341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-3341) · [Адаптер LMX: db.lm2:28956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28956)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_18e4c749ed01b616).

  **По теме:** [DevDocs: sqlite3_memory_used](https://devdocs.io/sqlite/c3ref/memory_highwater) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_memory_used](https://www.sqlite.org/c3ref/memory_highwater.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\mprintf`](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_4f38b9ae2f16c987)

  function печати форматированных string

  **Форма вызова `sqlite3_mprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Formatted String Printing Functions

  These routines are work-alikes of the "printf()" family of functions from the standard C library. These routines understand most of the common formatting options from the standard library printf() plus some additional non-standard formats ([%q], [%Q], [%w], and [%z]). See the built-in printf() documentation for details.

  The sqlite3_mprintf() and sqlite3_vmprintf() routines write their results into memory obtained from `sqlite3_malloc64()`. The strings returned by these two routines should be released by `sqlite3_free()`. Both routines return a NULL pointer if `sqlite3_malloc64()` is unable to allocate enough memory to hold the resulting string.

  The sqlite3_snprintf() routine is similar to "snprintf()" from the standard C library. The result is written into the buffer supplied as the second parameter whose size is given by the first parameter. Note that the order of the first two parameters is reversed from snprintf(). This is an historical accident that cannot be fixed without breaking backwards compatibility. Note also that sqlite3_snprintf() returns a pointer to its buffer instead of the number of characters actually written into the buffer. We admit that the number of characters written would be a more useful return value but we cannot change the implementation of sqlite3_snprintf() now without breaking compatibility.

  As long as the buffer size is greater than zero, sqlite3_snprintf() guarantees that the buffer is always zero-terminated. The first parameter "n" is the total size of the buffer, including space for the zero terminator. So the longest string that can be completely written will be n-1 characters.

  The sqlite3_vsnprintf() routine is a varargs version of sqlite3_snprintf().

  See also: built-in printf(), printf() SQL function

  </details>

  **Реализация C:** [sqlite3.c:34254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34254)

  Источник: [sqlite3.h:3214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-3214) · [Описание LMX: base_sqlite3.lmx:219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_sqlite3.lmx&lang=ru#line-219) · [sqlite3.h:3254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-3254) · [Описание LMX: base_sqlite3.lmx:219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_sqlite3.lmx&lang=ru#line-219)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_4f38b9ae2f16c987).

  **По теме:** [DevDocs: sqlite3_mprintf](https://devdocs.io/sqlite/c3ref/mprintf) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_mprintf](https://www.sqlite.org/c3ref/mprintf.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\mutex_alloc`](../../docs/core_catalog/bindings/db.lm2#L25137)

  mutex

  **Форма вызова [`sqlite3_mutex_alloc`](../../docs/core_catalog/bindings/db.lm2#L25137):**

  ```lm2
  db\sql\sqlite3\mutex_alloc(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Mutexes

  The SQLite core uses these routines for thread synchronization. Though they are intended for internal use by SQLite, code that links against SQLite is permitted to use any of these routines.

  The SQLite source code contains multiple implementations of these mutex routines. An appropriate implementation is selected automatically at compile-time. The following implementations are available in the SQLite core:

  -  SQLITE_MUTEX_PTHREADS
  -  SQLITE_MUTEX_W32
  -  SQLITE_MUTEX_NOOP

  The SQLITE_MUTEX_NOOP implementation is a set of routines that does no real locking and is appropriate for use in a single-threaded application. The SQLITE_MUTEX_PTHREADS and SQLITE_MUTEX_W32 implementations are appropriate for use on Unix and Windows.

  The sqlite3_mutex_alloc() routine allocates a new mutex and returns a pointer to it. The sqlite3_mutex_alloc() routine returns NULL if it is unable to allocate the requested mutex. The argument to sqlite3_mutex_alloc() must be one of these integer constants:

  -  SQLITE_MUTEX_FAST
  -  SQLITE_MUTEX_RECURSIVE
  -  SQLITE_MUTEX_STATIC_MAIN
  -  SQLITE_MUTEX_STATIC_MEM
  -  SQLITE_MUTEX_STATIC_OPEN
  -  SQLITE_MUTEX_STATIC_PRNG
  -  SQLITE_MUTEX_STATIC_LRU
  -  SQLITE_MUTEX_STATIC_PMEM
  -  SQLITE_MUTEX_STATIC_APP1
  -  SQLITE_MUTEX_STATIC_APP2
  -  SQLITE_MUTEX_STATIC_APP3
  -  SQLITE_MUTEX_STATIC_VFS1
  -  SQLITE_MUTEX_STATIC_VFS2
  -  SQLITE_MUTEX_STATIC_VFS3

  The first two constants (SQLITE_MUTEX_FAST and SQLITE_MUTEX_RECURSIVE) cause sqlite3_mutex_alloc() to create a new mutex. The new mutex is recursive when SQLITE_MUTEX_RECURSIVE is used but not necessarily so when SQLITE_MUTEX_FAST is used. The mutex implementation does not need to make a distinction between SQLITE_MUTEX_RECURSIVE and SQLITE_MUTEX_FAST if it does not want to. SQLite will only request a recursive mutex in cases where it really needs one. If a faster non-recursive mutex implementation is available on the host platform, the mutex subsystem might return such a mutex in response to SQLITE_MUTEX_FAST.

  The other allowed parameters to sqlite3_mutex_alloc() (anything other than SQLITE_MUTEX_FAST and SQLITE_MUTEX_RECURSIVE) each return a pointer to a static preexisting mutex. Nine static mutexes are used by the current version of SQLite. Future versions of SQLite may add additional static mutexes. Static mutexes are for internal use by SQLite only. Applications that use SQLite mutexes should use only the dynamic mutexes returned by SQLITE_MUTEX_FAST or SQLITE_MUTEX_RECURSIVE.

  Note that if one of the dynamic mutex parameters (SQLITE_MUTEX_FAST or SQLITE_MUTEX_RECURSIVE) is used then sqlite3_mutex_alloc() returns a different mutex on every call. For the static mutex types, the same mutex is returned on every call that has the same type number.

  The sqlite3_mutex_free() routine deallocates a previously allocated dynamic mutex. Attempting to deallocate a static mutex results in undefined behavior.

  The sqlite3_mutex_enter() and sqlite3_mutex_try() routines attempt to enter a mutex. If another thread is already within the mutex, sqlite3_mutex_enter() will block and sqlite3_mutex_try() will return SQLITE_BUSY. The sqlite3_mutex_try() interface returns `SQLITE_OK` upon successful entry. Mutexes created using SQLITE_MUTEX_RECURSIVE can be entered multiple times by the same thread. In such cases, the mutex must be exited an equal number of times before another thread can enter. If the same thread tries to enter any mutex other than an SQLITE_MUTEX_RECURSIVE more than once, the behavior is undefined.

  Some systems (for example, Windows 95) do not support the operation implemented by sqlite3_mutex_try(). On those systems, sqlite3_mutex_try() will always return SQLITE_BUSY. In most cases the SQLite core only uses sqlite3_mutex_try() as an optimization, so this is acceptable behavior. The exceptions are unix builds that set the SQLITE_ENABLE_SETLK_TIMEOUT build option. In that case a working sqlite3_mutex_try() is required.

  The sqlite3_mutex_leave() routine exits a mutex that was previously entered by the same thread. The behavior is undefined if the mutex is not currently entered by the calling thread or is not currently allocated.

  If the argument to sqlite3_mutex_enter(), sqlite3_mutex_try(), sqlite3_mutex_leave(), or sqlite3_mutex_free() is a NULL pointer, then any of the four routines behaves as a no-op.

  See also: `sqlite3_mutex_held()` and `sqlite3_mutex_notheld()`.

  Retrieve a pointer to a static mutex or allocate a new dynamic one.

  </details>

  **Реализация C:** [sqlite3.c:30660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-30660)

  Источник: [sqlite3.c:30657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-30657) · [sqlite3.h:8398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8398) · [Адаптер LMX: db.lm2:25128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25128)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_07e943bfa74782ac).

  **По теме:** [DevDocs: sqlite3_mutex_alloc](https://devdocs.io/sqlite/c3ref/mutex_alloc) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_mutex_alloc](https://www.sqlite.org/c3ref/mutex_alloc.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\mutex_free`](../../docs/core_catalog/bindings/db.lm2#L29496)

  * Освободите динамический mutex.

  **Форма вызова [`sqlite3_mutex_free`](../../docs/core_catalog/bindings/db.lm2#L29496):**

  ```lm2
  db\sql\sqlite3\mutex_free(input_arg1)
  ```

  **Реализация C:** [sqlite3.c:30681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-30681)

  Источник: [sqlite3.c:30678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-30678) · [sqlite3.h:8508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8508) · [Адаптер LMX: db.lm2:29485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29485)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_d944ff9d9ec14f13).

  **По теме:** [DevDocs: sqlite3_mutex_free](https://devdocs.io/sqlite/c3ref/mutex_alloc) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_mutex_free](https://www.sqlite.org/c3ref/mutex_alloc.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\realloc`](../../docs/core_catalog/bindings/db.lm2#L25422)

  * Открытый интерфейс sqlite3Realloc. Перед вызовом sqliteRealloc убедитесь, что подсистема memory * инициализирована.

  **Форма вызова [`sqlite3_realloc`](../../docs/core_catalog/bindings/db.lm2#L25422):**

  ```lm2
  db\sql\sqlite3\realloc(input_arg1 input_arg2)
  ```

  **Реализация C:** [sqlite3.c:32388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-32388)

  Источник: [sqlite3.c:32384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-32384) · [sqlite3.h:3336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-3336) · [Адаптер LMX: db.lm2:25413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25413)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_5f9bd8c04dbb2111).

  **По теме:** [DevDocs: sqlite3_realloc](https://devdocs.io/sqlite/c3ref/free) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_realloc](https://www.sqlite.org/c3ref/free.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\realloc64`](../../docs/core_catalog/bindings/db.lm2#L25434)

  **Форма вызова [`sqlite3_realloc64`](../../docs/core_catalog/bindings/db.lm2#L25434):**

  ```lm2
  db\sql\sqlite3\realloc64(input_arg1 input_arg2)
  ```

  **Реализация C:** [sqlite3.c:32395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-32395)

  Источник: [sqlite3.h:3337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-3337) · [Адаптер LMX: db.lm2:25427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25427) · [sqlite3.c:32395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-32395)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_26a3861a95beba40).

  **По теме:** [DevDocs: sqlite3_realloc64](https://devdocs.io/sqlite/c3ref/free) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_realloc64](https://www.sqlite.org/c3ref/free.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\release_memory`](../../docs/core_catalog/bindings/db.lm2#L25091)

  Попытка освободить динамическую memory

  **Форма вызова [`sqlite3_release_memory`](../../docs/core_catalog/bindings/db.lm2#L25091):**

  ```lm2
  db\sql\sqlite3\release_memory(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Attempt To Free Heap Memory

  The sqlite3_release_memory() interface attempts to free N bytes of heap memory by deallocating non-essential memory allocations held by the database library. Memory used to cache database pages to improve performance is an example of non-essential memory. sqlite3_release_memory() returns the number of bytes actually freed, which might be more or less than the amount requested. The sqlite3_release_memory() routine is a no-op returning zero if SQLite is not compiled with `SQLITE_ENABLE_MEMORY_MANAGEMENT`.

  See also: `sqlite3_db_release_memory()`

  Attempt to release up to n bytes of non-essential memory currently
  * held by SQLite. An example of non-essential memory is memory used to
  * cache database pages that are not currently in use.

  </details>

  **Реализация C:** [sqlite3.c:31849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-31849)

  Источник: [sqlite3.c:31844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-31844) · [sqlite3.h:7389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-7389) · [Адаптер LMX: db.lm2:25073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25073)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_6078821d134b391c).

  **По теме:** [DevDocs: sqlite3_release_memory](https://devdocs.io/sqlite/c3ref/release_memory) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_release_memory](https://www.sqlite.org/c3ref/release_memory.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\snprintf`](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_24d6f413dadf776f)

  **Форма вызова `sqlite3_snprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [sqlite3.c:34294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34294)

  Источник: [sqlite3.h:3256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-3256) · [Описание LMX: base_sqlite3.lmx:295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_sqlite3.lmx&lang=ru#line-295)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_24d6f413dadf776f).

  **По теме:** [DevDocs: sqlite3_snprintf](https://devdocs.io/sqlite/c3ref/mprintf) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_snprintf](https://www.sqlite.org/c3ref/mprintf.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\str_free`](../../docs/core_catalog/bindings/db.lm2#L29829)

  * Уничтожить динамически выделяемый object sqlite3_str и все * его содержимое за один вызов.

  **Форма вызова [`sqlite3_str_free`](../../docs/core_catalog/bindings/db.lm2#L29829):**

  ```lm2
  db\sql\sqlite3\str_free(input_arg1)
  ```

  **Реализация C:** [sqlite3.c:34150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34150)

  Источник: [sqlite3.c:34146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34146) · [sqlite3.h:8894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8894) · [Адаптер LMX: db.lm2:29824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29824)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_67e7d477d35c9e83).

  **По теме:** [DevDocs: sqlite3_str_free](https://devdocs.io/sqlite/c3ref/str_finish) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_str_free](https://www.sqlite.org/c3ref/str_finish.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vmprintf`](../../docs/core_catalog/bindings/db.lm2#L25253)

  * Печать в memory, полученную из sqlite3_malloc(). Опустите внутренние * расширения %-конверсии.

  **Форма вызова [`sqlite3_vmprintf`](../../docs/core_catalog/bindings/db.lm2#L25253):**

  ```lm2
  db\sql\sqlite3\vmprintf(input_arg1 input_arg2)
  ```

  **Реализация C:** [sqlite3.c:34230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34230)

  Источник: [sqlite3.c:34226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34226) · [sqlite3.h:3255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-3255) · [Адаптер LMX: db.lm2:25245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25245)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_7a3c58c033aa14f8).

  **По теме:** [DevDocs: sqlite3_vmprintf](https://devdocs.io/sqlite/c3ref/mprintf) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_vmprintf](https://www.sqlite.org/c3ref/mprintf.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vsnprintf`](../../docs/core_catalog/bindings/db.lm2#L25373)

  sqlite3_snprintf() работает как snprintf(), но игнорирует текущие настройки локали. Это важно для SQLite: в качестве десятичного разделителя нельзя использовать "," вместо ".", как требуют некоторые локали.

  **Форма вызова [`sqlite3_vsnprintf`](../../docs/core_catalog/bindings/db.lm2#L25373):**

  ```lm2
  db\sql\sqlite3\vsnprintf(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  sqlite3_snprintf() работает как snprintf(), но игнорирует текущие настройки локали. Это важно для SQLite: в качестве десятичного разделителя нельзя использовать "," вместо ".", как требуют некоторые локали.

  Первые два argument sqlite3_snprintf() переставлены местами относительно стандартной snprintf(). Исправить это без нарушения совместимости уже невозможно, поэтому такой порядок сохранён.

  sqlite3_vsnprintf() — вариант с переменным числом argument.

  </details>

  **Реализация C:** [sqlite3.c:34279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34279)

  Источник: [sqlite3.c:34266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34266) · [sqlite3.h:3257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-3257) · [Адаптер LMX: db.lm2:25358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25358)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_118ed25e2588b8df).

  **По теме:** [DevDocs: sqlite3_vsnprintf](https://devdocs.io/sqlite/c3ref/mprintf) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_vsnprintf](https://www.sqlite.org/c3ref/mprintf.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

### Файловая подсистема и синхронизация

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `zDbName`, `op`, `arg4` | В sqlite3_file_control arg1 — соединение, zDbName — база, op — управляющая операция, arg4 — её данные. Mutex-методы принимают mutex в arg1; sqlite3_sleep — число миллисекунд. |

- [`db\sql\file_control`](../../docs/core_catalog/bindings/db.lm2#L26221)

  низкоуровневый контроль файлов базы данных

  **Форма вызова [`sqlite3_file_control`](../../docs/core_catalog/bindings/db.lm2#L26221):**

  ```lm2
  db\sql\sqlite3\file_control(input_arg1 input_zDbName input_op input_arg4)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Low-Level Control Of Database Files

  The `sqlite3_file_control()` interface makes a direct call to the xFileControl method for the `sqlite3_io_methods` object associated with a particular database identified by the second argument. The name of the database is "main" for the main database or "temp" for the TEMP database, or the name that appears after the AS keyword for databases that are added using the ATTACH SQL command. A NULL pointer can be used in place of "main" to refer to the main database file. The third and fourth parameters to this routine are passed directly through to the second and third parameters of the xFileControl method. The return value of the xFileControl method becomes the return value of this routine.

  A few opcodes for `sqlite3_file_control()` are handled directly by the SQLite core and never invoke the sqlite3_io_methods.xFileControl method. The `SQLITE_FCNTL_FILE_POINTER` value for the op parameter causes a pointer to the underlying `sqlite3_file` object to be written into the space pointed to by the 4th parameter. The `SQLITE_FCNTL_JOURNAL_POINTER` works similarly except that it returns the `sqlite3_file` object associated with the journal file instead of the main database. The `SQLITE_FCNTL_VFS_POINTER` opcode returns a pointer to the underlying `sqlite3_vfs` object for the file. The `SQLITE_FCNTL_DATA_VERSION` returns the data version counter from the pager.

  If the second parameter (zDbName) does not match the name of any open database file, then SQLITE_ERROR is returned. This error code is not remembered and will not be recalled by `sqlite3_errcode()` or `sqlite3_errmsg()`. The underlying xFileControl method might also return SQLITE_ERROR. There is no way to distinguish between an incorrect zDbName and an SQLITE_ERROR return from the underlying xFileControl method.

  See also: file control opcodes

  Invoke the xFileControl method on a particular database.

  </details>

  **Реализация C:** [sqlite3.c:192575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192575)

  Источник: [sqlite3.c:192572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192572) · [sqlite3.h:8668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8668) · [Адаптер LMX: db.lm2:26205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26205)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_7a475eb64559b47d).

  **По теме:** [DevDocs: sqlite3_file_control](https://devdocs.io/sqlite/c3ref/file_control) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_file_control](https://www.sqlite.org/c3ref/file_control.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\mutex_enter`](../../docs/core_catalog/bindings/db.lm2#L29490)

  * Получить mutex p. Если mutex уже есть в каком-то другом thread, заблокируйте * до тех пор, пока он не будет получен.

  **Форма вызова [`sqlite3_mutex_enter`](../../docs/core_catalog/bindings/db.lm2#L29490):**

  ```lm2
  db\sql\sqlite3\mutex_enter(input_arg1)
  ```

  **Реализация C:** [sqlite3.c:30692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-30692)

  Источник: [sqlite3.c:30688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-30688) · [sqlite3.h:8509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8509) · [Адаптер LMX: db.lm2:29485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29485)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_525e7e1d3ff5956c).

  **По теме:** [DevDocs: sqlite3_mutex_enter](https://devdocs.io/sqlite/c3ref/mutex_alloc) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_mutex_enter](https://www.sqlite.org/c3ref/mutex_alloc.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\mutex_held`](../../docs/core_catalog/bindings/db.lm2#L29469)

  процедуры проверки mutex

  **Форма вызова [`sqlite3_mutex_held`](../../docs/core_catalog/bindings/db.lm2#L29469):**

  ```lm2
  db\sql\sqlite3\mutex_held(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Mutex Verification Routines

  The sqlite3_mutex_held() and sqlite3_mutex_notheld() routines are intended for use inside assert() statements. The SQLite core never uses these routines except inside an assert() and applications are advised to follow the lead of the core. The SQLite core only provides implementations for these routines when it is compiled with the SQLITE_DEBUG flag. External mutex implementations are only required to provide these routines if SQLITE_DEBUG is defined and if NDEBUG is not defined.

  These routines should return true if the mutex in their argument is held or not held, respectively, by the calling thread.

  The implementation is not required to provide versions of these routines that actually work. If the implementation does not provide working versions of these routines, it should at least provide stubs that always return true so that one does not get spurious assertion failures.

  If the argument to sqlite3_mutex_held() is a NULL pointer then the routine should return 1. This seems counter-intuitive since clearly the mutex cannot be held if it does not exist. But the reason the mutex does not exist is because the build is not using mutexes. And we do not want the assert() containing the call to sqlite3_mutex_held() to fail, so a non-zero return is the appropriate thing to do. The sqlite3_mutex_notheld() interface should also return 1 when given a NULL pointer.

  The sqlite3_mutex_held() and sqlite3_mutex_notheld() routine are
  * intended for use inside assert() statements.
  *
  * Because these routines raise false-positive alerts in TSAN, disable
  * them (make them always return 1) when compiling with TSAN.

  </details>

  **Реализация C:** [sqlite3.c:30733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-30733)

  Источник: [sqlite3.c:30726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-30726) · [sqlite3.h:8591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8591) · [Адаптер LMX: db.lm2:29461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29461)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_33262f6be9ec88ef).

  **По теме:** [DevDocs: sqlite3_mutex_held](https://devdocs.io/sqlite/c3ref/mutex_held) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_mutex_held](https://www.sqlite.org/c3ref/mutex_held.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\mutex_leave`](../../docs/core_catalog/bindings/db.lm2#L29504)

  * Процедура sqlite3_mutex_leave() завершает mutex, который ранее был * введен тем же thread. Поведение не определено, если mutex * в настоящий момент не введен. Если в качестве argument передается pointer NULL, * эта function неактивна.

  **Форма вызова [`sqlite3_mutex_leave`](../../docs/core_catalog/bindings/db.lm2#L29504):**

  ```lm2
  db\sql\sqlite3\mutex_leave(input_arg1)
  ```

  **Реализация C:** [sqlite3.c:30718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-30718)

  Источник: [sqlite3.c:30712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-30712) · [sqlite3.h:8511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8511) · [Адаптер LMX: db.lm2:29485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29485)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_4c739c9ac7f9538e).

  **По теме:** [DevDocs: sqlite3_mutex_leave](https://devdocs.io/sqlite/c3ref/mutex_alloc) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_mutex_leave](https://www.sqlite.org/c3ref/mutex_alloc.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\mutex_notheld`](../../docs/core_catalog/bindings/db.lm2#L29474)

  **Форма вызова [`sqlite3_mutex_notheld`](../../docs/core_catalog/bindings/db.lm2#L29474):**

  ```lm2
  db\sql\sqlite3\mutex_notheld(input_arg1)
  ```

  **Реализация C:** [sqlite3.c:30742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-30742)

  Источник: [sqlite3.h:8622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8622) · [Адаптер LMX: db.lm2:29461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29461) · [sqlite3.c:30742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-30742)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_f43ff774c78bd957).

  **По теме:** [DevDocs: sqlite3_mutex_notheld](https://devdocs.io/sqlite/c3ref/mutex_held) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_mutex_notheld](https://www.sqlite.org/c3ref/mutex_held.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\mutex_try`](../../docs/core_catalog/bindings/db.lm2#L29481)

  * Получить mutex p. В случае успеха верните SQLITE_OK. В противном случае, если mutex удерживается * другим thread и его невозможно получить, верните SQLITE_BUSY.

  **Форма вызова [`sqlite3_mutex_try`](../../docs/core_catalog/bindings/db.lm2#L29481):**

  ```lm2
  db\sql\sqlite3\mutex_try(input_arg1)
  ```

  <a id="worked-capi_9ef1e98e3456d537"></a>
  **Пример на LMX · `sqlite3_mutex_try`**

  Сверим ответ `mutex_try` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := db\sql\sqlite3\mutex_try(inputSqlite3Mutex1)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [sqlite3.c:30703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-30703)

  Источник: [sqlite3.c:30699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-30699) · [sqlite3.h:8510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8510) · [Адаптер LMX: db.lm2:29461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29461)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_9ef1e98e3456d537).

  **По теме:** [DevDocs: sqlite3_mutex_try](https://devdocs.io/sqlite/c3ref/mutex_alloc) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_mutex_try](https://www.sqlite.org/c3ref/mutex_alloc.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sleep`](../../docs/core_catalog/bindings/db.lm2#L25100)

  приостановить выполнение на короткое время

  **Форма вызова [`sqlite3_sleep`](../../docs/core_catalog/bindings/db.lm2#L25100):**

  ```lm2
  db\sql\sqlite3\sleep(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Suspend Execution For A Short Time

  The sqlite3_sleep() function causes the current thread to suspend execution for at least a number of milliseconds specified in its parameter.

  If the operating system does not support sleep requests with millisecond time resolution, then the time will be rounded up to the nearest second. The number of milliseconds of sleep actually requested from the operating system is returned.

  SQLite implements this interface by calling the xSleep() method of the default `sqlite3_vfs` object. If the xSleep() method of the default VFS is not implemented correctly, or not implemented at all, then the behavior of sqlite3_sleep() may deviate from the description in the previous paragraphs.

  If a negative argument is passed to sqlite3_sleep() the results vary by VFS and operating system. Some system treat a negative argument as an instruction to sleep forever. Others understand it to mean do not sleep at all. In SQLite version 3.42.0 and later, a negative argument passed into sqlite3_sleep() is changed to zero before it is relayed down into the xSleep method of the VFS.

  Sleep for a little while.  Return the amount of time slept.

  </details>

  **Реализация C:** [sqlite3.c:192546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192546)

  Источник: [sqlite3.c:192543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192543) · [sqlite3.h:6840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6840) · [Адаптер LMX: db.lm2:25073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25073)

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

- [`db\sql\PQdescribePortal`](../../docs/core_catalog/bindings/db.lm2#L23010)

  PQdescribePortal Получить информацию о ранее созданном портале.

  **Форма вызова [`PQdescribePortal`](../../docs/core_catalog/bindings/db.lm2#L23010):**

  ```lm2
  db\sql\postgresql_libpq\PQdescribePortal(input_conn input_portal)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это очень похоже на PQdescribePrepared, за исключением того, что информация о parameter не возвращается.  Обратите внимание, что на данный момент libpq на самом деле не предоставляет клиенту порталы; но это можно использовать с порталом, созданным командой SQL
  DECLARE CURSOR .

  </details>

  **Реализация C:** [fe-exec.c:2491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2491)

  Источник: [fe-exec.c:2481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2481) · [libpq-fe.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-612) · [Адаптер LMX: db.lm2:22995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22995)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_32b4f45076d1bcd4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQdescribePortal](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQfn`](../../docs/core_catalog/bindings/db.lm2#L23527)

  Интерфейс "Fast path" --- не рекомендуется для использования в приложениях.

  **Форма вызова [`PQfn`](../../docs/core_catalog/bindings/db.lm2#L23527):**

  ```lm2
  db\sql\postgresql_libpq\PQfn(input_conn input_fnid input_result_buf input_result_len input_result_is_int input_args input_nargs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ---------------- PQfn — отправить вызов function на серверную часть POSTGRES.

  в противном случае это должно быть 0 (каждый имеет длину, если integer, и значение/pointer)

  RETURNS PGresult со статусом = PGRES_COMMAND_OK в случае успеха.
  *result_len > 0, если есть return value, или 0, если нет.
  PGresult со статусом = PGRES_FATAL_ERROR, если серверная часть возвращает ошибку.
  NULL при сбое связи.  conn->errorMessage будет установлен.
  ----------------

  </details>

  **Реализация C:** [fe-exec.c:2997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2997)

  Источник: [fe-exec.c:2975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2975) · [libpq-fe.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-569) · [Адаптер LMX: db.lm2:23509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23509)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_1ed84f44e7849762).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfn](https://www.postgresql.org/docs/18/libpq-fastpath.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsendDescribePortal`](../../docs/core_catalog/bindings/db.lm2#L22991)

  PQsendDescribePortal Отправьте команду описания портала, но не ждите ее завершения.

  **Результат:** 1 в случае успешной отправки 0 в случае ошибки (установлен conn->errorMessage)

  **Форма вызова [`PQsendDescribePortal`](../../docs/core_catalog/bindings/db.lm2#L22991):**

  ```lm2
  db\sql\postgresql_libpq\PQsendDescribePortal(input_conn input_portal)
  ```

  <a id="worked-capi_5769a7bbf6a50c23"></a>
  **Пример на LMX · `PQsendDescribePortal`**

  Сверим ответ `PQsendDescribePortal` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := db\sql\postgresql_libpq\PQsendDescribePortal(conn portal)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [fe-exec.c:2521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2521)

  Источник: [fe-exec.c:2513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2513) · [libpq-fe.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-614) · [Адаптер LMX: db.lm2:22974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22974)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_5769a7bbf6a50c23).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendDescribePortal](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\dbd_pbquery`](../../docs/core_catalog/bindings/db.lm2#L21994)

  apr_dbd_pbquery: запрос с использованием подготовленного оператора + двоичные аргументы

  **Результат:** 0 для кода успеха или ошибки.

  **Форма вызова [`apr_dbd_pbquery`](../../docs/core_catalog/bindings/db.lm2#L21994):**

  ```lm2
  db\sql\apr_util\dbd_pbquery(input_driver input_pool input_handle input_nrows input_statement input_args)
  ```

  **Реализация C:** [apr_dbd.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-523)

  Источник: [apr_dbd.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-466) · [Адаптер LMX: db.lm2:21977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21977) · [apr_dbd.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-476) · [Адаптер LMX: db.lm2:21977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21977)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_4da9dde6840d4781).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_pbselect`](../../docs/core_catalog/bindings/db.lm2#L22036)

  apr_dbd_pbselect: выберите, используя подготовленный оператор + двоичные аргументы

  **Результат:** 0 для кода успеха или ошибки.

  **Форма вызова [`apr_dbd_pbselect`](../../docs/core_catalog/bindings/db.lm2#L22036):**

  ```lm2
  db\sql\apr_util\dbd_pbselect(input_driver input_pool input_handle input_res input_statement input_random input_args)
  ```

  **Реализация C:** [apr_dbd.c:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-532)

  Источник: [apr_dbd.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-481) · [Адаптер LMX: db.lm2:22017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22017) · [apr_dbd.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-492) · [Адаптер LMX: db.lm2:22017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22017)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_6758ed56751e4344).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_pvbquery`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_6de3d6ed4849493a)

  apr_dbd_pvbquery: запрос с использованием подготовленного оператора + двоичные аргументы

  **Результат:** 0 для кода успеха или ошибки.

  **Форма вызова `apr_dbd_pvbquery`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ... - список varargs двоичных аргументов

  </details>

  **Реализация C:** [apr_dbd.c:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-541)

  Источник: [apr_dbd.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-498) · [Описание LMX: platform_extra_apr_util.lmx:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=ru#line-263) · [apr_dbd.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-508) · [Описание LMX: platform_extra_apr_util.lmx:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=ru#line-263)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_6de3d6ed4849493a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_pvbselect`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_c66a9a5a109a231a)

  apr_dbd_pvbselect: выберите, используя подготовленный оператор + двоичные аргументы

  **Результат:** 0 для кода успеха или ошибки.

  **Форма вызова `apr_dbd_pvbselect`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ... - список varargs двоичных аргументов

  </details>

  **Реализация C:** [apr_dbd.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-554)

  Источник: [apr_dbd.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-513) · [Описание LMX: platform_extra_apr_util.lmx:264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=ru#line-264) · [apr_dbd.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-524) · [Описание LMX: platform_extra_apr_util.lmx:264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=ru#line-264)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_c66a9a5a109a231a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_pvquery`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_6be10522cff7f7dd)

  apr_dbd_pvquery: запрос с использованием подготовленного оператора + аргументы

  **Результат:** 0 для кода успеха или ошибки.

  **Форма вызова `apr_dbd_pvquery`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ... - список переменных аргументов

  </details>

  **Реализация C:** [apr_dbd.c:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-496)

  Источник: [apr_dbd.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-434) · [Описание LMX: platform_extra_apr_util.lmx:265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=ru#line-265) · [apr_dbd.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-444) · [Описание LMX: platform_extra_apr_util.lmx:265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=ru#line-265)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_6be10522cff7f7dd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_pvselect`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_dad671ab628af7bd)

  apr_dbd_pvselect: выберите с помощью подготовленного оператора + аргументы

  **Результат:** 0 для кода успеха или ошибки.

  **Форма вызова `apr_dbd_pvselect`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ... - список переменных аргументов

  </details>

  **Реализация C:** [apr_dbd.c:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-509)

  Источник: [apr_dbd.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-449) · [Описание LMX: platform_extra_apr_util.lmx:266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=ru#line-266) · [apr_dbd.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-460) · [Описание LMX: platform_extra_apr_util.lmx:266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=ru#line-266)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_dad671ab628af7bd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_select`](../../docs/core_catalog/bindings/db.lm2#L22059)

  apr_dbd_select: выполнить запрос SQL, который возвращает набор результатов.

  **Результат:** 0 для кода успеха или ошибки.

  **Форма вызова [`apr_dbd_select`](../../docs/core_catalog/bindings/db.lm2#L22059):**

  ```lm2
  db\sql\apr_util\dbd_select(input_driver input_pool input_handle input_res input_statement input_random)
  ```

  **Реализация C:** [apr_dbd.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-314)

  Источник: [apr_dbd.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-274) · [Адаптер LMX: db.lm2:22041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22041) · [apr_dbd.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-286) · [Адаптер LMX: db.lm2:22041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22041)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_62a68b8865d915f3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\complete`](../../docs/core_catalog/bindings/db.lm2#L24976)

  определить, является ли оператор SQL полным

  **Форма вызова [`sqlite3_complete`](../../docs/core_catalog/bindings/db.lm2#L24976):**

  ```lm2
  db\sql\sqlite3\complete(input_sql)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Determine If An SQL Statement Is Complete

  These routines are useful during command-line input to determine if the currently entered text seems to form a complete SQL statement or if additional input is needed before sending the text into SQLite for parsing. The sqlite3_complete(X) and sqlite3_complete16(X) routines return 1 if the input string X appears to be a complete SQL statement. A statement is judged to be complete if it ends with a semicolon token and is not a prefix of a well-formed CREATE TRIGGER statement.

  Semicolons that are embedded within string literals or quoted identifier names or comments are not independent tokens (they are part of the token in which they are embedded) and thus do not count as a statement terminator. Whitespace and comments that follow the final semicolon are ignored.

  The sqlite3_complete(X) and sqlite3_complete16(X) routines return 0 if the statement is incomplete. If a memory allocation fails, then SQLITE_NOMEM is returned.

  The sqlite3_incomplete(X) routine is similar to sqlite3_complete(X) except that sqlite3_incomplete(X) returns SQLITE_OK if the input X is complete, SQLITE_EMPTY if input X consists entirely of whitespace and/or comments, SQLITE_MISUSE if X is a NULL pointer, and some other non-zero value if X is incomplete. The non-zero return from sqlite3_incomplete(X) contains additional information about what is needed to complete the input X. See the header comment on the implemenation of the sqlite3_incomplete() routine for a full description of its non-zero return values. The sqlite3_incomplete(X) interface is only available for UTF-8 text.

  None of these routines do a full parse the SQL statements and thus will not detect syntactically incorrect SQL. They only determine if input text has properly terminated comments, string literals, and quoted identifiers, and if the statement ends with a semicolon.

  If SQLite has not been initialized using `sqlite3_initialize()` prior to invoking sqlite3_complete16() then sqlite3_initialize() is invoked automatically by sqlite3_complete16(). If that initialization fails, then the return value from sqlite3_complete16() will be non-zero regardless of whether or not the input SQL is complete.

  The X input to sqlite3_complete(X) and sqlite3_incomplete(X) must be a zero-terminated UTF-8 string.

  The input to `sqlite3_complete16()` must be a zero-terminated UTF-16 string in native byte order.

  </details>

  **Реализация C:** [sqlite3.c:188223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-188223)

  Источник: [sqlite3.h:2957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-2957) · [Адаптер LMX: db.lm2:24967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24967) · [sqlite3.h:3005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-3005) · [Адаптер LMX: db.lm2:24967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24967)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a5057cd117b3f1fc).

  **По теме:** [DevDocs: sqlite3_complete](https://devdocs.io/sqlite/c3ref/complete) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_complete](https://www.sqlite.org/c3ref/complete.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\complete16`](../../docs/core_catalog/bindings/db.lm2#L25047)

  * Эта процедура аналогична процедуре sqlite3_complete(), описанной * выше, за исключением того, что parameter должен иметь кодировку UTF-16 , а не * UTF-8..

  **Форма вызова [`sqlite3_complete16`](../../docs/core_catalog/bindings/db.lm2#L25047):**

  ```lm2
  db\sql\sqlite3\complete16(input_sql)
  ```

  **Реализация C:** [sqlite3.c:188233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-188233)

  Источник: [sqlite3.c:188228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-188228) · [sqlite3.h:3006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-3006) · [Адаптер LMX: db.lm2:25040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25040)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_45f24887f6ed43a0).

  **По теме:** [DevDocs: sqlite3_complete16](https://devdocs.io/sqlite/c3ref/complete) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_complete16](https://www.sqlite.org/c3ref/complete.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\expanded_sql`](../../docs/core_catalog/bindings/db.lm2#L29782)

  * Возвращает SQL, связанный с подготовленным оператором * с расширенными связанными parameter. Пространство для хранения возвращаемой string * получается из sqlite3_malloc(). Вызывающая сторона отвечает за * освобождение возвращаемой string, передав ее в sqlite3_free(). * * SQLITE_TRACE_SIZE_LIMIT устанавливает верхнюю границу размера расширенных * parameter.

  **Форма вызова [`sqlite3_expanded_sql`](../../docs/core_catalog/bindings/db.lm2#L29782):**

  ```lm2
  db\sql\sqlite3\expanded_sql(input_pStmt)
  ```

  **Реализация C:** [sqlite3.c:95505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95505)

  Источник: [sqlite3.c:95496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95496) · [sqlite3.h:4731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4731) · [Адаптер LMX: db.lm2:29772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29772)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_feeaf216fc5af292).

  **По теме:** [DevDocs: sqlite3_expanded_sql](https://devdocs.io/sqlite/c3ref/expanded_sql) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_expanded_sql](https://www.sqlite.org/c3ref/expanded_sql.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\expired`](../../docs/core_catalog/bindings/db.lm2#L29638)

  * Возврат TRUE (не ноль) оператора, предоставленного в качестве argument, * необходимо перекомпилировать. Оператор необходимо перекомпилировать всякий раз, * когда среда выполнения изменяется таким образом, что может изменить программу, * генерируемую sqlite3_prepare(). Например, если зарегистрированы новые function или * последовательности сортировки, или если * добавлена ​​или изменена function авторизации.

  **Форма вызова [`sqlite3_expired`](../../docs/core_catalog/bindings/db.lm2#L29638):**

  ```lm2
  db\sql\sqlite3\expired(input_arg1)
  ```

  **Реализация C:** [sqlite3.c:93273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93273)

  Источник: [sqlite3.c:93265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93265) · [sqlite3.h:6053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6053) · [Адаптер LMX: db.lm2:29609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29609)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_9ef8928b7940590f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\get_table`](../../docs/core_catalog/bindings/db.lm2#L26432)

  Удобные процедуры для выполнения запросов

  **Форма вызова [`sqlite3_get_table`](../../docs/core_catalog/bindings/db.lm2#L26432):**

  ```lm2
  db\sql\sqlite3\get_table(input_db input_zSql input_pazResult input_pnRow input_pnColumn input_pzErrmsg)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Convenience Routines For Running Queries

  This is a legacy interface that is preserved for backwards compatibility. Use of this interface is not recommended.

  Definition: A result table is a memory data structure created by the `sqlite3_get_table()` interface. A result table records the complete query results from one or more queries.

  The table conceptually has a number of rows and columns. But these numbers are not part of the result table itself. These numbers are obtained separately. Let N be the number of rows and M be the number of columns.

  A result table is an array of pointers to zero-terminated UTF-8 strings. There are (N+1)*M elements in the array. The first M pointers point to zero-terminated strings that contain the names of the columns. The remaining entries all point to query results. NULL values result in NULL pointers. All other values are in their UTF-8 zero-terminated string representation as returned by `sqlite3_column_text()`.

  A result table might consist of one or more memory allocations. It is not safe to pass a result table directly to `sqlite3_free()`. A result table should be deallocated using `sqlite3_free_table()`.

  As an example of the result table format, suppose a query result is as follows:

  Name | Age ----------------------- Alice | 43 Bob | 28 Cindy | 21

  There are two columns (M==2) and three rows (N==3). Thus the result table has 8 entries. Suppose the result table is stored in an array named azResult. Then azResult holds this content:

  azResult[0] = "Name"; azResult[1] = "Age"; azResult[2] = "Alice"; azResult[3] = "43"; azResult[4] = "Bob"; azResult[5] = "28"; azResult[6] = "Cindy"; azResult[7] = "21";

  The sqlite3_get_table() function evaluates one or more semicolon-separated SQL statements in the zero-terminated UTF-8 string of its 2nd parameter and returns a result table to the pointer given in its 3rd parameter.

  After the application has finished with the result from sqlite3_get_table(), it must pass the result table pointer to sqlite3_free_table() in order to release the memory that was malloced. Because of the way the `sqlite3_malloc()` happens within sqlite3_get_table(), the calling function must not try to call `sqlite3_free()` directly. Only `sqlite3_free_table()` is able to release the memory properly and safely.

  The sqlite3_get_table() interface is implemented as a wrapper around `sqlite3_exec()`. The sqlite3_get_table() routine does not have access to any internal data structures of SQLite. It uses only the public interface defined here. As a consequence, errors that occur in the wrapper layer outside of the internal `sqlite3_exec()` call are not reflected in subsequent calls to `sqlite3_errcode()` or `sqlite3_errmsg()`.

  </details>

  **Реализация C:** [sqlite3.c:158793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-158793)

  Источник: [sqlite3.h:3131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-3131) · [Адаптер LMX: db.lm2:26414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26414) · [sqlite3.h:3204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-3204) · [Адаптер LMX: db.lm2:26414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26414)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_5e720f9210298225).

  **По теме:** [DevDocs: sqlite3_get_table](https://devdocs.io/sqlite/c3ref/free_table) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_get_table](https://www.sqlite.org/c3ref/free_table.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\incomplete`](../../docs/core_catalog/bindings/db.lm2#L24989)

  * Возвращает ноль, если заданная string SQL завершена - если все комментарии, * строковые и BLOB-литералы, а также идентификаторы в кавычках закрыты, и * если вся string заканчивается на ";" и, возможно, на ";END;", если * string является оператором CREATE TRIGGER .

  **Форма вызова [`sqlite3_incomplete`](../../docs/core_catalog/bindings/db.lm2#L24989):**

  ```lm2
  db\sql\sqlite3\incomplete(input_sql)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  * Возвращает ноль, если заданная string SQL завершена - если все комментарии, * строковые и BLOB-литералы, а также идентификаторы в кавычках закрыты, и * если вся string заканчивается на ";" и, возможно, на ";END;", если * string является оператором CREATE TRIGGER . Ненулевой возврат указывает * на то, что string пуста или неполная. bit return value * указывают, чего не хватает и что необходимо для закрытия оператора. * * Для операторов CREATE TRIGGER  требуется специальная обработка. * Всякий раз, когда встречаются ключевые слова CREATE TRIGGER , оператор * должен заканчиваться на ";END;". * * Пусть код возврата будет значением R. R разбит на различные * подполя по границам byte: * * R = 0xwwwww00xxyyzz * * Другими словами, zz — это младший byte, yy — следующий * самый значимый byte, xx — третий byte, wwwwwwww — старшие * четыре byte return value. * * zz == SQLITE_OK Ввод завершен * zz == SQLITE_ERROR Ввод неполный * zz == SQLITE_EMPTY Ввод содержит только пробелы * zz == SQLITE_MISUSE Ввод представляет собой pointer NULL * zz != 0 Могут быть новые значения для zz добавлено в будущем * * yy == 0x01 Требуется точка с запятой в конце * yy == 0x02 Требуется "END" и точка с запятой * yy == 0x03 Требуется точка с запятой, "END" и точка с запятой * yy != 0 В будущем могут быть добавлены новые значения для yy * * xx == '\'' Неполная string или литерал blob * xx == '"' Неполный идентификатор в кавычках * xx == '`' Неполный идентификатор в кавычках в стиле MySQL * xx == ']' Неполный идентификатор в кавычках в стиле SQLServer * xx == '-' Неполный комментарий в стиле SQL * xx == '/' Неполный комментарий в стиле C * xx != 0 В будущем могут быть добавлены новые значения xx * * wwwwwwww Интерпретировать как integer со знаком, число * несовпадающих "(". Отрицательное значение означает, что * больше ")" и "(". * * ((R>>24)&0xff)!=0 Могут быть добавлены новые варианты использования 4-го byte * в будущем * * Эта реализация использует конечный автомат с состояниями 8: * * (0) NOTHING Мы еще не видели символа без пробелов. * * (1) START At начало или конец оператора SQL Эта подпрограмма * возвращает 1, если она заканчивается в состоянии START, и 0, если она заканчивается в любом другом состоянии. * * (2) NORMAL Мы находимся в середине оператора, который заканчивается одной точкой с запятой *. * * (3) EXPLAIN Ключевое слово EXPLAIN встречается в начале * оператора. * * (4) CREATE Ключевое слово CREATE встречается в начале оператора *, возможно, перед ним стоит EXPLAIN и/или за которым следует * TEMP или TEMPORARY * * (5) TRIGGER . Мы находимся в середине определения триггера, которое должно * заканчиваться точкой с запятой, ключевым словом END и еще одной точкой с запятой. * * (6) SEMI Мы видели первую точку с запятой в ";END;", которая встречается * в конце определения триггера. * * (7) END Мы видели ";END" в ";END;", которая появляется в конце * определения триггера. * * Переходы между состояниями выше определяются извлеченными token * из ввода значимы следующие token: * * (0) tkSEMI A точка с запятой. * (1) tkWS Whitespace. * (2) tkOTHER Любой другой token SQL. * (3) tkEXPLAIN Ключевое слово "explain". * (4) tkCREATE Ключевое слово "create". * (5) tkTEMP Ключевое слово "temp" или "temporary". * (6) tkTRIGGER Ключевое слово "trigger". * (7) tkEND The Ключевое слово "end" * * Пробелы никогда не вызывают смену состояний и всегда игнорируются * Это означает, что string SQL, содержащая все пробелы, недействительна. * * Если мы компилируем с SQLITE_OMIT_TRIGGER, все вычисления, необходимые * для распознавания конца триггера, могут быть опущены. Все, что нам нужно *, это найти точку с запятой, которая не является частью string или комментария.

  </details>

  **Реализация C:** [sqlite3.c:188025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-188025)

  Источник: [sqlite3.c:187932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-187932) · [sqlite3.h:3007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-3007) · [Адаптер LMX: db.lm2:24980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24980)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_bf38139f7645ccb5).

  **По теме:** [DevDocs: sqlite3_incomplete](https://devdocs.io/sqlite/c3ref/complete) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_incomplete](https://www.sqlite.org/c3ref/complete.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\normalized_sql`](../../docs/core_catalog/bindings/db.lm2#L29695)

  * Возвращает нормализованный SQL, связанный с подготовленным оператором.

  **Форма вызова [`sqlite3_normalized_sql`](../../docs/core_catalog/bindings/db.lm2#L29695):**

  ```lm2
  db\sql\sqlite3\normalized_sql(input_pStmt)
  ```

  **Реализация C:** [sqlite3.c:95525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95525)

  Источник: [sqlite3.c:95522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95522) · [sqlite3.h:4733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4733) · [Адаптер LMX: db.lm2:29688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29688)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_9915dad03d3c7fbb).

  **По теме:** [DevDocs: sqlite3_normalized_sql](https://devdocs.io/sqlite/c3ref/expanded_sql) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_normalized_sql](https://www.sqlite.org/c3ref/expanded_sql.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sql`](../../docs/core_catalog/bindings/db.lm2#L29705)

  Получение оператора SQL

  **Форма вызова [`sqlite3_sql`](../../docs/core_catalog/bindings/db.lm2#L29705):**

  ```lm2
  db\sql\sqlite3\sql(input_pStmt)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Retrieving Statement SQL

  The sqlite3_sql(P) interface returns a pointer to a copy of the UTF-8 SQL text used to create prepared statement P if P was created by `sqlite3_prepare_v2()`, `sqlite3_prepare_v3()`, `sqlite3_prepare16_v2()`, or `sqlite3_prepare16_v3()`. The sqlite3_expanded_sql(P) interface returns a pointer to a UTF-8 string containing the SQL text of prepared statement P with bound parameters expanded. The sqlite3_normalized_sql(P) interface returns a pointer to a UTF-8 string containing the normalized SQL text of prepared statement P. The semantics used to normalize a SQL statement are unspecified and subject to change. At a minimum, literal values will be replaced with suitable placeholders.

  For example, if a prepared statement is created using the SQL text "SELECT $abc,:xyz" and if parameter $abc is bound to integer 2345 and parameter :xyz is unbound, then sqlite3_sql() will return the original string, "SELECT $abc,:xyz" but sqlite3_expanded_sql() will return "SELECT 2345,NULL".

  The sqlite3_expanded_sql() interface returns NULL if insufficient memory is available to hold the result, or if the result would exceed the maximum string length determined by the `SQLITE_LIMIT_LENGTH`.

  The `SQLITE_TRACE_SIZE_LIMIT` compile-time option limits the size of bound parameter expansions. The `SQLITE_OMIT_TRACE` compile-time option causes sqlite3_expanded_sql() to always return NULL.

  The strings returned by sqlite3_sql(P) and sqlite3_normalized_sql(P) are managed by SQLite and are automatically freed when the prepared statement is finalized. The string returned by sqlite3_expanded_sql(P), on the other hand, is obtained from `sqlite3_malloc()` and must be freed by the application by passing it to `sqlite3_free()`.

  The sqlite3_normalized_sql() interface is only available if the `SQLITE_ENABLE_NORMALIZE` compile-time option is defined.

  Return the SQL associated with a prepared statement

  </details>

  **Реализация C:** [sqlite3.c:95491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95491)

  Источник: [sqlite3.c:95488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95488) · [sqlite3.h:4689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4689) · [Адаптер LMX: db.lm2:29688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29688)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_63ca093592dff3fb).

  **По теме:** [DevDocs: sqlite3_sql](https://devdocs.io/sqlite/c3ref/expanded_sql) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_sql](https://www.sqlite.org/c3ref/expanded_sql.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

### Строковые буферы, кодировки и вывод

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `encoding`, `s`, `N`, `arg2`, `arg3`, `zIn`, `zFormat` | Строка или builder и формат/шаблон. В sqlite3_str_append arg1 — builder, zIn — добавляемые байты, N — их число; glob/like получают шаблон и сравниваемую строку. |
| `res`, `fout`, `fp`, `fillAlign`, `fieldSep`, `printHeader`, `quiet`, `colWidth` | Результат запроса, выходной файловый поток и настройки табличного вывода: разделитель, заголовок и ширина столбцов. |

- [`db\sql\PQdisplayTuples`](../../docs/core_catalog/bindings/db.lm2#L23947)

  очень старые процедуры печати

  **Форма вызова [`PQdisplayTuples`](../../docs/core_catalog/bindings/db.lm2#L23947):**

  ```lm2
  db\sql\postgresql_libpq\PQdisplayTuples(input_res input_fp input_fillAlign input_fieldSep input_printHeader input_quiet)
  ```

  **Реализация C:** [fe-print.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=ru#line-605)

  Источник: [libpq-fe.h:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-668) · [Адаптер LMX: db.lm2:23933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23933) · [libpq-fe.h:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-671) · [Адаптер LMX: db.lm2:23933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23933)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_edd8067cef09edd5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQdsplen`](../../docs/core_catalog/bindings/db.lm2#L22665)

  Определить длину отображения многобайтовой кодировки char в *s

  **Форма вызова [`PQdsplen`](../../docs/core_catalog/bindings/db.lm2#L22665):**

  ```lm2
  db\sql\postgresql_libpq\PQdsplen(input_s input_encoding)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает отображаемую длину символа, начинающегося с s, используя указанную кодировку.

  </details>

  **Реализация C:** [fe-misc.c:1420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-1420)

  Источник: [fe-misc.c:1415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-1415) · [libpq-fe.h:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-724) · [Адаптер LMX: db.lm2:22657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22657)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_05556c4ba271a7d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQenv2encoding`](../../docs/core_catalog/bindings/db.lm2#L23989)

  Получить идентификатор кодировки из переменной среды PGCLIENTENCODING.

  **Форма вызова [`PQenv2encoding`](../../docs/core_catalog/bindings/db.lm2#L23989):**

  ```lm2
  db\sql\postgresql_libpq\PQenv2encoding()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите идентификатор кодировки из переменной среды PGCLIENTENCODING.

  </details>

  **Реализация C:** [fe-misc.c:1429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-1429)

  Источник: [fe-misc.c:1425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-1425) · [libpq-fe.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-727) · [Адаптер LMX: db.lm2:23983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23983)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_420d04f9146dce18).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQmblen`](../../docs/core_catalog/bindings/db.lm2#L22672)

  Определить длину многобайтового кода char в *s

  **Форма вызова [`PQmblen`](../../docs/core_catalog/bindings/db.lm2#L22672):**

  ```lm2
  db\sql\postgresql_libpq\PQmblen(input_s input_encoding)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Как pg_encoding_mblen().  Используйте это в вызывающих программах, которым нужна позиция динамически связанной библиотеки libpq в отношении кодировок, даже если это означает различное поведение при разных запусках исполняемого файла.

  </details>

  **Реализация C:** [fe-misc.c:1399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-1399)

  Источник: [fe-misc.c:1393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-1393) · [libpq-fe.h:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-718) · [Адаптер LMX: db.lm2:22657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22657)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_167abcbd36f69441).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQmblenBounded`](../../docs/core_catalog/bindings/db.lm2#L22679)

  То же, но не более расстояния до конца string s.

  **Форма вызова [`PQmblenBounded`](../../docs/core_catalog/bindings/db.lm2#L22679):**

  ```lm2
  db\sql\postgresql_libpq\PQmblenBounded(input_s input_encoding)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Как pg_encoding_mblen_bounded().  Используйте это в вызывающих программах, которым нужна позиция динамически связанной библиотеки libpq в отношении кодировок, даже если это означает различное поведение при разных запусках исполняемого файла.

  </details>

  **Реализация C:** [fe-misc.c:1410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-1410)

  Источник: [fe-misc.c:1404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-1404) · [libpq-fe.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-721) · [Адаптер LMX: db.lm2:22657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22657)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_4f8444466ea33269).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQprint`](../../docs/core_catalog/bindings/db.lm2#L22753)

  === в fe-print.c ===

  **Форма вызова [`PQprint`](../../docs/core_catalog/bindings/db.lm2#L22753):**

  ```lm2
  db\sql\postgresql_libpq\PQprint(input_fout input_res input_po)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PQprint()

  Отформатируйте результаты запроса для печати.

  PQprintOpt — это typedef (structure), содержащая различные flag и параметры. за подробностями обратитесь к libpq-fe.h

  Вероятно, эту function когда-нибудь придется удалить, поскольку psql ее больше не использует. Однако неясно, в какой степени это используется внешними клиентами.

  </details>

  **Реализация C:** [fe-print.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=ru#line-69)

  Источник: [fe-print.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=ru#line-55) · [libpq-fe.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-662) · [Адаптер LMX: db.lm2:22743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22743)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_2014a73354f65f9c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQprint](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQprintTuples`](../../docs/core_catalog/bindings/db.lm2#L23962)

  **Форма вызова [`PQprintTuples`](../../docs/core_catalog/bindings/db.lm2#L23962):**

  ```lm2
  db\sql\postgresql_libpq\PQprintTuples(input_res input_fout input_PrintAttNames input_TerseOutput input_colWidth)
  ```

  **Реализация C:** [fe-print.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=ru#line-702)

  Источник: [libpq-fe.h:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-678) · [Адаптер LMX: db.lm2:23952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23952) · [fe-print.c:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=ru#line-704)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_de477fb6bc7fe76f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\pg_char_to_encoding`](../../docs/core_catalog/bindings/db.lm2#L22538)

  === в encnames.c ===

  **Форма вызова [`pg_char_to_encoding`](../../docs/core_catalog/bindings/db.lm2#L22538):**

  ```lm2
  db\sql\postgresql_libpq\pg_char_to_encoding(input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Поиск кодировки по имени кодировки

  Возвращает кодировку ID или -1, если она не распознана.

  </details>

  **Реализация C:** [encnames.c:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Fcommon%2Fencnames.c&lang=ru#line-552)

  Источник: [encnames.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Fcommon%2Fencnames.c&lang=ru#line-546) · [libpq-fe.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-819) · [Адаптер LMX: db.lm2:22532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22532)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_b00b64568a124534).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\pg_encoding_to_char`](../../docs/core_catalog/bindings/db.lm2#L22603)

  **Форма вызова [`pg_encoding_to_char`](../../docs/core_catalog/bindings/db.lm2#L22603):**

  ```lm2
  db\sql\postgresql_libpq\pg_encoding_to_char(input_encoding)
  ```

  **Реализация C:** [encnames.c:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Fcommon%2Fencnames.c&lang=ru#line-590)

  Источник: [libpq-fe.h:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-822) · [Адаптер LMX: db.lm2:22598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22598)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_8efc0e1eb3dfa629).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\pg_valid_server_encoding_id`](../../docs/core_catalog/bindings/db.lm2#L22594)

  **Форма вызова [`pg_valid_server_encoding_id`](../../docs/core_catalog/bindings/db.lm2#L22594):**

  ```lm2
  db\sql\postgresql_libpq\pg_valid_server_encoding_id(input_encoding)
  ```

  **Реализация C:** [encnames.c:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Fcommon%2Fencnames.c&lang=ru#line-516)

  Источник: [libpq-fe.h:823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-823) · [Адаптер LMX: db.lm2:22589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22589)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_3db551cead9666fa).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\str_append`](../../docs/core_catalog/bindings/db.lm2#L28600)

  * Добавить N byte текста из z в object StrAccum. При необходимости увеличьте * размер memory allocation для StrAccum.

  **Форма вызова [`sqlite3_str_append`](../../docs/core_catalog/bindings/db.lm2#L28600):**

  ```lm2
  db\sql\sqlite3\str_append(input_arg1 input_zIn input_N)
  ```

  **Реализация C:** [sqlite3.c:34029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34029)

  Источник: [sqlite3.c:34025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34025) · [sqlite3.h:8968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8968) · [Адаптер LMX: db.lm2:28590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28590)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_ad943f5f079f01b0).

  **По теме:** [DevDocs: sqlite3_str_append](https://devdocs.io/sqlite/c3ref/str_append) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_str_append](https://www.sqlite.org/c3ref/str_append.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\str_appendall`](../../docs/core_catalog/bindings/db.lm2#L28585)

  * Добавить полный текст string с нулевым завершением z[] к string p.

  **Форма вызова [`sqlite3_str_appendall`](../../docs/core_catalog/bindings/db.lm2#L28585):**

  ```lm2
  db\sql\sqlite3\str_appendall(input_arg1 input_zIn)
  ```

  **Реализация C:** [sqlite3.c:34060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34060)

  Источник: [sqlite3.c:34057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34057) · [sqlite3.h:8969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8969) · [Адаптер LMX: db.lm2:28578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28578)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_1dc886e4920d8459).

  **По теме:** [DevDocs: sqlite3_str_appendall](https://devdocs.io/sqlite/c3ref/str_append) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_str_appendall](https://www.sqlite.org/c3ref/str_append.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\str_appendchar`](../../docs/core_catalog/bindings/db.lm2#L28639)

  * Добавить N копий символа c в заданный строковый buffer.

  **Форма вызова [`sqlite3_str_appendchar`](../../docs/core_catalog/bindings/db.lm2#L28639):**

  ```lm2
  db\sql\sqlite3\str_appendchar(input_arg1 input_N input_C)
  ```

  **Реализация C:** [sqlite3.c:33993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-33993)

  Источник: [sqlite3.c:33990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-33990) · [sqlite3.h:8970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8970) · [Адаптер LMX: db.lm2:28630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28630)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_9cd9a5b19e181814).

  **По теме:** [DevDocs: sqlite3_str_appendchar](https://devdocs.io/sqlite/c3ref/str_append) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_str_appendchar](https://www.sqlite.org/c3ref/str_append.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\str_appendf`](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_06b177fcd89cf251)

  добавление содержимого в динамическую string

  **Форма вызова `sqlite3_str_appendf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Add Content To A Dynamic String

  These interfaces add or remove content to an sqlite3_str object previously obtained from `sqlite3_str_new()`.

  The sqlite3_str_appendf(X,F,...) and sqlite3_str_vappendf(X,F,V) interfaces uses the built-in printf functionality of SQLite to append formatted text onto the end of `sqlite3_str` object X.

  The sqlite3_str_append(X,S,N) method appends exactly N bytes from string S onto the end of the `sqlite3_str` object X. N must be non-negative. S must contain at least N non-zero bytes of content. To append a zero-terminated string in its entirety, use the `sqlite3_str_appendall()` method instead.

  The sqlite3_str_appendall(X,S) method appends the complete content of zero-terminated string S onto the end of `sqlite3_str` object X.

  The sqlite3_str_appendchar(X,N,C) method appends N copies of the single-byte character C onto the end of `sqlite3_str` object X. This method can be used, for example, to add whitespace indentation.

  The sqlite3_str_reset(X) method resets the string under construction inside `sqlite3_str` object X back to zero bytes in length.

  The sqlite3_str_truncate(X,N) method changes the length of the string under construction to be N bytes or less. This routine is a no-op if N is negative or if the string is already N bytes or smaller in size.

  These methods do not return a result code. If an error occurs, that fact is recorded in the `sqlite3_str` object and can be recovered by a subsequent call to sqlite3_str_errcode(X).

  </details>

  **Реализация C:** [sqlite3.c:34390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34390)

  Источник: [sqlite3.h:8930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8930) · [Описание LMX: base_sqlite3.lmx:314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_sqlite3.lmx&lang=ru#line-314) · [sqlite3.h:8966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8966) · [Описание LMX: base_sqlite3.lmx:314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_sqlite3.lmx&lang=ru#line-314)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_06b177fcd89cf251).

  **По теме:** [DevDocs: sqlite3_str_appendf](https://devdocs.io/sqlite/c3ref/str_append) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_str_appendf](https://www.sqlite.org/c3ref/str_append.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\str_finish`](../../docs/core_catalog/bindings/db.lm2#L29814)

  Завершение динамической string

  **Форма вызова [`sqlite3_str_finish`](../../docs/core_catalog/bindings/db.lm2#L29814):**

  ```lm2
  db\sql\sqlite3\str_finish(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Finalize A Dynamic String

  The sqlite3_str_finish(X) interface destroys the sqlite3_str object X and returns a pointer to a memory buffer obtained from `sqlite3_malloc64()` that contains the constructed string. The calling application should pass the returned value to `sqlite3_free()` to avoid a memory leak. The sqlite3_str_finish(X) interface may return a NULL pointer if any errors were encountered during construction of the string. The sqlite3_str_finish(X) interface might also return a NULL pointer if the string in `sqlite3_str` object X is zero bytes long.

  The sqlite3_str_free(X) interface destroys both the sqlite3_str object X and the string content it contains. Calling sqlite3_str_free(X) is the equivalent of calling `sqlite3_free`(sqlite3_str_finish(X)).

  Finalize a string created using sqlite3_str_new().

  </details>

  **Реализация C:** [sqlite3.c:34095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34095)

  Источник: [sqlite3.c:34093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34093) · [sqlite3.h:8876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8876) · [Адаптер LMX: db.lm2:29805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29805)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_dbb08f54fc5762e7).

  **По теме:** [DevDocs: sqlite3_str_finish](https://devdocs.io/sqlite/c3ref/str_finish) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_str_finish](https://www.sqlite.org/c3ref/str_finish.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\str_length`](../../docs/core_catalog/bindings/db.lm2#L29801)

  Вернуть текущую длину p в byte

  **Форма вызова [`sqlite3_str_length`](../../docs/core_catalog/bindings/db.lm2#L29801):**

  ```lm2
  db\sql\sqlite3\str_length(input_arg1)
  ```

  <a id="worked-capi_3608b178d2c569a1"></a>
  **Пример на LMX · `sqlite3_str_length`**

  Сравним результат `str_length` с порогом 16, включая саму границу.

  ```lm2
  int: measured := db\sql\sqlite3\str_length(inputSqlite3Str1), atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [sqlite3.c:34112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34112)

  Источник: [sqlite3.c:34111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34111) · [sqlite3.h:9004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-9004) · [Адаптер LMX: db.lm2:29787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29787)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3608b178d2c569a1).

  **По теме:** [DevDocs: sqlite3_str_length](https://devdocs.io/sqlite/c3ref/str_errcode) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_str_length](https://www.sqlite.org/c3ref/str_errcode.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\str_new`](../../docs/core_catalog/bindings/db.lm2#L29222)

  Создание нового object динамической string

  **Форма вызова [`sqlite3_str_new`](../../docs/core_catalog/bindings/db.lm2#L29222):**

  ```lm2
  db\sql\sqlite3\str_new(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Create A New Dynamic String Object

  The sqlite3_str_new(D) interface allocates and initializes a new `sqlite3_str` object. To avoid memory leaks, the object returned by `sqlite3_str_new()` must be freed by a subsequent call to sqlite3_str_finish(X).

  The sqlite3_str_new(D) interface always returns a pointer to a valid `sqlite3_str` object, though in the event of an out-of-memory error the returned object might be a special singleton that will silently reject new text, always return SQLITE_NOMEM from `sqlite3_str_errcode()`, always return 0 for `sqlite3_str_length()`, and always return NULL from sqlite3_str_finish(X). It is always safe to use the value returned by sqlite3_str_new(D) as the sqlite3_str parameter to any of the other `sqlite3_str` methods.

  The D parameter to sqlite3_str_new(D) may be NULL. If the D parameter in sqlite3_str_new(D) is not NULL, then the maximum length of the string contained in the `sqlite3_str` object will be the value set for `sqlite3_limit`(D,`SQLITE_LIMIT_LENGTH`) instead of `SQLITE_MAX_LENGTH`.

  Allocate and initialize a new dynamic string object

  </details>

  **Реализация C:** [sqlite3.c:34182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34182)

  Источник: [sqlite3.c:34181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34181) · [sqlite3.h:8849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8849) · [Адаптер LMX: db.lm2:29212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29212)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_7f65c1ee63409164).

  **По теме:** [DevDocs: sqlite3_str_new](https://devdocs.io/sqlite/c3ref/str_new) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_str_new](https://www.sqlite.org/c3ref/str_new.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\str_truncate`](../../docs/core_catalog/bindings/db.lm2#L28625)

  Усеките текст string, чтобы его размер не превышал N byte.

  **Форма вызова [`sqlite3_str_truncate`](../../docs/core_catalog/bindings/db.lm2#L28625):**

  ```lm2
  db\sql\sqlite3\str_truncate(input_arg1 input_N)
  ```

  **Реализация C:** [sqlite3.c:34117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34117)

  Источник: [sqlite3.c:34116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34116) · [sqlite3.h:8972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8972) · [Адаптер LMX: db.lm2:28618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28618)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_ee1d2526dd9feec2).

  **По теме:** [DevDocs: sqlite3_str_truncate](https://devdocs.io/sqlite/c3ref/str_append) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_str_truncate](https://www.sqlite.org/c3ref/str_append.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\str_vappendf`](../../docs/core_catalog/bindings/db.lm2#L28613)

  **Форма вызова [`sqlite3_str_vappendf`](../../docs/core_catalog/bindings/db.lm2#L28613):**

  ```lm2
  db\sql\sqlite3\str_vappendf(input_arg1 input_zFormat input_arg3)
  ```

  **Реализация C:** [sqlite3.c:32937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-32937)

  Источник: [sqlite3.h:8967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8967) · [Адаптер LMX: db.lm2:28605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28605) · [sqlite3.c:32938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-32938)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_641e25bec56e7658).

  **По теме:** [DevDocs: sqlite3_str_vappendf](https://devdocs.io/sqlite/c3ref/str_append) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_str_vappendf](https://www.sqlite.org/c3ref/str_append.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\strglob`](../../docs/core_catalog/bindings/db.lm2#L25000)

  подстановка string.

  **Форма вызова [`sqlite3_strglob`](../../docs/core_catalog/bindings/db.lm2#L25000):**

  ```lm2
  db\sql\sqlite3\strglob(input_zGlob input_zStr)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  String Globbing

  ^The [sqlite3_strglob(P,X)] interface returns zero if and only if
  * string X matches the [GLOB] pattern P.
  * ^The definition of [GLOB] pattern matching used in
  * [sqlite3_strglob(P,X)] is the same as for the "X GLOB P" operator in the
  * SQL dialect understood by SQLite.  ^The [sqlite3_strglob(P,X)] function
  * is case sensitive.
  *
  * Note that this routine returns zero on a match and non-zero if the strings
  * do not match, the same as [sqlite3_stricmp()] and [sqlite3_strnicmp()].
  *
  *

  See also: [sqlite3_strlike()].

  * The sqlite3_strglob() interface.  Return 0 on a match (like strcmp()) and
  * non-zero if there is no match.

  </details>

  **Реализация C:** [sqlite3.c:135138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-135138)

  Источник: [sqlite3.c:135134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-135134) · [sqlite3.h:9980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-9980) · [Адаптер LMX: db.lm2:24993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24993)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_20ad0f89442680c7).

  **По теме:** [DevDocs: sqlite3_strglob](https://devdocs.io/sqlite/c3ref/strglob) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_strglob](https://www.sqlite.org/c3ref/strglob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\stricmp`](../../docs/core_catalog/bindings/db.lm2#L24949)

  сравнение string

  **Форма вызова [`sqlite3_stricmp`](../../docs/core_catalog/bindings/db.lm2#L24949):**

  ```lm2
  db\sql\sqlite3\stricmp(input_arg1 input_arg2)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  String Comparison

  The `sqlite3_stricmp()` and `sqlite3_strnicmp()` APIs allow applications and extensions to compare the contents of two buffers containing UTF-8 strings in a case-independent fashion, using the same definition of "case independence" that SQLite uses internally when comparing identifiers.

  Some systems have stricmp().  Others have strcasecmp().  Because
  * there is no consistency, we will define our own.
  *
  * IMPLEMENTATION-OF: R-30243-02494 The sqlite3_stricmp() and
  * sqlite3_strnicmp() APIs allow applications and extensions to compare
  * the contents of two buffers containing UTF-8 strings in a
  * case-independent fashion, using the same definition of "case
  * independence" that SQLite uses internally when comparing identifiers.

  </details>

  **Реализация C:** [sqlite3.c:37250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-37250)

  Источник: [sqlite3.c:37240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-37240) · [sqlite3.h:9969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-9969) · [Адаптер LMX: db.lm2:24940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24940)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3e40f2f0ada8ddf6).

  **По теме:** [DevDocs: sqlite3_stricmp](https://devdocs.io/sqlite/c3ref/stricmp) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_stricmp](https://www.sqlite.org/c3ref/stricmp.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\strlike`](../../docs/core_catalog/bindings/db.lm2#L25195)

  соответствие string LIKE.

  **Форма вызова [`sqlite3_strlike`](../../docs/core_catalog/bindings/db.lm2#L25195):**

  ```lm2
  db\sql\sqlite3\strlike(input_zGlob input_zStr input_cEsc)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  String LIKE Matching

  ^The [sqlite3_strlike(P,X,E)] interface returns zero if and only if
  * string X matches the [LIKE] pattern P with escape character E.
  * ^The definition of [LIKE] pattern matching used in
  * [sqlite3_strlike(P,X,E)] is the same as for the "X LIKE P ESCAPE E"
  * operator in the SQL dialect understood by SQLite.  ^For "X LIKE P" without
  * the ESCAPE clause, set the E parameter of [sqlite3_strlike(P,X,E)] to 0.
  * ^As with the LIKE operator, the [sqlite3_strlike(P,X,E)] function is case
  * insensitive - equivalent upper and lower case ASCII characters match
  * one another.
  *
  * ^The [sqlite3_strlike(P,X,E)] function matches Unicode characters, though
  * only ASCII characters are case folded.
  *
  * Note that this routine returns zero on a match and non-zero if the strings
  * do not match, the same as [sqlite3_stricmp()] and [sqlite3_strnicmp()].
  *
  *

  See also: [sqlite3_strglob()].

  * The sqlite3_strlike() interface.  Return 0 on a match and non-zero for
  * a miss - like strcmp().

  </details>

  **Реализация C:** [sqlite3.c:135152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-135152)

  Источник: [sqlite3.c:135148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-135148) · [sqlite3.h:9997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-9997) · [Адаптер LMX: db.lm2:25186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25186)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_ea04d06b8b29dfa3).

  **По теме:** [DevDocs: sqlite3_strlike](https://devdocs.io/sqlite/c3ref/strlike) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_strlike](https://www.sqlite.org/c3ref/strlike.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\strnicmp`](../../docs/core_catalog/bindings/db.lm2#L25181)

  **Форма вызова [`sqlite3_strnicmp`](../../docs/core_catalog/bindings/db.lm2#L25181):**

  ```lm2
  db\sql\sqlite3\strnicmp(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [sqlite3.c:37277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-37277)

  Источник: [sqlite3.h:9978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-9978) · [Адаптер LMX: db.lm2:25173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25173) · [sqlite3.c:37277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-37277)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_2841b43ff93c2bf7).

  **По теме:** [DevDocs: sqlite3_strnicmp](https://devdocs.io/sqlite/c3ref/stricmp) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_strnicmp](https://www.sqlite.org/c3ref/stricmp.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

<a id="example-capi_167abcbd36f69441"></a>
#### Пример на LMX · `PQmblen`

Строка C начинается со знака евро. Укажем кодировку PostgreSQL `PG_UTF8` (номер 6) и узнаем длину первого символа.

```lm2
FirstCharacter:
    const: @char: text
    return: int
    run:
        int: encoding := 6
        return: db\sql\postgresql_libpq\PQmblen(text encoding)
```

Знак евро занимает 3 байта. На столько можно продвинуться в корректной строке до следующего символа.

[`PQmblen`](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_167abcbd36f69441) · [Исходные данные](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lm2#L60) · [Проверка вызова](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lm2#L75)

**Практические примеры**

- [Проверить параметры PostgreSQL без соединения](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#scenario-more_data_libpq_conninfo)

### Обработчики, пользовательские данные и tracing

| Аргументы | Назначение и использование |
| --- | --- |
| `conn`, `db` | Открытое соединение с базой данных, в котором выполняется операция. |
| `proc`, `data`, `hook`, `xPreUpdate`, `xProfile`, `xAuth`, `xTrace`, `xCallback` | Обработчик события и его пользовательское состояние. Callback получает сведения об обновлении, авторизации, tracing или разблокировке согласно выбранному hook. |
| `arg1`, `arg3`, `arg2`, `arg4`, `N`, `flags`, `uMask`, `debug_port` | В hook-операциях SQLite arg1 — соединение, последующие позиции — callback и его состояние. Маска flags/uMask выбирает события; N задаёт интервал progress-handler. |

- [`db\sql\PQdefaultAuthDataHook`](../../docs/core_catalog/bindings/db.lm2#L22617)

  **Форма вызова [`PQdefaultAuthDataHook`](../../docs/core_catalog/bindings/db.lm2#L22617):**

  ```lm2
  db\sql\postgresql_libpq\PQdefaultAuthDataHook(input_type input_conn input_data)
  ```

  **Реализация C:** [fe-auth.c:1603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=ru#line-1603)

  Источник: [libpq-fe.h:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-817) · [Адаптер LMX: db.lm2:22608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22608)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_fa7bfa6a51611c31).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQinstanceData`](../../docs/core_catalog/bindings/db.lm2#L23746)

  Получает данные instance PGconn для предоставленной процедуры.

  **Форма вызова [`PQinstanceData`](../../docs/core_catalog/bindings/db.lm2#L23746):**

  ```lm2
  db\sql\postgresql_libpq\PQinstanceData(input_conn input_proc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите "instance data", если таковой имеется, для этого события.

  </details>

  **Реализация C:** [libpq-events.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=ru#line-121)

  Источник: [libpq-events.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=ru#line-117) · [libpq-events.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.h&lang=ru#line-78) · [Адаптер LMX: db.lm2:23738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23738)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_93f307338fee5218).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQinstanceData](https://www.postgresql.org/docs/18/libpq-events.html#LIBPQ-EVENTS-FUNCS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQnotifies`](../../docs/core_catalog/bindings/db.lm2#L24280)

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

  Отправьте четыре уведомления `NOTIFY TBL2` из второго клиента PostgreSQL. Соседний SQL-файл показывает вариант с правилом. Лицензия примера — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

  **Форма вызова [`PQnotifies`](../../docs/core_catalog/bindings/db.lm2#L24280):**

  ```lm2
  db\sql\postgresql_libpq\PQnotifies(input_conn)
  ```

  <a id="worked-capi_1c54b57dc0028e9e"></a>
  **Пример на LMX · `PQnotifies`**

  Сохраним адрес, возвращённый `PQnotifies`, и проверим его перед обращением к данным.

  ```lm2
  @db\sql\postgresql_libpq\PGnotify: address := db\sql\postgresql_libpq\PQnotifies(conn)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PQnotifies возвращает structure PGnotify* последнего асинхронного уведомления, которое еще не было обработано.

  возвращает NULL, если в данный момент нет необработанного асинхронного уведомления от серверной части

  Возвращённую structure должен освободить вызывающий код.

  Обратите внимание, что эта function не считывает новые данные из socket; поэтому обычно вызывающая сторона должна сначала вызвать PQconsumeInput().

  </details>

  **Реализация C:** [fe-exec.c:2684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2684)

  Источник: [fe-exec.c:2670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2670) · [libpq-fe.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-543) · [Адаптер LMX: db.lm2:24274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24274)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_1c54b57dc0028e9e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQnotifies](https://www.postgresql.org/docs/18/libpq-notify.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQregisterEventProc`](../../docs/core_catalog/bindings/db.lm2#L22866)

  Регистрирует процесс события с данным PGconn.

  **Форма вызова [`PQregisterEventProc`](../../docs/core_catalog/bindings/db.lm2#L22866):**

  ```lm2
  db\sql\postgresql_libpq\PQregisterEventProc(input_conn input_proc input_name input_passThrough)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Регистрирует процесс события с данным PGconn.

  Один и тот же процесс не может быть зарегистрирован более одного раза в PGconn.  Это ограничение необходимо, поскольку мы используем адрес процедуры для идентификации события для таких целей, как PQinstanceData().

  argument name используется в сообщениях об ошибках для облегчения отладки.
  Необходимо указать имя, но оно не обязательно должно быть уникальным.  string копируется, поэтому переданное значение не обязательно должно быть долгоживущим.

  argument passThrough представляет собой pointer на приложение, и ему может быть присвоено значение NULL, если это не требуется.  Он передается в процесс обработки событий всякий раз, когда вызывается процесс события, и libpq не затрагивает его иным образом.

  В случае успеха function возвращает ненулевое значение.  Если function завершается неудачей, возвращается ноль.

  </details>

  **Реализация C:** [libpq-events.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=ru#line-40)

  Источник: [libpq-events.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=ru#line-21) · [libpq-events.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.h&lang=ru#line-71) · [Адаптер LMX: db.lm2:22854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22854)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_a6ab7031e747b0a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQregisterEventProc](https://www.postgresql.org/docs/18/libpq-events.html#LIBPQ-EVENTS-FUNCS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetAuthDataHook`](../../docs/core_catalog/bindings/db.lm2#L22416)

  **Форма вызова [`PQsetAuthDataHook`](../../docs/core_catalog/bindings/db.lm2#L22416):**

  ```lm2
  db\sql\postgresql_libpq\PQsetAuthDataHook(input_hook)
  ```

  **Реализация C:** [fe-auth.c:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=ru#line-1597)

  Источник: [libpq-fe.h:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-815) · [Адаптер LMX: db.lm2:22411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22411)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_4862c38c91fee26c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetAuthDataHook](https://www.postgresql.org/docs/18/libpq-oauth.html#LIBPQ-OAUTH-AUTHDATA-HOOKS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetInstanceData`](../../docs/core_catalog/bindings/db.lm2#L22881)

  Устанавливает данные instance PGconn для предоставленной процедуры в data.

  **Форма вызова [`PQsetInstanceData`](../../docs/core_catalog/bindings/db.lm2#L22881):**

  ```lm2
  db\sql\postgresql_libpq\PQsetInstanceData(input_conn input_proc input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите "instance data" для события в PGconn.
  Возвращает ненулевое значение в случае успеха и ноль в случае неудачи.

  </details>

  **Реализация C:** [libpq-events.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=ru#line-98)

  Источник: [libpq-events.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=ru#line-93) · [libpq-events.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.h&lang=ru#line-75) · [Адаптер LMX: db.lm2:22871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22871)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_dae8f0e0d686e8d4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetInstanceData](https://www.postgresql.org/docs/18/libpq-events.html#LIBPQ-EVENTS-FUNCS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetTraceFlags`](../../docs/core_catalog/bindings/db.lm2#L23411)

  редактировать части некоторых сообщений для тестирования фреймворков

  **Форма вызова [`PQsetTraceFlags`](../../docs/core_catalog/bindings/db.lm2#L23411):**

  ```lm2
  db\sql\postgresql_libpq\PQsetTraceFlags(input_conn input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установить flag для текущего сеанса трассировки

  </details>

  **Реализация C:** [fe-trace.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-trace.c&lang=ru#line-64)

  Источник: [fe-trace.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-trace.c&lang=ru#line-62) · [libpq-fe.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-479) · [Адаптер LMX: db.lm2:23403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23403)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_1c5cd23286110e49).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetTraceFlags](https://www.postgresql.org/docs/18/libpq-control.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQtrace`](../../docs/core_catalog/bindings/db.lm2#L23554)

  === в fe-trace.c ===

  **Форма вызова [`PQtrace`](../../docs/core_catalog/bindings/db.lm2#L23554):**

  ```lm2
  db\sql\postgresql_libpq\PQtrace(input_conn input_debug_port)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Включить трассировку

  </details>

  **Реализация C:** [fe-trace.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-trace.c&lang=ru#line-35)

  Источник: [fe-trace.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-trace.c&lang=ru#line-33) · [libpq-fe.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-472) · [Адаптер LMX: db.lm2:23547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23547)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_9c441e6a6aa680d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQtrace](https://www.postgresql.org/docs/18/libpq-control.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQuntrace`](../../docs/core_catalog/bindings/db.lm2#L24322)

  Отключить отслеживание

  **Форма вызова [`PQuntrace`](../../docs/core_catalog/bindings/db.lm2#L24322):**

  ```lm2
  db\sql\postgresql_libpq\PQuntrace(input_conn)
  ```

  **Реализация C:** [fe-trace.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-trace.c&lang=ru#line-49)

  Источник: [fe-trace.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-trace.c&lang=ru#line-47) · [libpq-fe.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-474) · [Адаптер LMX: db.lm2:24305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24305)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_b020f1a8a3c32deb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQuntrace](https://www.postgresql.org/docs/18/libpq-control.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\get_auxdata`](../../docs/core_catalog/bindings/db.lm2#L26900)

  Вспомогательные данные function.

  **Форма вызова [`sqlite3_get_auxdata`](../../docs/core_catalog/bindings/db.lm2#L26900):**

  ```lm2
  db\sql\sqlite3\get_auxdata(input_arg1 input_N)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Function Auxiliary Data

  These functions may be used by (non-aggregate) SQL functions to associate auxiliary data with argument values. If the same argument value is passed to multiple invocations of the same SQL function during query execution, under some circumstances the associated auxiliary data might be preserved. An example of where this might be useful is in a regular-expression matching function. The compiled version of the regular expression can be stored as auxiliary data associated with the pattern string. Then as long as the pattern string remains the same, the compiled regular expression can be reused on multiple invocations of the same function.

  The sqlite3_get_auxdata(C,N) interface returns a pointer to the auxiliary data associated by the sqlite3_set_auxdata(C,N,P,X) function with the Nth argument value to the application-defined function. N is zero for the left-most function argument. If there is no auxiliary data associated with the function argument, the sqlite3_get_auxdata(C,N) interface returns a NULL pointer.

  The sqlite3_set_auxdata(C,N,P,X) interface saves P as auxiliary data for the N-th argument of the application-defined function. Subsequent calls to sqlite3_get_auxdata(C,N) return P from the most recent sqlite3_set_auxdata(C,N,P,X) call if the auxiliary data is still valid or NULL if the auxiliary data has been discarded. After each call to sqlite3_set_auxdata(C,N,P,X) where X is not NULL, SQLite will invoke the destructor function X with parameter P exactly once, when the auxiliary data is discarded. SQLite is free to discard the auxiliary data at any time, including:

  -  when the corresponding function parameter changes, or
  -  when `sqlite3_reset()` or `sqlite3_finalize()` is called for the SQL statement, or
  -  when sqlite3_set_auxdata() is invoked again on the same parameter, or
  -  during the original sqlite3_set_auxdata() call when a memory allocation error occurs.
  -  during the original sqlite3_set_auxdata() call if the function is evaluated during query planning instead of during query execution, as sometimes happens with `SQLITE_ENABLE_STAT4`.

  Note the last two bullets in particular. The destructor X in sqlite3_set_auxdata(C,N,P,X) might be called immediately, before the sqlite3_set_auxdata() interface even returns. Hence sqlite3_set_auxdata() should be called near the end of the function implementation and the function implementation should not make any use of P after sqlite3_set_auxdata() has been called. Furthermore, a call to sqlite3_get_auxdata() that occurs immediately after a corresponding call to sqlite3_set_auxdata() might still return NULL if an out-of-memory condition occurred during the sqlite3_set_auxdata() call or if the function is being evaluated during query planning rather than during query execution.

  In practice, auxiliary data is preserved between function calls for function parameters that are compile-time constants, including literal values and parameters and expressions composed from the same.

  The value of the N parameter to these interfaces should be non-negative. Future enhancements may make use of negative N values to define new kinds of function caching behavior.

  These routines must be called from the same thread in which the SQL function is running.

  See also: `sqlite3_get_clientdata()` and `sqlite3_set_clientdata()`.

  Return the auxiliary data pointer, if any, for the iArg'th argument to
  * the user-function defined by pCtx.
  *
  * The left-most argument is 0.
  *
  * Undocumented behavior:  If iArg is negative then access a cache of
  * auxiliary data pointers that is available to all functions within a
  * single prepared statement.  The iArg values must match.

  </details>

  **Реализация C:** [sqlite3.c:94480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94480)

  Источник: [sqlite3.c:94470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94470) · [sqlite3.h:6332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6332) · [Адаптер LMX: db.lm2:26888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26888)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_c787e9bf28572eb1).

  **По теме:** [DevDocs: sqlite3_get_auxdata](https://devdocs.io/sqlite/c3ref/get_auxdata) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_get_auxdata](https://www.sqlite.org/c3ref/get_auxdata.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\get_clientdata`](../../docs/core_catalog/bindings/db.lm2#L25928)

  Данные клиента подключения к базе данных

  **Форма вызова [`sqlite3_get_clientdata`](../../docs/core_catalog/bindings/db.lm2#L25928):**

  ```lm2
  db\sql\sqlite3\get_clientdata(input_arg1 input_arg2)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Database Connection Client Data

  These functions are used to associate one or more named pointers with a database connection. A call to sqlite3_set_clientdata(D,N,P,X) causes the pointer P to be attached to database connection D using name N. Subsequent calls to sqlite3_get_clientdata(D,N) will return a copy of pointer P or a NULL pointer if there were no prior calls to sqlite3_set_clientdata() with the same values of D and N. Names are compared using strcmp() and are thus case sensitive. It returns 0 on success and SQLITE_NOMEM on allocation failure.

  If P and X are both non-NULL, then the destructor X is invoked with argument P on the first of the following occurrences:

  -  An out-of-memory error occurs during the call to sqlite3_set_clientdata() which attempts to register pointer P.
  -  A subsequent call to sqlite3_set_clientdata(D,N,P,X) is made with the same D and N parameters.
  -  The database connection closes. SQLite does not make any guarantees about the order in which destructors are called, only that all destructors will be called exactly once at some point during the database connection closing process.

  SQLite does not do anything with client data other than invoke destructors on the client data at the appropriate time. The intended use for client data is to provide a mechanism for wrapper libraries to store additional information about an SQLite database connection.

  There is no limit (other than available memory) on the number of different client data pointers (with different names) that can be attached to a single database connection. However, the current implementation stores the content on a linked list. Insert and retrieval performance will be proportional to the number of entries. The design use case, and the use case for which the implementation is optimized, is that an application will store only small number of client data names, typically just one or two. This interface is not intended to be a generalized key/value store for thousands or millions of keys. It will work for that, but performance might be disappointing.

  There is no way to enumerate the client data pointers associated with a database connection. The N parameter can be thought of as a secret key such that only code that knows the secret key is able to access the associated data.

  Security

  Warning: These interfaces should not be exposed in scripting languages or in other circumstances where it might be possible for an attacker to invoke them. Any agent that can invoke these interfaces can probably also take control of the process.

  Database connection client data is only available for SQLite version 3.44.0 (dateof:3.44.0) and later.

  See also: `sqlite3_set_auxdata()` and `sqlite3_get_auxdata()`.

  Find existing client data.

  </details>

  **Реализация C:** [sqlite3.c:192272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192272)

  Источник: [sqlite3.c:192269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192269) · [sqlite3.h:6402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6402) · [Адаптер LMX: db.lm2:25916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25916)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_bee6be10fc6ea36e).

  **По теме:** [DevDocs: sqlite3_get_clientdata](https://devdocs.io/sqlite/c3ref/get_clientdata) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_get_clientdata](https://www.sqlite.org/c3ref/get_clientdata.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\preupdate_hook`](../../docs/core_catalog/bindings/db.lm2#L27788)

  Привязка перед обновлением.

  **Форма вызова [`sqlite3_preupdate_hook`](../../docs/core_catalog/bindings/db.lm2#L27788):**

  ```lm2
  db\sql\sqlite3\preupdate_hook(input_db input_xPreUpdate input_arg3)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  The pre-update hook.

  These interfaces are only available if SQLite is compiled using the `SQLITE_ENABLE_PREUPDATE_HOOK` compile-time option.

  The `sqlite3_preupdate_hook()` interface registers a callback function that is invoked prior to each INSERT, UPDATE, and DELETE operation on a database table. At most one preupdate hook may be registered at a time on a single database connection; each call to `sqlite3_preupdate_hook()` overrides the previous setting. The preupdate hook is disabled by invoking `sqlite3_preupdate_hook()` with a NULL pointer as the second parameter. The third parameter to `sqlite3_preupdate_hook()` is passed through as the first parameter to callbacks.

  The preupdate hook only fires for changes to real database tables; the preupdate hook is not invoked for changes to virtual tables or to system tables like sqlite_sequence or sqlite_stat1.

  The second parameter to the preupdate callback is a pointer to the database connection that registered the preupdate hook. The third parameter to the preupdate callback is one of the constants `SQLITE_INSERT`, `SQLITE_DELETE`, or `SQLITE_UPDATE` to identify the kind of update operation that is about to occur. The fourth parameter to the preupdate callback is the name of the database within the database connection that is being modified. This will be "main" for the main database or "temp" for TEMP tables or the name given after the AS keyword in the ATTACH statement for attached databases. The fifth parameter to the preupdate callback is the name of the table that is being modified.

  For an UPDATE or DELETE operation on a rowid table, the sixth parameter passed to the preupdate callback is the initial rowid of the row being modified or deleted. For an INSERT operation on a rowid table, or any operation on a WITHOUT ROWID table, the value of the sixth parameter is undefined. For an INSERT or UPDATE on a rowid table the seventh parameter is the final rowid value of the row being inserted or updated. The value of the seventh parameter passed to the callback function is not defined for operations on WITHOUT ROWID tables, or for DELETE operations on rowid tables.

  The sqlite3_preupdate_hook(D,C,P) function returns the P argument from the previous call on the same database connection D, or NULL for the first call on D.

  The `sqlite3_preupdate_old()`, `sqlite3_preupdate_new()`, `sqlite3_preupdate_count()`, and `sqlite3_preupdate_depth()` interfaces provide additional information about a preupdate event. These routines may only be called from within a preupdate callback. Invoking any of these routines from outside of a preupdate callback or with a database connection pointer that is different from the one supplied to the preupdate callback results in undefined and probably undesirable behavior.

  The sqlite3_preupdate_count(D) interface returns the number of columns in the row that is being inserted, updated, or deleted.

  The sqlite3_preupdate_old(D,N,P) interface writes into P a pointer to a protected sqlite3_value that contains the value of the Nth column of the table row before it is updated. The N parameter must be between 0 and one less than the number of columns or the behavior will be undefined. This must only be used within SQLITE_UPDATE and SQLITE_DELETE preupdate callbacks; if it is used by an SQLITE_INSERT callback then the behavior is undefined. The `sqlite3_value` that P points to will be destroyed when the preupdate callback returns.

  The sqlite3_preupdate_new(D,N,P) interface writes into P a pointer to a protected sqlite3_value that contains the value of the Nth column of the table row after it is updated. The N parameter must be between 0 and one less than the number of columns or the behavior will be undefined. This must only be used within SQLITE_INSERT and SQLITE_UPDATE preupdate callbacks; if it is used by an SQLITE_DELETE callback then the behavior is undefined. The `sqlite3_value` that P points to will be destroyed when the preupdate callback returns.

  The sqlite3_preupdate_depth(D) interface returns 0 if the preupdate callback was invoked as a result of a direct insert, update, or delete operation; or 1 for inserts, updates, or deletes invoked by top-level triggers; or 2 for changes resulting from triggers called by top-level triggers; and so forth.

  When the `sqlite3_blob_write()` API is used to update a blob column, the pre-update hook is invoked with SQLITE_DELETE, because the new values are not yet available. In this case, when a callback made with op==SQLITE_DELETE is actually a write using the sqlite3_blob_write() API, the `sqlite3_preupdate_blobwrite()` returns the index of the column being written. In other cases, where the pre-update hook is being invoked for some other reason, including a regular DELETE, sqlite3_preupdate_blobwrite() returns -1.

  See also: `sqlite3_update_hook()`

  </details>

  **Реализация C:** [sqlite3.c:190799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190799)

  Источник: [sqlite3.h:10890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-10890) · [Адаптер LMX: db.lm2:27772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27772) · [sqlite3.h:10987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-10987) · [Адаптер LMX: db.lm2:27772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27772)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_57b3f46da3dc78fe).

  **По теме:** [DevDocs: sqlite3_preupdate_hook](https://devdocs.io/sqlite/c3ref/preupdate_blobwrite) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_preupdate_hook](https://www.sqlite.org/c3ref/preupdate_blobwrite.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\profile`](../../docs/core_catalog/bindings/db.lm2#L27804)

  **Форма вызова [`sqlite3_profile`](../../docs/core_catalog/bindings/db.lm2#L27804):**

  ```lm2
  db\sql\sqlite3\profile(input_arg1 input_xProfile input_arg3)
  ```

  **Реализация C:** [sqlite3.c:190693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190693)

  Источник: [sqlite3.h:3611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-3611) · [Адаптер LMX: db.lm2:27793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27793) · [sqlite3.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-262) · [Адаптер LMX: db.lm2:27793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27793)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_145a7bd014926cf6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\progress_handler`](../../docs/core_catalog/bindings/db.lm2#L27408)

  callback хода выполнения запроса

  **Форма вызова [`sqlite3_progress_handler`](../../docs/core_catalog/bindings/db.lm2#L27408):**

  ```lm2
  db\sql\sqlite3\progress_handler(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Query Progress Callbacks

  The sqlite3_progress_handler(D,N,X,P) interface causes the callback function X to be invoked periodically during long running calls to `sqlite3_step()` and `sqlite3_prepare()` and similar for database connection D. An example use for this interface is to keep a GUI updated during a large query.

  The parameter P is passed through as the only parameter to the callback function X. The parameter N is the approximate number of virtual machine instructions that are evaluated between successive invocations of the callback X. If N is less than one then the progress handler is disabled.

  Only a single progress handler may be defined at one time per database connection; setting a new progress handler cancels the old one. Setting parameter X to NULL disables the progress handler. The progress handler is also disabled by setting N to a value less than 1.

  If the progress callback returns non-zero, the operation is interrupted. This feature can be used to implement a "Cancel" button on a GUI progress dialog box.

  The progress handler callback must not do anything that will modify the database connection that invoked the progress handler. Note that `sqlite3_prepare_v2()` and `sqlite3_step()` both modify their database connections for the meaning of "modify" in this paragraph.

  The progress handler callback would originally only be invoked from the bytecode engine. It still might be invoked during `sqlite3_prepare()` and similar because those routines might force a reparse of the schema which involves running the bytecode engine. However, beginning with SQLite version 3.41.0, the progress handler callback might also be invoked directly from `sqlite3_prepare()` while analyzing and generating code for complex queries.

  This routine sets the progress callback for an Sqlite database to the
  * given callback function with the given argument. The progress callback will
  * be invoked every nOps opcodes.

  </details>

  **Реализация C:** [sqlite3.c:190196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190196)

  Источник: [sqlite3.c:190191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190191) · [sqlite3.h:3709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-3709) · [Адаптер LMX: db.lm2:27393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27393)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_1dcf9b2523cf7046).

  **По теме:** [DevDocs: sqlite3_progress_handler](https://devdocs.io/sqlite/c3ref/progress_handler) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_progress_handler](https://www.sqlite.org/c3ref/progress_handler.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\rtree_geometry_callback`](../../docs/core_catalog/bindings/db.lm2#L26591)

  * Зарегистрируйте callback геометрии с именем zGeom, который можно использовать как часть * запроса геометрии R-Tree следующим образом: * * SELECT ... FROM <rtree> WHERE <rtree col> MATCH $zGeom(... params ...)

  **Форма вызова [`sqlite3_rtree_geometry_callback`](../../docs/core_catalog/bindings/db.lm2#L26591):**

  ```lm2
  db\sql\sqlite3\rtree_geometry_callback(input_db input_zGeom input_xGeom input_pContext)
  ```

  **Реализация C:** [sqlite3.c:226027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-226027)

  Источник: [sqlite3.h:11503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-11503) · [Адаптер LMX: db.lm2:26576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26576) · [sqlite3.h:11509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-11509) · [Адаптер LMX: db.lm2:26576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26576)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_e38ac8e358bae14f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\set_authorizer`](../../docs/core_catalog/bindings/db.lm2#L27838)

  callback авторизации во время компиляции

  **Форма вызова [`sqlite3_set_authorizer`](../../docs/core_catalog/bindings/db.lm2#L27838):**

  ```lm2
  db\sql\sqlite3\set_authorizer(input_arg1 input_xAuth input_pUserData)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Compile-Time Authorization Callbacks

  This routine registers an authorizer callback with a particular database connection, supplied in the first argument. The authorizer callback is invoked as SQL statements are being compiled by `sqlite3_prepare()` or its variants `sqlite3_prepare_v2()`, `sqlite3_prepare_v3()`, `sqlite3_prepare16()`, `sqlite3_prepare16_v2()`, and `sqlite3_prepare16_v3()`. At various points during the compilation process, as logic is being created to perform various actions, the authorizer callback is invoked to see if those actions are allowed.

  The authorizer callback should return `SQLITE_OK` to allow the action, `SQLITE_IGNORE` to disallow the specific action but allow the SQL statement to continue to be compiled, or `SQLITE_DENY` to cause the entire SQL statement to be rejected with an error. If the authorizer callback returns any value other than `SQLITE_IGNORE`, `SQLITE_OK`, or `SQLITE_DENY` then the `sqlite3_prepare_v2()` or equivalent call that triggered the authorizer will fail with an error message.

  When the callback returns `SQLITE_OK`, that means the operation requested is ok. When the callback returns `SQLITE_DENY`, the `sqlite3_prepare_v2()` or equivalent call that triggered the authorizer will fail with an error message explaining that access is denied.

  The first parameter to the authorizer callback is a copy of the third parameter to the sqlite3_set_authorizer() interface. The second parameter to the callback is an integer action code (`SQLITE_READ`) that specifies the particular action to be authorized. The third through sixth parameters to the callback are either NULL pointers or zero-terminated strings that contain additional details about the action to be authorized. Applications must always be prepared to encounter a NULL pointer in any of the third through the sixth parameters of the authorization callback.

  If the action code is `SQLITE_READ` and the callback returns `SQLITE_IGNORE` then the prepared statement statement is constructed to substitute a NULL value in place of the table column that would have been read if `SQLITE_OK` had been returned. The `SQLITE_IGNORE` return can be used to deny an untrusted user access to individual columns of a table.

  When a table is referenced by a SELECT but no column values are extracted from that table (for example in a query like "SELECT count(*) FROM tab") then the `SQLITE_READ` authorizer callback is invoked once for that table with a column name that is an empty string. If the action code is `SQLITE_DELETE` and the callback returns `SQLITE_IGNORE` then the DELETE operation proceeds but the truncate optimization is disabled and all rows are deleted individually.

  An authorizer is used when preparing (`sqlite3_prepare`) SQL statements from an untrusted source, to ensure that the SQL statements do not try to access data they are not allowed to see, or that they do not try to execute malicious statements that damage the database. For example, an application may allow a user to enter arbitrary SQL queries for evaluation by a database. But the application does not want the user to be able to make arbitrary changes to the database. An authorizer could then be put in place while the user-entered SQL is being prepared (`sqlite3_prepare`) that disallows everything except SELECT statements.

  Applications that need to process SQL from untrusted sources might also consider lowering resource limits using `sqlite3_limit()` and limiting database size using the max_page_count PRAGMA in addition to using an authorizer.

  Only a single authorizer can be in place on a database connection at a time. Each call to sqlite3_set_authorizer overrides the previous call. Disable the authorizer by installing a NULL callback. The authorizer is disabled by default.

  #### Limitations And Caveats

  - The authorizer callback must not do anything that will modify the database connection that invoked the authorizer callback. Note that `sqlite3_prepare_v2()` and `sqlite3_step()` both modify their database connections for the meaning of "modify" in this paragraph.

  - ^When `sqlite3_prepare_v2()` is used to prepare a statement, the statement might be re-prepared during `sqlite3_step()` due to a schema change. Hence, the application should ensure that the correct authorizer callback remains in place during the `sqlite3_step()`.

  - ^The authorizer callback is invoked only during `sqlite3_prepare()` or its variants. Authorization is not performed during statement evaluation in `sqlite3_step()`, unless as stated in the previous paragraph, sqlite3_step() invokes sqlite3_prepare_v2() to reprepare a statement after a schema change.

  - Authorizer callbacks for the expressions of a generated column are invoked when the schema is parsed (and specifically when the CREATE TABLE statement that contains the generated column is parsed) not when the generated column is used in a DML statement. This is deliberate, as one of the purposes of generated columns is to give schema designers the ability to provide gated access to privileged columns and/or functions.

  Set or clear the access authorization function.
  *
  * The access authorization function is be called during the compilation
  * phase to verify that the user has read and/or write access permission on
  * various fields of the database.  The first argument to the auth function
  * is a copy of the 3rd argument to this routine.  The second argument
  * to the auth function is one of these constants:
  *
  *       SQLITE_CREATE_INDEX
  *       SQLITE_CREATE_TABLE
  *       SQLITE_CREATE_TEMP_INDEX
  *       SQLITE_CREATE_TEMP_TABLE
  *       SQLITE_CREATE_TEMP_TRIGGER
  *       SQLITE_CREATE_TEMP_VIEW
  *       SQLITE_CREATE_TRIGGER
  *       SQLITE_CREATE_VIEW
  *       SQLITE_DELETE
  *       SQLITE_DROP_INDEX
  *       SQLITE_DROP_TABLE
  *       SQLITE_DROP_TEMP_INDEX
  *       SQLITE_DROP_TEMP_TABLE
  *       SQLITE_DROP_TEMP_TRIGGER
  *       SQLITE_DROP_TEMP_VIEW
  *       SQLITE_DROP_TRIGGER
  *       SQLITE_DROP_VIEW
  *       SQLITE_INSERT
  *       SQLITE_PRAGMA
  *       SQLITE_READ
  *       SQLITE_SELECT
  *       SQLITE_TRANSACTION
  *       SQLITE_UPDATE
  *
  * The third and fourth arguments to the auth function are the name of
  * the table and the column that are being accessed.  The auth function
  * should return either SQLITE_OK, SQLITE_DENY, or SQLITE_IGNORE.  If
  * SQLITE_OK is returned, it means that access is allowed.  SQLITE_DENY
  * means that the SQL statement will never-run - the sqlite3_exec() call
  * will return with an error.  SQLITE_IGNORE means that the SQL statement
  * should run but attempts to read the specified column will return NULL
  * and attempts to write the column will be ignored.
  *
  * Setting the auth function to NULL disables this hook.  The default
  * setting of the auth function is NULL.

  </details>

  **Реализация C:** [sqlite3.c:126569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-126569)

  Источник: [sqlite3.c:126524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-126524) · [sqlite3.h:3390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-3390) · [Адаптер LMX: db.lm2:27823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27823)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a63dd1bfb65d2ed0).

  **По теме:** [DevDocs: sqlite3_set_authorizer](https://devdocs.io/sqlite/c3ref/set_authorizer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_set_authorizer](https://www.sqlite.org/c3ref/set_authorizer.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\set_auxdata`](../../docs/core_catalog/bindings/db.lm2#L26966)

  * Установите pointer вспомогательных данных и function удаления для argument iArg * для пользовательской function, определенной pCtx. Любое предыдущее значение * удаляется путем вызова function удаления, указанной при его установке. * * Крайний левый argument — 0. * * Недокументированное поведение: если iArg отрицательно, сделайте данные доступными * для всех function в текущем подготовленном операторе, используя iArg в качестве * кода доступа.

  **Форма вызова [`sqlite3_set_auxdata`](../../docs/core_catalog/bindings/db.lm2#L26966):**

  ```lm2
  db\sql\sqlite3\set_auxdata(input_arg1 input_N input_arg3 input_arg4)
  ```

  **Реализация C:** [sqlite3.c:94511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94511)

  Источник: [sqlite3.c:94500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94500) · [sqlite3.h:6400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6400) · [Адаптер LMX: db.lm2:26951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26951)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_11a921a8d8fe752e).

  **По теме:** [DevDocs: sqlite3_set_auxdata](https://devdocs.io/sqlite/c3ref/get_auxdata) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_set_auxdata](https://www.sqlite.org/c3ref/get_auxdata.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\set_clientdata`](../../docs/core_catalog/bindings/db.lm2#L26372)

  **Форма вызова [`sqlite3_set_clientdata`](../../docs/core_catalog/bindings/db.lm2#L26372):**

  ```lm2
  db\sql\sqlite3\set_clientdata(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [sqlite3.c:192295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192295)

  Источник: [sqlite3.h:6461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6461) · [Адаптер LMX: db.lm2:26361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26361) · [sqlite3.c:192296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192296)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_56147eb3200577f2).

  **По теме:** [DevDocs: sqlite3_set_clientdata](https://devdocs.io/sqlite/c3ref/get_clientdata) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_set_clientdata](https://www.sqlite.org/c3ref/get_clientdata.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\trace`](../../docs/core_catalog/bindings/db.lm2#L27857)

  Устаревшие function трассировки и профилирования устарели

  **Форма вызова [`sqlite3_trace`](../../docs/core_catalog/bindings/db.lm2#L27857):**

  ```lm2
  db\sql\sqlite3\trace(input_arg1 input_xTrace input_arg3)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Deprecated Tracing And Profiling Functions DEPRECATED

  These routines are deprecated. Use the `sqlite3_trace_v2()` interface instead of the routines described here.

  These routines register callback functions that can be used for tracing and profiling the execution of SQL statements.

  The callback function registered by sqlite3_trace() is invoked at various times when an SQL statement is being run by `sqlite3_step()`. The sqlite3_trace() callback is invoked with a UTF-8 rendering of the SQL statement text as the statement first begins executing. Additional sqlite3_trace() callbacks might occur as each triggered subprogram is entered. The callbacks for triggers contain a UTF-8 SQL comment that identifies the trigger.

  The `SQLITE_TRACE_SIZE_LIMIT` compile-time option can be used to limit the length of bound parameter expansion in the output of sqlite3_trace().

  The callback function registered by sqlite3_profile() is invoked as each SQL statement finishes. The profile callback contains the original statement text and an estimate of wall-clock time of how long that statement took to run. The profile callback time is in units of nanoseconds, however the current implementation is only capable of millisecond resolution so the six least significant digits in the time are meaningless. Future versions of SQLite might provide greater resolution on the profiler callback. Invoking either `sqlite3_trace()` or `sqlite3_trace_v2()` will cancel the profile callback.

  Register a trace function.  The pArg from the previously registered trace
  * is returned.
  *
  * A NULL trace function means that no tracing is executes.  A non-NULL
  * trace is a pointer to a function that is invoked at the start of each
  * SQL statement.

  </details>

  **Реализация C:** [sqlite3.c:190642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190642)

  Источник: [sqlite3.c:190633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190633) · [sqlite3.h:3577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-3577) · [Адаптер LMX: db.lm2:27843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27843)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_2f75708a205ba65e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\trace_v2`](../../docs/core_catalog/bindings/db.lm2#L28659)

  SQL Trace Hook

  **Форма вызова [`sqlite3_trace_v2`](../../docs/core_catalog/bindings/db.lm2#L28659):**

  ```lm2
  db\sql\sqlite3\trace_v2(input_arg1 input_uMask input_xCallback input_pCtx)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  SQL Trace Hook

  The sqlite3_trace_v2(D,M,X,P) interface registers a trace callback function X against database connection D, using property mask M and context pointer P. If the X callback is NULL or if the M mask is zero, then tracing is disabled. The M argument should be the bitwise OR-ed combination of zero or more `SQLITE_TRACE` constants.

  Each call to either sqlite3_trace(D,X,P) or sqlite3_trace_v2(D,M,X,P) overrides (cancels) all prior calls to sqlite3_trace(D,X,P) or sqlite3_trace_v2(D,M,X,P) for the database connection D. Each database connection may have at most one trace callback.

  The X callback is invoked whenever any of the events identified by mask M occur. The integer return value from the callback is currently ignored, though this may change in future releases. Callback implementations should return zero to ensure future compatibility.

  A trace callback is invoked with four arguments: callback(T,C,P,X). The T argument is one of the `SQLITE_TRACE` constants to indicate why the callback was invoked. The C argument is a copy of the context pointer. The P and X arguments are pointers whose meanings depend on T.

  The sqlite3_trace_v2() interface is intended to replace the legacy interfaces `sqlite3_trace()` and `sqlite3_profile()`, both of which are deprecated.

  </details>

  **Реализация C:** [sqlite3.c:190663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190663)

  Источник: [sqlite3.h:3671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-3671) · [Адаптер LMX: db.lm2:28644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28644) · [sqlite3.h:3702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-3702) · [Адаптер LMX: db.lm2:28644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28644)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_81c77d997f16dfd1).

  **По теме:** [DevDocs: sqlite3_trace_v2](https://devdocs.io/sqlite/c3ref/trace_v2) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_trace_v2](https://www.sqlite.org/c3ref/trace_v2.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\unlock_notify`](../../docs/core_catalog/bindings/db.lm2#L27875)

  уведомление о разблокировке

  **Форма вызова [`sqlite3_unlock_notify`](../../docs/core_catalog/bindings/db.lm2#L27875):**

  ```lm2
  db\sql\sqlite3\unlock_notify(input_pBlocked input_xNotify input_pNotifyArg)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Unlock Notification

  When running in shared-cache mode, a database operation may fail with an `SQLITE_LOCKED` error if the required locks on the shared-cache or individual tables within the shared-cache cannot be obtained. See SQLite Shared-Cache Mode for a description of shared-cache locking. This API may be used to register a callback that SQLite will invoke when the connection currently holding the required lock relinquishes it. This API is only available if the library was compiled with the `SQLITE_ENABLE_UNLOCK_NOTIFY` C-preprocessor symbol defined.

  See Also: Using the SQLite Unlock Notification Feature.

  Shared-cache locks are released when a database connection concludes its current transaction, either by committing it or rolling it back.

  When a connection (known as the blocked connection) fails to obtain a shared-cache lock and SQLITE_LOCKED is returned to the caller, the identity of the database connection (the blocking connection) that has locked the required resource is stored internally. After an application receives an SQLITE_LOCKED error, it may call the sqlite3_unlock_notify() method with the blocked connection handle as the first argument to register for a callback that will be invoked when the blocking connection's current transaction is concluded. The callback is invoked from within the `sqlite3_step` or `sqlite3_close` call that concludes the blocking connection's transaction.

  If sqlite3_unlock_notify() is called in a multi-threaded application, there is a chance that the blocking connection will have already concluded its transaction by the time sqlite3_unlock_notify() is invoked. If this happens, then the specified callback is invoked immediately, from within the call to sqlite3_unlock_notify().

  If the blocked connection is attempting to obtain a write-lock on a shared-cache table, and more than one other connection currently holds a read-lock on the same table, then SQLite arbitrarily selects one of the other connections to use as the blocking connection.

  There may be at most one unlock-notify callback registered by a blocked connection. If sqlite3_unlock_notify() is called when the blocked connection already has a registered unlock-notify callback, then the new callback replaces the old. If sqlite3_unlock_notify() is called with a NULL pointer as its second argument, then any existing unlock-notify callback is canceled. The blocked connection's unlock-notify callback may also be canceled by closing the blocked connection using `sqlite3_close()`.

  The unlock-notify callback is not reentrant. If an application invokes any sqlite3_xxx API functions from within an unlock-notify callback, a crash or deadlock may be the result.

  Unless deadlock is detected (see below), sqlite3_unlock_notify() always returns SQLITE_OK.

  Callback Invocation Details

  When an unlock-notify callback is registered, the application provides a single void* pointer that is passed to the callback when it is invoked. However, the signature of the callback function allows SQLite to pass it an array of void* context pointers. The first argument passed to an unlock-notify callback is a pointer to an array of void* pointers, and the second is the number of entries in the array.

  When a blocking connection's transaction is concluded, there may be more than one blocked connection that has registered for an unlock-notify callback. If two or more such blocked connections have specified the same callback function, then instead of invoking the callback function multiple times, it is invoked once with the set of void* context pointers specified by the blocked connections bundled together into an array. This gives the application an opportunity to prioritize any actions related to the set of unblocked database connections.

  Deadlock Detection

  Assuming that after registering for an unlock-notify callback a database waits for the callback to be issued before taking any further action (a reasonable assumption), then using this API may cause the application to deadlock. For example, if connection X is waiting for connection Y's transaction to be concluded, and similarly connection Y is waiting on connection X's transaction, then neither connection will proceed and the system may remain deadlocked indefinitely.

  To avoid this scenario, the sqlite3_unlock_notify() performs deadlock detection. If a given call to sqlite3_unlock_notify() would put the system in a deadlocked state, then SQLITE_LOCKED is returned and no unlock-notify callback is registered. The system is said to be in a deadlocked state if connection A has registered for an unlock-notify callback on the conclusion of connection B's transaction, and connection B has itself registered for an unlock-notify callback when connection A's transaction is concluded.

  Indirect deadlock is also detected, so the system is also considered to be deadlocked if connection B has registered for an unlock-notify callback on the conclusion of connection C's transaction, where connection C is waiting on connection A. Any number of levels of indirection are allowed.

  The "DROP TABLE" Exception

  When a call to `sqlite3_step()` returns SQLITE_LOCKED, it is almost always appropriate to call sqlite3_unlock_notify(). There is however, one exception. When executing a "DROP TABLE" or "DROP INDEX" statement, SQLite checks if there are any currently executing SELECT statements that belong to the same connection. If there are, SQLITE_LOCKED is returned. In this case there is no "blocking connection", so invoking sqlite3_unlock_notify() results in the unlock-notify callback being invoked immediately. If the application then re-attempts the "DROP TABLE" or "DROP INDEX" query, an infinite loop might be the result.

  One way around this problem is to check the extended error code returned by an sqlite3_step() call. If there is a blocking connection, then the extended error code is set to SQLITE_LOCKED_SHAREDCACHE. Otherwise, in the special "DROP TABLE/INDEX" case, the extended error code is just SQLITE_LOCKED.

  </details>

  **Реализация C:** [sqlite3.c:193775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193775)

  Источник: [sqlite3.h:9847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-9847) · [Адаптер LMX: db.lm2:27862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27862) · [sqlite3.h:9962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-9962) · [Адаптер LMX: db.lm2:27862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27862)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_fd4a7633271393c9).

  **По теме:** [DevDocs: sqlite3_unlock_notify](https://devdocs.io/sqlite/c3ref/unlock_notify) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_unlock_notify](https://www.sqlite.org/c3ref/unlock_notify.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\update_hook`](../../docs/core_catalog/bindings/db.lm2#L27895)

  callback для уведомлений об изменении данных

  **Форма вызова [`sqlite3_update_hook`](../../docs/core_catalog/bindings/db.lm2#L27895):**

  ```lm2
  db\sql\sqlite3\update_hook(input_arg1 input_arg2 input_arg3)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Data Change Notification Callbacks

  The sqlite3_update_hook() interface registers a callback function with the database connection identified by the first argument to be invoked whenever a row is updated, inserted or deleted in a rowid table. Any callback set by a previous call to this function for the same database connection is overridden.

  The second argument is a pointer to the function to invoke when a row is updated, inserted or deleted in a rowid table. The update hook is disabled by invoking sqlite3_update_hook() with a NULL pointer as the second parameter. The first argument to the callback is a copy of the third argument to sqlite3_update_hook().

  The second callback argument is one of `SQLITE_INSERT`, `SQLITE_DELETE`, or `SQLITE_UPDATE`, depending on the operation that caused the callback to be invoked. The third and fourth arguments to the callback contain pointers to the database and table name containing the affected row. The final callback parameter is the rowid of the row.

  In the case of an update, this is the rowid after the update takes place.

  The update hook is not invoked when internal system tables are modified (i.e. sqlite_sequence). The update hook is not invoked when WITHOUT ROWID tables are modified.

  In the current implementation, the update hook is not invoked when conflicting rows are deleted because of an ON CONFLICT REPLACE (`ON CONFLICT`) clause. Nor is the update hook invoked when rows are deleted using the truncate optimization. The exceptions defined in this paragraph might change in a future release of SQLite.

  Whether the update hook is invoked before or after the corresponding change is currently unspecified and may differ depending on the type of change. Do not rely on the order of the hook call with regards to the final result of the operation which triggers the hook.

  The update hook implementation must not do anything that will modify the database connection that invoked the update hook. Any actions to modify the database connection must be deferred until after the completion of the `sqlite3_step()` call that triggered the update hook. Note that `sqlite3_prepare_v2()` and `sqlite3_step()` both modify their database connections for the meaning of "modify" in this paragraph.

  The sqlite3_update_hook(D,C,P) function returns the P argument from the previous call on the same database connection D, or NULL for the first call on D.

  See also the `sqlite3_commit_hook()`, `sqlite3_rollback_hook()`, and `sqlite3_preupdate_hook()` interfaces.

  </details>

  **Реализация C:** [sqlite3.c:190748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190748)

  Источник: [sqlite3.h:7280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-7280) · [Адаптер LMX: db.lm2:27880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27880) · [sqlite3.h:7337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-7337) · [Адаптер LMX: db.lm2:27880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27880)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_91317f692dd5b388).

  **По теме:** [DevDocs: sqlite3_update_hook](https://devdocs.io/sqlite/c3ref/update_hook) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_update_hook](https://www.sqlite.org/c3ref/update_hook.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\user_data`](../../docs/core_catalog/bindings/db.lm2#L29405)

  Пользовательские данные для function

  **Форма вызова [`sqlite3_user_data`](../../docs/core_catalog/bindings/db.lm2#L29405):**

  ```lm2
  db\sql\sqlite3\user_data(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  User Data For Functions

  The sqlite3_user_data() interface returns a copy of the pointer that was the pUserData parameter (the 5th parameter) of the `sqlite3_create_function()` and `sqlite3_create_function16()` routines that originally registered the application defined function.

  This routine must be called from the same thread in which the application-defined function is running.

  Extract the user data from a sqlite3_context structure and return a
  * pointer to it.

  </details>

  **Реализация C:** [sqlite3.c:94278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94278)

  Источник: [sqlite3.c:94274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94274) · [sqlite3.h:6305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6305) · [Адаптер LMX: db.lm2:29395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29395)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_0f5215826561f752).

  **По теме:** [DevDocs: sqlite3_user_data](https://devdocs.io/sqlite/c3ref/user_data) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_user_data](https://www.sqlite.org/c3ref/user_data.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

### Протокол, pipeline и режим обмена

| Аргументы | Назначение и использование |
| --- | --- |
| `conn` | Открытое соединение с базой данных, в котором выполняется операция. |
| `conn`, `res`, `field_num`, `buffer`, `nbytes`, `arg` | Соединение и режим обмена; buffer/nbytes передают порцию COPY. res/field_num выбирают поле результата для сведений о его исходной таблице. |

- [`db\sql\PQendcopy`](../../docs/core_catalog/bindings/db.lm2#L24160)

  PQendcopy После завершения части передачи данных при копировании приложение должно вызвать эту процедуру, чтобы завершить командный протокол.

  **Результат:** 0 в случае успеха 1 в случае неудачи

  **Форма вызова [`PQendcopy`](../../docs/core_catalog/bindings/db.lm2#L24160):**

  ```lm2
  db\sql\postgresql_libpq\PQendcopy(input_conn)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это устарело; проще использовать PQgetResult для получения статуса передачи.

  </details>

  **Реализация C:** [fe-exec.c:2966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2966)

  Источник: [fe-exec.c:2953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2953) · [libpq-fe.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-556) · [Адаптер LMX: db.lm2:24146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24146)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_a9b3bd3df47a365c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQendcopy](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-DEPRECATED) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQenterPipelineMode`](../../docs/core_catalog/bindings/db.lm2#L24166)

  Подпрограммы для управления режимом конвейера

  **Форма вызова [`PQenterPipelineMode`](../../docs/core_catalog/bindings/db.lm2#L24166):**

  ```lm2
  db\sql\postgresql_libpq\PQenterPipelineMode(input_conn)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PQenterPipelineMode Переводит неактивное соединение в режим конвейера.

  В случае успеха возвращает 1. В случае сбоя устанавливается errorMessage и возвращается 0.

  Команды, отправленные после этого, могут быть конвейеризированы в соединении; нет необходимости ждать завершения одного перед отправкой следующего.

  Постановка в очередь нового запроса или синхронизация во время COPY не разрешены.

  Набор команд завершается PQpipelineSync.  В режиме конвейера можно установить несколько точек синхронизации.  Из конвейерного режима можно выйти, вызвав PQexitPipelineMode() после обработки всех результатов.

  На самом деле это ничего не отправляет по сети, а просто переводит libpq в состояние, в котором она может работать по конвейеру.

  </details>

  **Реализация C:** [fe-exec.c:3073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3073)

  Источник: [fe-exec.c:3053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3053) · [libpq-fe.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-536) · [Адаптер LMX: db.lm2:24146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24146)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_ffdc75db7ebfe1a4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQenterPipelineMode](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQexitPipelineMode`](../../docs/core_catalog/bindings/db.lm2#L24172)

  PQexitPipelineMode Завершить режим конвейера и вернуться в обычный командный режим.

  **Форма вызова [`PQexitPipelineMode`](../../docs/core_catalog/bindings/db.lm2#L24172):**

  ```lm2
  db\sql\postgresql_libpq\PQexitPipelineMode(input_conn)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает 1 в случае успеха (режим конвейера успешно завершен или не в режиме конвейера).

  Возвращает 0, если он находится в конвейерном режиме и его еще нельзя завершить.  Будет установлено сообщение об ошибке.

  </details>

  **Реализация C:** [fe-exec.c:3104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3104)

  Источник: [fe-exec.c:3093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3093) · [libpq-fe.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-538) · [Адаптер LMX: db.lm2:24146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24146)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_70379624e079ade6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQexitPipelineMode](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQftable`](../../docs/core_catalog/bindings/db.lm2#L23810)

  **Форма вызова [`PQftable`](../../docs/core_catalog/bindings/db.lm2#L23810):**

  ```lm2
  db\sql\postgresql_libpq\PQftable(input_res input_field_num)
  ```

  **Реализация C:** [fe-exec.c:3717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3717)

  Источник: [libpq-fe.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-594) · [Адаптер LMX: db.lm2:23803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23803)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_ab2114117f8cbff1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQftable](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQftablecol`](../../docs/core_catalog/bindings/db.lm2#L23845)

  **Форма вызова [`PQftablecol`](../../docs/core_catalog/bindings/db.lm2#L23845):**

  ```lm2
  db\sql\postgresql_libpq\PQftablecol(input_res input_field_num)
  ```

  **Реализация C:** [fe-exec.c:3728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3728)

  Источник: [libpq-fe.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-595) · [Адаптер LMX: db.lm2:23820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23820)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_2c16cd2c65ad2d13).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQftablecol](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQfullProtocolVersion`](../../docs/core_catalog/bindings/db.lm2#L24451)

  **Форма вызова [`PQfullProtocolVersion`](../../docs/core_catalog/bindings/db.lm2#L24451):**

  ```lm2
  db\sql\postgresql_libpq\PQfullProtocolVersion(input_conn)
  ```

  <a id="worked-capi_020b185303706717"></a>
  **Пример на LMX · `PQfullProtocolVersion`**

  Проверим, совпадает ли числовая версия с сохранённой в `expectedVersion`.

  ```lm2
  int:
      versionCode := db\sql\postgresql_libpq\PQfullProtocolVersion(conn)
      sameVersion := versionCode = expectedVersion
  ```

  При несовпадении у нас есть оба номера версии, их можно вывести вместе.

  **Реализация C:** [fe-connect.c:7624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7624)

  Источник: [libpq-fe.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-412) · [Адаптер LMX: db.lm2:24421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24421)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_020b185303706717).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfullProtocolVersion](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQisnonblocking`](../../docs/core_catalog/bindings/db.lm2#L24457)

  вернуть статус блокировки соединения с базой данных true == неблокируется, false == блокируется

  **Форма вызова [`PQisnonblocking`](../../docs/core_catalog/bindings/db.lm2#L24457):**

  ```lm2
  db\sql\postgresql_libpq\PQisnonblocking(input_conn)
  ```

  **Реализация C:** [fe-exec.c:4014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4014)

  Источник: [fe-exec.c:4009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4009) · [libpq-fe.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-560) · [Адаптер LMX: db.lm2:24421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24421)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_a8465bd2557f87b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQisnonblocking](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQpipelineSync`](../../docs/core_catalog/bindings/db.lm2#L24196)

  PQpipelineSync Отправьте сообщение синхронизации как часть конвейера и сбросьте его на сервер.

  **Форма вызова [`PQpipelineSync`](../../docs/core_catalog/bindings/db.lm2#L24196):**

  ```lm2
  db\sql\postgresql_libpq\PQpipelineSync(input_conn)
  ```

  **Реализация C:** [fe-exec.c:3303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3303)

  Источник: [fe-exec.c:3298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3298) · [libpq-fe.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-539) · [Адаптер LMX: db.lm2:24146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24146)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_6eba9f66de093279).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQpipelineSync](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQputnbytes`](../../docs/core_catalog/bindings/db.lm2#L23204)

  PQputnbytes — аналогично PQputline, но buffer не обязательно должен заканчиваться нулем. Возвращает 0, если OK, EOF , если нет.

  **Форма вызова [`PQputnbytes`](../../docs/core_catalog/bindings/db.lm2#L23204):**

  ```lm2
  db\sql\postgresql_libpq\PQputnbytes(input_conn input_buffer input_nbytes)
  ```

  **Реализация C:** [fe-exec.c:2945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2945)

  Источник: [fe-exec.c:2940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2940) · [libpq-fe.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-555) · [Адаптер LMX: db.lm2:23186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23186)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_bb0dc4c26c535b9a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQputnbytes](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-DEPRECATED) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsendPipelineSync`](../../docs/core_catalog/bindings/db.lm2#L24221)

  PQsendPipelineSync Отправка сообщения синхронизации как часть конвейера без сброса на сервер.

  **Форма вызова [`PQsendPipelineSync`](../../docs/core_catalog/bindings/db.lm2#L24221):**

  ```lm2
  db\sql\postgresql_libpq\PQsendPipelineSync(input_conn)
  ```

  **Реализация C:** [fe-exec.c:3313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3313)

  Источник: [fe-exec.c:3308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3308) · [libpq-fe.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-541) · [Адаптер LMX: db.lm2:24146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24146)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_500ec2cf085a9f76).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendPipelineSync](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetnonblocking`](../../docs/core_catalog/bindings/db.lm2#L23356)

  Установить блокирующее/неблокирующее соединение с серверной частью

  **Форма вызова [`PQsetnonblocking`](../../docs/core_catalog/bindings/db.lm2#L23356):**

  ```lm2
  db\sql\postgresql_libpq\PQsetnonblocking(input_conn input_arg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PQsetnonblocking:
  устанавливает неблокируемое соединение с базой данных PGconn, если аргумент имеет значение true, или блокирует его, если аргумент имеет значение false. Это не защитит вас от PQexec(), вы будете в безопасности только при использовании неблокирующего API.
  Необходимо вызывать только при подключенном соединении с базой данных.

  </details>

  **Реализация C:** [fe-exec.c:3975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3975)

  Источник: [fe-exec.c:3968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3968) · [libpq-fe.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-558) · [Адаптер LMX: db.lm2:23348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23348)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_e2ff0b29dce9a641).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetnonblocking](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

### Сериализация, файлы и состояние транзакции

| Аргументы | Назначение и использование |
| --- | --- |
| `db` | Открытое соединение с базой данных, в котором выполняется операция. |
| `db`, `zSchema`, `type`, `zValue`, `mFlags`, `pData`, `szDb`, `szBuf` | Схема базы и её байтовое представление. szDb — размер образа, szBuf — ёмкость буфера, piSize получает размер сериализации; mFlags задаёт режим использования памяти. |

- [`db\sql\autovacuum_pages`](../../docs/core_catalog/bindings/db.lm2#L27716)

  callback суммы сжатия автоочистки

  **Форма вызова [`sqlite3_autovacuum_pages`](../../docs/core_catalog/bindings/db.lm2#L27716):**

  ```lm2
  db\sql\sqlite3\autovacuum_pages(input_db input_arg2 input_arg3 input_arg4)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Autovacuum Compaction Amount Callback

  The sqlite3_autovacuum_pages(D,C,P,X) interface registers a callback function C that is invoked prior to each autovacuum of the database file. The callback is passed a copy of the generic data pointer (P), the schema-name of the attached database that is being autovacuumed, the size of the database file in pages, the number of free pages, and the number of bytes per page, respectively. The callback should return the number of free pages that should be removed by the autovacuum. If the callback returns zero, then no autovacuum happens. If the value returned is greater than or equal to the number of free pages, then a complete autovacuum happens.

  If there are multiple ATTACH-ed database files that are being modified as part of a transaction commit, then the autovacuum pages callback is invoked separately for each file.

  The callback is not reentrant. The callback function should not attempt to invoke any other SQLite interface. If it does, bad things may happen, including segmentation faults and corrupt database files. The callback function should be a simple function that does some arithmetic on its input parameters and returns a result.

  The X parameter to sqlite3_autovacuum_pages(D,C,P,X) is an optional destructor for the P parameter. If X is not NULL, then X(P) is invoked whenever the database connection closes or when the callback is overwritten by another invocation of sqlite3_autovacuum_pages().

  There is only one autovacuum pages callback per database connection. Each call to the sqlite3_autovacuum_pages() interface overrides all previous invocations for that database connection. If the callback argument (C) to sqlite3_autovacuum_pages(D,C,P,X) is a NULL pointer, then the autovacuum steps callback is canceled. The return value from sqlite3_autovacuum_pages() is normally SQLITE_OK, but might be some other error code if something goes wrong. The current implementation will only return SQLITE_OK or SQLITE_MISUSE, but other return codes might be added in future releases.

  If no autovacuum pages callback is specified (the usual case) or a NULL pointer is provided for the callback, then the default behavior is to vacuum all free pages. So, in other words, the default behavior is the same as if the callback function were something like this:

  unsigned int demonstration_autovac_pages_callback( void *pClientData, const char *zSchema, unsigned int nDbPage, unsigned int nFreePage, unsigned int nBytePerPage ){ return nFreePage; }

  </details>

  **Реализация C:** [sqlite3.c:190825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190825)

  Источник: [sqlite3.h:7214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-7214) · [Адаптер LMX: db.lm2:27698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27698) · [sqlite3.h:7272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-7272) · [Адаптер LMX: db.lm2:27698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27698)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_7a0bd18455d85d0d).

  **По теме:** [DevDocs: sqlite3_autovacuum_pages](https://devdocs.io/sqlite/c3ref/autovacuum_pages) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_autovacuum_pages](https://www.sqlite.org/c3ref/autovacuum_pages.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\database_file_object`](../../docs/core_catalog/bindings/db.lm2#L24963)

  файл базы данных, соответствующий журналу

  **Форма вызова [`sqlite3_database_file_object`](../../docs/core_catalog/bindings/db.lm2#L24963):**

  ```lm2
  db\sql\sqlite3\database_file_object(input_arg1)
  ```

  <a id="worked-capi_3b728c6261415403"></a>
  **Пример на LMX · `sqlite3_database_file_object`**

  Сохраним адрес, возвращённый `database_file_object`, и проверим его перед обращением к данным.

  ```lm2
  @db\sql\sqlite3\sqlite3_file: address := db\sql\sqlite3\database_file_object(inputCharPtr1)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Database File Corresponding To A Journal

  If X is the name of a rollback or WAL-mode journal file that is passed into the xOpen method of `sqlite3_vfs`, then sqlite3_database_file_object(X) returns a pointer to the `sqlite3_file` object that represents the main database file.

  This routine is intended for use in custom VFS implementations only. It is not a general-purpose interface. The argument sqlite3_file_object(X) must be a filename pointer that has been passed into `sqlite3_vfs`.xOpen method where the flags parameter to xOpen contains one of the bits `SQLITE_OPEN_MAIN_JOURNAL` or `SQLITE_OPEN_WAL`. Any other use of this routine results in undefined and probably undesirable behavior.

  Return the sqlite3_file for the main database given the name
  * of the corresponding WAL or Journal name as passed into
  * xOpen.

  </details>

  **Реализация C:** [sqlite3.c:64111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-64111)

  Источник: [sqlite3.c:64106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-64106) · [sqlite3.h:4144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-4144) · [Адаптер LMX: db.lm2:24953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24953)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3b728c6261415403).

  **По теме:** [DevDocs: sqlite3_database_file_object](https://devdocs.io/sqlite/c3ref/database_file_object) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_database_file_object](https://www.sqlite.org/c3ref/database_file_object.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\deserialize`](../../docs/core_catalog/bindings/db.lm2#L26549)

  Десериализация базы данных

  **Форма вызова [`sqlite3_deserialize`](../../docs/core_catalog/bindings/db.lm2#L26549):**

  ```lm2
  db\sql\sqlite3\deserialize(input_db input_zSchema input_pData input_szDb input_szBuf input_mFlags)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Deserialize a database

  The sqlite3_deserialize(D,S,P,N,M,F) interface causes the database connection D to disconnect from database S and then reopen S as an in-memory database based on the serialization contained in P. If S is a NULL pointer, the main database is used. The serialized database P is N bytes in size. M is the size of the buffer P, which might be larger than N. If M is larger than N, and the SQLITE_DESERIALIZE_READONLY bit is not set in F, then SQLite is permitted to add content to the in-memory database, in page-sized chunks, as long as the total size does not exceed M bytes.

  The parameter M must be greater than or equal to N. Ideally, M should have a value which is N+(512×K)+20 where K determines how must extra space is available to hold new content as the database grows. K can be 0 if the database is read-only.

  If the database content in P is malformed in a malicious way then it is possible that SQLite might try to read a few more than N bytes from P. If the veracity of the database content P is uncertain, then applications are advised to allocate about 20 extra bytes on the end of the P buffer to avoid a memory error.

  If the SQLITE_DESERIALIZE_FREEONCLOSE bit is set in F, then SQLite will invoke sqlite3_free() on the serialization buffer when the database connection closes. If the SQLITE_DESERIALIZE_RESIZEABLE bit is set, then SQLite will try to increase the buffer size using sqlite3_realloc64() if writes on the database cause it to grow larger than M bytes.

  Applications must not modify the buffer P or invalidate it before the database connection D is closed.

  The sqlite3_deserialize() interface will fail with SQLITE_BUSY if the database is currently in a read transaction or is involved in a backup operation.

  It is not possible to deserialize into the TEMP database. If the S argument to sqlite3_deserialize(D,S,P,N,M,F) is "temp" then the function returns SQLITE_ERROR.

  The deserialized database should not be in WAL mode. If the database is in WAL mode, then any attempt to use the database file will result in an `SQLITE_CANTOPEN` error. The application can set the file format version numbers (bytes 18 and 19) of the input database P to 0x01 prior to invoking sqlite3_deserialize(D,S,P,N,M,F) to force the database file into rollback mode and work around this limitation.

  If sqlite3_deserialize(D,S,P,N,M,F) fails for any reason and if the SQLITE_DESERIALIZE_FREEONCLOSE bit is set in argument F, then `sqlite3_free()` is invoked on argument P prior to returning.

  This interface is omitted if SQLite is compiled with the `SQLITE_OMIT_DESERIALIZE` option.

  </details>

  **Реализация C:** [sqlite3.c:55460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-55460)

  Источник: [sqlite3.h:11285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-11285) · [Адаптер LMX: db.lm2:26531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26531) · [sqlite3.h:11340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-11340) · [Адаптер LMX: db.lm2:26531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26531)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_255be25652faa9ad).

  **По теме:** [DevDocs: sqlite3_deserialize](https://devdocs.io/sqlite/c3ref/deserialize) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_deserialize](https://www.sqlite.org/c3ref/deserialize.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\serialize`](../../docs/core_catalog/bindings/db.lm2#L26507)

  Сериализация базы данных

  **Форма вызова [`sqlite3_serialize`](../../docs/core_catalog/bindings/db.lm2#L26507):**

  ```lm2
  db\sql\sqlite3\serialize(input_db input_zSchema input_piSize input_mFlags)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Serialize a database

  The sqlite3_serialize(D,S,P,F) interface returns a pointer to memory that is a serialization of the S database on database connection D. If S is a NULL pointer, the main database is used. If P is not a NULL pointer, then the size of the database in bytes is written into *P.

  For an ordinary on-disk database file, the serialization is just a copy of the disk file. For an in-memory database or a "TEMP" database, the serialization is the same sequence of bytes which would be written to disk if that database were backed up to disk.

  The usual case is that sqlite3_serialize() copies the serialization of the database into memory obtained from `sqlite3_malloc64()` and returns a pointer to that memory. The caller is responsible for freeing the returned value to avoid a memory leak. However, if the F argument contains the SQLITE_SERIALIZE_NOCOPY bit, then no memory allocations are made, and the sqlite3_serialize() function will return a pointer to the contiguous memory representation of the database that SQLite is currently using for that database, or NULL if no such contiguous memory representation of the database exists.

  A contiguous memory representation of the database will usually only exist if there has been a prior call to sqlite3_deserialize(D,S,...) with the same values of D and S. The size of the database is written into *P even if the SQLITE_SERIALIZE_NOCOPY bit is set but no contiguous copy of the database exists.

  After the call, if the SQLITE_SERIALIZE_NOCOPY bit had been set, the returned buffer content will remain accessible and unchanged until either the next write operation on the connection or when the connection is closed, and applications must not modify the buffer. If the bit had been clear, the returned buffer will not be accessed by SQLite after the call.

  A call to sqlite3_serialize(D,S,P,F) might return NULL even if the SQLITE_SERIALIZE_NOCOPY bit is omitted from argument F if a memory allocation error occurs.

  This interface is omitted if SQLite is compiled with the `SQLITE_OMIT_DESERIALIZE` option.

  </details>

  **Реализация C:** [sqlite3.c:55369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-55369)

  Источник: [sqlite3.h:11218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-11218) · [Адаптер LMX: db.lm2:26493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26493) · [sqlite3.h:11262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-11262) · [Адаптер LMX: db.lm2:26493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26493)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_21963b4fe6f427d7).

  **По теме:** [DevDocs: sqlite3_serialize](https://devdocs.io/sqlite/c3ref/serialize) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_serialize](https://www.sqlite.org/c3ref/serialize.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\txn_state`](../../docs/core_catalog/bindings/db.lm2#L25959)

  определение состояния транзакции базы данных

  **Форма вызова [`sqlite3_txn_state`](../../docs/core_catalog/bindings/db.lm2#L25959):**

  ```lm2
  db\sql\sqlite3\txn_state(input_arg1 input_zSchema)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Determine the transaction state of a database

  The sqlite3_txn_state(D,S) interface returns the current transaction state of schema S in database connection D. If S is NULL, then the highest transaction state of any schema on database connection D is returned. Transaction states are (in order of lowest to highest):

  -  SQLITE_TXN_NONE
  -  SQLITE_TXN_READ
  -  SQLITE_TXN_WRITE

  If the S argument to sqlite3_txn_state(D,S) is not the name of a valid schema, then -1 is returned.

  Return the transaction state for a single databse, or the maximum
  * transaction state over all attached databases if zSchema is null.

  </details>

  **Реализация C:** [sqlite3.c:189700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-189700)

  Источник: [sqlite3.c:189696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-189696) · [sqlite3.h:7097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-7097) · [Адаптер LMX: db.lm2:25947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25947)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_bb556cbb09b13990).

  **По теме:** [DevDocs: sqlite3_txn_state](https://devdocs.io/sqlite/c3ref/txn_state) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_txn_state](https://www.sqlite.org/c3ref/txn_state.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\win32_set_directory`](../../docs/core_catalog/bindings/db.lm2#L28872)

  Специальный интерфейс Win32

  **Форма вызова [`sqlite3_win32_set_directory`](../../docs/core_catalog/bindings/db.lm2#L28872):**

  ```lm2
  db\sql\sqlite3\win32_set_directory(input_type input_zValue)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Win32 Specific Interface

  These interfaces are available only on Windows. The `sqlite3_win32_set_directory` interface is used to set the value associated with the `sqlite3_temp_directory` or `sqlite3_data_directory` variable, to zValue, depending on the value of the type parameter. The zValue parameter should be NULL to cause the previous value to be freed via `sqlite3_free`; a non-NULL value will be copied into memory obtained from `sqlite3_malloc` prior to being used.

  The `sqlite3_win32_set_directory` interface returns `SQLITE_OK` to indicate success, `SQLITE_ERROR` if the type is unsupported, or `SQLITE_NOMEM` if memory could not be allocated. The value of the `sqlite3_data_directory` variable is intended to act as a replacement for the current directory on the sub-platforms of Win32 where that concept is not present, e.g. WinRT and UWP.

  The `sqlite3_win32_set_directory8` and `sqlite3_win32_set_directory16` interfaces behave exactly the same as the sqlite3_win32_set_directory interface except the string parameter must be UTF-8 or UTF-16, respectively.

  </details>

  **Реализация C:** [sqlite3.c:50669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-50669)

  Источник: [sqlite3.h:6961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6961) · [Адаптер LMX: db.lm2:28861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28861) · [sqlite3.h:6980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6980) · [Адаптер LMX: db.lm2:28861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28861)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_da662ed5374069b1).

  **По теме:** [DevDocs: sqlite3_win32_set_directory](https://devdocs.io/sqlite/c3ref/win32_set_directory) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_win32_set_directory](https://www.sqlite.org/c3ref/win32_set_directory.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\win32_set_directory16`](../../docs/core_catalog/bindings/db.lm2#L28856)

  **Форма вызова [`sqlite3_win32_set_directory16`](../../docs/core_catalog/bindings/db.lm2#L28856):**

  ```lm2
  db\sql\sqlite3\win32_set_directory16(input_type input_zValue)
  ```

  **Реализация C:** [sqlite3.c:50647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-50647)

  Источник: [sqlite3.h:6985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6985) · [Адаптер LMX: db.lm2:28849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28849) · [sqlite3.c:50648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-50648)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_ce2543d7f21944af).

  **По теме:** [DevDocs: sqlite3_win32_set_directory16](https://devdocs.io/sqlite/c3ref/win32_set_directory) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_win32_set_directory16](https://www.sqlite.org/c3ref/win32_set_directory.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\win32_set_directory8`](../../docs/core_catalog/bindings/db.lm2#L28844)

  **Форма вызова [`sqlite3_win32_set_directory8`](../../docs/core_catalog/bindings/db.lm2#L28844):**

  ```lm2
  db\sql\sqlite3\win32_set_directory8(input_type input_zValue)
  ```

  **Реализация C:** [sqlite3.c:50603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-50603)

  Источник: [sqlite3.h:6984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6984) · [Адаптер LMX: db.lm2:28837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28837) · [sqlite3.c:50604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-50604)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_244c77aa1bf150a4).

  **По теме:** [DevDocs: sqlite3_win32_set_directory8](https://devdocs.io/sqlite/c3ref/win32_set_directory) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_win32_set_directory8](https://www.sqlite.org/c3ref/win32_set_directory.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

### Пароли и инициализация TLS

| Аргументы | Назначение и использование |
| --- | --- |
| `conn` | Открытое соединение с базой данных, в котором выполняется операция. |
| `user`, `passwd`, `conn`, `algorithm`, `do_init` | Пользователь, пароль и алгоритм для подготовки пароля PostgreSQL. do_init у PQinitSSL выбирает инициализацию TLS библиотекой. |

- [`db\sql\PQchangePassword`](../../docs/core_catalog/bindings/db.lm2#L23128)

  PQchangePassword — экспортированная процедура смены пароля.

  **Форма вызова [`PQchangePassword`](../../docs/core_catalog/bindings/db.lm2#L23128):**

  ```lm2
  db\sql\postgresql_libpq\PQchangePassword(input_conn input_user input_passwd)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это предназначено для использования клиентскими приложениями, которые хотят изменить пароль пользователя. Пароль не отправляется в открытом виде, поскольку он зашифрован на стороне клиента. Это хорошо, поскольку гарантирует, что сервер никогда не узнает пароль в открытом виде и, следовательно, не попадет в журналы, на экраны pg_stat и т. д. Шифрование пароля выполняется с помощью PQencryptPasswordConn(), которому в качестве argument алгоритма передается NULL. Следовательно, шифрование выполняется в соответствии с настройкой сервера password_encryption. Мы экспортируем function, чтобы клиенты не зависели от конкретных деталей реализации в отношении того, как сервер меняет пароли.

  argument — это object подключения, имя SQL целевого пользователя и пароль в виде открытого текста.

  return value — это PGresult выполненного оператора ALTER USER  или NULL, если мы никогда этого не добьемся. Вызывающая сторона отвечает за PQclear() за возвращенный PGresult.

  PQresultStatus() следует вызывать для проверки return value на наличие ошибок, а PQerrorMessage() — для получения дополнительной информации о таких ошибках.

  </details>

  **Реализация C:** [fe-auth.c:1533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=ru#line-1533)

  Источник: [fe-auth.c:1507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=ru#line-1507) · [libpq-fe.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-812) · [Адаптер LMX: db.lm2:23119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23119)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_e10be9994d432cd9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQchangePassword](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQencryptPassword`](../../docs/core_catalog/bindings/db.lm2#L22549)

  PQencryptPassword — экспортированная процедура шифрования пароля с помощью MD5.

  **Форма вызова [`PQencryptPassword`](../../docs/core_catalog/bindings/db.lm2#L22549):**

  ```lm2
  db\sql\postgresql_libpq\PQencryptPassword(input_passwd input_user)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function эквивалентна вызову PQencryptPasswordConn с "md5" в качестве method шифрования, за исключением того, что для этого не требуется object соединения.  Эта function устарела, вместо нее используйте PQencryptPasswordConn.

  </details>

  **Реализация C:** [fe-auth.c:1365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=ru#line-1365)

  Источник: [fe-auth.c:1356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=ru#line-1356) · [libpq-fe.h:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-810) · [Адаптер LMX: db.lm2:22542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22542)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_5023225378f32410).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQencryptPassword](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQencryptPasswordConn`](../../docs/core_catalog/bindings/db.lm2#L23143)

  PQencryptPasswordConn — экспортированная процедура шифрования пароля.

  **Форма вызова [`PQencryptPasswordConn`](../../docs/core_catalog/bindings/db.lm2#L23143):**

  ```lm2
  db\sql\postgresql_libpq\PQencryptPasswordConn(input_conn input_passwd input_user input_algorithm)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Он предназначен для использования клиентскими приложениями, которые хотят отправлять такие команды, как ALTER USER joe PASSWORD 'pwd'.  . Пароль не обязательно отправлять в открытом виде, если он зашифрован на стороне клиента.  Это хорошо, потому что это гарантирует, что пароль в открытом виде не попадет в журналы, на экраны pg_stat и т. д. Мы экспортируем function, чтобы клиенты не зависели от деталей низкого уровня, например, является ли шифрование MD5 или чем-то еще.

  argument — это object подключения, пароль в открытом виде, имя SQL пользователя, для которого он предназначен, и string, указывающая алгоритм, используемый для шифрования пароля.  Если алгоритм NULL, он запрашивает у сервера текущее значение 'password_encryption'.  Если вы хотите избежать этого, например. чтобы избежать блокировки, вы можете выполнить «show password_encryption» самостоятельно перед вызовом этой function и передать ее в качестве алгоритма.

  return value представляет собой string malloc.  Клиент может предположить, что string не содержит специальных символов, требующих экранирования.
  В случае ошибки сообщение об ошибке сохраняется в object соединения и возвращает NULL.

  </details>

  **Реализация C:** [fe-auth.c:1408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=ru#line-1408)

  Источник: [fe-auth.c:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=ru#line-1383) · [libpq-fe.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-811) · [Адаптер LMX: db.lm2:23133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23133)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_1d7460c4d5ff70c6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQencryptPasswordConn](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQinitSSL`](../../docs/core_catalog/bindings/db.lm2#L22575)

  Сообщите libpq, нужно ли инициализировать OpenSSL.

  **Форма вызова [`PQinitSSL`](../../docs/core_catalog/bindings/db.lm2#L22575):**

  ```lm2
  db\sql\postgresql_libpq\PQinitSSL(input_do_init)
  ```

  <a id="worked-capi_6c1fe25e5e449290"></a>
  **Пример на LMX · `PQinitSSL`**

  Вызовем `PQinitSSL` только при изменении настроек.

  ```lm2
  if: settingsChanged
      db\sql\postgresql_libpq\PQinitSSL(do_init)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Экспортированная function, позволяющая приложению сообщать нам, что OpenSSL уже инициализирован.  Поскольку OpenSSL 1.1.0 it больше не требуется для явной инициализации libssl и libcrypto, это не является операцией.  Эта function остается для обратной совместимости с API.

  </details>

  **Реализация C:** [fe-secure.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-117)

  Источник: [fe-secure.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-110) · [libpq-fe.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-434) · [Адаптер LMX: db.lm2:22570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22570)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_6c1fe25e5e449290).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQinitSSL](https://www.postgresql.org/docs/18/libpq-ssl.html#LIBPQ-SSL-INITIALIZE) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

### Версия, инициализация и возможности

| Аргументы | Назначение и использование |
| --- | --- |
| `conn`, `handle` | Открытое соединение с базой данных, в котором выполняется операция. |
| `driver`, `pool` | Driver выбирает реализацию SQL-доступа APR; pool задаёт время жизни создаваемых объектов APR. |
| `arg1`, `arg2`, `arg3`, `op`, `N`, `P`, `zPassPhrase`, `iErrCode` | Параметры конкретной служебной операции: sqlite3_randomness получает число байтов N и буфер P; keyword_check — текст и длину; log — код ошибки и формат. |

- [`db\sql\PQbackendPID`](../../docs/core_catalog/bindings/db.lm2#L24426)

  **Форма вызова [`PQbackendPID`](../../docs/core_catalog/bindings/db.lm2#L24426):**

  ```lm2
  db\sql\postgresql_libpq\PQbackendPID(input_conn)
  ```

  **Реализация C:** [fe-connect.c:7680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7680)

  Источник: [libpq-fe.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-416) · [Адаптер LMX: db.lm2:24421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24421)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_5107febc49b524a0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQbackendPID](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQisthreadsafe`](../../docs/core_catalog/bindings/db.lm2#L23995)

  libpq является thread-safe?

  **Форма вызова [`PQisthreadsafe`](../../docs/core_catalog/bindings/db.lm2#L23995):**

  ```lm2
  db\sql\postgresql_libpq\PQisthreadsafe()
  ```

  **Реализация C:** [fe-exec.c:4023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4023)

  Источник: [fe-exec.c:4021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4021) · [libpq-fe.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-561) · [Адаптер LMX: db.lm2:23983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23983)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_552ba7505e6ffeff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQisthreadsafe](https://www.postgresql.org/docs/18/libpq-threading.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQlibVersion`](../../docs/core_catalog/bindings/db.lm2#L24001)

  Получите используемую версию библиотеки libpq.

  **Форма вызова [`PQlibVersion`](../../docs/core_catalog/bindings/db.lm2#L24001):**

  ```lm2
  db\sql\postgresql_libpq\PQlibVersion()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  PQlibVersion: вернуть номер версии libpq.

  </details>

  **Реализация C:** [fe-misc.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-65)

  Источник: [fe-misc.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-61) · [libpq-fe.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-708) · [Адаптер LMX: db.lm2:23983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23983)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_51a6709113661bd7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQlibVersion](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQregisterThreadLock`](../../docs/core_catalog/bindings/db.lm2#L24054)

  **Форма вызова [`PQregisterThreadLock`](../../docs/core_catalog/bindings/db.lm2#L24054):**

  ```lm2
  db\sql\postgresql_libpq\PQregisterThreadLock(input_newhandler)
  ```

  **Реализация C:** [fe-connect.c:8302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-8302)

  Источник: [libpq-fe.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-470) · [Адаптер LMX: db.lm2:24048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24048)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_972d55051d9c385c).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\dbd_get_driver`](../../docs/core_catalog/bindings/db.lm2#L21650)

  apr_dbd_get_driver: получить структуру драйвера для имени.

  **Результат:** APR_SUCCESS для успеха APR_ENOTIMPL для отсутствия драйвера (когда DSO не включен) APR_EDSOOPEN, если файл драйвера DSO не открывается APR_ESYMNOTFOUND, если файл драйвера не содержит драйвера

  **Форма вызова [`apr_dbd_get_driver`](../../docs/core_catalog/bindings/db.lm2#L21650):**

  ```lm2
  db\sql\apr_util\dbd_get_driver(input_pool input_name input_driver)
  ```

  **Реализация C:** [apr_dbd.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-155)

  Источник: [apr_dbd.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-95) · [Адаптер LMX: db.lm2:21638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21638) · [apr_dbd.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-105) · [Адаптер LMX: db.lm2:21638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21638)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_7b3340a9777762f7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_get_name`](../../docs/core_catalog/bindings/db.lm2#L21688)

  apr_dbd_get_name: получить имя записи из набора результатов.

  **Результат:** имя записи или NULL, если столбец выходит за пределы.

  **Форма вызова [`apr_dbd_get_name`](../../docs/core_catalog/bindings/db.lm2#L21688):**

  ```lm2
  db\sql\apr_util\dbd_get_name(input_driver input_res input_col)
  ```

  **Реализация C:** [apr_dbd.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-348)

  Источник: [apr_dbd.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-333) · [Адаптер LMX: db.lm2:21677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21677) · [apr_dbd.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-340) · [Адаптер LMX: db.lm2:21677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21677)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_68a6a19f0d5a349b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_init`](../../docs/core_catalog/bindings/db.lm2#L22111)

  apr_dbd_init: выполнить однократную инициализацию. Звоните только один раз.

  **Форма вызова [`apr_dbd_init`](../../docs/core_catalog/bindings/db.lm2#L22111):**

  ```lm2
  db\sql\apr_util\dbd_init(input_pool)
  ```

  **Реализация C:** [apr_dbd.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-90)

  Источник: [apr_dbd.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-89) · [Адаптер LMX: db.lm2:22105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22105) · [apr_dbd.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-93) · [Адаптер LMX: db.lm2:22105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22105)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_b5a20d7783e3a70d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_name`](../../docs/core_catalog/bindings/db.lm2#L22123)

  apr_dbd_name: узнать имя драйвера

  **Результат:** - имя

  **Форма вызова [`apr_dbd_name`](../../docs/core_catalog/bindings/db.lm2#L22123):**

  ```lm2
  db\sql\apr_util\dbd_name(input_driver)
  ```

  **Реализация C:** [apr_dbd.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-282)

  Источник: [apr_dbd.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-170) · [Адаптер LMX: db.lm2:22116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22116) · [apr_dbd.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-175) · [Адаптер LMX: db.lm2:22116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22116)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_ecdcc3ba5f672b2d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_native_handle`](../../docs/core_catalog/bindings/db.lm2#L21751)

  apr_dbd_native_handle: получить собственный handle базовой базы данных.

  **Результат:** - родная ручка

  **Форма вызова [`apr_dbd_native_handle`](../../docs/core_catalog/bindings/db.lm2#L21751):**

  ```lm2
  db\sql\apr_util\dbd_native_handle(input_driver input_handle)
  ```

  **Реализация C:** [apr_dbd.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-287)

  Источник: [apr_dbd.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-177) · [Адаптер LMX: db.lm2:21742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21742) · [apr_dbd.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-183) · [Адаптер LMX: db.lm2:21742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21742)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_3913aa85c9090c39).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\activate_cerod`](../../docs/core_catalog/bindings/db.lm2#L25022)

  * Укажите ключ активации для базы данных CEROD. Если * не активировано, ни одна из процедур CEROD не будет работать.

  **Форма вызова [`sqlite3_activate_cerod`](../../docs/core_catalog/bindings/db.lm2#L25022):**

  ```lm2
  db\sql\sqlite3\activate_cerod(input_zPassPhrase)
  ```

  Источник: [sqlite3.h:6831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6831) · [Адаптер LMX: db.lm2:25017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25017) · [sqlite3.h:6835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6835) · [Адаптер LMX: db.lm2:25017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25017)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_26bc3456e01e54cb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\global_recover`](../../docs/core_catalog/bindings/db.lm2#L28899)

  * Эта function сейчас является анахронизмом. Раньше он использовался для восстановления после сбоя * malloc(), но теперь SQLite делает это автоматически.

  **Форма вызова [`sqlite3_global_recover`](../../docs/core_catalog/bindings/db.lm2#L28899):**

  ```lm2
  db\sql\sqlite3\global_recover()
  ```

  **Реализация C:** [sqlite3.c:192343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192343)

  Источник: [sqlite3.c:192339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192339) · [sqlite3.h:6055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6055) · [Адаптер LMX: db.lm2:28892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28892)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_185bb9f6d8abe17a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\initialize`](../../docs/core_catalog/bindings/db.lm2#L28908)

  Инициализация библиотеки SQLite

  **Форма вызова [`sqlite3_initialize`](../../docs/core_catalog/bindings/db.lm2#L28908):**

  ```lm2
  db\sql\sqlite3\initialize()
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Initialize The SQLite Library

  The sqlite3_initialize() routine initializes the SQLite library. The sqlite3_shutdown() routine deallocates any resources that were allocated by sqlite3_initialize(). These routines are designed to aid in process initialization and shutdown on embedded systems. Workstation applications using SQLite normally do not need to invoke either of these routines.

  A call to sqlite3_initialize() is an "effective" call if it is the first time sqlite3_initialize() is invoked during the lifetime of the process, or if it is the first time sqlite3_initialize() is invoked following a call to sqlite3_shutdown(). Only an effective call of sqlite3_initialize() does any initialization. All other calls are harmless no-ops.

  A call to sqlite3_shutdown() is an "effective" call if it is the first call to sqlite3_shutdown() since the last sqlite3_initialize(). Only an effective call to sqlite3_shutdown() does any deinitialization. All other valid calls to sqlite3_shutdown() are harmless no-ops.

  The sqlite3_initialize() interface is threadsafe, but sqlite3_shutdown() is not. The sqlite3_shutdown() interface must only be called from a single thread. All open database connections must be closed and all other SQLite resources must be deallocated prior to invoking sqlite3_shutdown().

  Among other things, sqlite3_initialize() will invoke sqlite3_os_init(). Similarly, sqlite3_shutdown() will invoke sqlite3_os_end().

  The sqlite3_initialize() routine returns `SQLITE_OK` on success. If for some reason, sqlite3_initialize() is unable to initialize the library (perhaps it is unable to allocate a needed resource such as a mutex) it returns an error code other than `SQLITE_OK`.

  The sqlite3_initialize() routine is called internally by many other SQLite interfaces so that an application usually does not need to invoke sqlite3_initialize() directly. For example, `sqlite3_open()` calls sqlite3_initialize() so the SQLite library will be automatically initialized when `sqlite3_open()` is called if it has not been initialized already.

  However, if SQLite is compiled with the `SQLITE_OMIT_AUTOINIT` compile-time option, then the automatic calls to sqlite3_initialize() are omitted and the application must call sqlite3_initialize() directly prior to using any other SQLite interface. For maximum portability, it is recommended that applications always invoke sqlite3_initialize() directly prior to using any other SQLite interface. Future releases of SQLite may require this.

  In other words, the behavior exhibited when SQLite is compiled with `SQLITE_OMIT_AUTOINIT` might become the default behavior in some future release of SQLite.

  The sqlite3_os_init() routine does operating-system specific initialization of the SQLite library. The sqlite3_os_end() routine undoes the effect of sqlite3_os_init(). Typical tasks performed by these routines include allocation or deallocation of static resources, initialization of global variables, setting up a default `sqlite3_vfs` module, or setting up a default configuration using `sqlite3_config()`.

  The application should never invoke either sqlite3_os_init() or sqlite3_os_end() directly. The application should only invoke sqlite3_initialize() and sqlite3_shutdown(). The sqlite3_os_init() interface is called automatically by sqlite3_initialize() and sqlite3_os_end() is called by sqlite3_shutdown().

  Appropriate implementations for sqlite3_os_init() and sqlite3_os_end() are built into SQLite when it is compiled for Unix, Windows, or OS/2. When built for other platforms (`custom builds`) (using the SQLITE_OS_OTHER=1 compile-time option) the application must supply a suitable implementation for sqlite3_os_init() and sqlite3_os_end(). An application-supplied implementation of sqlite3_os_init() or sqlite3_os_end() must return `SQLITE_OK` on success and some other error code upon failure.

  </details>

  **Реализация C:** [sqlite3.c:188711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-188711)

  Источник: [sqlite3.h:1614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-1614) · [Адаптер LMX: db.lm2:28892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28892) · [sqlite3.h:1689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-1689) · [Адаптер LMX: db.lm2:28892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28892)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_48d7b0e6e0f41b55).

  **По теме:** [DevDocs: sqlite3_initialize](https://devdocs.io/sqlite/c3ref/initialize) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_initialize](https://www.sqlite.org/c3ref/initialize.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\keyword_check`](../../docs/core_catalog/bindings/db.lm2#L25207)

  **Форма вызова [`sqlite3_keyword_check`](../../docs/core_catalog/bindings/db.lm2#L25207):**

  ```lm2
  db\sql\sqlite3\keyword_check(input_arg1 input_arg2)
  ```

  **Реализация C:** [sqlite3.c:187122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-187122)

  Источник: [sqlite3.h:8829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8829) · [Адаптер LMX: db.lm2:25200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25200) · [sqlite3.c:187122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-187122)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_64d03244817062dc).

  **По теме:** [DevDocs: sqlite3_keyword_check](https://devdocs.io/sqlite/c3ref/keyword_check) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_keyword_check](https://www.sqlite.org/c3ref/keyword_check.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\keyword_count`](../../docs/core_catalog/bindings/db.lm2#L28916)

  Проверка ключевых слов SQL

  **Форма вызова [`sqlite3_keyword_count`](../../docs/core_catalog/bindings/db.lm2#L28916):**

  ```lm2
  db\sql\sqlite3\keyword_count()
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  SQL Keyword Checking

  These routines provide access to the set of SQL language keywords recognized by SQLite. Applications can use these routines to determine whether or not a specific identifier needs to be escaped (for example, by enclosing in double-quotes) so as not to confuse the parser.

  The sqlite3_keyword_count() interface returns the number of distinct keywords understood by SQLite.

  The sqlite3_keyword_name(N,Z,L) interface finds the 0-based N-th keyword and makes *Z point to that keyword expressed as UTF8 and writes the number of bytes in the keyword into *L. The string that *Z points to is not zero-terminated. The sqlite3_keyword_name(N,Z,L) routine returns SQLITE_OK if N is within bounds and SQLITE_ERROR if not. If either Z or L are NULL or invalid pointers then calls to sqlite3_keyword_name(N,Z,L) result in undefined behavior.

  The sqlite3_keyword_check(Z,L) interface checks to see whether or not the L-byte UTF8 identifier that Z points to is a keyword, returning non-zero if it is and zero if not.

  The parser used by SQLite is forgiving. It is often possible to use a keyword as an identifier as long as such use does not result in a parsing ambiguity. For example, the statement "CREATE TABLE BEGIN(REPLACE,PRAGMA,END);" is accepted by SQLite, and creates a new table named "BEGIN" with three columns named "REPLACE", "PRAGMA", and "END". Nevertheless, best practice is to avoid using keywords as identifiers. Common techniques used to avoid keyword name collisions include:

  -  Put all identifier names inside double-quotes. This is the official SQL way to escape identifier names.
  -  Put identifier names inside [...]. This is not standard SQL, but it is what SQL Server does and so lots of programmers use this technique.
  -  Begin every identifier with the letter "Z" as no SQL keywords start with "Z".
  -  Include a digit somewhere in every identifier name.

  Note that the number of keywords understood by SQLite can depend on compile-time options. For example, "VACUUM" is not a keyword if SQLite is compiled with the [-DSQLITE_OMIT_VACUUM] option. Also, new keywords may be added to future releases of SQLite.

  </details>

  **Реализация C:** [sqlite3.c:187121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-187121)

  Источник: [sqlite3.h:8780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8780) · [Адаптер LMX: db.lm2:28892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28892) · [sqlite3.h:8827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8827) · [Адаптер LMX: db.lm2:28892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28892)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_7ade3f57c6a7b376).

  **По теме:** [DevDocs: sqlite3_keyword_count](https://devdocs.io/sqlite/c3ref/keyword_check) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_keyword_count](https://www.sqlite.org/c3ref/keyword_check.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\keyword_name`](../../docs/core_catalog/bindings/db.lm2#L25280)

  **Форма вызова [`sqlite3_keyword_name`](../../docs/core_catalog/bindings/db.lm2#L25280):**

  ```lm2
  db\sql\sqlite3\keyword_name(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [sqlite3.c:187114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-187114)

  Источник: [sqlite3.h:8828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8828) · [Адаптер LMX: db.lm2:25271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25271) · [sqlite3.c:187114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-187114)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_b196f5b13addebd0).

  **По теме:** [DevDocs: sqlite3_keyword_name](https://devdocs.io/sqlite/c3ref/keyword_check) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_keyword_name](https://www.sqlite.org/c3ref/keyword_check.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\libversion`](../../docs/core_catalog/bindings/db.lm2#L28883)

  реализация-OF: R-53536-42575 function sqlite3_libversion() возвращает * pointer на строковую константу sqlite3_version[].

  **Форма вызова [`sqlite3_libversion`](../../docs/core_catalog/bindings/db.lm2#L28883):**

  ```lm2
  db\sql\sqlite3\libversion()
  ```

  **Реализация C:** [sqlite3.c:188449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-188449)

  Источник: [sqlite3.c:188446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-188446) · [sqlite3.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-189) · [Адаптер LMX: db.lm2:28876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28876)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_ddd759b981d420d6).

  **По теме:** [DevDocs: sqlite3_libversion](https://devdocs.io/sqlite/c3ref/libversion) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_libversion](https://www.sqlite.org/c3ref/libversion.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\libversion_number`](../../docs/core_catalog/bindings/db.lm2#L28923)

  реализация-OF: R-35210-63508 function sqlite3_libversion_number() * возвращает integer, равное SQLITE_VERSION_NUMBER.

  **Пример LMX:**

  ```lm2
  db\sql\sqlite3\libversion_number()
  ```

  Ожидаемый результат — `3054001`.

  **Форма вызова [`sqlite3_libversion_number`](../../docs/core_catalog/bindings/db.lm2#L28923):**

  ```lm2
  db\sql\sqlite3\libversion_number()
  ```

  **Реализация C:** [sqlite3.c:188462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-188462)

  Источник: [sqlite3.c:188459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-188459) · [sqlite3.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-191) · [Адаптер LMX: db.lm2:28892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28892)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_606884d65faa1050).

  **По теме:** [DevDocs: sqlite3_libversion_number](https://devdocs.io/sqlite/c3ref/libversion) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_libversion_number](https://www.sqlite.org/c3ref/libversion.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\log`](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_fa80c4e4839a61cb)

  Интерфейс регистрации ошибок

  **Форма вызова `sqlite3_log`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Error Logging Interface

  The `sqlite3_log()` interface writes a message into the error log established by the `SQLITE_CONFIG_LOG` option to `sqlite3_config()`. If logging is enabled, the zFormat string and subsequent arguments are used with `sqlite3_snprintf()` to generate the final output string.

  The sqlite3_log() interface is intended for use by extensions such as virtual tables, collating functions, and SQL functions. While there is nothing to prevent an application from calling sqlite3_log(), doing so is considered bad form.

  The zFormat string must not be NULL.

  To avoid deadlocks and other threading problems, the sqlite3_log() routine will not use dynamically allocated memory. The log message is stored in a fixed-length buffer on the stack. If the log message is longer than a few hundred characters, it will be truncated to the length of the buffer.

  </details>

  **Реализация C:** [sqlite3.c:34349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34349)

  Источник: [sqlite3.h:10020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-10020) · [Описание LMX: base_sqlite3.lmx:213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_sqlite3.lmx&lang=ru#line-213) · [sqlite3.h:10041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-10041) · [Описание LMX: base_sqlite3.lmx:213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_sqlite3.lmx&lang=ru#line-213)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_fa80c4e4839a61cb).

  **По теме:** [DevDocs: sqlite3_log](https://devdocs.io/sqlite/c3ref/log) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_log](https://www.sqlite.org/c3ref/log.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\msize`](../../docs/core_catalog/bindings/db.lm2#L28992)

  **Форма вызова [`sqlite3_msize`](../../docs/core_catalog/bindings/db.lm2#L28992):**

  ```lm2
  db\sql\sqlite3\msize(input_arg1)
  ```

  <a id="worked-capi_e6a958b8348191a0"></a>
  **Пример на LMX · `sqlite3_msize`**

  Соберём входные данные для `msize` в одном описании метода.

  ```lm2
  ReadMsize:
      @: arg1
      return: db\sql\sqlite3\sqlite3_uint64
      run:
          return: db\sql\sqlite3\msize(arg1)
  ```

  При вызове `run` получим значение типа `sqlite3_uint64`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [sqlite3.c:32208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-32208)

  Источник: [sqlite3.h:3339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-3339) · [Адаптер LMX: db.lm2:28987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28987) · [sqlite3.c:32208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-32208)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_e6a958b8348191a0).

  **По теме:** [DevDocs: sqlite3_msize](https://devdocs.io/sqlite/c3ref/free) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_msize](https://www.sqlite.org/c3ref/free.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\os_end`](../../docs/core_catalog/bindings/db.lm2#L28930)

  * Завершение работы интерфейса операционной системы. * * Некоторым операционным системам может потребоваться выполнить некоторую очистку в этой процедуре, * чтобы освободить динамически выделенные object. Но не в юниксе. * Эта процедура неактивна для unix.

  **Форма вызова [`sqlite3_os_end`](../../docs/core_catalog/bindings/db.lm2#L28930):**

  ```lm2
  db\sql\sqlite3\os_end()
  ```

  **Реализация C — варианты исходников:** [sqlite3.c:40642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-40642) · [sqlite3.c:49235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-49235) · [sqlite3.c:54609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-54609)

  Источник: [sqlite3.c:49228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-49228) · [sqlite3.h:1692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-1692) · [Адаптер LMX: db.lm2:28892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28892)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_ce974760397ae970).

  **По теме:** [DevDocs: sqlite3_os_end](https://devdocs.io/sqlite/c3ref/initialize) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_os_end](https://www.sqlite.org/c3ref/initialize.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\os_init`](../../docs/core_catalog/bindings/db.lm2#L28935)

  **Форма вызова [`sqlite3_os_init`](../../docs/core_catalog/bindings/db.lm2#L28935):**

  ```lm2
  db\sql\sqlite3\os_init()
  ```

  **Реализация C — варианты исходников:** [sqlite3.c:40639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-40639) · [sqlite3.c:49105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-49105) · [sqlite3.c:54482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-54482)

  Источник: [sqlite3.h:1691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-1691) · [Адаптер LMX: db.lm2:28892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28892)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_d87f4e49e3926c30).

  **По теме:** [DevDocs: sqlite3_os_init](https://devdocs.io/sqlite/c3ref/initialize) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_os_init](https://www.sqlite.org/c3ref/initialize.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\preupdate_count`](../../docs/core_catalog/bindings/db.lm2#L29157)

  * Эта function вызывается из callback перед обновлением, чтобы получить * количество столбцов в обновляемой, удаляемой или вставляемой строке.

  **Форма вызова [`sqlite3_preupdate_count`](../../docs/core_catalog/bindings/db.lm2#L29157):**

  ```lm2
  db\sql\sqlite3\preupdate_count(input_arg1)
  ```

  **Реализация C:** [sqlite3.c:95667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95667)

  Источник: [sqlite3.c:95663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95663) · [sqlite3.h:11001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-11001) · [Адаптер LMX: db.lm2:29079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29079)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_506c032abb7f761c).

  **По теме:** [DevDocs: sqlite3_preupdate_count](https://devdocs.io/sqlite/c3ref/preupdate_blobwrite) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_preupdate_count](https://www.sqlite.org/c3ref/preupdate_blobwrite.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\preupdate_depth`](../../docs/core_catalog/bindings/db.lm2#L29167)

  * Эта function предназначена для вызова только из callback * перед обновлением. Он возвращает ноль, если изменение, вызвавшее callback, было * выполнено немедленно оператором пользователя SQL. Или, если изменение было сделано * программой-триггером, оно возвращает количество программ-триггеров, * находящихся в настоящее время в stack (1 для триггера верхнего уровня, 2 для триггера, запущенного * триггером верхнего уровня и т. д.). * * Для целей предыдущего абзаца триггером считается внешний ключ CASCADE, SET NULL * or SET DEFAULT action.

  **Форма вызова [`sqlite3_preupdate_depth`](../../docs/core_catalog/bindings/db.lm2#L29167):**

  ```lm2
  db\sql\sqlite3\preupdate_depth(input_arg1)
  ```

  **Реализация C:** [sqlite3.c:95690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95690)

  Источник: [sqlite3.c:95679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95679) · [sqlite3.h:11002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-11002) · [Адаптер LMX: db.lm2:29079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29079)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_f6fce9a960dab316).

  **По теме:** [DevDocs: sqlite3_preupdate_depth](https://devdocs.io/sqlite/c3ref/preupdate_blobwrite) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_preupdate_depth](https://www.sqlite.org/c3ref/preupdate_blobwrite.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\preupdate_new`](../../docs/core_catalog/bindings/db.lm2#L27360)

  * Эта function вызывается из callback перед обновлением для получения * field строки, которая в данный момент обновляется или вставляется.

  **Форма вызова [`sqlite3_preupdate_new`](../../docs/core_catalog/bindings/db.lm2#L27360):**

  ```lm2
  db\sql\sqlite3\preupdate_new(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [sqlite3.c:95722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95722)

  Источник: [sqlite3.c:95718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95718) · [sqlite3.h:11003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-11003) · [Адаптер LMX: db.lm2:27347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27347)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_82bcf2d104be1615).

  **По теме:** [DevDocs: sqlite3_preupdate_new](https://devdocs.io/sqlite/c3ref/preupdate_blobwrite) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_preupdate_new](https://www.sqlite.org/c3ref/preupdate_blobwrite.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\preupdate_old`](../../docs/core_catalog/bindings/db.lm2#L27371)

  * Эта function вызывается из callback перед обновлением для получения * field строки, которая в данный момент обновляется или удаляется.

  **Форма вызова [`sqlite3_preupdate_old`](../../docs/core_catalog/bindings/db.lm2#L27371):**

  ```lm2
  db\sql\sqlite3\preupdate_old(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [sqlite3.c:95562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95562)

  Источник: [sqlite3.c:95558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95558) · [sqlite3.h:11000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-11000) · [Адаптер LMX: db.lm2:27347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27347)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_5732b4aad6daf597).

  **По теме:** [DevDocs: sqlite3_preupdate_old](https://devdocs.io/sqlite/c3ref/preupdate_blobwrite) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_preupdate_old](https://www.sqlite.org/c3ref/preupdate_blobwrite.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\randomness`](../../docs/core_catalog/bindings/db.lm2#L25315)

  Генератор псевдослучайных чисел

  **Форма вызова [`sqlite3_randomness`](../../docs/core_catalog/bindings/db.lm2#L25315):**

  ```lm2
  db\sql\sqlite3\randomness(input_N input_P)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Pseudo-Random Number Generator

  SQLite contains a high-quality pseudo-random number generator (PRNG) used to select random ROWIDs (`ROWID`) when inserting new records into a table that already uses the largest possible ROWID. The PRNG is also used for the built-in random() and randomblob() SQL functions. This interface allows applications to access the same PRNG for other purposes.

  A call to this routine stores N bytes of randomness into buffer P. The P parameter can be a NULL pointer.

  If this routine has not been previously called or if the previous call had N less than one or a NULL pointer for P, then the PRNG is seeded using randomness obtained from the xRandomness method of the default `sqlite3_vfs` object. If the previous call to this routine had an N of 1 or more and a non-NULL P then the pseudo-randomness is generated internally and without recourse to the `sqlite3_vfs` xRandomness method.

  Return N random bytes.

  </details>

  **Реализация C:** [sqlite3.c:35861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-35861)

  Источник: [sqlite3.c:35858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-35858) · [sqlite3.h:3367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-3367) · [Адаптер LMX: db.lm2:25305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25305)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_94e8ae985ba712ca).

  **По теме:** [DevDocs: sqlite3_randomness](https://devdocs.io/sqlite/c3ref/randomness) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_randomness](https://www.sqlite.org/c3ref/randomness.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\shutdown`](../../docs/core_catalog/bindings/db.lm2#L28944)

  * Отменить эффекты sqlite3_initialize(). Не следует вызывать, * если имеются незавершенные соединения с базой данных или выделение memory, или * пока какая-либо часть SQLite используется в любом thread. Эта процедура * не является потокобезопасной. Но безопасно вызывать эту процедуру *, когда SQLite уже выключен. Если SQLite уже закрыт * при вызове этой подпрограммы, то эта подпрограмма является безвредной и неактивной.

  **Форма вызова [`sqlite3_shutdown`](../../docs/core_catalog/bindings/db.lm2#L28944):**

  ```lm2
  db\sql\sqlite3\shutdown()
  ```

  **Реализация C:** [sqlite3.c:188740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-188740)

  Источник: [sqlite3.c:188732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-188732) · [sqlite3.h:1690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-1690) · [Адаптер LMX: db.lm2:28892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28892)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a241bc744d048a90).

  **По теме:** [DevDocs: sqlite3_shutdown](https://devdocs.io/sqlite/c3ref/initialize) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_shutdown](https://www.sqlite.org/c3ref/initialize.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sourceid`](../../docs/core_catalog/bindings/db.lm2#L28889)

  Вернуть идентификатор источника для этой библиотеки

  **Форма вызова [`sqlite3_sourceid`](../../docs/core_catalog/bindings/db.lm2#L28889):**

  ```lm2
  db\sql\sqlite3\sourceid()
  ```

  **Реализация C:** [sqlite3.c:271129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-271129)

  Источник: [sqlite3.c:271128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-271128) · [sqlite3.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-190) · [Адаптер LMX: db.lm2:28876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28876)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_d1f41cb0d76adb67).

  **По теме:** [DevDocs: sqlite3_sourceid](https://devdocs.io/sqlite/c3ref/libversion) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_sourceid](https://www.sqlite.org/c3ref/libversion.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\system_errno`](../../docs/core_catalog/bindings/db.lm2#L29176)

  код системной ошибки низкого уровня

  **Форма вызова [`sqlite3_system_errno`](../../docs/core_catalog/bindings/db.lm2#L29176):**

  ```lm2
  db\sql\sqlite3\system_errno(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Low-level system error code

  Attempt to return the underlying operating system error code or error number that caused the most recent I/O error or failure to open a file. The return value is OS-dependent. For example, on unix systems, after `sqlite3_open_v2()` returns `SQLITE_CANTOPEN`, this interface could be called to get back the underlying "errno" that caused the problem, such as ENOSPC, EAUTH, EISDIR, and so forth.

  </details>

  **Реализация C:** [sqlite3.c:191235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-191235)

  Источник: [sqlite3.h:11007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-11007) · [Адаптер LMX: db.lm2:29079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29079) · [sqlite3.h:11018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-11018) · [Адаптер LMX: db.lm2:29079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29079)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_be40c48c9e581b5c).

  **По теме:** [DevDocs: sqlite3_system_errno](https://devdocs.io/sqlite/c3ref/system_errno) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_system_errno](https://www.sqlite.org/c3ref/system_errno.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\test_control`](../../docs/core_catalog/bindings/help/base_sqlite3.md#method-capi_3621e8f42a778bb4)

  Интерфейс тестирования

  **Форма вызова `sqlite3_test_control`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Testing Interface

  The sqlite3_test_control() interface is used to read out internal state of SQLite and to inject faults into SQLite for testing purposes. The first parameter is an operation code that determines the number, meaning, and operation of all subsequent parameters.

  This interface is not for use by applications. It exists solely for verifying the correct operation of the SQLite library. Depending on how the SQLite library is compiled, this interface might not exist.

  The details of the operation codes, their meanings, the parameters they take, and what they do are all subject to change without notice. Unlike most of the SQLite API, this function is not guaranteed to operate consistently from one release to the next.

  </details>

  **Реализация C:** [sqlite3.c:192628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192628)

  Источник: [sqlite3.h:8711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8711) · [Описание LMX: base_sqlite3.lmx:331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_sqlite3.lmx&lang=ru#line-331) · [sqlite3.h:8728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-8728) · [Описание LMX: base_sqlite3.lmx:331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_sqlite3.lmx&lang=ru#line-331)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3621e8f42a778bb4).

  **По теме:** [DevDocs: sqlite3_test_control](https://devdocs.io/sqlite/c3ref/test_control) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_test_control](https://www.sqlite.org/c3ref/test_control.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\thread_cleanup`](../../docs/core_catalog/bindings/db.lm2#L28982)

  * Это удобная процедура, которая гарантирует, что все данные, * специфичные для этого thread, будут освобождены. * * SQLite больше не использует данные, специфичные для thread, поэтому эта процедура теперь * неактивна. Он сохранен для исторической совместимости.

  **Форма вызова [`sqlite3_thread_cleanup`](../../docs/core_catalog/bindings/db.lm2#L28982):**

  ```lm2
  db\sql\sqlite3\thread_cleanup()
  ```

  **Реализация C:** [sqlite3.c:192423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192423)

  Источник: [sqlite3.c:192416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192416) · [sqlite3.h:6056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6056) · [Адаптер LMX: db.lm2:28968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28968)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_7e5d7b46288fb594).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\threadsafe`](../../docs/core_catalog/bindings/db.lm2#L28953)

  проверка, является ли библиотека thread-safe

  **Форма вызова [`sqlite3_threadsafe`](../../docs/core_catalog/bindings/db.lm2#L28953):**

  ```lm2
  db\sql\sqlite3\threadsafe()
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Test To See If The Library Is Threadsafe

  The sqlite3_threadsafe() function returns zero if and only if SQLite was compiled with mutexing code omitted due to the `SQLITE_THREADSAFE` compile-time option being set to 0.

  SQLite can be compiled with or without mutexes. When the `SQLITE_THREADSAFE` C preprocessor macro is 1 or 2, mutexes are enabled and SQLite is threadsafe. When the `SQLITE_THREADSAFE` macro is 0, the mutexes are omitted. Without the mutexes, it is not safe to use SQLite concurrently from more than one thread.

  Enabling mutexes incurs a measurable performance penalty. So if speed is of utmost importance, it makes sense to disable the mutexes. But for maximum safety, mutexes should be enabled. The default behavior is for mutexes to be enabled.

  This interface can be used by an application to make sure that the version of SQLite that it is linking against was compiled with the desired setting of the `SQLITE_THREADSAFE` macro.

  This interface only reports on the compile-time mutex setting of the `SQLITE_THREADSAFE` flag. If SQLite is compiled with SQLITE_THREADSAFE=1 or =2 then mutexes are enabled by default but can be fully or partially disabled using a call to `sqlite3_config()` with the verbs `SQLITE_CONFIG_SINGLETHREAD`, `SQLITE_CONFIG_MULTITHREAD`, or `SQLITE_CONFIG_SERIALIZED`. The return value of the sqlite3_threadsafe() function shows only the compile-time setting of thread safety, not any run-time changes to that setting made by sqlite3_config(). In other words, the return value from sqlite3_threadsafe() is unchanged by calls to sqlite3_config().

  See the threading mode documentation for additional information.

  IMPLEMENTATION-OF: R-20790-14025 The sqlite3_threadsafe() function returns
  * zero if and only if SQLite was compiled with mutexing code omitted due to
  * the SQLITE_THREADSAFE compile-time option being set to 0.

  </details>

  **Реализация C:** [sqlite3.c:188468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-188468)

  Источник: [sqlite3.c:188464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-188464) · [sqlite3.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-223) · [Адаптер LMX: db.lm2:28892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28892)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a59156859c2773f6).

  **По теме:** [DevDocs: sqlite3_threadsafe](https://devdocs.io/sqlite/c3ref/threadsafe) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_threadsafe](https://www.sqlite.org/c3ref/threadsafe.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

<a id="example-capi_606884d65faa1050"></a>
#### Пример на LMX · `sqlite3_libversion_number`

Для приложения требуется SQLite 3.54.0 или новее. В числовой записи версии каждому младшему полю отведено три цифры.

```lm2
HasSqlite354:
    return: int
    run:
        int: version := db\sql\sqlite3\libversion_number()
        return: version >= 3054000
```

Версия 3.54.1 даёт 3054001. Она проходит проверку по нижней границе 3054000.

[`sqlite3_libversion_number`](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_606884d65faa1050) · [Исходные данные](../../docs/core_catalog/bindings/base_sqlite3.help.lm2#L49) · [Проверка вызова](../../docs/core_catalog/bindings/base_sqlite3.help.lm2#L62)

**Практические примеры**

- [Сумма заказа через параметры SQL](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#scenario-data_sqlite_bound_total)
- [Отменить изменение в транзакции](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#scenario-data_sqlite_rollback)
- [Сделать независимую копию базы](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#scenario-data_sqlite_snapshot)
