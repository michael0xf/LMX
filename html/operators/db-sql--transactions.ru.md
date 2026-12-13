# Транзакции и сохранение

Транзакции и сохранение — библиотеки Apache APR-util, libpq и SQLite.

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\sql`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SQLite | [Справка](../../docs/core_catalog/bindings/base_sqlite3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L24346) | Встраиваемые SQL-базы, подготовленные запросы, транзакции и расширения. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L20985) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libpq | [Справка](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L21623) | Подключение к PostgreSQL, выполнение SQL-запросов и чтение результатов. |

<a id="purpose-transactions"></a>
## Транзакции и сохранение

Транзакционные интерфейсы управляют фиксацией и откатом. Резервное копирование, snapshots, сериализация и WAL относятся к сохранению состояния базы и имеют собственные этапы начала, работы и завершения.

### Состояние транзакции и обработчики

| Аргументы | Назначение и использование |
| --- | --- |
| `conn`, `handle` | Открытое соединение с базой данных, в котором выполняется операция. |
| `driver`, `pool` | Driver выбирает реализацию SQL-доступа APR; pool задаёт время жизни создаваемых объектов APR. |
| `trans`, `arg1`, `arg2`, `arg3`, `mode` | Транзакция APR и режим её выполнения. В sqlite3_commit_hook/rollback_hook arg1 — соединение, arg2 — callback, arg3 — его пользовательское состояние. |

- [`db\sql\PQtransactionStatus`](../../docs/core_catalog/bindings/db.lm2#L23827)

  **Форма вызова [`PQtransactionStatus`](../../docs/core_catalog/bindings/db.lm2#L23827):**

  ```lm2
  db\sql\postgresql_libpq\PQtransactionStatus(input_conn)
  ```

  **Реализация C:** [fe-connect.c:7589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7589)

  Источник: [libpq-fe.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-408) · [Адаптер LMX: db.lm2:23822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23822)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_aaca8b2eac1f832c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQtransactionStatus](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\dbd_transaction_end`](../../docs/core_catalog/bindings/db.lm2#L21542)

  apr_dbd_transaction_end: завершить транзакцию (фиксация в случае успеха, откат в случае ошибки). Может быть, нет операции.

  **Результат:** 0 для кода успеха или ошибки.

  **Форма вызова [`apr_dbd_transaction_end`](../../docs/core_catalog/bindings/db.lm2#L21542):**

  ```lm2
  db\sql\apr_util\dbd_transaction_end(input_driver input_pool input_trans)
  ```

  **Реализация C:** [apr_dbd.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-255)

  Источник: [apr_dbd.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-226) · [Адаптер LMX: db.lm2:21531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21531) · [apr_dbd.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-235) · [Адаптер LMX: db.lm2:21531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21531)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_7db1e1860bf07ebe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_transaction_mode_get`](../../docs/core_catalog/bindings/db.lm2#L21240)

  apr_dbd_transaction_mode_get: получить режим транзакции

  **Результат:** способ транзакции

  **Форма вызова [`apr_dbd_transaction_mode_get`](../../docs/core_catalog/bindings/db.lm2#L21240):**

  ```lm2
  db\sql\apr_util\dbd_transaction_mode_get(input_driver input_trans)
  ```

  <a id="worked-capi_0de1514c4ba9fff3"></a>
  **Пример на LMX · `apr_dbd_transaction_mode_get`**

  Сверим ответ `dbd_transaction_mode_get` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := db\sql\apr_util\dbd_transaction_mode_get(driver trans)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [apr_dbd.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-263)

  Источник: [apr_dbd.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-243) · [Адаптер LMX: db.lm2:21231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21231) · [apr_dbd.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-249) · [Адаптер LMX: db.lm2:21231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21231)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_0de1514c4ba9fff3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_transaction_mode_set`](../../docs/core_catalog/bindings/db.lm2#L21256)

  apr_dbd_transaction_mode_set: установить режим транзакции

  **Результат:** режим транзакции, действующий после звонка

  **Форма вызова [`apr_dbd_transaction_mode_set`](../../docs/core_catalog/bindings/db.lm2#L21256):**

  ```lm2
  db\sql\apr_util\dbd_transaction_mode_set(input_driver input_trans input_mode)
  ```

  **Реализация C:** [apr_dbd.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-269)

  Источник: [apr_dbd.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-252) · [Адаптер LMX: db.lm2:21245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21245) · [apr_dbd.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-259) · [Адаптер LMX: db.lm2:21245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21245)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_3f9f461b6f2e2de6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_transaction_start`](../../docs/core_catalog/bindings/db.lm2#L21453)

  apr_dbd_transaction_start: начать транзакцию. Может быть, нет операции.

  **Результат:** 0 для кода успеха или ошибки.

  **Форма вызова [`apr_dbd_transaction_start`](../../docs/core_catalog/bindings/db.lm2#L21453):**

  ```lm2
  db\sql\apr_util\dbd_transaction_start(input_driver input_pool input_handle input_trans)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что режимы транзакций, устанавливаемые вызовом apr_dbd_transaction_mode_set(), будут влиять на все вызовы запроса/выбора в транзакции. По умолчанию любая ошибка в запросе/выборе во время транзакции приведет к тому, что транзакция унаследует error code, и любые дальнейшие вызовы запроса/выбора немедленно завершатся ошибкой. Переведите транзакцию в режим «игнорировать ошибки " mode to avoid that. Use "rollback», чтобы выполнить явный откат.

  </details>

  **Реализация C:** [apr_dbd.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-242)

  Источник: [apr_dbd.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-207) · [Адаптер LMX: db.lm2:21440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21440) · [apr_dbd.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=ru#line-221) · [Адаптер LMX: db.lm2:21440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-21440)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_737c2c23dc136946).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\commit_hook`](../../docs/core_catalog/bindings/db.lm2#L27199)

  callback уведомлений о фиксации и откате

  **Форма вызова [`sqlite3_commit_hook`](../../docs/core_catalog/bindings/db.lm2#L27199):**

  ```lm2
  db\sql\sqlite3\commit_hook(input_arg1 input_arg2 input_arg3)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Commit And Rollback Notification Callbacks

  The sqlite3_commit_hook() interface registers a callback function to be invoked whenever a transaction is committed (`COMMIT`). Any callback set by a previous call to sqlite3_commit_hook() for the same database connection is overridden. The sqlite3_rollback_hook() interface registers a callback function to be invoked whenever a transaction is rolled back (`ROLLBACK`). Any callback set by a previous call to sqlite3_rollback_hook() for the same database connection is overridden. The pArg argument is passed through to the callback. If the callback on a commit hook function returns non-zero, then the commit is converted into a rollback.

  The sqlite3_commit_hook(D,C,P) and sqlite3_rollback_hook(D,C,P) functions return the P argument from the previous call of the same function on the same database connection D, or NULL for the first call for each function on D.

  The commit and rollback hook callbacks are not reentrant. The callback implementation must not do anything that will modify the database connection that invoked the callback. Any actions to modify the database connection must be deferred until after the completion of the `sqlite3_step()` call that triggered the commit or rollback hook in the first place. Note that running any other SQL statements, including SELECT statements, or merely calling `sqlite3_prepare_v2()` and `sqlite3_step()` will modify the database connections for the meaning of "modify" in this paragraph.

  Registering a NULL function disables the callback.

  When the commit hook callback routine returns zero, the COMMIT operation is allowed to continue normally. If the commit hook returns non-zero, then the COMMIT is converted into a ROLLBACK. The rollback hook is invoked on a rollback that results from a commit hook returning non-zero, just as it would be with any other rollback.

  For the purposes of this API, a transaction is said to have been rolled back if an explicit "ROLLBACK" statement is executed, or an error or constraint causes an implicit rollback to occur. The rollback callback is not invoked if a transaction is automatically rolled back because the database connection is closed.

  See also the `sqlite3_update_hook()` interface.

  </details>

  **Реализация C:** [sqlite3.c:190723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190723)

  Источник: [sqlite3.h:7164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-7164) · [Адаптер LMX: db.lm2:27186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27186) · [sqlite3.h:7211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-7211) · [Адаптер LMX: db.lm2:27186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27186)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_18b9c5930973fb5a).

  **По теме:** [DevDocs: sqlite3_commit_hook](https://devdocs.io/sqlite/c3ref/commit_hook) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_commit_hook](https://www.sqlite.org/c3ref/commit_hook.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\get_autocommit`](../../docs/core_catalog/bindings/db.lm2#L28590)

  проверка режима автоматической фиксации

  **Форма вызова [`sqlite3_get_autocommit`](../../docs/core_catalog/bindings/db.lm2#L28590):**

  ```lm2
  db\sql\sqlite3\get_autocommit(input_arg1)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Test For Auto-Commit Mode

  The sqlite3_get_autocommit() interface returns non-zero or zero if the given database connection is or is not in autocommit mode, respectively. Autocommit mode is on by default. Autocommit mode is disabled by a BEGIN statement. Autocommit mode is re-enabled by a COMMIT or ROLLBACK.

  If certain kinds of errors occur on a statement within a multi-statement transaction (errors including `SQLITE_FULL`, `SQLITE_IOERR`, `SQLITE_NOMEM`, `SQLITE_BUSY`, and `SQLITE_INTERRUPT`) then the transaction might be rolled back automatically. The only way to find out whether SQLite automatically rolled back the transaction after an error is to use this function.

  If another thread changes the autocommit status of the database connection while this routine is running, then the return value is undefined.

  Test to see whether or not the database connection is in autocommit
  * mode.  Return TRUE if it is and FALSE if not.  Autocommit mode is on
  * by default.  Autocommit is disabled by a BEGIN statement and reenabled
  * by the next COMMIT or ROLLBACK.

  </details>

  **Реализация C:** [sqlite3.c:192354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192354)

  Источник: [sqlite3.c:192348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192348) · [sqlite3.h:6996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-6996) · [Адаптер LMX: db.lm2:28534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28534)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_1c39635259c472c1).

  **По теме:** [DevDocs: sqlite3_get_autocommit](https://devdocs.io/sqlite/c3ref/get_autocommit) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_get_autocommit](https://www.sqlite.org/c3ref/get_autocommit.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

  <a id="scenario-data_sqlite_rollback"></a>
  **Отменить изменение в транзакции**

  Внесём на счёт 50, начнём транзакцию и спишем 20. Затем отменим транзакцию: это позволяет проверить, что временное изменение не стало окончательным.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/db.lm2"
  include: "../bindings/extensions/sqlite3.lm2"

  SqliteRollback:
      return: int
      run:
          []char: databasePath := ":memory:\0"
          []char: createAccountSql := "CREATE TABLE account(balance INT); INSERT INTO account VALUES(50)\0"
          []char: withdrawSql := "BEGIN; UPDATE account SET balance=balance-20\0"
          []char: rollbackSql := "ROLLBACK\0"
          []char: readBalanceSql := "SELECT balance FROM account\0"
          @db\sql\sqlite3\sqlite3: connection := 0
          @db\sql\sqlite3\sqlite3_stmt: query := 0
          Standard\assert(db\sql\open(@databasePath[0], @connection) = SqliteNative\SQLITE_OK())
          Standard\assert(db\sql\exec(connection, @createAccountSql[0], 0, 0, 0) = SqliteNative\SQLITE_OK())
          Standard\assert(db\sql\exec(connection, @withdrawSql[0], 0, 0, 0) = SqliteNative\SQLITE_OK())
          Standard\assert(db\sql\get_autocommit(connection) = 0)
          Standard\assert(db\sql\exec(connection, @rollbackSql[0], 0, 0, 0) = SqliteNative\SQLITE_OK())
          Standard\assert(db\sql\get_autocommit(connection) != 0)
          Standard\assert(db\sql\prepare_v2(connection, @readBalanceSql[0], -1, @query, 0) = SqliteNative\SQLITE_OK())
          Standard\assert(db\sql\step(query) = SqliteNative\SQLITE_ROW())
          int: balance := db\sql\column_int(query, 0)
          Standard\assert(balance = 50)
          Standard\assert(db\sql\step(query) = SqliteNative\SQLITE_DONE())
          Standard\assert(db\sql\finalize(query) = SqliteNative\SQLITE_OK())
          Standard\assert(db\sql\close(connection) = SqliteNative\SQLITE_OK())
          Standard\assert(balance = 50)
          Standard\puts("balance after rollback: 50")
          return: 0
  ```

  После ROLLBACK остаток снова равен 50, а соединение вернулось в режим автоматического завершения запросов. Метод SqliteRollback\run() печатает balance after rollback: 50.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_sqlite_rollback.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_sqlite_rollback.lm3&lang=ru&ref=main#line-1)

- [`db\sql\rollback_hook`](../../docs/core_catalog/bindings/db.lm2#L27265)

  **Форма вызова [`sqlite3_rollback_hook`](../../docs/core_catalog/bindings/db.lm2#L27265):**

  ```lm2
  db\sql\sqlite3\rollback_hook(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [sqlite3.c:190773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190773)

  Источник: [sqlite3.h:7212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-7212) · [Адаптер LMX: db.lm2:27256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27256) · [sqlite3.c:190774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190774)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_8541dc0d6cda2251).

  **По теме:** [DevDocs: sqlite3_rollback_hook](https://devdocs.io/sqlite/c3ref/commit_hook) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_rollback_hook](https://www.sqlite.org/c3ref/commit_hook.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

### Резервное копирование

| Аргументы | Назначение и использование |
| --- | --- |
| `p`, `pDest`, `zDestName`, `pSource`, `zSourceName`, `nPage` | Соединения и имена баз назначения/источника. p — объект backup, nPage — число страниц для одного шага; отрицательное значение просит перенести все оставшиеся страницы. |

- [`db\sql\backup_finish`](../../docs/core_catalog/bindings/db.lm2#L28755)

  * Освободите все ресурсы, связанные с handle sqlite3_backup*.

  **Форма вызова [`sqlite3_backup_finish`](../../docs/core_catalog/bindings/db.lm2#L28755):**

  ```lm2
  db\sql\sqlite3\backup_finish(input_p)
  ```

  **Реализация C:** [sqlite3.c:84986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-84986)

  Источник: [sqlite3.c:84983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-84983) · [sqlite3.h:9843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-9843) · [Адаптер LMX: db.lm2:28749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28749)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_848f9f2442847981).

  **По теме:** [DevDocs: sqlite3_backup_finish](https://devdocs.io/sqlite/c3ref/backup_finish) · [Википедия: Резервное копирование](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B7%D0%B5%D1%80%D0%B2%D0%BD%D0%BE%D0%B5_%D0%BA%D0%BE%D0%BF%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_backup_finish](https://www.sqlite.org/c3ref/backup_finish.html#sqlite3backupfinish) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\backup_init`](../../docs/core_catalog/bindings/db.lm2#L25927)

  онлайн-резервное копирование API.

  **Форма вызова [`sqlite3_backup_init`](../../docs/core_catalog/bindings/db.lm2#L25927):**

  ```lm2
  db\sql\sqlite3\backup_init(input_pDest input_zDestName input_pSource input_zSourceName)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Online Backup API.

  The backup API copies the content of one database into another. It is useful either for creating backups of databases or for copying in-memory databases to or from persistent files.

  See Also: Using the SQLite Online Backup API

  SQLite holds a write transaction open on the destination database file for the duration of the backup operation. The source database is read-locked only while it is being read; it is not locked continuously for the entire backup operation. Thus, the backup may be performed on a live source database without preventing other database connections from reading or writing to the source database while the backup is underway.

  To perform a backup operation:

  -  sqlite3_backup_init() is called once to initialize the backup,
  -  sqlite3_backup_step() is called one or more times to transfer the data between the two databases, and finally
  -  sqlite3_backup_finish() is called to release all resources associated with the backup operation.

  There should be exactly one call to sqlite3_backup_finish() for each successful call to sqlite3_backup_init().

  sqlite3_backup_init()

  The D and N arguments to sqlite3_backup_init(D,N,S,M) are the database connection associated with the destination database and the database name, respectively. The database name is "main" for the main database, "temp" for the temporary database, or the name specified after the AS keyword in an ATTACH statement for an attached database. The S and M arguments passed to sqlite3_backup_init(D,N,S,M) identify the database connection and database name of the source database, respectively. The source and destination database connections (parameters S and D) must be different or else sqlite3_backup_init(D,N,S,M) will fail with an error.

  A call to sqlite3_backup_init() will fail, returning NULL, if there is already a read or read-write transaction open on the destination database.

  If an error occurs within sqlite3_backup_init(D,N,S,M), then NULL is returned and an error code and error message are stored in the destination database connection D. The error code and message for the failed call to sqlite3_backup_init() can be retrieved using the `sqlite3_errcode()`, `sqlite3_errmsg()`, and/or `sqlite3_errmsg16()` functions. A successful call to sqlite3_backup_init() returns a pointer to an `sqlite3_backup` object. The `sqlite3_backup` object may be used with the sqlite3_backup_step() and sqlite3_backup_finish() functions to perform the specified backup operation.

  sqlite3_backup_step()

  Function sqlite3_backup_step(B,N) will copy up to N pages between the source and destination databases specified by `sqlite3_backup` object B. If N is negative, all remaining source pages are copied. If sqlite3_backup_step(B,N) successfully copies N pages and there are still more pages to be copied, then the function returns `SQLITE_OK`.

  If sqlite3_backup_step(B,N) successfully finishes copying all pages from source to destination, then it returns `SQLITE_DONE`. If an error occurs while running sqlite3_backup_step(B,N), then an error code is returned. As well as `SQLITE_OK` and `SQLITE_DONE`, a call to sqlite3_backup_step() may return `SQLITE_READONLY`, `SQLITE_NOMEM`, `SQLITE_BUSY`, `SQLITE_LOCKED`, or an SQLITE_IOERR_XXX (`SQLITE_IOERR_ACCESS`) extended error code.

  The sqlite3_backup_step() might return `SQLITE_READONLY` if

  -  the destination database was opened read-only, or
  -  the destination database is using write-ahead-log journaling and the destination and source page sizes differ, or
  -  the destination database is an in-memory database and the destination and source page sizes differ.

  If sqlite3_backup_step() cannot obtain a required file-system lock, then the busy-handler function (`sqlite3_busy_handler`) is invoked (if one is specified). If the busy-handler returns non-zero before the lock is available, then `SQLITE_BUSY` is returned to the caller. In this case the call to sqlite3_backup_step() can be retried later.

  If the source database connection is being used to write to the source database when sqlite3_backup_step() is called, then `SQLITE_LOCKED` is returned immediately. Again, in this case the call to sqlite3_backup_step() can be retried later on. If SQLITE_IOERR_XXX (`SQLITE_IOERR_ACCESS`), `SQLITE_NOMEM`, or `SQLITE_READONLY` is returned, then there is no point in retrying the call to sqlite3_backup_step().

  These errors are considered fatal. The application must accept that the backup operation has failed and pass the backup operation handle to the sqlite3_backup_finish() to release associated resources.

  The first call to sqlite3_backup_step() obtains an exclusive lock on the destination file. The exclusive lock is not released until either sqlite3_backup_finish() is called or the backup operation is complete and sqlite3_backup_step() returns `SQLITE_DONE`. Every call to sqlite3_backup_step() obtains a shared lock on the source database that lasts for the duration of the sqlite3_backup_step() call.

  Because the source database is not locked between calls to sqlite3_backup_step(), the source database may be modified mid-way through the backup process. If the source database is modified by an external process or via a database connection other than the one being used by the backup operation, then the backup will be automatically restarted by the next call to sqlite3_backup_step(). If the source database is modified by using the same database connection as is used by the backup operation, then the backup database is automatically updated at the same time.

  sqlite3_backup_finish()

  When sqlite3_backup_step() has returned `SQLITE_DONE`, or when the application wishes to abandon the backup operation, the application should destroy the `sqlite3_backup` by passing it to sqlite3_backup_finish(). The sqlite3_backup_finish() interfaces releases all resources associated with the `sqlite3_backup` object. If sqlite3_backup_step() has not yet returned `SQLITE_DONE`, then any active write-transaction on the destination database is rolled back. The `sqlite3_backup` object is invalid and may not be used following a call to sqlite3_backup_finish().

  The value returned by sqlite3_backup_finish is `SQLITE_OK` if no sqlite3_backup_step() errors occurred, regardless of whether or not sqlite3_backup_step() completed. If an out-of-memory condition or IO error occurred during any prior sqlite3_backup_step() call on the same `sqlite3_backup` object, then sqlite3_backup_finish() returns the corresponding error code.

  A return of `SQLITE_BUSY` or `SQLITE_LOCKED` from sqlite3_backup_step() is not a permanent error and does not affect the return value of sqlite3_backup_finish().

  sqlite3_backup_remaining() and sqlite3_backup_pagecount()

  The sqlite3_backup_remaining() routine returns the number of pages still to be backed up at the conclusion of the most recent sqlite3_backup_step(). The sqlite3_backup_pagecount() routine returns the total number of pages in the source database at the conclusion of the most recent sqlite3_backup_step(). The values returned by these functions are only updated by sqlite3_backup_step(). If the source database is modified in a way that changes the size of the source database or the number of pages remaining, those changes are not reflected in the output of sqlite3_backup_pagecount() and sqlite3_backup_remaining() until after the next sqlite3_backup_step().

  Concurrent Usage of Database Handles

  The source database connection may be used by the application for other purposes while a backup operation is underway or being initialized. If SQLite is compiled and configured to support threadsafe database connections, then the source database connection may be used concurrently from within other threads.

  However, the application must guarantee that the destination database connection is not passed to any other API (by any thread) after sqlite3_backup_init() is called and before the corresponding call to sqlite3_backup_finish(). SQLite does not currently check to see if the application incorrectly accesses the destination database connection and so no error code is reported, but the operations may malfunction nevertheless. Use of the destination database connection while a backup is in progress might also cause a mutex deadlock.

  If running in shared cache mode, the application must guarantee that the shared cache used by the destination database is not accessed while the backup is running. In practice this means that the application must guarantee that the disk file being backed up to is not accessed by any connection within the process, not just the specific connection that was passed to sqlite3_backup_init().

  The `sqlite3_backup` object itself is partially threadsafe. Multiple threads may safely make multiple concurrent calls to sqlite3_backup_step(). However, the sqlite3_backup_remaining() and sqlite3_backup_pagecount() APIs are not strictly speaking threadsafe. If they are invoked at the same time as another thread is invoking sqlite3_backup_step() it is possible that they return invalid values.

  Alternatives To Using The Backup API

  Other techniques for safely creating a consistent backup of an SQLite database include:

  -  The VACUUM INTO command.
  -  The `sqlite3_rsync` utility program.

  </details>

  **Реализация C:** [sqlite3.c:84529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-84529)

  Источник: [sqlite3.h:9640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-9640) · [Адаптер LMX: db.lm2:25912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25912) · [sqlite3.h:9836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-9836) · [Адаптер LMX: db.lm2:25912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25912)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_47dbd8a055218cee).

  **По теме:** [DevDocs: sqlite3_backup_init](https://devdocs.io/sqlite/c3ref/backup_finish) · [Википедия: Резервное копирование](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B7%D0%B5%D1%80%D0%B2%D0%BD%D0%BE%D0%B5_%D0%BA%D0%BE%D0%BF%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_backup_init](https://www.sqlite.org/c3ref/backup_finish.html#sqlite3backupinit) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\backup_pagecount`](../../docs/core_catalog/bindings/db.lm2#L28761)

  * Возвращает общее количество страниц в исходной базе данных на момент * самого последнего вызова sqlite3_backup_step().

  **Форма вызова [`sqlite3_backup_pagecount`](../../docs/core_catalog/bindings/db.lm2#L28761):**

  ```lm2
  db\sql\sqlite3\backup_pagecount(input_p)
  ```

  <a id="worked-capi_634eb57b6bb82d58"></a>
  **Пример на LMX · `sqlite3_backup_pagecount`**

  Сравним результат `backup_pagecount` с порогом 16, включая саму границу.

  ```lm2
  int: measured := db\sql\sqlite3\backup_pagecount(p)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [sqlite3.c:85056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-85056)

  Источник: [sqlite3.c:85052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-85052) · [sqlite3.h:9845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-9845) · [Адаптер LMX: db.lm2:28749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28749)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_634eb57b6bb82d58).

  **По теме:** [DevDocs: sqlite3_backup_pagecount](https://devdocs.io/sqlite/c3ref/backup_finish) · [Википедия: Резервное копирование](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B7%D0%B5%D1%80%D0%B2%D0%BD%D0%BE%D0%B5_%D0%BA%D0%BE%D0%BF%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_backup_pagecount](https://www.sqlite.org/c3ref/backup_finish.html#sqlite3backuppagecount) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\backup_remaining`](../../docs/core_catalog/bindings/db.lm2#L28767)

  * Возвращает количество страниц, подлежащих резервному копированию, на момент последнего * вызова sqlite3_backup_step().

  **Форма вызова [`sqlite3_backup_remaining`](../../docs/core_catalog/bindings/db.lm2#L28767):**

  ```lm2
  db\sql\sqlite3\backup_remaining(input_p)
  ```

  **Реализация C:** [sqlite3.c:85042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-85042)

  Источник: [sqlite3.c:85038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-85038) · [sqlite3.h:9844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-9844) · [Адаптер LMX: db.lm2:28749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28749)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_8e71cdc34bef7cba).

  **По теме:** [DevDocs: sqlite3_backup_remaining](https://devdocs.io/sqlite/c3ref/backup_finish) · [Википедия: Резервное копирование](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B7%D0%B5%D1%80%D0%B2%D0%BD%D0%BE%D0%B5_%D0%BA%D0%BE%D0%BF%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_backup_remaining](https://www.sqlite.org/c3ref/backup_finish.html#sqlite3backupremaining) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\backup_step`](../../docs/core_catalog/bindings/db.lm2#L24931)

  * Скопируйте страницы nPage из исходного b-дерева в место назначения.

  **Форма вызова [`sqlite3_backup_step`](../../docs/core_catalog/bindings/db.lm2#L24931):**

  ```lm2
  db\sql\sqlite3\backup_step(input_p input_nPage)
  ```

  **Реализация C:** [sqlite3.c:84713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-84713)

  Источник: [sqlite3.c:84710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-84710) · [sqlite3.h:9842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-9842) · [Адаптер LMX: db.lm2:24922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24922)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_2b921eceea567b06).

  **По теме:** [DevDocs: sqlite3_backup_step](https://devdocs.io/sqlite/c3ref/backup_finish) · [Википедия: Резервное копирование](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B7%D0%B5%D1%80%D0%B2%D0%BD%D0%BE%D0%B5_%D0%BA%D0%BE%D0%BF%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_backup_step](https://www.sqlite.org/c3ref/backup_finish.html#sqlite3backupstep) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

  <a id="scenario-data_sqlite_snapshot"></a>
  **Сделать независимую копию базы**

  Скопируем базу в другое соединение SQLite, также находящееся в памяти. После копирования изменим исходную запись: так можно увидеть, что резервная копия хранит прежнее состояние.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/db.lm2"
  include: "../bindings/extensions/sqlite3.lm2"

  SqliteSnapshot:
      return: int
      run:
          []char: databasePath := ":memory:\0"
          []char: seedCounterSql := "CREATE TABLE counter(value INT); INSERT INTO counter VALUES(7)\0"
          []char: mainSchema := "main\0"
          []char: changeCounterSql := "UPDATE counter SET value=99\0"
          []char: readCounterSql := "SELECT value FROM counter\0"
          @db\sql\sqlite3\sqlite3: original := 0
          @db\sql\sqlite3\sqlite3: snapshot := 0
          @db\sql\sqlite3\sqlite3_stmt: query := 0
          Standard\assert(db\sql\open(@databasePath[0], @original) = SqliteNative\SQLITE_OK())
          Standard\assert(db\sql\open(@databasePath[0], @snapshot) = SqliteNative\SQLITE_OK())
          Standard\assert(db\sql\exec(original, @seedCounterSql[0], 0, 0, 0) = SqliteNative\SQLITE_OK())
          @db\sql\sqlite3\sqlite3_backup: backup := db\sql\backup_init(snapshot, @mainSchema[0], original, @mainSchema[0])
          Standard\assert(backup != 0)
          Standard\assert(db\sql\backup_step(backup, -1) = SqliteNative\SQLITE_DONE())
          Standard\assert(db\sql\backup_finish(backup) = SqliteNative\SQLITE_OK())
          Standard\assert(db\sql\exec(original, @changeCounterSql[0], 0, 0, 0) = SqliteNative\SQLITE_OK())
          Standard\assert(db\sql\prepare_v2(snapshot, @readCounterSql[0], -1, @query, 0) = SqliteNative\SQLITE_OK())
          Standard\assert(db\sql\step(query) = SqliteNative\SQLITE_ROW())
          int: saved := db\sql\column_int(query, 0)
          Standard\assert(saved = 7)
          Standard\assert(db\sql\finalize(query) = SqliteNative\SQLITE_OK())
          Standard\assert(db\sql\close(snapshot) = SqliteNative\SQLITE_OK())
          Standard\assert(db\sql\close(original) = SqliteNative\SQLITE_OK())
          Standard\assert(saved = 7)
          Standard\puts("snapshot value: 7")
          return: 0
  ```

  В исходной базе значение становится 99, а запрос к копии возвращает 7. Завершаем объект копирования, освобождаем запрос и закрываем оба соединения.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_sqlite_snapshot.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_sqlite_snapshot.lm3&lang=ru&ref=main#line-1)

### Snapshots и сериализация

| Аргументы | Назначение и использование |
| --- | --- |
| `db` | Открытое соединение с базой данных, в котором выполняется операция. |
| `db`, `zSchema`, `zDb`, `ppSnapshot`, `pSnapshot`, `p1`, `p2`, `arg1` | Соединение и имя схемы, получаемый/открываемый snapshot либо два snapshots для сравнения. В sqlite3_snapshot_free arg1 — освобождаемый snapshot. |

- [`db\sql\snapshot_cmp`](../../docs/core_catalog/bindings/db.lm2#L29044)

  Сравните возраст двух handle моментальных снимков.

  **Форма вызова [`sqlite3_snapshot_cmp`](../../docs/core_catalog/bindings/db.lm2#L29044):**

  ```lm2
  db\sql\sqlite3\snapshot_cmp(input_p1 input_p2)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Compare the ages of two snapshot handles.

  The sqlite3_snapshot_cmp(P1, P2) interface is used to compare the ages of two valid snapshot handles.

  If the two snapshot handles are not associated with the same database file, the result of the comparison is undefined.

  Additionally, the result of the comparison is only valid if both of the snapshot handles were obtained by calling sqlite3_snapshot_get() since the last time the wal file was deleted. The wal file is deleted when the database is changed back to rollback mode or when the number of database clients drops to zero. If either snapshot handle was obtained before the wal file was last deleted, the value returned by this function is undefined.

  Otherwise, this API returns a negative value if P1 refers to an older snapshot than P2, zero if the two handles refer to the same database snapshot, and a positive value if P1 is a newer snapshot than P2.

  This interface is only available if SQLite is compiled with the `SQLITE_ENABLE_SNAPSHOT` option.

  Return a +ve value if snapshot p1 is newer than p2. A -ve value if
  * p1 is older than p2 and zero if p1 and p2 are the same snapshot.

  </details>

  **Реализация C:** [sqlite3.c:71531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-71531)

  Источник: [sqlite3.c:71527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-71527) · [sqlite3.h:11163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-11163) · [Адаптер LMX: db.lm2:29033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29033)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_cad4b378a2cf8565).

  **По теме:** [DevDocs: sqlite3_snapshot_cmp](https://devdocs.io/sqlite/c3ref/snapshot_cmp) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_snapshot_cmp](https://www.sqlite.org/c3ref/snapshot_cmp.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\snapshot_free`](../../docs/core_catalog/bindings/db.lm2#L29029)

  Уничтожить снимок

  **Форма вызова [`sqlite3_snapshot_free`](../../docs/core_catalog/bindings/db.lm2#L29029):**

  ```lm2
  db\sql\sqlite3\snapshot_free(input_arg1)
  ```

  <a id="worked-capi_36de700cd1d32470"></a>
  **Пример на LMX · `sqlite3_snapshot_free`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      db\sql\sqlite3\snapshot_free(inputSqlite3Snapshot1)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `snapshot_free`.

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Destroy a snapshot

  The sqlite3_snapshot_free(P) interface destroys `sqlite3_snapshot` P. The application must eventually free every `sqlite3_snapshot` object using this routine to avoid a memory leak.

  The `sqlite3_snapshot_free()` interface is only available when the `SQLITE_ENABLE_SNAPSHOT` compile-time option is used.

  Free a snapshot handle obtained from sqlite3_snapshot_get().

  </details>

  **Реализация C:** [sqlite3.c:193569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193569)

  Источник: [sqlite3.c:193566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193566) · [sqlite3.h:11150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-11150) · [Адаптер LMX: db.lm2:29022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29022)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_36de700cd1d32470).

  **По теме:** [DevDocs: sqlite3_snapshot_free](https://devdocs.io/sqlite/c3ref/snapshot_free) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_snapshot_free](https://www.sqlite.org/c3ref/snapshot_free.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\snapshot_get`](../../docs/core_catalog/bindings/db.lm2#L25907)

  Запись снимка базы данных

  **Форма вызова [`sqlite3_snapshot_get`](../../docs/core_catalog/bindings/db.lm2#L25907):**

  ```lm2
  db\sql\sqlite3\snapshot_get(input_db input_zSchema input_ppSnapshot)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Record A Database Snapshot

  The sqlite3_snapshot_get(D,S,P) interface attempts to make a new `sqlite3_snapshot` object that records the current state of schema S in database connection D. On success, the sqlite3_snapshot_get(D,S,P) interface writes a pointer to the newly created `sqlite3_snapshot` object into *P and returns SQLITE_OK. If there is not already a read-transaction open on schema S when this function is called, one is opened automatically.

  If a read-transaction is opened by this function, then it is guaranteed that the returned snapshot object may not be invalidated by a database writer or checkpointer until after the read-transaction is closed. This is not guaranteed if a read-transaction is already open when this function is called. In that case, any subsequent write or checkpoint operation on the database may invalidate the returned snapshot handle, even while the read-transaction remains open.

  The following must be true for this function to succeed. If any of the following statements are false when sqlite3_snapshot_get() is called, SQLITE_ERROR is returned. The final value of *P is undefined in this case.

  -  The database handle must not be in autocommit mode.

  -  Schema S of database connection D must be a WAL mode database.

  -  There must not be a write transaction open on schema S of database connection D.

  -  One or more transactions must have been written to the current wal file since it was created on disk (by any connection). This means that a snapshot cannot be taken on a wal mode database with no wal file immediately after it is first opened. At least one transaction must be written to it first.

  This function may also return SQLITE_NOMEM. If it is called with the database handle in autocommit mode but fails for some other reason, whether or not a read transaction is opened on schema S is undefined.

  The `sqlite3_snapshot` object returned from a successful call to `sqlite3_snapshot_get()` must be freed using `sqlite3_snapshot_free()` to avoid a memory leak.

  The `sqlite3_snapshot_get()` interface is only available when the `SQLITE_ENABLE_SNAPSHOT` compile-time option is used.

  Obtain a snapshot handle for the snapshot of database zDb currently
  * being read by handle db.

  </details>

  **Реализация C:** [sqlite3.c:193442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193442)

  Источник: [sqlite3.c:193438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193438) · [sqlite3.h:11044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-11044) · [Адаптер LMX: db.lm2:25893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25893)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_d304c51f744ac869).

  **По теме:** [DevDocs: sqlite3_snapshot_get](https://devdocs.io/sqlite/c3ref/snapshot_get) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_snapshot_get](https://www.sqlite.org/c3ref/snapshot_get.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\snapshot_open`](../../docs/core_catalog/bindings/db.lm2#L25965)

  Запуск транзакции чтения для исторического снимка

  **Форма вызова [`sqlite3_snapshot_open`](../../docs/core_catalog/bindings/db.lm2#L25965):**

  ```lm2
  db\sql\sqlite3\snapshot_open(input_db input_zSchema input_pSnapshot)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Start a read transaction on an historical snapshot

  The sqlite3_snapshot_open(D,S,P) interface either starts a new read transaction or upgrades an existing one for schema S of database connection D such that the read transaction refers to historical snapshot P, rather than the most recent change to the database. The `sqlite3_snapshot_open()` interface returns SQLITE_OK on success or an appropriate error code if it fails.

  In order to succeed, the database connection must not be in autocommit mode when sqlite3_snapshot_open(D,S,P) is called. If there is already a read transaction open on schema S, then the database handle must have no active statements (SELECT statements that have been passed to sqlite3_step() but not sqlite3_reset() or sqlite3_finalize()). SQLITE_ERROR is returned if either of these conditions is violated, or if schema S does not exist, or if the snapshot object is invalid.

  A call to sqlite3_snapshot_open() will fail to open if the specified snapshot has been overwritten by a checkpoint. In this case SQLITE_ERROR_SNAPSHOT is returned.

  If there is already a read transaction open when this function is invoked, then the same read transaction remains open (on the same database snapshot) if SQLITE_ERROR, SQLITE_BUSY or SQLITE_ERROR_SNAPSHOT is returned. If another error code - for example SQLITE_PROTOCOL or an SQLITE_IOERR error code - is returned, then the final state of the read transaction is undefined. If SQLITE_OK is returned, then the read transaction is now open on database snapshot P.

  A call to sqlite3_snapshot_open(D,S,P) will fail if the database connection D does not know that the database file for schema S is in WAL mode. A database connection might not know that the database file is in WAL mode if there has been no prior I/O on that database connection, or if the database entered WAL mode after the most recent I/O on the database connection. (Hint: Run "PRAGMA application_id" against a newly opened database connection in order to make it ready to use snapshots.)

  The `sqlite3_snapshot_open()` interface is only available when the `SQLITE_ENABLE_SNAPSHOT` compile-time option is used.

  Open a read-transaction on the snapshot identified by pSnapshot.

  </details>

  **Реализация C:** [sqlite3.c:193482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193482)

  Источник: [sqlite3.c:193479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193479) · [sqlite3.h:11101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-11101) · [Адаптер LMX: db.lm2:25951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25951)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_9c09a16711476334).

  **По теме:** [DevDocs: sqlite3_snapshot_open](https://devdocs.io/sqlite/c3ref/snapshot_open) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_snapshot_open](https://www.sqlite.org/c3ref/snapshot_open.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\snapshot_recover`](../../docs/core_catalog/bindings/db.lm2#L25432)

  восстановление снимков из файла wal

  **Форма вызова [`sqlite3_snapshot_recover`](../../docs/core_catalog/bindings/db.lm2#L25432):**

  ```lm2
  db\sql\sqlite3\snapshot_recover(input_db input_zDb)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Recover snapshots from a wal file

  If a WAL file remains on disk after all database connections close (either through the use of the `SQLITE_FCNTL_PERSIST_WAL` file control or because the last process to have the database opened exited without calling `sqlite3_close()`) and a new connection is subsequently opened on that database and WAL file, the `sqlite3_snapshot_open()` interface will only be able to open the last transaction added to the WAL file even though the WAL file contains other valid transactions.

  This function attempts to scan the WAL file associated with database zDb of database handle db and make all valid snapshots available to sqlite3_snapshot_open(). It is an error if there is already a read transaction open on the database, or if the database is not a WAL mode database.

  SQLITE_OK is returned if successful, or an SQLite error code otherwise.

  This interface is only available if SQLite is compiled with the `SQLITE_ENABLE_SNAPSHOT` option.

  Recover as many snapshots as possible from the wal file associated with
  * schema zDb of database db.

  </details>

  **Реализация C:** [sqlite3.c:193538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193538)

  Источник: [sqlite3.c:193534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193534) · [sqlite3.h:11193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-11193) · [Адаптер LMX: db.lm2:25420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25420)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_7f77e63380f1b9c3).

  **По теме:** [DevDocs: sqlite3_snapshot_recover](https://devdocs.io/sqlite/c3ref/snapshot_recover) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_snapshot_recover](https://www.sqlite.org/c3ref/snapshot_recover.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

### WAL и сохранение состояния

| Аргументы | Назначение и использование |
| --- | --- |
| `db` | Открытое соединение с базой данных, в котором выполняется операция. |
| `pSession`, `pIn`, `pOut`, `xOutput`, `xInput`, `pRebaser`, `xFilter`, `pCtx` | Итератор, сессия или changeset для переноса изменений. В потоковых вариантах xInput/xOutput читают и пишут порции через свои контексты; xFilter/xConflict обрабатывают таблицы и конфликты. |
| `pnOut`, `ppOut`, `pnData`, `ppData`, `pnPatchset`, `ppPatchset` | Пары pp*/pn* возвращают буфер набора изменений или patchset и его размер в байтах. Буфер освобождают через sqlite3_free. |
| `zDb`, `zTab`, `bIndirect`, `op`, `zFromDb`, `zTbl`, `eMode`, `pnLog` | База/таблица и режим checkpoint или записи изменений. pnLog/pnCkpt получают число кадров WAL и число перенесённых кадров. |
| `arg1`, `arg2`, `arg3` | В sqlite3_wal_hook arg1 — соединение, arg2 — callback, arg3 — его состояние. У changegroup_* и rebaser_* arg1 указывает на соответствующий объект. |
| `arg2`, `arg3`, `arg4`, `bNew`, `iCol`, `iVal`, `pVal`, `nVal` | В change_double/null/text arg2/arg3 соответствуют bNew/iCol: новое или старое значение и индекс столбца. У change_double arg4 — добавляемое число; text получает текст UTF-8 через pVal/nVal, где nVal — число байтов либо отрицательное значение для строки с NUL в конце. |
| `pp`, `ppNew`, `ppSession` | Места для созданных объектов: pp — changegroup, ppNew — rebaser, ppSession — session. Каждый объект освобождают соответствующим методом *_delete. |

- [`db\sql\wal_autocheckpoint`](../../docs/core_catalog/bindings/db.lm2#L26613)

  Настройка автоматической контрольной точки

  **Форма вызова [`sqlite3_wal_autocheckpoint`](../../docs/core_catalog/bindings/db.lm2#L26613):**

  ```lm2
  db\sql\sqlite3\wal_autocheckpoint(input_db input_N)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Configure an auto-checkpoint

  The sqlite3_wal_autocheckpoint(D,N) is a wrapper around `sqlite3_wal_hook()` that causes any database on database connection D to automatically checkpoint after committing a transaction if there are N or more frames in the write-ahead log file. Passing zero or a negative value as the N parameter disables automatic checkpoints entirely.

  The callback registered by this function replaces any existing callback registered using `sqlite3_wal_hook()`. Likewise, registering a callback using `sqlite3_wal_hook()` disables the automatic checkpoint mechanism configured by this function.

  The wal_autocheckpoint pragma can be used to invoke this interface from SQL.

  Checkpoints initiated by this mechanism are PASSIVE (`sqlite3_wal_checkpoint_v2`).

  Every new database connection defaults to having the auto-checkpoint enabled with a threshold of 1000 or `SQLITE_DEFAULT_WAL_AUTOCHECKPOINT` pages.

  The use of this interface is only necessary if the default setting is found to be suboptimal for a particular application.

  Configure an sqlite3_wal_hook() callback to automatically checkpoint
  * a database after committing a transaction if there are nFrame or
  * more frames in the log file. Passing zero or a negative value as the
  * nFrame parameter disables automatic checkpoints entirely.
  *
  * The callback registered by this function replaces any existing callback
  * registered using sqlite3_wal_hook(). Likewise, registering a callback
  * using sqlite3_wal_hook() disables the automatic checkpoint mechanism
  * configured by this function.

  </details>

  **Реализация C:** [sqlite3.c:190882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190882)

  Источник: [sqlite3.c:190871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190871) · [sqlite3.h:10097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-10097) · [Адаптер LMX: db.lm2:26601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26601)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_80d10de21a109dd1).

  **По теме:** [DevDocs: sqlite3_wal_autocheckpoint](https://devdocs.io/sqlite/c3ref/wal_autocheckpoint) · [Википедия: Упреждающая журнализация](https://ru.wikipedia.org/wiki/%D0%A3%D0%BF%D1%80%D0%B5%D0%B6%D0%B4%D0%B0%D1%8E%D1%89%D0%B0%D1%8F_%D0%B6%D1%83%D1%80%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_wal_autocheckpoint](https://www.sqlite.org/c3ref/wal_autocheckpoint.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\wal_checkpoint`](../../docs/core_catalog/bindings/db.lm2#L25443)

  контрольная точка базы данных

  **Форма вызова [`sqlite3_wal_checkpoint`](../../docs/core_catalog/bindings/db.lm2#L25443):**

  ```lm2
  db\sql\sqlite3\wal_checkpoint(input_db input_zDb)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Checkpoint a database

  The sqlite3_wal_checkpoint(D,X) is equivalent to `sqlite3_wal_checkpoint_v2`(D,X,`SQLITE_CHECKPOINT_PASSIVE`,0,0).

  In brief, sqlite3_wal_checkpoint(D,X) causes the content in the write-ahead log for database X on database connection D to be transferred into the database file and for the write-ahead log to be reset. See the checkpointing documentation for addition information.

  This interface used to be the only way to cause a checkpoint to occur. But then the newer and more powerful `sqlite3_wal_checkpoint_v2()` interface was added. This interface is retained for backwards compatibility and as a convenience for applications that need to manually start a callback but which do not need the full power (and corresponding complication) of `sqlite3_wal_checkpoint_v2()`.

  Checkpoint database zDb. If zDb is NULL, or if the buffer zDb points
  * to contains a zero-length string, all attached databases are
  * checkpointed.

  </details>

  **Реализация C:** [sqlite3.c:191003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-191003)

  Источник: [sqlite3.c:190998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190998) · [sqlite3.h:10129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-10129) · [Адаптер LMX: db.lm2:25420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25420)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_0a1c8391469b1256).

  **По теме:** [DevDocs: sqlite3_wal_checkpoint](https://devdocs.io/sqlite/c3ref/wal_checkpoint) · [Википедия: Упреждающая журнализация](https://ru.wikipedia.org/wiki/%D0%A3%D0%BF%D1%80%D0%B5%D0%B6%D0%B4%D0%B0%D1%8E%D1%89%D0%B0%D1%8F_%D0%B6%D1%83%D1%80%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_wal_checkpoint](https://www.sqlite.org/c3ref/wal_checkpoint.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\wal_checkpoint_v2`](../../docs/core_catalog/bindings/db.lm2#L25727)

  контрольная точка базы данных

  **Форма вызова [`sqlite3_wal_checkpoint_v2`](../../docs/core_catalog/bindings/db.lm2#L25727):**

  ```lm2
  db\sql\sqlite3\wal_checkpoint_v2(input_db input_zDb input_eMode input_pnLog input_pnCkpt)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Checkpoint a database

  The sqlite3_wal_checkpoint_v2(D,X,M,L,C) interface runs a checkpoint operation on database X of database connection D in mode M. Status information is written back into integers pointed to by L and C. The M parameter must be a valid checkpoint mode:

  #### SQLITE_CHECKPOINT_PASSIVE

  Checkpoint as many frames as possible without waiting for any database readers or writers to finish, then sync the database file if all frames in the log were checkpointed. The busy-handler callback is never invoked in the SQLITE_CHECKPOINT_PASSIVE mode. On the other hand, passive mode might leave the checkpoint unfinished if there are concurrent readers or writers.

  #### SQLITE_CHECKPOINT_FULL

  This mode blocks (it invokes the busy-handler callback (`sqlite3_busy_handler`)) until there is no database writer and all readers are reading from the most recent database snapshot. It then checkpoints all frames in the log file and syncs the database file. This mode blocks new database writers while it is pending, but new database readers are allowed to continue unimpeded.

  #### SQLITE_CHECKPOINT_RESTART

  This mode works the same way as SQLITE_CHECKPOINT_FULL with the addition that after checkpointing the log file it blocks (calls the busy-handler callback) until all readers are reading from the database file only. This ensures that the next writer will restart the log file from the beginning. Like SQLITE_CHECKPOINT_FULL, this mode blocks new database writer attempts while it is pending, but does not impede readers.

  #### SQLITE_CHECKPOINT_TRUNCATE

  This mode works the same way as SQLITE_CHECKPOINT_RESTART with the addition that it also truncates the log file to zero bytes just prior to a successful return.

  #### SQLITE_CHECKPOINT_NOOP

  This mode always checkpoints zero frames. The only reason to invoke a NOOP checkpoint is to access the values returned by sqlite3_wal_checkpoint_v2() via output parameters *pnLog and *pnCkpt.

  If pnLog is not NULL, then *pnLog is set to the total number of frames in the log file or to -1 if the checkpoint could not run because of an error or because the database is not in WAL mode. If pnCkpt is not NULL,then *pnCkpt is set to the total number of checkpointed frames in the log file (including any that were already checkpointed before the function was called) or to -1 if the checkpoint could not run due to an error or because the database is not in WAL mode. Note that upon successful completion of an SQLITE_CHECKPOINT_TRUNCATE, the log file will have been truncated to zero bytes and so both *pnLog and *pnCkpt will be set to zero.

  All calls obtain an exclusive "checkpoint" lock on the database file. If any other process is running a checkpoint operation at the same time, the lock cannot be obtained and SQLITE_BUSY is returned. Even if there is a busy-handler configured, it will not be invoked in this case.

  The SQLITE_CHECKPOINT_FULL, RESTART and TRUNCATE modes also obtain the exclusive "writer" lock on the database file. If the writer lock cannot be obtained immediately, and a busy-handler is configured, it is invoked and the writer lock retried until either the busy-handler returns 0 or the lock is successfully obtained. The busy-handler is also invoked while waiting for database readers as described above.

  If the busy-handler returns 0 before the writer lock is obtained or while waiting for database readers, the checkpoint operation proceeds from that point in the same way as SQLITE_CHECKPOINT_PASSIVE - checkpointing as many frames as possible without blocking any further. SQLITE_BUSY is returned in this case.

  If parameter zDb is NULL or points to a zero length string, then the specified operation is attempted on all WAL databases attached to database connection db. In this case the values written to output parameters *pnLog and *pnCkpt are undefined. If an SQLITE_BUSY error is encountered when processing one or more of the attached WAL databases, the operation is still attempted on any remaining attached databases and SQLITE_BUSY is returned at the end.

  If any other error occurs while processing an attached database, processing is abandoned and the error code is returned to the caller immediately. If no error (SQLITE_BUSY or otherwise) is encountered while processing the attached databases, SQLITE_OK is returned.

  If database zDb is the name of an attached database that is not in WAL mode, SQLITE_OK is returned and both *pnLog and *pnCkpt set to -1. If zDb is not NULL (or a zero length string) and is not the name of any attached database, SQLITE_ERROR is returned to the caller.

  Unless it returns SQLITE_MISUSE, the sqlite3_wal_checkpoint_v2() interface sets the error information that is queried by `sqlite3_errcode()` and `sqlite3_errmsg()`.

  The PRAGMA wal_checkpoint command can be used to invoke this interface from SQL.

  </details>

  **Реализация C:** [sqlite3.c:190933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190933)

  Источник: [sqlite3.h:10151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-10151) · [Адаптер LMX: db.lm2:25710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25710) · [sqlite3.h:10248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-10248) · [Адаптер LMX: db.lm2:25710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25710)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_4e031fb5a1b3cb62).

  **По теме:** [DevDocs: sqlite3_wal_checkpoint_v2](https://devdocs.io/sqlite/c3ref/wal_checkpoint_v2) · [Википедия: Упреждающая журнализация](https://ru.wikipedia.org/wiki/%D0%A3%D0%BF%D1%80%D0%B5%D0%B6%D0%B4%D0%B0%D1%8E%D1%89%D0%B0%D1%8F_%D0%B6%D1%83%D1%80%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_wal_checkpoint_v2](https://www.sqlite.org/c3ref/wal_checkpoint_v2.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\wal_hook`](../../docs/core_catalog/bindings/db.lm2#L27361)

  Перехватчик фиксации журнала упреждающей записи

  **Форма вызова [`sqlite3_wal_hook`](../../docs/core_catalog/bindings/db.lm2#L27361):**

  ```lm2
  db\sql\sqlite3\wal_hook(input_arg1 input_arg2 input_arg3)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Write-Ahead Log Commit Hook

  The `sqlite3_wal_hook()` function is used to register a callback that is invoked each time data is committed to a database in wal mode.

  The callback is invoked by SQLite after the commit has taken place and the associated write-lock on the database released, so the implementation may read, write or checkpoint the database as required.

  The first parameter passed to the callback function when it is invoked is a copy of the third parameter passed to sqlite3_wal_hook() when registering the callback. The second is a copy of the database handle. The third parameter is the name of the database that was written to - either "main" or the name of an ATTACH-ed database. The fourth parameter is the number of pages currently in the write-ahead log file, including those that were just committed.

  The callback function should normally return `SQLITE_OK`. If an error code is returned, that error will propagate back up through the SQLite code base to cause the statement that provoked the callback to report an error, though the commit will have still occurred. If the callback returns `SQLITE_ROW` or `SQLITE_DONE`, or if it returns a value that does not correspond to any valid SQLite error code, the results are undefined.

  A single database handle may have at most a single write-ahead log callback registered at one time. Calling `sqlite3_wal_hook()` replaces the default behavior or previously registered write-ahead log callback.

  The return value is a copy of the third parameter from the previous call, if any, or 0.

  The `sqlite3_wal_autocheckpoint()` interface and the wal_autocheckpoint pragma both invoke `sqlite3_wal_hook()` and will overwrite any prior `sqlite3_wal_hook()` settings.

  If a write-ahead log callback is set using this function then `sqlite3_wal_checkpoint_v2()` or PRAGMA wal_checkpoint should be invoked periodically to keep the write-ahead log file from growing without bound.

  Passing a NULL pointer for the callback disables automatic checkpointing entirely. To re-enable the default behavior, call sqlite3_wal_autocheckpoint(db,1000) or use PRAGMA wal_checkpoint.

  </details>

  **Реализация C:** [sqlite3.c:190903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190903)

  Источник: [sqlite3.h:10043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-10043) · [Адаптер LMX: db.lm2:27347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27347) · [sqlite3.h:10091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-10091) · [Адаптер LMX: db.lm2:27347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27347)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_5f23495b42d7a29c).

  **По теме:** [DevDocs: sqlite3_wal_hook](https://devdocs.io/sqlite/c3ref/wal_hook) · [Википедия: Упреждающая журнализация](https://ru.wikipedia.org/wiki/%D0%A3%D0%BF%D1%80%D0%B5%D0%B6%D0%B4%D0%B0%D1%8E%D1%89%D0%B0%D1%8F_%D0%B6%D1%83%D1%80%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_wal_hook](https://www.sqlite.org/c3ref/wal_hook.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changegroup_add`](../../docs/core_catalog/bindings/db.lm2#L25139)

  Добавить набор изменений в группу изменений

  **Форма вызова [`sqlite3changegroup_add`](../../docs/core_catalog/bindings/db.lm2#L25139):**

  ```lm2
  db\sql\sqlite3\sqlite3changegroup_add(input_arg1 input_nData input_pData)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Add A Changeset To A Changegroup

  Add all changes within the changeset (or patchset) in buffer pData (size nData bytes) to the changegroup.

  If the buffer contains a patchset, then all prior calls to this function on the same changegroup object must also have specified patchsets. Or, if the buffer contains a changeset, so must have the earlier calls to this function. Otherwise, SQLITE_ERROR is returned and no changes are added to the changegroup.

  Rows within the changeset and changegroup are identified by the values in their PRIMARY KEY columns. A change in the changeset is considered to apply to the same row as a change already present in the changegroup if the two rows have the same primary key.

  Changes to rows that do not already appear in the changegroup are simply copied into it. Or, if both the new changeset and the changegroup contain changes that apply to a single row, the final contents of the changegroup depends on the type of each change, as follows:

  <table border=1 style="margin-left:8ex;margin-right:8ex"> <tr><th style="white-space:pre">Existing Change </th> <th style="white-space:pre">New Change </th> <th>Output Change <tr><td>INSERT <td>INSERT <td> The new change is ignored. This case does not occur if the new changeset was recorded immediately after the changesets already added to the changegroup. <tr><td>INSERT <td>UPDATE <td> The INSERT change remains in the changegroup. The values in the INSERT change are modified as if the row was inserted by the existing change and then updated according to the new change. <tr><td>INSERT <td>DELETE <td> The existing INSERT is removed from the changegroup. The DELETE is not added. <tr><td>UPDATE <td>INSERT <td> The new change is ignored. This case does not occur if the new changeset was recorded immediately after the changesets already added to the changegroup. <tr><td>UPDATE <td>UPDATE <td> The existing UPDATE remains within the changegroup. It is amended so that the accompanying values are as if the row was updated once by the existing change and then again by the new change. <tr><td>UPDATE <td>DELETE <td> The existing UPDATE is replaced by the new DELETE within the changegroup. <tr><td>DELETE <td>INSERT <td> If one or more of the column values in the row inserted by the new change differ from those in the row deleted by the existing change, the existing DELETE is replaced by an UPDATE within the changegroup. Otherwise, if the inserted row is exactly the same as the deleted row, the existing DELETE is simply discarded. <tr><td>DELETE <td>UPDATE <td> The new change is ignored. This case does not occur if the new changeset was recorded immediately after the changesets already added to the changegroup. <tr><td>DELETE <td>DELETE <td> The new change is ignored. This case does not occur if the new changeset was recorded immediately after the changesets already added to the changegroup. </table>

  If the new changeset contains changes to a table that is already present in the changegroup, then the number of columns and the position of the primary key columns for the table must be consistent. If this is not the case, this function fails with SQLITE_SCHEMA. Except, if the changegroup object has been configured with a database schema using the sqlite3changegroup_schema() API, then it is possible to combine changesets with different numbers of columns for a single table, provided that they are otherwise compatible.

  If the input changeset appears to be corrupt and the corruption is detected, SQLITE_CORRUPT is returned. Or, if an out-of-memory condition occurs during processing, this function returns SQLITE_NOMEM.

  In all cases, if an error occurs the state of the final contents of the changegroup is undefined. If no error occurs, SQLITE_OK is returned.

  Add the changeset currently stored in buffer pData, size nData bytes,
  * to changeset-group p.

  </details>

  **Реализация C:** [sqlite3.c:241868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241868)

  Источник: [sqlite3.c:241864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241864) · [sqlite3.h:12553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-12553) · [Адаптер LMX: db.lm2:25126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25126)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a4a5f269247467f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changegroup_add_change`](../../docs/core_catalog/bindings/db.lm2#L25191)

  добавление одного изменения в группу изменений.

  **Форма вызова [`sqlite3changegroup_add_change`](../../docs/core_catalog/bindings/db.lm2#L25191):**

  ```lm2
  db\sql\sqlite3\sqlite3changegroup_add_change(input_arg1 input_arg2)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Add A Single Change To A Changegroup

  This function adds the single change currently indicated by the iterator passed as the second argument to the changegroup object. The rules for adding the change are just as described for sqlite3changegroup_add().

  If the change is successfully added to the changegroup, SQLITE_OK is returned. Otherwise, an SQLite error code is returned.

  The iterator must point to a valid entry when this function is called. If it does not, SQLITE_ERROR is returned and no change is added to the changegroup. Additionally, the iterator must not have been opened with the SQLITE_CHANGESETAPPLY_INVERT flag. In this case SQLITE_ERROR is also returned.

  Add a single change to a changeset-group.

  </details>

  **Реализация C:** [sqlite3.c:241883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241883)

  Источник: [sqlite3.c:241880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241880) · [sqlite3.h:12636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-12636) · [Адаптер LMX: db.lm2:25180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25180)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_1b0af884a9d4dbc5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changegroup_add_strm`](../../docs/core_catalog/bindings/db.lm2#L25226)

  * Потоковые версии changegroup_add().

  **Форма вызова [`sqlite3changegroup_add_strm`](../../docs/core_catalog/bindings/db.lm2#L25226):**

  ```lm2
  db\sql\sqlite3\sqlite3changegroup_add_strm(input_arg1 input_xInput input_pIn)
  ```

  **Реализация C:** [sqlite3.c:241917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241917)

  Источник: [sqlite3.c:241914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241914) · [sqlite3.h:13399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-13399) · [Адаптер LMX: db.lm2:25215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25215)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_6db4532509aadad7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changegroup_change_begin`](../../docs/core_catalog/bindings/db.lm2#L25008)

  Начало добавления изменения в группу изменений.

  **Форма вызова [`sqlite3changegroup_change_begin`](../../docs/core_catalog/bindings/db.lm2#L25008):**

  ```lm2
  db\sql\sqlite3\sqlite3changegroup_change_begin(input_arg1 input_eOp input_zTab input_bIndirect input_pzErr)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Begin adding a change to a changegroup

  This API is used, in concert with other sqlite3changegroup_change_xxx() APIs, to add changes to a changegroup object one at a time. To add a single change, the caller must:

  1. Invoke sqlite3changegroup_change_begin() to indicate the type of change (INSERT, UPDATE or DELETE), the affected table and whether or not the change should be marked as indirect.

  2. Invoke sqlite3changegroup_change_int64() or one of the other four value functions - _null(), _double(), _text() or _blob() - one or more times to specify old.* and new.* values for the change being constructed.

  3. Invoke sqlite3changegroup_change_finish() to either finish adding the change to the group, or to discard the change altogether.

  The first argument to this function must be a pointer to the existing changegroup object that the change will be added to. The second argument must be SQLITE_INSERT, SQLITE_UPDATE or SQLITE_DELETE. The third is the name of the table that the change affects, and the fourth is a boolean flag specifying whether the change should be marked as "indirect" (if bIndirect is non-zero) or not indirect (if bIndirect is zero).

  Following a successful call to this function, this function may not be called again on the same changegroup object until after sqlite3changegroup_change_finish() has been called. Doing so is an SQLITE_MISUSE error.

  The changegroup object passed as the first argument must be already configured with schema data for the specified table. It may be configured either by calling sqlite3changegroup_schema() with a database that contains the table, or sqlite3changegroup_add() with a changeset that contains the table. If the changegroup object has not been configured with a schema for the specified table when this function is called, SQLITE_ERROR is returned.

  If successful, SQLITE_OK is returned. Otherwise, if an error occurs, an SQLite error code is returned. In this case, if argument pzErr is non-NULL, then (*pzErr) may be set to point to a buffer containing a utf-8 formated, nul-terminated, English language error message. It is the responsibility of the caller to eventually free this buffer using sqlite3_free().

  Begin adding a change to a changegroup object.

  </details>

  **Реализация C:** [sqlite3.c:242392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242392)

  Источник: [sqlite3.c:242389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242389) · [sqlite3.h:13492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-13492) · [Адаптер LMX: db.lm2:24991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24991)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_ef390ffb8ee283be).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changegroup_change_double`](../../docs/core_catalog/bindings/db.lm2#L25086)

  добавьте double в группу изменений

  **Форма вызова [`sqlite3changegroup_change_double`](../../docs/core_catalog/bindings/db.lm2#L25086):**

  ```lm2
  db\sql\sqlite3\sqlite3changegroup_change_double(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Add an double to a changegroup

  This function is similar to sqlite3changegroup_change_int64(). Except that it configures the change currently being constructed with a real value instead of a 64-bit integer.

  Configure the change currently under construction with a real value.

  </details>

  **Реализация C:** [sqlite3.c:242524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242524)

  Источник: [sqlite3.c:242521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242521) · [sqlite3.h:13591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-13591) · [Адаптер LMX: db.lm2:25072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25072)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_6901362ece7ab082).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changegroup_change_finish`](../../docs/core_catalog/bindings/db.lm2#L25157)

  завершить добавление по одному изменений в группу изменений.

  **Форма вызова [`sqlite3changegroup_change_finish`](../../docs/core_catalog/bindings/db.lm2#L25157):**

  ```lm2
  db\sql\sqlite3\sqlite3changegroup_change_finish(input_arg1 input_bDiscard input_pzErr)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Finish adding one-at-at-time changes to a changegroup

  This function may only be called following a successful call to sqlite3changegroup_change_begin(). Otherwise, it is an SQLITE_MISUSE error.

  If parameter bDiscard is non-zero, then the current change is simply discarded. In this case this function is always successful and SQLITE_OK returned.

  If parameter bDiscard is zero, then an attempt is made to add the current change to the changegroup. Assuming the changegroup is configured to produce a changeset (not a patchset), this requires that:

  If the change is an INSERT or DELETE, then a value must be specified for all columns of the new.* or old.* record, respectively.

  If the change is an UPDATE record, then values must be provided for the PRIMARY KEY columns of the old.* record, but must not be provided for PRIMARY KEY columns of the new.* record.

  If the change is an UPDATE record, then for each non-PRIMARY KEY column in the old.* record for which a value has been provided, a value must also be provided for the same column in the new.* record. Similarly, for each non-PK column in the old.* record for which a value is not provided, a value must not be provided for the same column in the new.* record.

  All values specified for PRIMARY KEY columns must be non-NULL.

  Otherwise, it is an error.

  If the changegroup already contains a change for the same row (identified by PRIMARY KEY columns), then the current change is combined with the existing change in the same way as for sqlite3changegroup_add().

  For a patchset, all of the above rules apply except that it doesn't matter whether or not values are provided for the non-PK old.* record columns for an UPDATE or DELETE change. This means that code used to produce a changeset using the sqlite3changegroup_change_xxx() APIs may also be used to produce patchsets.

  If the call is successful, SQLITE_OK is returned. Otherwise, if an error occurs, an SQLite error code is returned. If an error is returned and parameter pzErr is not NULL, then (*pzErr) may be set to point to a buffer containing a nul-terminated, utf-8 encoded, English language error message. It is the responsibility of the caller to eventually free any such error message buffer using sqlite3_free().

  Finish any change currently being constructed by the changegroup object.

  </details>

  **Реализация C:** [sqlite3.c:242598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242598)

  Источник: [sqlite3.c:242595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242595) · [sqlite3.h:13626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-13626) · [Адаптер LMX: db.lm2:25144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25144)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3eb5bfbaa0183d53).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changegroup_change_int64`](../../docs/core_catalog/bindings/db.lm2#L25106)

  Добавьте битовое integer 64 в группу изменений.

  **Форма вызова [`sqlite3changegroup_change_int64`](../../docs/core_catalog/bindings/db.lm2#L25106):**

  ```lm2
  db\sql\sqlite3\sqlite3changegroup_change_int64(input_arg1 input_bNew input_iCol input_iVal)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Add a 64-bit integer to a changegroup

  This function may only be called between a successful call to sqlite3changegroup_change_begin() and its matching sqlite3changegroup_change_finish() call. If it is called at any other time, it is an SQLITE_MISUSE error. Calling this function specifies a 64-bit integer value to be used in the change currently being added to the changegroup object passed as the first argument.

  The second parameter, bNew, specifies whether the value is to be part of the new.* (if bNew is non-zero) or old.* (if bNew is zero) record of the change under construction. If this does not match the type of change specified by the preceding call to sqlite3changegroup_change_begin() (i.e. an old.* value for an SQLITE_INSERT change, or a new.* value for an SQLITE_DELETE), then SQLITE_ERROR is returned.

  The third parameter specifies the column of the old.* or new.* record that the value will be a part of. If the specified table has an explicit primary key, then this is the index of the table column, numbered from 0 in the order specified within the CREATE TABLE statement. Or, if the table uses an implicit rowid key, then the column 0 is the rowid and the explicit columns are numbered starting from 1. If the iCol parameter is less than 0 or greater than the index of the last column in the table, SQLITE_RANGE is returned.

  The fourth parameter is the integer value to use as part of the old.* or new.* record.

  If this call is successful, SQLITE_OK is returned. Otherwise, if an error occurs, an SQLite error code is returned.

  Configure the change currently under construction with an integer value.

  </details>

  **Реализация C:** [sqlite3.c:242484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242484)

  Источник: [sqlite3.c:242481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242481) · [sqlite3.h:13544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-13544) · [Адаптер LMX: db.lm2:25091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25091)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_5e60b5306dcf627a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changegroup_change_null`](../../docs/core_catalog/bindings/db.lm2#L25025)

  добавьте NULL в группу изменений

  **Форма вызова [`sqlite3changegroup_change_null`](../../docs/core_catalog/bindings/db.lm2#L25025):**

  ```lm2
  db\sql\sqlite3\sqlite3changegroup_change_null(input_arg1 input_arg2 input_arg3)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Add a NULL to a changegroup

  This function is similar to sqlite3changegroup_change_int64(). Except that it configures the change currently under construction with a NULL value instead of a 64-bit integer.

  Configure the change currently under construction with a null value.

  </details>

  **Реализация C:** [sqlite3.c:242505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242505)

  Источник: [sqlite3.c:242502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242502) · [sqlite3.h:13582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-13582) · [Адаптер LMX: db.lm2:25013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25013)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_25d9f9da26106d93).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changegroup_change_text`](../../docs/core_catalog/bindings/db.lm2#L25046)

  добавление текстового значения в группу изменений

  **Форма вызова [`sqlite3changegroup_change_text`](../../docs/core_catalog/bindings/db.lm2#L25046):**

  ```lm2
  db\sql\sqlite3\sqlite3changegroup_change_text(input_arg1 input_arg2 input_arg3 input_pVal input_nVal)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Add a text value to a changegroup

  This function is similar to sqlite3changegroup_change_int64(). It configures the currently accumulated change with a text value instead of a 64-bit integer. Parameter pVal points to a buffer containing the text encoded using utf-8. Parameter nVal may either be the size of the text value in bytes, or else a negative value, in which case the buffer pVal points to is assumed to be nul-terminated.

  Configure the change currently under construction with a text value.

  </details>

  **Реализация C:** [sqlite3.c:242545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242545)

  Источник: [sqlite3.c:242542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242542) · [sqlite3.h:13600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-13600) · [Адаптер LMX: db.lm2:25030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25030)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_eb98eeb0137f011e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changegroup_config`](../../docs/core_catalog/bindings/db.lm2#L25122)

  Настройте object группы изменений

  **Форма вызова [`sqlite3changegroup_config`](../../docs/core_catalog/bindings/db.lm2#L25122):**

  ```lm2
  db\sql\sqlite3\sqlite3changegroup_config(input_arg1 input_arg2 input_pArg)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Configure a changegroup object

  Configure the changegroup object passed as the first argument. At present the only valid value for the second parameter is `SQLITE_CHANGEGROUP_CONFIG_PATCHSET`.

  Configure a changegroup object.

  </details>

  **Реализация C:** [sqlite3.c:241815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241815)

  Источник: [sqlite3.c:241812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241812) · [sqlite3.h:13455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-13455) · [Адаптер LMX: db.lm2:25111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25111)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_4bb73412a4a2d046).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changegroup_delete`](../../docs/core_catalog/bindings/db.lm2#L28799)

  удалить object группы изменений

  **Форма вызова [`sqlite3changegroup_delete`](../../docs/core_catalog/bindings/db.lm2#L28799):**

  ```lm2
  db\sql\sqlite3\sqlite3changegroup_delete(input_arg1)
  ```

  <a id="worked-capi_437514c827c5037a"></a>
  **Пример на LMX · `sqlite3changegroup_delete`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      db\sql\sqlite3\sqlite3changegroup_delete(inputSqlite3Changegroup1)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `sqlite3changegroup_delete`.

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Delete A Changegroup Object

  Delete a changegroup object.

  </details>

  **Реализация C:** [sqlite3.c:241947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241947)

  Источник: [sqlite3.c:241944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241944) · [sqlite3.h:12691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-12691) · [Адаптер LMX: db.lm2:28794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28794)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_437514c827c5037a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changegroup_new`](../../docs/core_catalog/bindings/db.lm2#L28494)

  Создать новый object группы изменений

  **Форма вызова [`sqlite3changegroup_new`](../../docs/core_catalog/bindings/db.lm2#L28494):**

  ```lm2
  db\sql\sqlite3\sqlite3changegroup_new(input_pp)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Create A New Changegroup Object

  An sqlite3_changegroup object is used to combine two or more changesets (or patchsets) into a single changeset (or patchset). A single changegroup object may combine changesets or patchsets, but not both. The output is always in the same format as the input.

  If successful, this function returns SQLITE_OK and populates (*pp) with a pointer to a new sqlite3_changegroup object before returning. The caller should eventually free the returned object using a call to sqlite3changegroup_delete(). If an error occurs, an SQLite error code (i.e. SQLITE_NOMEM) is returned and *pp is set to NULL.

  The usual usage pattern for an sqlite3_changegroup object is as follows:

  -  It is created using a call to sqlite3changegroup_new().

  -  Zero or more changesets (or patchsets) are added to the object by calling sqlite3changegroup_add().

  -  The result of combining all input changesets together is obtained by the application via a call to sqlite3changegroup_output().

  -  The object is deleted using a call to sqlite3changegroup_delete().

  Any number of calls to add() and output() may be made between the calls to new() and delete(), and in any order.

  As well as the regular sqlite3changegroup_add() and sqlite3changegroup_output() functions, also available are the streaming versions sqlite3changegroup_add_strm() and sqlite3changegroup_output_strm().

  Allocate a new, empty, sqlite3_changegroup.

  </details>

  **Реализация C:** [sqlite3.c:241799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241799)

  Источник: [sqlite3.c:241796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241796) · [sqlite3.h:12483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-12483) · [Адаптер LMX: db.lm2:28485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28485)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_727374fec09cac73).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changegroup_output`](../../docs/core_catalog/bindings/db.lm2#L25175)

  Получить составной набор изменений из группы изменений.

  **Форма вызова [`sqlite3changegroup_output`](../../docs/core_catalog/bindings/db.lm2#L25175):**

  ```lm2
  db\sql\sqlite3\sqlite3changegroup_output(input_arg1 input_pnData input_ppData)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Obtain A Composite Changeset From A Changegroup

  Obtain a buffer containing a changeset (or patchset) representing the current contents of the changegroup. If the inputs to the changegroup were themselves changesets, the output is a changeset. Or, if the inputs were patchsets, the output is also a patchset.

  As with the output of the sqlite3session_changeset() and sqlite3session_patchset() functions, all changes related to a single table are grouped together in the output of this function. Tables appear in the same order as for the very first changeset added to the changegroup. If the second or subsequent changesets added to the changegroup contain changes for tables that do not appear in the first changeset, they are appended onto the end of the output changeset, again in the order in which they are first encountered.

  If an error occurs, an SQLite error code is returned and the output variables (*pnData) and (*ppData) are set to 0. Otherwise, SQLITE_OK is returned and the output variables are set to the size of and a pointer to the output buffer, respectively. In this case it is the responsibility of the caller to eventually free the buffer using a call to sqlite3_free().

  Obtain a buffer containing a changeset representing the concatenation
  * of all changesets added to the group so far.

  </details>

  **Реализация C:** [sqlite3.c:241906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241906)

  Источник: [sqlite3.c:241902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241902) · [sqlite3.h:12660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-12660) · [Адаптер LMX: db.lm2:25162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25162)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_ca3450039d05d6c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changegroup_output_strm`](../../docs/core_catalog/bindings/db.lm2#L25242)

  * Потоковые версии changegroup_output().

  **Форма вызова [`sqlite3changegroup_output_strm`](../../docs/core_catalog/bindings/db.lm2#L25242):**

  ```lm2
  db\sql\sqlite3\sqlite3changegroup_output_strm(input_arg1 input_xOutput input_pOut)
  ```

  **Реализация C:** [sqlite3.c:241936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241936)

  Источник: [sqlite3.c:241933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241933) · [sqlite3.h:13403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-13403) · [Адаптер LMX: db.lm2:25231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25231)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a92f59441818cabf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changegroup_schema`](../../docs/core_catalog/bindings/db.lm2#L25210)

  добавление схемы в группу изменений.

  **Форма вызова [`sqlite3changegroup_schema`](../../docs/core_catalog/bindings/db.lm2#L25210):**

  ```lm2
  db\sql\sqlite3\sqlite3changegroup_schema(input_arg1 input_arg2 input_zDb)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Add a Schema to a Changegroup

  This method may be used to optionally enforce the rule that the changesets added to the changegroup handle must match the schema of database zDb ("main", "temp", or the name of an attached database). If sqlite3changegroup_add() is called to add a changeset that is not compatible with the configured schema, SQLITE_SCHEMA is returned and the changegroup object is left in an undefined state.

  A changeset schema is considered compatible with the database schema in the same way as for sqlite3changeset_apply(). Specifically, for each table in the changeset, there exists a database table with:

  -  The name identified by the changeset, and
  -  at least as many columns as recorded in the changeset, and
  -  the primary key columns in the same position as recorded in the changeset.

  The output of the changegroup object always has the same schema as the database nominated using this function. In cases where changesets passed to sqlite3changegroup_add() have fewer columns than the corresponding table in the database schema, these are filled in using the default column values from the database schema. This makes it possible to combined changesets that have different numbers of columns for a single table within a changegroup, provided that they are otherwise compatible.

  Provide a database schema to the changegroup object.

  </details>

  **Реализация C:** [sqlite3.c:241842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241842)

  Источник: [sqlite3.c:241839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241839) · [sqlite3.h:12521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-12521) · [Адаптер LMX: db.lm2:25196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25196)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_b20764d7b0196c9b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3rebaser_configure`](../../docs/core_catalog/bindings/db.lm2#L26872)

  Настройте object перебазирования набора изменений. EXPERIMENTAL

  **Форма вызова [`sqlite3rebaser_configure`](../../docs/core_catalog/bindings/db.lm2#L26872):**

  ```lm2
  db\sql\sqlite3\sqlite3rebaser_configure(input_arg1 input_nRebase input_pRebase)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Configure a changeset rebaser object. EXPERIMENTAL

  Configure the changeset rebaser object to rebase changesets according to the conflict resolutions described by buffer pRebase (size nRebase bytes), which must have been obtained from a previous call to sqlite3changeset_apply_v2().

  Call this one or more times to configure a rebaser.

  </details>

  **Реализация C:** [sqlite3.c:242303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242303)

  Источник: [sqlite3.c:242300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242300) · [sqlite3.h:13181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-13181) · [Адаптер LMX: db.lm2:26859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26859)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_f2a3208cfcb6b88d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3rebaser_create`](../../docs/core_catalog/bindings/db.lm2#L28507)

  Создайте object ребазера набора изменений. EXPERIMENTAL

  **Форма вызова [`sqlite3rebaser_create`](../../docs/core_catalog/bindings/db.lm2#L28507):**

  ```lm2
  db\sql\sqlite3\sqlite3rebaser_create(input_ppNew)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Create a changeset rebaser object. EXPERIMENTAL

  Allocate a new changeset rebaser object. If successful, set (*ppNew) to point to the new object and return SQLITE_OK. Otherwise, if an error occurs, return an SQLite error code (e.g. SQLITE_NOMEM) and set (*ppNew) to NULL.

  Create a new rebaser object.

  </details>

  **Реализация C:** [sqlite3.c:242286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242286)

  Источник: [sqlite3.c:242283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242283) · [sqlite3.h:13170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-13170) · [Адаптер LMX: db.lm2:28499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28499)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_b0291872bd99dc07).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3rebaser_delete`](../../docs/core_catalog/bindings/db.lm2#L28972)

  Удалить object ребазера набора изменений. EXPERIMENTAL

  **Форма вызова [`sqlite3rebaser_delete`](../../docs/core_catalog/bindings/db.lm2#L28972):**

  ```lm2
  db\sql\sqlite3\sqlite3rebaser_delete(input_p)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Delete a changeset rebaser object. EXPERIMENTAL

  Delete the changeset rebaser object and all associated resources. There should be one call to this function for each successful invocation of sqlite3rebaser_create().

  Destroy a rebaser object

  </details>

  **Реализация C:** [sqlite3.c:242360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242360)

  Источник: [sqlite3.c:242357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242357) · [sqlite3.h:13215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-13215) · [Адаптер LMX: db.lm2:28964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28964)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a2f6946f1d136e90).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3rebaser_rebase`](../../docs/core_catalog/bindings/db.lm2#L26895)

  Перебазировать набор изменений EXPERIMENTAL

  **Форма вызова [`sqlite3rebaser_rebase`](../../docs/core_catalog/bindings/db.lm2#L26895):**

  ```lm2
  db\sql\sqlite3\sqlite3rebaser_rebase(input_arg1 input_nIn input_pIn input_pnOut input_ppOut)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Rebase a changeset EXPERIMENTAL

  Argument pIn must point to a buffer containing a changeset nIn bytes in size. This function allocates and populates a buffer with a copy of the changeset rebased according to the configuration of the rebaser object passed as the first argument. If successful, (*ppOut) is set to point to the new buffer containing the rebased changeset and (*pnOut) to its size in bytes and SQLITE_OK returned. It is the responsibility of the caller to eventually free the new buffer using sqlite3_free(). Otherwise, if an error occurs, (*ppOut) and (*pnOut) are set to zero and an SQLite error code returned.

  Rebase a changeset according to current rebaser configuration

  </details>

  **Реализация C:** [sqlite3.c:242320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242320)

  Источник: [sqlite3.c:242317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242317) · [sqlite3.h:13195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-13195) · [Адаптер LMX: db.lm2:26877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26877)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_deb542c4af9d8b92).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3rebaser_rebase_strm`](../../docs/core_catalog/bindings/db.lm2#L26917)

  * Перебазируйте набор изменений в соответствии с текущей конфигурацией ребазера.

  **Форма вызова [`sqlite3rebaser_rebase_strm`](../../docs/core_catalog/bindings/db.lm2#L26917):**

  ```lm2
  db\sql\sqlite3\sqlite3rebaser_rebase_strm(input_pRebaser input_xInput input_pIn input_xOutput input_pOut)
  ```

  **Реализация C:** [sqlite3.c:242339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242339)

  Источник: [sqlite3.c:242336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242336) · [sqlite3.h:13407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-13407) · [Адаптер LMX: db.lm2:26900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26900)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_beeccb619a412569).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3session_attach`](../../docs/core_catalog/bindings/db.lm2#L26988)

  присоединение таблицы к object сеанса

  **Форма вызова [`sqlite3session_attach`](../../docs/core_catalog/bindings/db.lm2#L26988):**

  ```lm2
  db\sql\sqlite3\sqlite3session_attach(input_pSession input_zTab)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Attach A Table To A Session Object

  If argument zTab is not NULL, then it is the name of a table to attach to the session object passed as the first argument. All subsequent changes made to the table while the session object is enabled will be recorded. See documentation for sqlite3session_changeset() for further details.

  Or, if argument zTab is NULL, then changes are recorded for all tables in the database. If additional tables are added to the database (by executing "CREATE TABLE" statements) after this call is made, changes for the new tables are also recorded.

  Changes can only be recorded for tables that have a PRIMARY KEY explicitly defined as part of their CREATE TABLE statement. It does not matter if the PRIMARY KEY is an "INTEGER PRIMARY KEY" (rowid alias) or not. The PRIMARY KEY may consist of a single column, or may be a composite key.

  It is not an error if the named table does not exist in the database. Nor is it an error if the named table does not have a PRIMARY KEY. However, no changes will be recorded in either of these scenarios.

  Changes are not recorded for individual rows that have NULL values stored in one or more of their PRIMARY KEY columns.

  SQLITE_OK is returned if the call completes without error. Or, if an error occurs, an SQLite error code (e.g. SQLITE_NOMEM) is returned.

  #### Special sqlite_stat1 Handling

  As of SQLite version 3.22.0, the "sqlite_stat1" table is an exception to some of the rules above. In SQLite, the schema of sqlite_stat1 is:

  CREATE TABLE sqlite_stat1(tbl,idx,stat)

  Even though sqlite_stat1 does not have a PRIMARY KEY, changes are recorded for it as if the PRIMARY KEY is (tbl,idx). Additionally, changes are recorded for rows for which (idx IS NULL) is true. However, for such rows a zero-length blob (SQL value X'') is stored in the changeset or patchset instead of a NULL value. This allows such changesets to be manipulated by legacy implementations of sqlite3changeset_invert(), concat() and similar.

  The sqlite3changeset_apply() function automatically converts the zero-length blob back to a NULL value when updating the sqlite_stat1 table. However, if the application calls sqlite3changeset_new(), sqlite3changeset_old() or sqlite3changeset_conflict on a changeset iterator directly (including on a changeset iterator passed to a conflict-handler callback) then the X'' value is returned. The application must translate X'' to NULL itself if required.

  Legacy (older than 3.22.0) versions of the sessions module cannot capture changes made to the sqlite_stat1 table. Legacy versions of the sqlite3changeset_apply() function silently ignore any modifications to the sqlite_stat1 table that are part of a changeset or patchset.

  </details>

  **Реализация C:** [sqlite3.c:237527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-237527)

  Источник: [sqlite3.h:11765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-11765) · [Адаптер LMX: db.lm2:26978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26978) · [sqlite3.h:11823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-11823) · [Адаптер LMX: db.lm2:26978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26978)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_4626439567666dd2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3session_config`](../../docs/core_catalog/bindings/db.lm2#L24745)

  Настройка глобальных parameter

  **Форма вызова [`sqlite3session_config`](../../docs/core_catalog/bindings/db.lm2#L24745):**

  ```lm2
  db\sql\sqlite3\sqlite3session_config(input_op input_pArg)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Configure global parameters

  The sqlite3session_config() interface is used to make global configuration changes to the sessions module in order to tune it to the specific needs of the application.

  The sqlite3session_config() interface is not threadsafe. If it is invoked while any other thread is inside any other sessions method then the results are undefined. Furthermore, if it is invoked after any sessions related objects have been created, the results are also undefined.

  The first argument to the sqlite3session_config() function must be one of the SQLITE_SESSION_CONFIG_XXX constants defined below. The interpretation of the (void*) value passed as the second parameter and the effect of calling this function depends on the value of the first parameter.

  #### SQLITE_SESSION_CONFIG_STRMSIZE

  By default, the sessions module streaming interfaces attempt to input and output data in approximately 1 KiB chunks. This operand may be used to set and query the value of this configuration setting. The pointer passed as the second argument must point to a value of type (int). If this value is greater than 0, it is used as the new streaming data chunk size for both input and output. Before returning, the (int) value pointed to by pArg is set to the final value of the streaming interface chunk size.

  This function returns SQLITE_OK if successful, or an SQLite error code otherwise.

  Global configuration

  </details>

  **Реализация C:** [sqlite3.c:242371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242371)

  Источник: [sqlite3.c:242368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242368) · [sqlite3.h:13415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-13415) · [Адаптер LMX: db.lm2:24734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24734)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_ec6ed651229c9f77).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3session_create`](../../docs/core_catalog/bindings/db.lm2#L25888)

  Создать новый object сеанса

  **Форма вызова [`sqlite3session_create`](../../docs/core_catalog/bindings/db.lm2#L25888):**

  ```lm2
  db\sql\sqlite3\sqlite3session_create(input_db input_zDb input_ppSession)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Create A New Session Object

  Create a new session object attached to database handle db. If successful, a pointer to the new object is written to *ppSession and SQLITE_OK is returned. If an error occurs, *ppSession is set to NULL and an SQLite error code (e.g. SQLITE_NOMEM) is returned.

  It is possible to create multiple session objects attached to a single database handle.

  Session objects created using this function should be deleted using the sqlite3session_delete() function before the database handle that they are attached to is itself closed. If the database handle is closed before the session object is deleted, then the results of calling any session module function, including sqlite3session_delete() on the session object are undefined.

  Because the session module uses the `sqlite3_preupdate_hook()` API, it is not possible for an application to register a pre-update hook on a database handle that has one or more session objects attached. Nor is it possible to create a session object attached to a database handle for which a pre-update hook is already defined. The results of attempting either of these things are undefined.

  The session object will be used to create changesets for tables in database zDb, where zDb is either "main", or "temp", or the name of an attached database. It is not an error if database zDb is not attached to the database when the session object is created.

  </details>

  **Реализация C:** [sqlite3.c:237416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-237416)

  Источник: [sqlite3.h:11617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-11617) · [Адаптер LMX: db.lm2:25876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25876) · [sqlite3.h:11648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-11648) · [Адаптер LMX: db.lm2:25876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25876)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_7962fd7e9d2a92a1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3session_delete`](../../docs/core_catalog/bindings/db.lm2#L29017)

  удалить object сеанса

  **Форма вызова [`sqlite3session_delete`](../../docs/core_catalog/bindings/db.lm2#L29017):**

  ```lm2
  db\sql\sqlite3\sqlite3session_delete(input_pSession)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Delete A Session Object

  Delete a session object previously allocated using sqlite3session_create(). Once a session object has been deleted, the results of attempting to use pSession with any other session module function are undefined.

  Session objects must be deleted before the database handle to which they are attached is closed. Refer to the documentation for sqlite3session_create() for details.

  Delete a session object previously allocated using sqlite3session_create().

  </details>

  **Реализация C:** [sqlite3.c:237479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-237479)

  Источник: [sqlite3.c:237476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-237476) · [sqlite3.h:11654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-11654) · [Адаптер LMX: db.lm2:29009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29009)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_d2ffd7ed60140f23).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3session_diff`](../../docs/core_catalog/bindings/db.lm2#L27008)

  загрузка разницы между таблицами в сеанс

  **Форма вызова [`sqlite3session_diff`](../../docs/core_catalog/bindings/db.lm2#L27008):**

  ```lm2
  db\sql\sqlite3\sqlite3session_diff(input_pSession input_zFromDb input_zTbl input_pzErrMsg)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Load The Difference Between Tables Into A Session

  If it is not already attached to the session object passed as the first argument, this function attaches table zTbl in the same manner as the sqlite3session_attach() function. If zTbl does not exist, or if it does not have a primary key, this function is a no-op (but does not return an error).

  Argument zFromDb must be the name of a database ("main", "temp" etc.) attached to the same database handle as the session object that contains a table compatible with the table attached to the session by this function. A table is considered compatible if it:

  -  Has the same name,
  -  Has the same set of columns declared in the same order, and
  -  Has the same PRIMARY KEY definition.

  If the tables are not compatible, SQLITE_SCHEMA is returned. If the tables are compatible but do not have any PRIMARY KEY columns, it is not an error but no changes are added to the session object. As with other session APIs, tables without PRIMARY KEYs are simply ignored.

  This function adds a set of changes to the session object that could be used to update the table in database zFrom (call this the "from-table") so that its content is the same as the table attached to the session object (call this the "to-table"). Specifically:

  -  For each row (primary key) that exists in the to-table but not in the from-table, an INSERT record is added to the session object.

  -  For each row (primary key) that exists in the to-table but not in the from-table, a DELETE record is added to the session object.

  -  For each row (primary key) that exists in both tables, but features different non-PK values in each, an UPDATE record is added to the session.

  To clarify, if this function is called and then a changeset constructed using sqlite3session_changeset(), then after applying that changeset to database zFrom the contents of the two compatible tables would be identical.

  Unless the call to this function is a no-op as described above, it is an error if database zFrom does not exist or does not contain the required compatible table.

  If the operation is successful, SQLITE_OK is returned. Otherwise, an SQLite error code. In this case, if argument pzErrMsg is not NULL, *pzErrMsg may be set to point to a buffer containing an English language error message. It is the responsibility of the caller to free this buffer using sqlite3_free().

  </details>

  **Реализация C:** [sqlite3.c:237289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-237289)

  Источник: [sqlite3.h:11975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-11975) · [Адаптер LMX: db.lm2:26993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26993) · [sqlite3.h:12033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-12033) · [Адаптер LMX: db.lm2:26993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-26993)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_8bca689cbb705c6e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3session_enable`](../../docs/core_catalog/bindings/db.lm2#L27023)

  включить или отключить object сеанса

  **Форма вызова [`sqlite3session_enable`](../../docs/core_catalog/bindings/db.lm2#L27023):**

  ```lm2
  db\sql\sqlite3\sqlite3session_enable(input_pSession input_bEnable)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Enable Or Disable A Session Object

  Enable or disable the recording of changes by a session object. When enabled, a session object records changes made to the database. When disabled - it does not. A newly created session object is enabled. Refer to the documentation for sqlite3session_changeset() for further details regarding how enabling and disabling a session object affects the eventual changesets.

  Passing zero to this function disables the session. Passing a value greater than zero enables it. Passing a value less than zero is a no-op, and may be used to query the current state of the session.

  The return value indicates the final state of the session object: 0 if the session is disabled, or 1 if it is enabled.

  Enable or disable the session object passed as the first argument.

  </details>

  **Реализация C:** [sqlite3.c:238352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238352)

  Источник: [sqlite3.c:238349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238349) · [sqlite3.h:11715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-11715) · [Адаптер LMX: db.lm2:27013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27013)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_8144953da61c8de2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3session_indirect`](../../docs/core_catalog/bindings/db.lm2#L27038)

  установка или снятие flag косвенного изменения

  **Форма вызова [`sqlite3session_indirect`](../../docs/core_catalog/bindings/db.lm2#L27038):**

  ```lm2
  db\sql\sqlite3\sqlite3session_indirect(input_pSession input_bIndirect)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Set Or Clear the Indirect Change Flag

  Each change recorded by a session object is marked as either direct or indirect. A change is marked as indirect if either:

  -  The session object "indirect" flag is set when the change is made, or
  -  The change is made by an SQL trigger or foreign key action instead of directly as a result of a users SQL statement.

  If a single row is affected by more than one operation within a session, then the change is considered indirect if all operations meet the criteria for an indirect change above, or direct otherwise.

  This function is used to set, clear or query the session object indirect flag. If the second argument passed to this function is zero, then the indirect flag is cleared. If it is greater than zero, the indirect flag is set. Passing a value less than zero does not modify the current value of the indirect flag, and may be used to query the current state of the indirect flag for the specified session object.

  The return value indicates the final state of the indirect flag: 0 if it is clear, or 1 if it is set.

  Enable or disable the session object passed as the first argument.

  </details>

  **Реализация C:** [sqlite3.c:238366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238366)

  Источник: [sqlite3.c:238363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238363) · [sqlite3.h:11735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-11735) · [Адаптер LMX: db.lm2:27027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27027)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_d54dc8c78a1edcd3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3session_isempty`](../../docs/core_catalog/bindings/db.lm2#L28985)

  Проверьте, записаны ли в наборе изменений какие-либо изменения.

  **Форма вызова [`sqlite3session_isempty`](../../docs/core_catalog/bindings/db.lm2#L28985):**

  ```lm2
  db\sql\sqlite3\sqlite3session_isempty(input_pSession)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Test if a changeset has recorded any changes.

  Return non-zero if no changes to attached tables have been recorded by the session object passed as the first argument. Otherwise, if one or more changes have been recorded, return zero.

  Even if this function returns zero, it is possible that calling sqlite3session_changeset() on the session handle may still return a changeset that contains no changes. This can happen when a row in an attached table is modified and then later on the original values are restored. However, if this function returns non-zero, then it is guaranteed that a call to sqlite3session_changeset() will return a changeset containing zero changes.

  Return true if there have been no changes to monitored tables recorded
  * by the session object passed as the only argument.

  </details>

  **Реализация C:** [sqlite3.c:238381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238381)

  Источник: [sqlite3.c:238377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238377) · [sqlite3.h:12076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-12076) · [Адаптер LMX: db.lm2:28977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28977)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_cbcc6ec156c6ab6c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3session_memory_used`](../../docs/core_catalog/bindings/db.lm2#L29005)

  Запрос объема динамической memory, используемой object сеанса.

  **Форма вызова [`sqlite3session_memory_used`](../../docs/core_catalog/bindings/db.lm2#L29005):**

  ```lm2
  db\sql\sqlite3\sqlite3session_memory_used(input_pSession)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Query for the amount of heap memory used by a session object.

  This API returns the total amount of heap memory in bytes currently used by the session object passed as the only argument.

  Return the amount of heap memory in use.

  </details>

  **Реализация C:** [sqlite3.c:238397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238397)

  Источник: [sqlite3.c:238394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238394) · [sqlite3.h:12093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-12093) · [Адаптер LMX: db.lm2:28989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28989)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_bc6c53a119a941c5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3session_object_config`](../../docs/core_catalog/bindings/db.lm2#L27055)

  Настройка object сеанса

  **Форма вызова [`sqlite3session_object_config`](../../docs/core_catalog/bindings/db.lm2#L27055):**

  ```lm2
  db\sql\sqlite3\sqlite3session_object_config(input_arg1 input_op input_pArg)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Configure a Session Object

  This method is used to configure a session object after it has been created. At present the only valid values for the second parameter are `SQLITE_SESSION_OBJCONFIG_SIZE` and `SQLITE_SESSION_OBJCONFIG_ROWID`.

  Configure the session object passed as the first argument.

  </details>

  **Реализация C:** [sqlite3.c:238404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238404)

  Источник: [sqlite3.c:238401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238401) · [sqlite3.h:11669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-11669) · [Адаптер LMX: db.lm2:27043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27043)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_566fc9d9dd64a5f0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3session_patchset`](../../docs/core_catalog/bindings/db.lm2#L27090)

  Создание набора исправлений из object сеанса

  **Форма вызова [`sqlite3session_patchset`](../../docs/core_catalog/bindings/db.lm2#L27090):**

  ```lm2
  db\sql\sqlite3\sqlite3session_patchset(input_pSession input_pnPatchset input_ppPatchset)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Generate A Patchset From A Session Object

  The differences between a patchset and a changeset are that:

  -  DELETE records consist of the primary key fields only. The original values of other fields are omitted.
  -  The original values of any modified fields are omitted from UPDATE records.

  A patchset blob may be used with up to date versions of all sqlite3changeset_xxx API functions except for sqlite3changeset_invert(), which returns SQLITE_CORRUPT if it is passed a patchset. Similarly, attempting to use a patchset blob with old versions of the sqlite3changeset_xxx APIs also provokes an SQLITE_CORRUPT error.

  Because the non-primary key "old.*" fields are omitted, no SQLITE_CHANGESET_DATA conflicts can be detected or reported if a patchset is passed to the sqlite3changeset_apply() API. Other conflict types work in the same way as for changesets.

  Changes within a patchset are ordered in the same way as for changesets generated by the sqlite3session_changeset() function (i.e. all changes for a single table are grouped together, tables appear in the order in which they were attached to the session object).

  </details>

  **Реализация C:** [sqlite3.c:238340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238340)

  Источник: [sqlite3.h:12041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-12041) · [Адаптер LMX: db.lm2:27077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27077) · [sqlite3.h:12070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-12070) · [Адаптер LMX: db.lm2:27077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27077)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_ebcad9c7f9975360).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3session_patchset_strm`](../../docs/core_catalog/bindings/db.lm2#L27122)

  * Потоковая версия sqlite3session_patchset().

  **Форма вызова [`sqlite3session_patchset_strm`](../../docs/core_catalog/bindings/db.lm2#L27122):**

  ```lm2
  db\sql\sqlite3\sqlite3session_patchset_strm(input_pSession input_xOutput input_pOut)
  ```

  **Реализация C:** [sqlite3.c:238324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238324)

  Источник: [sqlite3.c:238321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238321) · [sqlite3.h:13394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-13394) · [Адаптер LMX: db.lm2:27111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27111)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_faa40046c9489353).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3session_table_filter`](../../docs/core_catalog/bindings/db.lm2#L27140)

  Установите фильтр таблицы для object сеанса.

  **Форма вызова [`sqlite3session_table_filter`](../../docs/core_catalog/bindings/db.lm2#L27140):**

  ```lm2
  db\sql\sqlite3\sqlite3session_table_filter(input_pSession input_xFilter input_pCtx)
  ```

  <details>
  <summary>Исходная документация SQLite (англ.)</summary>

  Set a table filter on a Session Object.

  The second argument (xFilter) is the "filter callback". For changes to rows in tables that are not attached to the Session object, the filter is called to determine whether changes to the table's rows should be tracked or not. If xFilter returns 0, changes are not tracked. Note that once a table is attached, xFilter will not be called again.

  </details>

  **Реализация C:** [sqlite3.c:237509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-237509)

  Источник: [sqlite3.h:11828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-11828) · [Адаптер LMX: db.lm2:27127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27127) · [sqlite3.h:11838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.h&lang=ru#line-11838) · [Адаптер LMX: db.lm2:27127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_93208dd99399029e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)
