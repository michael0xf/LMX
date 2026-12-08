# Транзакции и сохранение

Транзакции и сохранение — библиотеки Apache APR-util, libpq и SQLite.

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\sql`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SQLite | [Справка](../../docs/core_catalog/bindings/base_sqlite3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L24690) | Встраиваемые SQL-базы, подготовленные запросы, транзакции и расширения. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L21313) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libpq | [Справка](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L21951) | Подключение к PostgreSQL, выполнение SQL-запросов и чтение результатов. |

<a id="purpose-transactions"></a>
## Транзакции и сохранение

Транзакционные интерфейсы управляют фиксацией и откатом. Резервное копирование, snapshots, сериализация и WAL относятся к сохранению состояния базы и имеют собственные этапы начала, работы и завершения.

### Состояние транзакции и обработчики

| Аргументы | Назначение и использование |
| --- | --- |
| `conn`, `handle` | Открытое соединение с базой данных, в котором выполняется операция. |
| `driver`, `pool` | Driver выбирает реализацию SQL-доступа APR; pool задаёт время жизни создаваемых объектов APR. |
| `trans`, `arg1`, `arg2`, `arg3`, `mode` | Транзакция APR и режим её выполнения. В sqlite3_commit_hook/rollback_hook arg1 — соединение, arg2 — callback, arg3 — его пользовательское состояние. |

- [`db\sql\PQtransactionStatus`](../../docs/core_catalog/bindings/db.lm2#L24171)

  **Форма вызова [`PQtransactionStatus`](../../docs/core_catalog/bindings/db.lm2#L24171):**

  ```lm2
  db\sql\postgresql_libpq\PQtransactionStatus(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-connect.c:7589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7589)

  Источник: [libpq-fe.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L408)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_aaca8b2eac1f832c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQtransactionStatus](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\dbd_transaction_end`](../../docs/core_catalog/bindings/db.lm2#L21870)

  apr_dbd_transaction_end: завершить транзакцию (фиксация в случае успеха, откат в случае ошибки). Может быть, нет операции.

  **Результат:** 0 для кода успеха или ошибки.

  **Форма вызова [`apr_dbd_transaction_end`](../../docs/core_catalog/bindings/db.lm2#L21870):**

  ```lm2
  db\sql\apr_util\dbd_transaction_end(input_driver input_pool input_trans)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_dbd.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-255)

  Источник: [apr_dbd.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L226) · [apr_dbd.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L235)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_7db1e1860bf07ebe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_transaction_mode_get`](../../docs/core_catalog/bindings/db.lm2#L21568)

  apr_dbd_transaction_mode_get: получить режим транзакции

  **Результат:** способ транзакции

  **Форма вызова [`apr_dbd_transaction_mode_get`](../../docs/core_catalog/bindings/db.lm2#L21568):**

  ```lm2
  db\sql\apr_util\dbd_transaction_mode_get(input_driver input_trans)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_dbd.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-263)

  Источник: [apr_dbd.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L243) · [apr_dbd.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L249)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_0de1514c4ba9fff3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_transaction_mode_set`](../../docs/core_catalog/bindings/db.lm2#L21584)

  apr_dbd_transaction_mode_set: установить режим транзакции

  **Результат:** режим транзакции, действующий после звонка

  **Форма вызова [`apr_dbd_transaction_mode_set`](../../docs/core_catalog/bindings/db.lm2#L21584):**

  ```lm2
  db\sql\apr_util\dbd_transaction_mode_set(input_driver input_trans input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_dbd.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-269)

  Источник: [apr_dbd.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L252) · [apr_dbd.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L259)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_3f9f461b6f2e2de6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_transaction_start`](../../docs/core_catalog/bindings/db.lm2#L21781)

  apr_dbd_transaction_start: начать транзакцию. Может быть, нет операции.

  **Результат:** 0 для кода успеха или ошибки.

  **Форма вызова [`apr_dbd_transaction_start`](../../docs/core_catalog/bindings/db.lm2#L21781):**

  ```lm2
  db\sql\apr_util\dbd_transaction_start(input_driver input_pool input_handle input_trans)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_dbd.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-242)

  Источник: [apr_dbd.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L207) · [apr_dbd.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L221)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_737c2c23dc136946).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\commit_hook`](../../docs/core_catalog/bindings/db.lm2#L27493)

  * CAPI3REF: callback уведомлений о фиксации и откате * METHOD: sqlite3 * * ^Интерфейс sqlite3_commit_hook() регистрирует callback *, которая будет вызываться всякий раз, когда транзакция [COMMIT | совершено]. * ^Любой callback, установленный предыдущим вызовом sqlite3_commit_hook() * для того же соединения с базой данных, переопределяется. * ^Интерфейс sqlite3_rollback_hook() регистрирует callback, * которая будет вызываться всякий раз, когда транзакция [ROLLBACK | откатился назад]. * ^Любой callback, установленный предыдущим вызовом sqlite3_rollback_hook() * для того же соединения с базой данных, переопределяется. * ^argument pArg передается callback. * ^Если callback function фиксации фиксации возвращает ненулевое значение, * тогда фиксация преобразуется в откат. * * ^function sqlite3_commit_hook(D,C,P) и sqlite3_rollback_hook(D,C,P) * возвращают argument P из предыдущего вызова той же function * в том же [подключении к базе данных] D, или NULL для * первого вызова каждой function в D. * * callback фиксации и отката не являются реентерабельными. * Реализация callback не должна делать ничего, что могло бы изменить * соединение с базой данных, вызвавшее callback. Любые действия * по изменению соединения с базой данных должны быть отложены до тех пор, пока * не завершится вызов [sqlite3_step()], который в первую очередь инициировал фиксацию * или откат. * Обратите внимание, что выполнение любых других операторов SQL, включая операторы SELECT, * или простой вызов [sqlite3_prepare_v2()] и [sqlite3_step()] изменит * соединения с базой данных по смыслу "modify" в этом параграфе. * * ^Регистрация function NULL отключает callback. * * ^Когда процедура callback перехватчика фиксации возвращает ноль, операция [COMMIT] * может продолжаться в обычном режиме. ^Если хук фиксации * возвращает ненулевое значение, то [COMMIT] преобразуется в [ROLLBACK]. * ^Хук отката вызывается при откате, который является результатом * хука фиксации, возвращающего ненулевое значение, как и при любом другом откате. * * ^Для целей настоящего API считается, что транзакция была * откатана, если выполняется явный оператор "ROLLBACK" или * ошибка или ограничение вызывают неявный откат. * ^callback отката не вызывается, если транзакция * автоматически откатывается из-за закрытия соединения с базой данных. * * См. также интерфейс [sqlite3_update_hook()].

  **Форма вызова [`sqlite3_commit_hook`](../../docs/core_catalog/bindings/db.lm2#L27493):**

  ```lm2
  db\sql\sqlite3\commit_hook(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:190723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190723)

  Источник: [sqlite3.h:7164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7164) · [sqlite3.h:7211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7211)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_18b9c5930973fb5a).

  **По теме:** [DevDocs: sqlite3_commit_hook](https://devdocs.io/sqlite/c3ref/commit_hook) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_commit_hook](https://www.sqlite.org/c3ref/commit_hook.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\get_autocommit`](../../docs/core_catalog/bindings/db.lm2#L28854)

  * CAPI3REF: проверка режима автоматической фиксации * KEYWORDS: {режим автоматической фиксации} * METHOD: sqlite3 * * ^Интерфейс sqlite3_get_autocommit() возвращает ненулевое значение или * ноль, если данное соединение с базой данных находится или не находится в режиме автоматической фиксации * соответственно. ^Режим автофиксации включен по умолчанию. * ^Режим автофиксации отключается оператором [BEGIN]. * ^Режим автофиксации повторно включается с помощью [COMMIT] или [ROLLBACK]. * * Если в операторе в транзакции, состоящей из нескольких операторов, * возникают определенные виды ошибок (ошибки, включая [SQLITE_FULL], [SQLITE_IOERR], * [SQLITE_NOMEM], [SQLITE_BUSY],  и [SQLITE_INTERRUPT]), * транзакция может быть автоматически отменена. Единственный способ * узнать, автоматически ли SQLite откатил транзакцию после * ошибки, — это использовать эту function. * * Если другой thread изменит статус автофиксации соединения с базой данных * во время работы этой процедуры, то return value * будет неопределенным.

  **Форма вызова [`sqlite3_get_autocommit`](../../docs/core_catalog/bindings/db.lm2#L28854):**

  ```lm2
  db\sql\sqlite3\get_autocommit(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:192354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192354)

  Источник: [sqlite3.c:192348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192348) · [sqlite3.h:6996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6996)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_1c39635259c472c1).

  **По теме:** [DevDocs: sqlite3_get_autocommit](https://devdocs.io/sqlite/c3ref/get_autocommit) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_get_autocommit](https://www.sqlite.org/c3ref/get_autocommit.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\rollback_hook`](../../docs/core_catalog/bindings/db.lm2#L27557)

  **Форма вызова [`sqlite3_rollback_hook`](../../docs/core_catalog/bindings/db.lm2#L27557):**

  ```lm2
  db\sql\sqlite3\rollback_hook(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:190773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190773)

  Источник: [sqlite3.h:7212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7212) · [sqlite3.c:190774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190774)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_8541dc0d6cda2251).

  **По теме:** [DevDocs: sqlite3_rollback_hook](https://devdocs.io/sqlite/c3ref/commit_hook) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_rollback_hook](https://www.sqlite.org/c3ref/commit_hook.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

### Резервное копирование

| Аргументы | Назначение и использование |
| --- | --- |
| `p`, `pDest`, `zDestName`, `pSource`, `zSourceName`, `nPage` | Соединения и имена баз назначения/источника. p — объект backup, nPage — число страниц для одного шага; отрицательное значение просит перенести все оставшиеся страницы. |

- [`db\sql\backup_finish`](../../docs/core_catalog/bindings/db.lm2#L29019)

  * Освободите все ресурсы, связанные с handle sqlite3_backup*.

  **Форма вызова [`sqlite3_backup_finish`](../../docs/core_catalog/bindings/db.lm2#L29019):**

  ```lm2
  db\sql\sqlite3\backup_finish(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:84986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-84986)

  Источник: [sqlite3.c:84983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L84983) · [sqlite3.h:9843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9843)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_848f9f2442847981).

  **По теме:** [DevDocs: sqlite3_backup_finish](https://devdocs.io/sqlite/c3ref/backup_finish) · [Википедия: Резервное копирование](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B7%D0%B5%D1%80%D0%B2%D0%BD%D0%BE%D0%B5_%D0%BA%D0%BE%D0%BF%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_backup_finish](https://www.sqlite.org/c3ref/backup_finish.html#sqlite3backupfinish) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\backup_init`](../../docs/core_catalog/bindings/db.lm2#L26270)

  * CAPI3REF: онлайн-резервное копирование API. * * Резервная копия API копирует содержимое одной базы данных в другую. * Это полезно либо для создания резервных копий баз данных, либо для * копирования баз данных в memory в постоянные файлы или из них. * * См. также: [Использование SQLite Online Backup API] * * ^SQLite сохраняет открытой транзакцию записи в целевом файле базы данных * на время операции резервного копирования. * ^Исходная база данных заблокирована для чтения только во время чтения; * он не заблокирован постоянно на протяжении всей операции резервного копирования. * ^Таким образом, резервное копирование может выполняться для активной исходной базы данных, * не препятствуя другим соединениям с базой данных * читать или записывать в исходную базу данных во время резервного копирования. * * ^(Для выполнения операции резервного копирования: * <ol> * <li> sqlite3_backup_init()  вызывается один раз для инициализации * резервной копии, * <li> sqlite3_backup_step()  вызывается один или несколько раз для передачи * данных между двумя базами данных и, наконец, * <li> sqlite3_backup_finish()  вызывается для освобождения всех ресурсов, * связанных с операцией резервного копирования. * </ol>)^ * Каждому успешному вызову sqlite3_backup_init() должен соответствовать ровно один вызов sqlite3_backup_finish(). * * [[sqlite3_backup_init()]] sqlite3_backup_init() * * ^Arguments D и N в sqlite3_backup_init(D,N,S,M) задают соответственно * [database connection] целевой database * и её имя. * ^Имя database — "main" для основной database, "temp" для * временной database или имя, указанное после keyword AS в * statement [ATTACH] для присоединённой database. * ^argument S и M, передаваемые в * sqlite3_backup_init(D,N,S,M), идентифицируют [соединение с базой данных] * и имя базы данных-источника соответственно. * ^Источник и пункт назначения [подключения к базе данных] (parameter S и D) * должны быть разными, иначе sqlite3_backup_init(D,N,S,M) завершится с * ошибкой. * * ^Вызов sqlite3_backup_init() завершится неудачей и вернет NULL, если * уже открыта транзакция чтения или чтения-записи в * целевой базе данных. * * ^Если ошибка возникает внутри sqlite3_backup_init(D,N,S,M), то NULL * возвращается, а error code и сообщение об ошибке сохраняются в * месте назначения [соединение с базой данных] D. * ^error code и сообщение о неудачном вызове sqlite3_backup_init() * можно получить с помощью [sqlite3_errcode()], [sqlite3_errmsg()], and/или * function [sqlite3_errmsg16()]. * ^Успешный вызов sqlite3_backup_init() возвращает pointer на object * [sqlite3_backup]. * ^object [sqlite3_backup] может использоваться с function sqlite3_backup_step() и * sqlite3_backup_finish() для выполнения указанной * операции резервного копирования. * * [[sqlite3_backup_step()]] sqlite3_backup_step() * * ^function sqlite3_backup_step(B,N) скопирует до N страниц между * исходной и целевой базами данных, указанными в [sqlite3_backup] object B. * ^Если N отрицательно, копируются все оставшиеся исходные страницы. * ^Если sqlite3_backup_step(B,N) успешно копирует N страниц и осталось * еще скопировать страницы, то function возвращает [SQLITE_OK]. * ^Если sqlite3_backup_step(B,N) успешно завершает копирование всех страниц * из источника в место назначения, он возвращает [SQLITE_DONE]. * ^Если при выполнении sqlite3_backup_step(B,N) возникает ошибка, * то возвращается [error code]. ^Помимо [SQLITE_OK] и * [SQLITE_DONE], вызов sqlite3_backup_step() может вернуть [SQLITE_READONLY], * [SQLITE_NOMEM], [SQLITE_BUSY], [SQLITE_LOCKED],  или * [SQLITE_IOERR_ACCESS | SQLITE_IOERR_XXX] расширенный error code. * * ^(sqlite3_backup_step() может вернуть [SQLITE_READONLY], если * <ol> * <li>  целевая база данных была открыта read-only, или * <li> целевая база данных использует журнал упреждающей записи * и размеры целевой и исходной страниц различаются, или * <li> целевая база данных является базой данных в memory и * размеры целевой и исходной страниц различаются. * </ol>)^ * * ^Если sqlite3_backup_step() не может получить необходимую lock файловой системы, * то [sqlite3_busy_handler | function busy-handler] * вызывается (если она указана). ^ Если * обработчик занятости возвращает ненулевое значение до того, как lock становится доступной, то * [SQLITE_BUSY] возвращается вызывающей стороне. ^В этом случае вызов * sqlite3_backup_step() можно повторить позже. ^Если источник * [соединение с базой данных] * используется для записи в исходную базу данных при вызове sqlite3_backup_step() *, то [SQLITE_LOCKED] возвращается немедленно. ^ Опять же, в этом * случае вызов sqlite3_backup_step() можно повторить позже. ^(Если возвращается * [SQLITE_IOERR_ACCESS | SQLITE_IOERR_XXX], [SQLITE_NOMEM], or * [SQLITE_READONLY], то * нет смысла повторять вызов sqlite3_backup_step(). Эти * ошибки считаются фатальными.)^ Приложение должно признать *, что операция резервного копирования не удалась, и передать handle операции резервного копирования * в sqlite3_backup_finish() для освобождения связанных ресурсов. * * ^Первый вызов sqlite3_backup_step() получает исключительную lock * файла назначения. ^Исключительная lock не снимается до тех пор, пока * не будет вызвана sqlite3_backup_finish() или не завершится операция резервного копирования * и sqlite3_backup_step() не вернет [SQLITE_DONE]. ^Каждый вызов * sqlite3_backup_step() получает [общую lock] исходной базы данных, которая * действует в течение всего времени вызова sqlite3_backup_step(). * ^Поскольку исходная база данных не блокируется между вызовами * sqlite3_backup_step(), исходная база данных может быть изменена в середине * процесса резервного копирования. ^Если исходная база данных изменена * внешним процессом или через соединение с базой данных, отличное от того, которое * используется операцией резервного копирования, то резервное копирование будет автоматически * перезапущено при следующем вызове sqlite3_backup_step(). ^Если исходная * база данных изменена с использованием того же соединения с базой данных, которое используется * при операции резервного копирования, то резервная база данных * автоматически обновляется в то же время. * * [[sqlite3_backup_finish()]] sqlite3_backup_finish() * * Когда sqlite3_backup_step() вернул [SQLITE_DONE] или когда * приложение хочет отказаться от операции резервного копирования, приложение * должно уничтожить [sqlite3_backup], передав его в sqlite3_backup_finish(). * ^Интерфейсы sqlite3_backup_finish() освобождают все * ресурсы, связанные с object [sqlite3_backup]. * ^Если sqlite3_backup_step() еще не вернул [SQLITE_DONE], то любая * активная транзакция записи в целевой базе данных откатывается. * object [sqlite3_backup] недействителен * и не может использоваться после вызова sqlite3_backup_finish(). * * ^Значение, возвращаемое sqlite3_backup_finish, равно [SQLITE_OK], если * sqlite3_backup_step() не произошло ошибок, независимо от того, * sqlite3_backup_step() завершена или нет. * ^Если во время любого предыдущего * sqlite3_backup_step() вызова того же object [sqlite3_backup] возникла ситуация нехватки memory или ошибка IO, то * sqlite3_backup_finish() возвращает соответствующий [error code]. * * ^Возврат [SQLITE_BUSY] или [SQLITE_LOCKED] из sqlite3_backup_step() * не является постоянной ошибкой и не влияет на return value * sqlite3_backup_finish(). * * [[sqlite3_backup_remaining()]] [[sqlite3_backup_pagecount()]] * sqlite3_backup_remaining()  и sqlite3_backup_pagecount() * * ^Процедура sqlite3_backup_remaining() возвращает количество страниц, * которые еще необходимо сохранить в резервной копии. вывод самого последнего sqlite3_backup_step(). * ^Процедура sqlite3_backup_pagecount() возвращает общее количество страниц * в исходной базе данных по завершении самого последнего * sqlite3_backup_step(). * ^(Значения, возвращаемые этими function, обновляются только с помощью * sqlite3_backup_step(). Если исходная база данных изменена таким образом, что * меняет размер исходной базы данных или количество оставшихся страниц, * эти изменения не отражаются в выводе sqlite3_backup_pagecount() * и sqlite3_backup_remaining() до следующего * sqlite3_backup_step().)^ * * Параллельное использование базы данных handle * * ^Источник [соединение с базой данных] может использоваться приложением для других * целей во время операции резервного копирования. или инициализируется. * ^Если SQLite скомпилирован и настроен для поддержки потоковобезопасных * соединений с базой данных, то соединение с исходной базой данных может использоваться * одновременно из других thread. * * Однако приложение должно гарантировать, что назначение * [соединение с базой данных] не будет передано какому-либо другому API (любым thread) после * sqlite3_backup_init() и до соответствующего вызова * sqlite3_backup_finish(). SQLite в настоящее время не проверяет *, обращается ли приложение к месту назначения [подключение к базе данных] * и поэтому error code не сообщается, но операции, тем не менее, могут работать неправильно *. Использование соединения с целевой базой данных во время * резервного копирования также может привести к взаимоблокировке mutex. * * При работе в [режиме общего cache] приложение должно * гарантировать, что общий cache, используемый целевой базой данных *, не будет доступен во время резервного копирования. На практике это означает, * что приложение должно гарантировать, что к файлу диска, на котором * создается резервная копия, не будет доступа ни для одного соединения внутри процесса, * а не только для конкретного соединения, которое было передано в sqlite3_backup_init(). * * Сам object [sqlite3_backup] частично потокобезопасен. Несколько * thread могут безопасно выполнять несколько одновременных вызовов sqlite3_backup_step(). * Однако API sqlite3_backup_remaining() и sqlite3_backup_pagecount() *, строго говоря, не являются потокобезопасными. Если они вызываются * в то же время, когда другой thread вызывает sqlite3_backup_step(), * возможно, что они возвращают недопустимые значения. * * Альтернативы использованию резервной копии API * * Другие методы безопасного создания согласованной резервной копии базы данных SQLite * включают: * * <ul> * <li> The [VACUUM INTO] command. * <li> Утилита [sqlite3_rsync]. * </ul>

  **Форма вызова [`sqlite3_backup_init`](../../docs/core_catalog/bindings/db.lm2#L26270):**

  ```lm2
  db\sql\sqlite3\backup_init(input_pDest input_zDestName input_pSource input_zSourceName)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:84529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-84529)

  Источник: [sqlite3.h:9640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9640) · [sqlite3.h:9836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9836)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_47dbd8a055218cee).

  **По теме:** [DevDocs: sqlite3_backup_init](https://devdocs.io/sqlite/c3ref/backup_finish) · [Википедия: Резервное копирование](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B7%D0%B5%D1%80%D0%B2%D0%BD%D0%BE%D0%B5_%D0%BA%D0%BE%D0%BF%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_backup_init](https://www.sqlite.org/c3ref/backup_finish.html#sqlite3backupinit) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\backup_pagecount`](../../docs/core_catalog/bindings/db.lm2#L29025)

  * Возвращает общее количество страниц в исходной базе данных на момент * самого последнего вызова sqlite3_backup_step().

  **Форма вызова [`sqlite3_backup_pagecount`](../../docs/core_catalog/bindings/db.lm2#L29025):**

  ```lm2
  db\sql\sqlite3\backup_pagecount(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:85056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-85056)

  Источник: [sqlite3.c:85052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L85052) · [sqlite3.h:9845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9845)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_634eb57b6bb82d58).

  **По теме:** [DevDocs: sqlite3_backup_pagecount](https://devdocs.io/sqlite/c3ref/backup_finish) · [Википедия: Резервное копирование](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B7%D0%B5%D1%80%D0%B2%D0%BD%D0%BE%D0%B5_%D0%BA%D0%BE%D0%BF%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_backup_pagecount](https://www.sqlite.org/c3ref/backup_finish.html#sqlite3backuppagecount) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\backup_remaining`](../../docs/core_catalog/bindings/db.lm2#L29031)

  * Возвращает количество страниц, подлежащих резервному копированию, на момент последнего * вызова sqlite3_backup_step().

  **Форма вызова [`sqlite3_backup_remaining`](../../docs/core_catalog/bindings/db.lm2#L29031):**

  ```lm2
  db\sql\sqlite3\backup_remaining(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:85042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-85042)

  Источник: [sqlite3.c:85038](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L85038) · [sqlite3.h:9844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9844)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_8e71cdc34bef7cba).

  **По теме:** [DevDocs: sqlite3_backup_remaining](https://devdocs.io/sqlite/c3ref/backup_finish) · [Википедия: Резервное копирование](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B7%D0%B5%D1%80%D0%B2%D0%BD%D0%BE%D0%B5_%D0%BA%D0%BE%D0%BF%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_backup_remaining](https://www.sqlite.org/c3ref/backup_finish.html#sqlite3backupremaining) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\backup_step`](../../docs/core_catalog/bindings/db.lm2#L25291)

  * Скопируйте страницы nPage из исходного b-дерева в место назначения.

  **Форма вызова [`sqlite3_backup_step`](../../docs/core_catalog/bindings/db.lm2#L25291):**

  ```lm2
  db\sql\sqlite3\backup_step(input_p input_nPage)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:84713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-84713)

  Источник: [sqlite3.c:84710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L84710) · [sqlite3.h:9842](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9842)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_2b921eceea567b06).

  **По теме:** [DevDocs: sqlite3_backup_step](https://devdocs.io/sqlite/c3ref/backup_finish) · [Википедия: Резервное копирование](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B7%D0%B5%D1%80%D0%B2%D0%BD%D0%BE%D0%B5_%D0%BA%D0%BE%D0%BF%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_backup_step](https://www.sqlite.org/c3ref/backup_finish.html#sqlite3backupstep) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

### Snapshots и сериализация

| Аргументы | Назначение и использование |
| --- | --- |
| `db` | Открытое соединение с базой данных, в котором выполняется операция. |
| `db`, `zSchema`, `zDb`, `ppSnapshot`, `pSnapshot`, `p1`, `p2`, `arg1` | Соединение и имя схемы, получаемый/открываемый snapshot либо два snapshots для сравнения. В sqlite3_snapshot_free arg1 — освобождаемый snapshot. |

- [`db\sql\snapshot_cmp`](../../docs/core_catalog/bindings/db.lm2#L29306)

  * CAPI3REF: Сравните возраст двух handle моментальных снимков. * METHOD: sqlite3_snapshot * * Интерфейс sqlite3_snapshot_cmp(P1, P2)  используется для сравнения возраста * двух действительных handle моментальных снимков. * * Если два handle снимка не связаны с одним и тем же * файлом базы данных, результат сравнения не определен. * * Кроме того, результат сравнения действителен только в том случае, если * оба handle моментального снимка были получены путем вызова sqlite3_snapshot_get() с момента * последнего удаления файла wal. Файл wal удаляется, когда база данных * возвращается в режим отката или когда количество клиентов * базы данных падает до нуля. Если какой-либо handle моментального снимка был получен до того, как * файл wal был последний раз удален, значение, возвращаемое этой function *, не определено. * * В противном случае этот API возвращает отрицательное значение, если P1 ссылается на * более старый снимок, чем P2, ноль, если два handle ссылаются на один и тот же снимок * базы данных, и положительное значение, если P1 является более новым снимком, чем P2. * * Этот интерфейс доступен только в том случае, если SQLite скомпилирован с опцией * [SQLITE_ENABLE_SNAPSHOT].

  **Форма вызова [`sqlite3_snapshot_cmp`](../../docs/core_catalog/bindings/db.lm2#L29306):**

  ```lm2
  db\sql\sqlite3\snapshot_cmp(input_p1 input_p2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:71531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-71531)

  Источник: [sqlite3.c:71527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L71527) · [sqlite3.h:11163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11163)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_cad4b378a2cf8565).

  **По теме:** [DevDocs: sqlite3_snapshot_cmp](https://devdocs.io/sqlite/c3ref/snapshot_cmp) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_snapshot_cmp](https://www.sqlite.org/c3ref/snapshot_cmp.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\snapshot_free`](../../docs/core_catalog/bindings/db.lm2#L29291)

  * CAPI3REF: Уничтожить снимок * DESTRUCTOR: sqlite3_snapshot * * ^Интерфейс [sqlite3_snapshot_free(P)] уничтожает [sqlite3_snapshot] P. * Приложение должно в конечном итоге освободить каждый object [sqlite3_snapshot] *, используя эту процедуру, чтобы избежать утечки memory. * * Интерфейс [sqlite3_snapshot_free()] доступен только тогда, когда используется * опция времени компиляции [SQLITE_ENABLE_SNAPSHOT].

  **Форма вызова [`sqlite3_snapshot_free`](../../docs/core_catalog/bindings/db.lm2#L29291):**

  ```lm2
  db\sql\sqlite3\snapshot_free(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:193569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193569)

  Источник: [sqlite3.c:193566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L193566) · [sqlite3.h:11150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11150)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_36de700cd1d32470).

  **По теме:** [DevDocs: sqlite3_snapshot_free](https://devdocs.io/sqlite/c3ref/snapshot_free) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_snapshot_free](https://www.sqlite.org/c3ref/snapshot_free.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\snapshot_get`](../../docs/core_catalog/bindings/db.lm2#L26250)

  * CAPI3REF: Запись снимка базы данных * CONSTRUCTOR: sqlite3_snapshot * * ^Интерфейс [sqlite3_snapshot_get(D,S,P)] пытается создать * новый object [sqlite3_snapshot], который записывает текущее состояние * схемы S в соединении с базой данных D. ^В случае успеха интерфейс * [sqlite3_snapshot_get(D,S,P)] записывает pointer на вновь созданный * object [sqlite3_snapshot] в *P и возвращает SQLITE_OK. * Если на схеме S еще нет открытой транзакции чтения, * когда вызывается эта function, она открывается автоматически. * * Если этой function открывается транзакция чтения, то гарантируется, * что возвращенный object моментального снимка не может быть признан недействительным средством записи * базы данных или контрольным pointer до тех пор, пока транзакция чтения не будет закрыта. Это * не гарантируется, если транзакция чтения уже открыта на момент вызова этой * function. В этом случае любая последующая операция записи или контрольной точки * в базе данных может сделать недействительным handle возвращенного снимка, * даже если транзакция чтения остается открытой. * * Для успешного выполнения этой function должно выполняться следующее. Если какое-либо из * следующих утверждений ложно при вызове sqlite3_snapshot_get() *, возвращается SQLITE_ERROR. В этом случае окончательное значение *P не определено *. * * <ul> * <li> handle базы данных не должен находиться в [режиме автофиксации]. * * <li> Схема S [подключения к базе данных] D должна быть базой данных [режим WAL]. * * <li> Не должно быть открытой транзакции записи в схеме S соединения базы данных * D. * * <li> Одна или несколько транзакций должны быть записаны в текущий * файл wal, поскольку он был создан на диске (любым соединением). Это означает, * что моментальный снимок базы данных в режиме wal без файла wal невозможно сделать сразу после ее первого открытия. Сначала в него должна быть записана хотя бы одна транзакция*. * </ul> * * Эта function также может возвращать SQLITE_NOMEM. Если он вызывается с * handle базы данных в режиме автофиксации, но завершается неудачно по какой-либо другой причине, * будет ли открыта транзакция чтения в схеме S, не определено. * * object [sqlite3_snapshot], возвращенный в результате успешного вызова * [sqlite3_snapshot_get()], должен быть освобожден с помощью [sqlite3_snapshot_free()] * во избежание утечки memory. * * Интерфейс [sqlite3_snapshot_get()] доступен только при использовании опции * [SQLITE_ENABLE_SNAPSHOT] времени компиляции.

  **Форма вызова [`sqlite3_snapshot_get`](../../docs/core_catalog/bindings/db.lm2#L26250):**

  ```lm2
  db\sql\sqlite3\snapshot_get(input_db input_zSchema input_ppSnapshot)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:193442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193442)

  Источник: [sqlite3.c:193438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L193438) · [sqlite3.h:11044](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11044)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_d304c51f744ac869).

  **По теме:** [DevDocs: sqlite3_snapshot_get](https://devdocs.io/sqlite/c3ref/snapshot_get) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_snapshot_get](https://www.sqlite.org/c3ref/snapshot_get.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\snapshot_open`](../../docs/core_catalog/bindings/db.lm2#L26308)

  * CAPI3REF: Запуск транзакции чтения для исторического снимка * METHOD: sqlite3_snapshot * * ^Интерфейс [sqlite3_snapshot_open(D,S,P)] либо запускает новую транзакцию чтения *, либо обновляет существующую для схемы S * [соединение с базой данных] D так, что транзакция чтения ссылается на * исторический [снимок] P, а не на самое последнее изменение в * базе данных. ^Интерфейс [sqlite3_snapshot_open()] возвращает SQLITE_OK * в случае успеха или соответствующий [error code] в случае неудачи. * * ^Для успеха соединение с базой данных не должно * находиться в [режиме автофиксации] при вызове [sqlite3_snapshot_open(D,S,P)]. Если * уже открыта транзакция чтения в схеме S, то handle базы данных * не должен иметь активных операторов (инструкции SELECT, которые были переданы * в sqlite3_step(), но не в sqlite3_reset() или sqlite3_finalize()). * SQLITE_ERROR , возвращаются, если любое из этих условий нарушено, или * если схема S не существует, или если object моментального снимка недействителен. * * ^A Вызов sqlite3_snapshot_open() не сможет открыться, если указанный * снимок был перезаписан [контрольной точкой]. В этом случае * SQLITE_ERROR_SNAPSHOT * * Если при вызове этой function уже есть открытая транзакция чтения, то та же транзакция чтения остается открытой (в том же * снимке базы данных), если возвращается SQLITE_ERROR, SQLITE_BUSY  или SQLITE_ERROR_SNAPSHOT *. Если возвращается другой error code. пример SQLITE_PROTOCOL или error code * SQLITE_IOERR - тогда окончательное состояние * транзакции чтения не определено. Если возвращается SQLITE_OK, то * транзакция чтения теперь открыта для снимка базы данных P. * * ^(Вызов [sqlite3_snapshot_open(D,S,P)] завершится неудачей, если * соединение с базой данных D не знает, что файл базы данных для. * схема S находится в [режиме WAL]. Соединение с базой данных может не знать *, что файл базы данных находится в [режиме WAL], если ранее не было * операций ввода-вывода в этом соединении с базой данных или если база данных перешла в [режим WAL] * после последнего ввода-вывода в соединении с базой данных.)^ * (Подсказка: запустите "[PRAGMA application_id]" для нового * открытого соединения с базой данных, чтобы подготовить его к использованию снимков.) * * Интерфейс [sqlite3_snapshot_open()] доступен только при использовании * [SQLITE_ENABLE_SNAPSHOT] параметра времени компиляции.

  **Форма вызова [`sqlite3_snapshot_open`](../../docs/core_catalog/bindings/db.lm2#L26308):**

  ```lm2
  db\sql\sqlite3\snapshot_open(input_db input_zSchema input_pSnapshot)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:193482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193482)

  Источник: [sqlite3.c:193479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L193479) · [sqlite3.h:11101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11101)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_9c09a16711476334).

  **По теме:** [DevDocs: sqlite3_snapshot_open](https://devdocs.io/sqlite/c3ref/snapshot_open) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_snapshot_open](https://www.sqlite.org/c3ref/snapshot_open.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\snapshot_recover`](../../docs/core_catalog/bindings/db.lm2#L25790)

  * CAPI3REF: восстановление снимков из файла wal * METHOD: sqlite3_snapshot * * Если [файл WAL] остается на диске после закрытия всех соединений с базой данных * (либо с помощью [SQLITE_FCNTL_PERSIST_WAL] [управления файлами] *, либо потому, что последний процесс, открывавший базу данных, завершился без * вызова [sqlite3_close()]) и впоследствии открывается * новое соединение с этой базой данных и [файлом WAL], интерфейс [sqlite3_snapshot_open()] * сможет открыть только последнюю транзакцию, добавленную в файл WAL *, даже если файл WAL содержит другие действительные транзакции. * * Эта function пытается сканировать файл WAL, связанный с базой данных zDb * handle базы данных db, и сделать все действительные снимки доступными для * sqlite3_snapshot_open(). Это ошибка, если в базе данных уже открыта * транзакция чтения или если база данных не является * базой данных режима WAL. * * SQLITE_OK возвращается в случае успеха или error code SQLite в противном случае. * * Этот интерфейс доступен только в том случае, если SQLite скомпилирован с опцией * [SQLITE_ENABLE_SNAPSHOT].

  **Форма вызова [`sqlite3_snapshot_recover`](../../docs/core_catalog/bindings/db.lm2#L25790):**

  ```lm2
  db\sql\sqlite3\snapshot_recover(input_db input_zDb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:193538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-193538)

  Источник: [sqlite3.c:193534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L193534) · [sqlite3.h:11193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11193)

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

- [`db\sql\wal_autocheckpoint`](../../docs/core_catalog/bindings/db.lm2#L26926)

  * CAPI3REF: Настройка автоматической контрольной точки * METHOD: sqlite3 * * ^[sqlite3_wal_autocheckpoint(D,N)] — это оболочка вокруг * [sqlite3_wal_hook()], которая приводит к тому, что любая база данных в [подключение к базе данных] D * автоматически переходит в [контрольную точку] * после фиксации транзакции, если в ней есть N или * больше frame. [журнал упреждающей записи]. ^Передача нуля или * отрицательного значения в качестве parameter N полностью отключает автоматические * контрольные точки. * * ^callback, зарегистрированный этой function, заменяет любой существующий callback, * зарегистрированный с помощью [sqlite3_wal_hook()]. ^Аналогично, регистрация callback * с помощью [sqlite3_wal_hook()] отключает механизм автоматической проверки *, настроенный этой function. * * ^[прагма wal_autocheckpoint] может использоваться для вызова этого интерфейса * из SQL. * * ^Проверочные точки, инициируемые этим механизмом: * [sqlite3_wal_checkpoint_v2|PASSIVE]. * * ^Каждое новое [подключение к базе данных] по умолчанию включает автоматическую контрольную точку * с порогом 1000 или [SQLITE_DEFAULT_WAL_AUTOCHECKPOINT] * страниц. * * ^Использование этого интерфейса необходимо только в том случае, если настройка по умолчанию * окажется неоптимальной для конкретного приложения.

  **Форма вызова [`sqlite3_wal_autocheckpoint`](../../docs/core_catalog/bindings/db.lm2#L26926):**

  ```lm2
  db\sql\sqlite3\wal_autocheckpoint(input_db input_N)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:190882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190882)

  Источник: [sqlite3.c:190871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190871) · [sqlite3.h:10097](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10097)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_80d10de21a109dd1).

  **По теме:** [DevDocs: sqlite3_wal_autocheckpoint](https://devdocs.io/sqlite/c3ref/wal_autocheckpoint) · [Википедия: Упреждающая журнализация](https://ru.wikipedia.org/wiki/%D0%A3%D0%BF%D1%80%D0%B5%D0%B6%D0%B4%D0%B0%D1%8E%D1%89%D0%B0%D1%8F_%D0%B6%D1%83%D1%80%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_wal_autocheckpoint](https://www.sqlite.org/c3ref/wal_autocheckpoint.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\wal_checkpoint`](../../docs/core_catalog/bindings/db.lm2#L25801)

  * CAPI3REF: контрольная точка базы данных * METHOD: sqlite3 * * ^(sqlite3_wal_checkpoint(D,X) эквивалентен * [sqlite3_wal_checkpoint_v2](D,X,[SQLITE_CHECKPOINT_PASSIVE],0,0).)^ * * Вкратце, sqlite3_wal_checkpoint(D,X) вызывает содержимое в * [Журнал упреждающей записи] для базы данных X в [подключении к базе данных] D должен быть * перенесен в файл базы данных и для * сброса журнала упреждающей записи. Дополнительную * информацию см. в документации по [контрольным точкам]. * * Этот интерфейс был единственным способом вызвать * контрольную точку. Но затем был добавлен более новый и более мощный интерфейс [sqlite3_wal_checkpoint_v2()] *. Этот интерфейс сохранен для * обратной совместимости и для удобства * запустить callback, но для которого не требуются все возможности (и соответствующие * усложнения) [sqlite3_wal_checkpoint_v2()].

  **Форма вызова [`sqlite3_wal_checkpoint`](../../docs/core_catalog/bindings/db.lm2#L25801):**

  ```lm2
  db\sql\sqlite3\wal_checkpoint(input_db input_zDb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:191003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-191003)

  Источник: [sqlite3.c:190998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L190998) · [sqlite3.h:10129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10129)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_0a1c8391469b1256).

  **По теме:** [DevDocs: sqlite3_wal_checkpoint](https://devdocs.io/sqlite/c3ref/wal_checkpoint) · [Википедия: Упреждающая журнализация](https://ru.wikipedia.org/wiki/%D0%A3%D0%BF%D1%80%D0%B5%D0%B6%D0%B4%D0%B0%D1%8E%D1%89%D0%B0%D1%8F_%D0%B6%D1%83%D1%80%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_wal_checkpoint](https://www.sqlite.org/c3ref/wal_checkpoint.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\wal_checkpoint_v2`](../../docs/core_catalog/bindings/db.lm2#L26070)

  * CAPI3REF: контрольная точка базы данных * METHOD: sqlite3 * * ^(Интерфейс sqlite3_wal_checkpoint_v2(D,X,M,L,C) запускает операцию контрольной точки * для базы данных X [подключение к базе данных] D в режиме M. Информация о состоянии * записывается обратно в integer, на которые указывают L и C.)^ * ^(parameter M должен быть допустимым [контрольная точка mode]:)^ * * <dl> * <dt>SQLITE_CHECKPOINT_PASSIVE<dd> * ^Проверьте как можно больше frame, не дожидаясь завершения операций чтения или записи базы данных, затем синхронизируйте файл базы данных, если все frame * в журнале были отмечены контрольными точками. ^callback обработчика занятости * никогда не вызывается в режиме SQLITE_CHECKPOINT_PASSIVE. * ^С другой стороны, пассивный режим может оставить контрольную точку незавершенной, * если есть одновременные операции чтения или записи. * * <dt>SQLITE_CHECKPOINT_FULL<dd> * ^Этот режим блокируется (он вызывает * [sqlite3_busy_handler|callback обработчика занятости]) до тех пор, пока не исчезнет * модуль записи базы данных и все читатели не начнут читать из самого последнего * снимка базы данных. ^Затем он проверяет все frame в файле журнала и синхронизирует * файл базы данных. ^Этот режим блокирует новые средства записи базы данных, * но новым читателям базы данных разрешено беспрепятственно продолжать работу. * * <dt>SQLITE_CHECKPOINT_RESTART<dd> * ^Этот режим работает так же, как SQLITE_CHECKPOINT_FULL, с тем дополнением, * что после проверки файла журнала он блокируется (вызывает * [callback обработчика занятости]) * до тех пор, пока все читатели не будут читать только из файла базы данных. ^Это гарантирует, * что следующий автор перезапустит файл журнала с самого начала. * ^Как и SQLITE_CHECKPOINT_FULL, этот режим блокирует новые * попытки записи базы данных, пока они ожидаются, но не препятствует чтению. * * <dt>SQLITE_CHECKPOINT_TRUNCATE<dd> * ^Этот режим работает так же, как и SQLITE_CHECKPOINT_RESTART, с тем * дополнением, что он также обрезает файл журнала до нуля непосредственно перед * успешным возвратом. * * <dt>SQLITE_CHECKPOINT_NOOP<dd> * ^Этот режим всегда проверяет нулевые frame. Единственная причина для вызова * контрольной точки NOOP — доступ к значениям, возвращаемым * sqlite3_wal_checkpoint_v2() через выходные parameter *pnLog и *pnCkpt. * </dl> * * ^Если pnLog не NULL, то *pnLog устанавливается на общее количество frame в * файл журнала или в -1, если контрольная точка не может быть запущена из-за * ошибки или потому, что база данных не находится в [режиме WAL]. ^ Если pnCkpt не * NULL, то *pnCkpt устанавливается на общее количество frame с контрольными точками в * файле журнала (включая те, которые уже были отмечены контрольными точками до вызова function *) или на -1, если контрольная точка не может быть запущена из-за ошибки или * потому что база данных не находится в базе данных. Режим WAL. ^Обратите внимание, что после успешного * завершения SQLITE_CHECKPOINT_TRUNCATE файл журнала будет * усечен до нуля byte, и поэтому *pnLog и *pnCkpt будут установлены в ноль. * * ^Все вызовы получают эксклюзивную lock "checkpoint" для файла базы данных. ^ Если * какой-либо другой процесс одновременно выполняет операцию контрольной точки, * lock не может быть получена и возвращается SQLITE_BUSY. ^Даже если настроен * обработчик занятости, в этом случае он не будет вызываться. * * ^Режимы SQLITE_CHECKPOINT_FULL, RESTART  и TRUNCATE также получают * эксклюзивную lock "writer" для файла базы данных. ^Если lock записи невозможно * получить немедленно и настроен обработчик занятости, она вызывается и * lock записи повторяется до тех пор, пока обработчик занятости не вернет 0 или lock * не будет успешно получена. ^Обработчик занятости также вызывается во время ожидания * чтения базы данных, как описано выше. ^ Если обработчик занятости возвращает 0 до * получения lock записи или во время ожидания чтения базы данных, * операция контрольной точки продолжается с этой точки так же, как * SQLITE_CHECKPOINT_PASSIVE - проверка как можно большего количества frame * без дальнейшей lock. В этом случае возвращается ^SQLITE_BUSY. * * ^Если parameter zDb равен NULL или указывает на string нулевой длины, то указанная * операция предпринимается для всех баз данных WAL, [присоединенных] к * [подключению к базе данных] db. В этом случае значения *, записанные в выходные parameter *pnLog и *pnCkpt, не определены. ^Если * возникает ошибка SQLITE_BUSY при обработке одной или нескольких * присоединенных баз данных WAL, операция по-прежнему предпринимается для всех оставшихся * присоединенных баз данных, и в конце возвращается SQLITE_BUSY. ^Если при обработке присоединенной базы данных возникает любая другая * ошибка, обработка прекращается * и вызывающей стороне немедленно возвращается error code. ^Если при обработке присоединенных * баз данных не обнаружено ошибок * (SQLITE_BUSY или другая), возвращается SQLITE_OK. * * ^Если база данных zDb — это имя подключенной базы данных, которая не находится в режиме WAL *, возвращается SQLITE_OK, и для *pnLog и *pnCkpt устанавливается значение -1. ^ Если * zDb не является NULL (или string нулевой длины) и не является именем какой-либо * присоединенной базы данных, вызывающей стороне возвращается SQLITE_ERROR. * * ^Если он не возвращает SQLITE_MISUSE, * интерфейс sqlite3_wal_checkpoint_v2() * устанавливает информацию об ошибке, запрашиваемую * [sqlite3_errcode()] и [sqlite3_errmsg()]. * * ^Команду [PRAGMA wal_checkpoint]  можно использовать для вызова этого интерфейса * из SQL.

  **Форма вызова [`sqlite3_wal_checkpoint_v2`](../../docs/core_catalog/bindings/db.lm2#L26070):**

  ```lm2
  db\sql\sqlite3\wal_checkpoint_v2(input_db input_zDb input_eMode input_pnLog input_pnCkpt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:190933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190933)

  Источник: [sqlite3.h:10151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10151) · [sqlite3.h:10248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10248)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_4e031fb5a1b3cb62).

  **По теме:** [DevDocs: sqlite3_wal_checkpoint_v2](https://devdocs.io/sqlite/c3ref/wal_checkpoint_v2) · [Википедия: Упреждающая журнализация](https://ru.wikipedia.org/wiki/%D0%A3%D0%BF%D1%80%D0%B5%D0%B6%D0%B4%D0%B0%D1%8E%D1%89%D0%B0%D1%8F_%D0%B6%D1%83%D1%80%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_wal_checkpoint_v2](https://www.sqlite.org/c3ref/wal_checkpoint_v2.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\wal_hook`](../../docs/core_catalog/bindings/db.lm2#L27650)

  * CAPI3REF: Перехватчик фиксации журнала упреждающей записи * METHOD: sqlite3 * * ^function [sqlite3_wal_hook()] используется для регистрации callback, который * вызывается каждый раз, когда данные фиксируются в базе данных в режиме wal. * * ^(callback вызывается SQLite после того, как произошла фиксация и * снята соответствующая lock записи в базе данных)^, поэтому реализация * может читать, записывать или [контрольную точку] базу данных по мере необходимости. * * ^Первый parameter, передаваемый в callback при ее вызове, * является копией третьего parameter, передаваемого в sqlite3_wal_hook() при * регистрации callback. ^Второй — это копия handle базы данных. * ^Третий parameter — это имя базы данных, в которую была записана запись — * либо "main", либо имя базы данных с именем [ATTACH]. ^Четвертый parameter * — это количество страниц в файле журнала упреждающей записи, * включая те, которые были только что зафиксированы. * * ^callback обычно должна возвращать [SQLITE_OK]. ^Если возвращается error code, * эта ошибка будет распространяться обратно через * базу кода SQLite, заставляя оператор, который спровоцировал callback, * сообщить об ошибке, хотя фиксация все равно произойдет. Если callback * возвращает [SQLITE_ROW] или [SQLITE_DONE] или если он возвращает значение *, которое не соответствует ни одному допустимому error code SQLite, результаты * не определены. * * ^Один handle базы данных может иметь не более одного callback * журнала упреждающей записи, зарегистрированного одновременно. ^Вызов [sqlite3_wal_hook()] * заменяет поведение по умолчанию или ранее зарегистрированный callback с упреждающей записью * в журнал. * * ^return value — это копия третьего parameter из * предыдущего вызова, если таковой имеется, или 0. * * ^Интерфейс [sqlite3_wal_autocheckpoint()] и * [прагма wal_autocheckpoint] вызывают [sqlite3_wal_hook()] и * перезаписывают любые предыдущие настройки [sqlite3_wal_hook()]. * * ^Если с помощью этой function установлен callback журнала упреждающей записи, то * [sqlite3_wal_checkpoint_v2()] или [PRAGMA wal_checkpoint] * ] следует периодически вызывать, чтобы файл журнала упреждающей записи * не рос без ограничений. * * ^Передача pointer NULL для callback полностью отключает автоматическое * создание контрольных точек. Чтобы снова включить поведение по умолчанию, вызовите * sqlite3_wal_autocheckpoint(db,1000) или используйте [PRAGMA wal_checkpoint].

  **Форма вызова [`sqlite3_wal_hook`](../../docs/core_catalog/bindings/db.lm2#L27650):**

  ```lm2
  db\sql\sqlite3\wal_hook(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:190903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-190903)

  Источник: [sqlite3.h:10043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10043) · [sqlite3.h:10091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10091)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_5f23495b42d7a29c).

  **По теме:** [DevDocs: sqlite3_wal_hook](https://devdocs.io/sqlite/c3ref/wal_hook) · [Википедия: Упреждающая журнализация](https://ru.wikipedia.org/wiki/%D0%A3%D0%BF%D1%80%D0%B5%D0%B6%D0%B4%D0%B0%D1%8E%D1%89%D0%B0%D1%8F_%D0%B6%D1%83%D1%80%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_wal_hook](https://www.sqlite.org/c3ref/wal_hook.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changegroup_add`](../../docs/core_catalog/bindings/db.lm2#L25499)

  * CAPI3REF: Добавить набор изменений в группу изменений * METHOD: sqlite3_changegroup * * Добавьте все изменения в наборе изменений (или наборе исправлений) в buffer pData (размер * nData byte) в группу изменений. * * Если buffer содержит набор исправлений, то все предыдущие вызовы этой function * для того же object группы изменений также должны иметь указанные наборы исправлений. Или, если * buffer содержит набор изменений, то же самое должно быть и с более ранними вызовами этой * function. В противном случае возвращается SQLITE_ERROR и никакие изменения * в группу изменений не добавляются. * * Строки в наборе изменений и группе изменений идентифицируются * по значениям в их столбцах PRIMARY KEY . Считается, что изменение в наборе изменений * применяется к той же строке, что и изменение, уже присутствующее в группе изменений, если * две строки имеют один и тот же первичный ключ. * * Изменения в строках, которых еще нет в группе изменений, * просто копируются в нее. Или, если и новый набор изменений, и группа изменений * содержат изменения, применимые к одной строке, окончательное содержимое * группы изменений зависит от type каждого изменения следующим образом: * * <table border=1 style="margin-left:8ex;margin-right:8ex"> * <tr><th style="white-space:pre">Существующее изменение </th> * <th style="white-space:pre">Новое изменение </th> * <th>Выходное изменение * <tr><td>INSERT <td>INSERT <td> * Новое изменение игнорируется. Этого случая не происходит, если новый * набор изменений был записан сразу после того, как наборы изменений уже были * добавлены в группу изменений. * <tr><td>INSERT <td>UPDATE <td> *  Изменение INSERT остается в группе изменений. Значения в изменении * INSERT изменяются так, как если бы строка была вставлена ​​* существующим изменением, а затем обновлена ​​в соответствии с новым изменением. * <tr><td>INSERT <td>DELETE <td> * Существующий INSERT удален из группы изменений. DELETE * не добавлен. * <tr><td>UPDATE <td>INSERT <td> * Новое изменение игнорируется. Этого случая не происходит, если новый * набор изменений был записан сразу после того, как наборы изменений уже были * добавлены в группу изменений. * <tr><td>UPDATE <td>UPDATE <td> * Существующий UPDATE остается в группе изменений. В нее * вносятся поправки, так что сопутствующие значения выглядят так, как если бы строка была обновлена один раз * существующим изменением, а затем еще раз новым изменением. * <tr><td>UPDATE <td>DELETE <td> * Существующий UPDATE заменяется новым DELETE в * группе изменений. * <tr><td>DELETE <td>INSERT <td> * Если одно или несколько значений столбца в строке, вставленной * новым изменением, отличаются от значений в строке, удаленной * существующим изменением, существующий DELETE заменяется на UPDATE в * группе изменений. В противном случае, если вставленная строка * точно такая же, как удаленная, существующая строка DELETE просто отбрасывается. * <tr><td>DELETE <td>UPDATE <td> * Новое изменение игнорируется. Этого случая не происходит, если новый * набор изменений был записан сразу после того, как наборы изменений уже были * добавлены в группу изменений. * <tr><td>DELETE <td>DELETE <td> * Новое изменение игнорируется. Этого случая не происходит, если новый * набор изменений был записан сразу после того, как наборы изменений уже были * добавлены в группу изменений. * </table> * * Если новый набор изменений содержит изменения в таблице, которая уже присутствует * в группе изменений, то количество столбцов и положение * столбцов первичного ключа для таблицы должны быть согласованными. Если это не так *, эта function завершается сбоем с SQLITE_SCHEMA. За исключением случаев, когда object группы изменений * настроен со схемой базы данных с использованием * sqlite3changegroup_schema() API, , тогда можно комбинировать наборы изменений * с различным количеством столбцов для одной таблицы, при условии, что * они совместимы в остальном. * * Если входной набор изменений выглядит поврежденным и повреждение * обнаружено, возвращается SQLITE_CORRUPT. Или, если во время обработки * возникает нехватка memory, эта function возвращает SQLITE_NOMEM. * * Во всех случаях, если происходит ошибка, состояние окончательного содержимого * группы изменений не определено. Если ошибок не возникает, возвращается SQLITE_OK.

  **Форма вызова [`sqlite3changegroup_add`](../../docs/core_catalog/bindings/db.lm2#L25499):**

  ```lm2
  db\sql\sqlite3\sqlite3changegroup_add(input_arg1 input_nData input_pData)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:241868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241868)

  Источник: [sqlite3.c:241864](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L241864) · [sqlite3.h:12553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12553)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a4a5f269247467f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changegroup_add_change`](../../docs/core_catalog/bindings/db.lm2#L25551)

  * CAPI3REF: добавление одного изменения в группу изменений. * METHOD: sqlite3_changegroup * * Эта function добавляет единственное изменение, указанное в настоящий момент iterator, * переданным в качестве второго argument object группы изменений. Правила * добавления изменения такие же, как описано для [sqlite3changegroup_add()]. * * Если изменение успешно добавлено в группу изменений, * возвращается SQLITE_OK. В противном случае возвращается error code SQLite. * * iterator должен указывать на допустимую запись при вызове этой function. * Если это не так, возвращается SQLITE_ERROR, и в * группу изменений не добавляется никаких изменений. Кроме того, iterator не должен быть * открыт с flag SQLITE_CHANGESETAPPLY_INVERT. В этом случае также * возвращается SQLITE_ERROR.

  **Форма вызова [`sqlite3changegroup_add_change`](../../docs/core_catalog/bindings/db.lm2#L25551):**

  ```lm2
  db\sql\sqlite3\sqlite3changegroup_add_change(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:241883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241883)

  Источник: [sqlite3.c:241880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L241880) · [sqlite3.h:12636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12636)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_1b0af884a9d4dbc5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changegroup_add_strm`](../../docs/core_catalog/bindings/db.lm2#L25585)

  * Потоковые версии changegroup_add().

  **Форма вызова [`sqlite3changegroup_add_strm`](../../docs/core_catalog/bindings/db.lm2#L25585):**

  ```lm2
  db\sql\sqlite3\sqlite3changegroup_add_strm(input_arg1 input_xInput input_pIn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:241917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241917)

  Источник: [sqlite3.c:241914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L241914) · [sqlite3.h:13399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13399)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_6db4532509aadad7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changegroup_change_begin`](../../docs/core_catalog/bindings/db.lm2#L25368)

  * CAPI3REF: Начало добавления изменения в группу изменений. * * Этот API используется совместно с другими API-интерфейсами sqlite3changegroup_change_xxx() * для добавления изменений в object группы изменений по одному. Чтобы добавить * одно изменение, вызывающая сторона должна: * * 1. Вызовите sqlite3changegroup_change_begin(), чтобы указать type * изменения (INSERT, UPDATE  или DELETE), затрагиваемую таблицу и следует ли * помечать изменение как косвенное. * * 2. Вызовите sqlite3changegroup_change_int64() или одну из других четырех * function значений — _null(), _double(), _text() или _blob() — один или * несколько раз, чтобы указать значения old.* и new.* для * создаваемого изменения. * * 3. Вызовите sqlite3changegroup_change_finish(), чтобы либо завершить добавление * изменения в группу, либо вообще отменить изменение. * * Первый argument этой function должен быть pointer на существующий * object группы изменений, к которому будет добавлено изменение. Второй argument * должен быть SQLITE_INSERT, SQLITE_UPDATE  или SQLITE_DELETE. Третий — это * имя таблицы, на которую влияет изменение, а четвертый — boolean * flag, определяющий, должно ли изменение быть помечено как "indirect" (если * bIndirect ненулевое значение) или не косвенно (если bIndirect равно нулю). * * После успешного вызова этой function эту function нельзя * вызывать снова для того же object группы изменений до тех пор, пока * не будет вызвана sqlite3changegroup_change_finish(). Это ошибка * SQLITE_MISUSE. * * object группы изменений, переданный в качестве первого argument, должен быть уже * настроен с использованием данных схемы для указанной таблицы. Его можно настроить * либо вызовом sqlite3changegroup_schema() с базой данных, * содержащей таблицу, либо sqlite3changegroup_add() с набором изменений, содержащим * таблицу. Если object группы изменений не был настроен со схемой для * указанной таблицы при вызове этой function, возвращается SQLITE_ERROR. * * В случае успеха возвращается SQLITE_OK. В противном случае при возникновении ошибки возвращается error code * SQLite. В этом случае, если argument pzErr не является NULL, * тогда (*pzErr) может быть установлен так, чтобы указывать на buffer, содержащий сообщение об ошибке на английском языке в формате utf-8 * с нулевым завершением. Ответственность * за освобождение этого buffer с помощью sqlite3_free() лежит на вызывающем object.

  **Форма вызова [`sqlite3changegroup_change_begin`](../../docs/core_catalog/bindings/db.lm2#L25368):**

  ```lm2
  db\sql\sqlite3\sqlite3changegroup_change_begin(input_arg1 input_eOp input_zTab input_bIndirect input_pzErr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:242392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242392)

  Источник: [sqlite3.c:242389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242389) · [sqlite3.h:13492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13492)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_ef390ffb8ee283be).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changegroup_change_double`](../../docs/core_catalog/bindings/db.lm2#L25446)

  * CAPI3REF: добавьте double в группу изменений * * Эта function аналогична sqlite3changegroup_change_int64(). За исключением того, что * оно настраивает создаваемое в данный момент изменение с реальным значением * вместо integer 64-bit.

  **Форма вызова [`sqlite3changegroup_change_double`](../../docs/core_catalog/bindings/db.lm2#L25446):**

  ```lm2
  db\sql\sqlite3\sqlite3changegroup_change_double(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:242524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242524)

  Источник: [sqlite3.c:242521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242521) · [sqlite3.h:13591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13591)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_6901362ece7ab082).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changegroup_change_finish`](../../docs/core_catalog/bindings/db.lm2#L25517)

  * CAPI3REF: завершить добавление по одному изменений в группу изменений. * * Эту function можно вызвать только после успешного вызова * sqlite3changegroup_change_begin(). В противном случае это ошибка SQLITE_MISUSE. * * Если parameter bDiscard ненулевой, то текущее изменение просто * отбрасывается. В этом случае эта function всегда завершается успешно и возвращает SQLITE_OK *. * * Если parameter bDiscard равен нулю, то предпринимается попытка добавить * текущее изменение в группу изменений. Предполагая, что группа изменений настроена на * создание набора изменений (а не набора исправлений), для этого необходимо, чтобы: * * * Если изменение представляет собой INSERT или DELETE, то значение должно быть указано * для всех столбцов новой.* или старой.* record соответственно. * * * Если изменение представляет собой record UPDATE, то значения должны быть указаны * для столбцов PRIMARY KEY  старой.* record, но не должны указываться * для столбцов PRIMARY KEY  новой.* record. * * * Если изменение представляет собой record UPDATE, то для каждого столбца, отличного от PRIMARY KEY * , в старой record.*, для которого было указано значение, * значение также должно быть указано для того же столбца в новой record.*. * Аналогично, для каждого столбца, отличного от PK, в старой record.*, для которого * значение не указано, значение не должно быть указано для того же * столбца в новой record.*. * * * Все значения, указанные для столбцов PRIMARY KEY , не должны быть NULL. * * В противном случае это ошибка. * * Если группа изменений уже содержит изменение для той же строки (идентифицированное * столбцами PRIMARY KEY ), то текущее изменение объединяется с * существующим изменением таким же образом, как для sqlite3changegroup_add(). * * Для набора исправлений применяются все вышеперечисленные правила, за исключением того, что не имеет значения * предоставлены ли значения для столбцов record old.*, отличных от PK, * для изменений UPDATE или DELETE. Это означает, что код, используемый для создания * набора изменений с использованием API sqlite3changegroup_change_xxx(), также может * использоваться для создания наборов исправлений. * * Если вызов успешен, возвращается SQLITE_OK. В противном случае, * если возникает ошибка, возвращается error code SQLite. Если возвращается ошибка и * parameter pzErr не равен NULL, то (*pzErr) можно установить так, чтобы он указывал на buffer, * содержащий сообщение об ошибке на английском языке, заканчивающееся нулем, в кодировке utf-8. * Ответственность за освобождение buffer сообщений об ошибках в конечном итоге * с помощью sqlite3_free() лежит на вызывающей стороне.

  **Форма вызова [`sqlite3changegroup_change_finish`](../../docs/core_catalog/bindings/db.lm2#L25517):**

  ```lm2
  db\sql\sqlite3\sqlite3changegroup_change_finish(input_arg1 input_bDiscard input_pzErr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:242598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242598)

  Источник: [sqlite3.c:242595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242595) · [sqlite3.h:13626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13626)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3eb5bfbaa0183d53).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changegroup_change_int64`](../../docs/core_catalog/bindings/db.lm2#L25466)

  * CAPI3REF: Добавьте битовое integer 64 в группу изменений. * * Эту function можно вызывать только между успешным вызовом * sqlite3changegroup_change_begin() и соответствующим * вызовом sqlite3changegroup_change_finish(). Если он вызывается в любое * другое время, это ошибка SQLITE_MISUSE. Вызов этой function * определяет integer значение 64, которое будет использоваться в текущем * изменении, добавляемом в object группы изменений, передаваемый в качестве первого argument. * * Второй parameter, bNew, указывает, должно ли значение быть частью * новой.* (если bNew не равно нулю) или старой.* (если bNew равно нулю) record * создаваемого изменения. Если это не соответствует type изменения, * указанному предыдущим вызовом sqlite3changegroup_change_begin() (т.е. * старому.* значению для изменения SQLITE_INSERT или новому.* значению * для SQLITE_DELETE), то возвращается SQLITE_ERROR. * * Третий parameter указывает столбец старой.* или новой.* record, частью которой * будет значение. Если указанная таблица имеет явный * первичный ключ, то это index столбца таблицы, пронумерованный от 0 в порядке, * указанном в операторе CREATE TABLE . Или, если в таблице используется * неявный ключ идентификатора строки, то столбец 0 является идентификатором строки, а явные столбцы * нумеруются, начиная с 1. Если parameter iCol меньше 0 или больше * index последнего столбца в таблице, возвращается SQLITE_RANGE. * * Четвертый parameter — это integer значение, которое будет использоваться как часть старой.* или * новой.* record. * * Если этот вызов успешен, возвращается SQLITE_OK. В противном случае, если возникает ошибка *, возвращается error code SQLite.

  **Форма вызова [`sqlite3changegroup_change_int64`](../../docs/core_catalog/bindings/db.lm2#L25466):**

  ```lm2
  db\sql\sqlite3\sqlite3changegroup_change_int64(input_arg1 input_bNew input_iCol input_iVal)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:242484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242484)

  Источник: [sqlite3.c:242481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242481) · [sqlite3.h:13544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13544)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_5e60b5306dcf627a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changegroup_change_null`](../../docs/core_catalog/bindings/db.lm2#L25385)

  * CAPI3REF: добавьте NULL в группу изменений * * Эта function аналогична sqlite3changegroup_change_int64(). За исключением того, что * оно настраивает разрабатываемое в настоящее время изменение со значением NULL * вместо битового integer 64.

  **Форма вызова [`sqlite3changegroup_change_null`](../../docs/core_catalog/bindings/db.lm2#L25385):**

  ```lm2
  db\sql\sqlite3\sqlite3changegroup_change_null(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:242505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242505)

  Источник: [sqlite3.c:242502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242502) · [sqlite3.h:13582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13582)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_25d9f9da26106d93).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changegroup_change_text`](../../docs/core_catalog/bindings/db.lm2#L25406)

  * CAPI3REF: добавление текстового значения в группу изменений * * Эта function аналогична sqlite3changegroup_change_int64(). Он конфигурирует * текущие накопленные изменения с помощью текстового значения вместо 64-битного * integer. parameter pVal указывает на buffer, содержащий текст, закодированный с помощью *utf-8. parameter nVal может быть либо размером текстового значения в byte, либо * в противном случае отрицательным значением, и в этом случае buffer, на который указывает pVal, предполагается, * заканчивающийся нулем.

  **Форма вызова [`sqlite3changegroup_change_text`](../../docs/core_catalog/bindings/db.lm2#L25406):**

  ```lm2
  db\sql\sqlite3\sqlite3changegroup_change_text(input_arg1 input_arg2 input_arg3 input_pVal input_nVal)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:242545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242545)

  Источник: [sqlite3.c:242542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242542) · [sqlite3.h:13600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13600)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_eb98eeb0137f011e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changegroup_config`](../../docs/core_catalog/bindings/db.lm2#L25482)

  * CAPI3REF: Настройте object группы изменений * * Настройте object группы изменений, передаваемый в качестве первого argument. * В настоящее время единственным допустимым значением второго parameter является * [SQLITE_CHANGEGROUP_CONFIG_PATCHSET].

  **Форма вызова [`sqlite3changegroup_config`](../../docs/core_catalog/bindings/db.lm2#L25482):**

  ```lm2
  db\sql\sqlite3\sqlite3changegroup_config(input_arg1 input_arg2 input_pArg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:241815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241815)

  Источник: [sqlite3.c:241812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L241812) · [sqlite3.h:13455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13455)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_4bb73412a4a2d046).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changegroup_delete`](../../docs/core_catalog/bindings/db.lm2#L29063)

  * CAPI3REF: удалить object группы изменений * DESTRUCTOR: sqlite3_changegroup

  **Форма вызова [`sqlite3changegroup_delete`](../../docs/core_catalog/bindings/db.lm2#L29063):**

  ```lm2
  db\sql\sqlite3\sqlite3changegroup_delete(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:241947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241947)

  Источник: [sqlite3.c:241944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L241944) · [sqlite3.h:12691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12691)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_437514c827c5037a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changegroup_new`](../../docs/core_catalog/bindings/db.lm2#L28758)

  * CAPI3REF: Создать новый object группы изменений * CONSTRUCTOR: sqlite3_changegroup * * object sqlite3_changegroup используется для объединения двух или более наборов изменений * (или наборов исправлений) в один набор изменений (или набор исправлений). Один object группы изменений* может объединять наборы изменений или наборы исправлений, но не оба сразу. Выходные данные * всегда имеют тот же format, что и входные. * * В случае успеха эта function возвращает SQLITE_OK и заполняет (*pp) pointer на новый object sqlite3_changegroup перед возвратом. Вызывающий * должен в конечном итоге освободить возвращенный object, вызвав * sqlite3changegroup_delete(). В случае возникновения ошибки возвращается error code SQLite * (т. е. SQLITE_NOMEM), а для *pp устанавливается значение NULL. * * Обычный шаблон использования object sqlite3_changegroup следующий: * * <ul> * <li> Он создается с помощью вызова sqlite3changegroup_new(). * * <li> Ноль или несколько наборов изменений (или наборов патчей) добавляются к object * путем вызова sqlite3changegroup_add(). * * <li> . Результат объединения всех входных наборов изменений получается * приложением посредством вызова sqlite3changegroup_output(). * * <li> The object удаляется с помощью вызова sqlite3changegroup_delete(). * </ul> * * Любое количество вызовов add() и output() может быть сделано между вызовами * new() и delete() и в любом порядке. * * Помимо обычных function sqlite3changegroup_add() и * sqlite3changegroup_output(), также доступны потоковые * версии sqlite3changegroup_add_strm() и sqlite3changegroup_output_strm().

  **Форма вызова [`sqlite3changegroup_new`](../../docs/core_catalog/bindings/db.lm2#L28758):**

  ```lm2
  db\sql\sqlite3\sqlite3changegroup_new(input_pp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:241799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241799)

  Источник: [sqlite3.c:241796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L241796) · [sqlite3.h:12483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12483)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_727374fec09cac73).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changegroup_output`](../../docs/core_catalog/bindings/db.lm2#L25535)

  * CAPI3REF: Получить составной набор изменений из группы изменений. * METHOD: sqlite3_changegroup * * Получить buffer, содержащий набор изменений (или набор исправлений), * представляющий текущее содержимое группы изменений. Если входные данные группы изменений * сами по себе были наборами изменений, то выходные данные являются набором изменений. Или, если входные данные * были наборами исправлений, выходные данные также являются набором исправлений. * * Как и в случае с выводом function sqlite3session_changeset() и * sqlite3session_patchset(), все изменения, относящиеся к одной * таблице, группируются вместе в выводе этой function. Таблицы отображаются * в том же порядке, что и для самого первого набора изменений, добавленного в группу изменений. * Если второй или последующие наборы изменений, добавленные в группу изменений, содержат * изменения для таблиц, которых нет в первом наборе изменений, они * добавляются в конец выходного набора изменений, опять же в том порядке, * в котором они впервые встречаются. * * При возникновении ошибки возвращается error code SQLite, а выходным * переменным (*pnData) и (*ppData) присваивается значение 0. В противном случае возвращается SQLITE_OK *, а выходным переменным присваиваются размер и * pointer на output buffer соответственно. В этом случае * ответственность за освобождение buffer лежит на вызывающем * вызове sqlite3_free().

  **Форма вызова [`sqlite3changegroup_output`](../../docs/core_catalog/bindings/db.lm2#L25535):**

  ```lm2
  db\sql\sqlite3\sqlite3changegroup_output(input_arg1 input_pnData input_ppData)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:241906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241906)

  Источник: [sqlite3.c:241902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L241902) · [sqlite3.h:12660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12660)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_ca3450039d05d6c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changegroup_output_strm`](../../docs/core_catalog/bindings/db.lm2#L25600)

  * Потоковые версии changegroup_output().

  **Форма вызова [`sqlite3changegroup_output_strm`](../../docs/core_catalog/bindings/db.lm2#L25600):**

  ```lm2
  db\sql\sqlite3\sqlite3changegroup_output_strm(input_arg1 input_xOutput input_pOut)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:241936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241936)

  Источник: [sqlite3.c:241933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L241933) · [sqlite3.h:13403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13403)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a92f59441818cabf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changegroup_schema`](../../docs/core_catalog/bindings/db.lm2#L25570)

  * CAPI3REF: добавление схемы в группу изменений. * METHOD: sqlite3_changegroup_schema * * Этот method может использоваться для опционального применения правила, согласно которому наборы изменений, * добавленные в handle группы изменений, должны соответствовать схеме базы данных zDb * ("main", "temp",  или имени присоединенной базы данных). Если * sqlite3changegroup_add() вызывается для добавления набора изменений, * несовместимого с настроенной схемой, возвращается SQLITE_SCHEMA, а object группы изменений * остается в неопределенном состоянии. * * Схема набора изменений считается совместимой со схемой базы данных * так же, как и для sqlite3changeset_apply(). В частности, для каждой * таблицы в наборе изменений существует таблица базы данных с: * * <ul> * <li> Именем, указанным в наборе изменений, * <li> как минимум с таким же количеством столбцов, как записано в наборе изменений, и * <li> столбцами первичного ключа в той же позиции, что записано в * наборе изменений. * </ul> * * Выходные данные object группы изменений всегда имеют ту же схему, что и * база данных, назначенная с помощью этой function. В тех случаях, когда наборы изменений, переданные * в sqlite3changegroup_add(), содержат меньше столбцов, чем соответствующая таблица * в схеме базы данных, они заполняются с использованием значений столбцов по умолчанию * из схемы базы данных. Это позволяет комбинировать * наборы изменений, которые имеют разное количество столбцов для одной таблицы * внутри группы изменений, при условии, что в остальном они совместимы.

  **Форма вызова [`sqlite3changegroup_schema`](../../docs/core_catalog/bindings/db.lm2#L25570):**

  ```lm2
  db\sql\sqlite3\sqlite3changegroup_schema(input_arg1 input_arg2 input_zDb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:241842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241842)

  Источник: [sqlite3.c:241839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L241839) · [sqlite3.h:12521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12521)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_b20764d7b0196c9b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3rebaser_configure`](../../docs/core_catalog/bindings/db.lm2#L27177)

  * CAPI3REF: Настройте object перебазирования набора изменений. * EXPERIMENTAL * * Настройте object перебазирования набора изменений для перебазирования наборов изменений * в соответствии с разрешениями конфликтов, описанными buffer pRebase (размер nRebase * byte), который должен быть получен в результате предыдущего вызова * sqlite3changeset_apply_v2().

  **Форма вызова [`sqlite3rebaser_configure`](../../docs/core_catalog/bindings/db.lm2#L27177):**

  ```lm2
  db\sql\sqlite3\sqlite3rebaser_configure(input_arg1 input_nRebase input_pRebase)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:242303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242303)

  Источник: [sqlite3.c:242300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242300) · [sqlite3.h:13181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13181)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_f2a3208cfcb6b88d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3rebaser_create`](../../docs/core_catalog/bindings/db.lm2#L28771)

  * CAPI3REF: Создайте object ребазера набора изменений. * EXPERIMENTAL * * Выделите новый object ребазера набора изменений. В случае успеха установите (*ppNew), чтобы * указать на новый object и вернуть SQLITE_OK. В противном случае, если возникает ошибка *, верните error code SQLite (например, SQLITE_NOMEM) и установите (*ppNew) * на NULL.

  **Форма вызова [`sqlite3rebaser_create`](../../docs/core_catalog/bindings/db.lm2#L28771):**

  ```lm2
  db\sql\sqlite3\sqlite3rebaser_create(input_ppNew)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:242286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242286)

  Источник: [sqlite3.c:242283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242283) · [sqlite3.h:13170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13170)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_b0291872bd99dc07).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3rebaser_delete`](../../docs/core_catalog/bindings/db.lm2#L29234)

  * CAPI3REF: Удалить object ребазера набора изменений. * EXPERIMENTAL * * Удалите object ребазера набора изменений и все связанные ресурсы. Для * каждого успешного вызова * sqlite3rebaser_create() должен быть один вызов этой function.

  **Форма вызова [`sqlite3rebaser_delete`](../../docs/core_catalog/bindings/db.lm2#L29234):**

  ```lm2
  db\sql\sqlite3\sqlite3rebaser_delete(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:242360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242360)

  Источник: [sqlite3.c:242357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242357) · [sqlite3.h:13215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13215)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a2f6946f1d136e90).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3rebaser_rebase`](../../docs/core_catalog/bindings/db.lm2#L27199)

  * CAPI3REF: Перебазировать набор изменений * EXPERIMENTAL * * argument pIn должен указывать на buffer, содержащий набор изменений размером * nIn в byte. Эта function выделяет и заполняет buffer копией * набора изменений, перебазированного в соответствии с конфигурацией * object rebaser, переданного в качестве первого argument. В случае успеха (*ppOut) * устанавливается так, чтобы указывать на новый buffer, содержащий перебазированный набор изменений, а * (*pnOut) — на его размер в byte, и возвращается SQLITE_OK. Вызвавшая сторона несет ответственность за освобождение нового buffer с помощью * sqlite3_free(). В противном случае, если возникает ошибка, (*ppOut) и (*pnOut) * устанавливаются в ноль и возвращается error code SQLite.

  **Форма вызова [`sqlite3rebaser_rebase`](../../docs/core_catalog/bindings/db.lm2#L27199):**

  ```lm2
  db\sql\sqlite3\sqlite3rebaser_rebase(input_arg1 input_nIn input_pIn input_pnOut input_ppOut)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:242320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242320)

  Источник: [sqlite3.c:242317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242317) · [sqlite3.h:13195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13195)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_deb542c4af9d8b92).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3rebaser_rebase_strm`](../../docs/core_catalog/bindings/db.lm2#L27218)

  * Перебазируйте набор изменений в соответствии с текущей конфигурацией ребазера.

  **Форма вызова [`sqlite3rebaser_rebase_strm`](../../docs/core_catalog/bindings/db.lm2#L27218):**

  ```lm2
  db\sql\sqlite3\sqlite3rebaser_rebase_strm(input_pRebaser input_xInput input_pIn input_xOutput input_pOut)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:242339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242339)

  Источник: [sqlite3.c:242336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242336) · [sqlite3.h:13407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13407)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_beeccb619a412569).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3session_attach`](../../docs/core_catalog/bindings/db.lm2#L27287)

  * CAPI3REF: присоединение таблицы к object сеанса * METHOD: sqlite3_session * * Если argument zTab не равен NULL, то это имя таблицы, * прикрепляемой к object сеанса, передаваемое в качестве первого argument. Все последующие изменения *, внесенные в таблицу, пока object сеанса включен, будут записаны. См. * документацию для [sqlite3session_changeset()] для получения более подробной информации. * * Или, если argument zTab равен NULL, то изменения записываются для всех таблиц * в базе данных. Если в базу данных добавляются дополнительные таблицы (путем * выполнения операторов "CREATE TABLE") после выполнения этого вызова, изменения для * новых таблиц также записываются. * * Изменения могут быть записаны только для таблиц, в которых PRIMARY KEY  явно * определен как часть оператора CREATE TABLE . Не имеет значения, является ли * PRIMARY KEY  "INTEGER PRIMARY KEY" (псевдоним строки) или нет. PRIMARY * KEY  может состоять из одного столбца или быть составным ключом. * * Это не ошибка, если именованная таблица не существует в базе данных. Также * это не ошибка, если именованная таблица не имеет PRIMARY KEY. Однако * никакие изменения не будут записаны ни в одном из этих сценариев. * * Изменения не записываются для отдельных строк, значения NULL которых хранятся * в одном или нескольких столбцах PRIMARY KEY . * * SQLITE_OK возвращается, если вызов завершается без ошибок. Или, если возникает ошибка *, возвращается error code SQLite (например, SQLITE_NOMEM). * * <h3>Special sqlite_stat1 Handling</h3> * * Начиная с версии SQLite 3.22.0, , таблица "sqlite_stat1" является исключением из * некоторых правил, приведенных выше. В SQLite схема sqlite_stat1 выглядит так: * * CREATE TABLE sqlite_stat1(tbl,idx,stat) * * * Несмотря на то, что sqlite_stat1 не имеет PRIMARY KEY, , изменения * записываются для него так, как будто PRIMARY KEY is (tbl,idx). Дополнительно изменения * записываются для строк, для которых (idx IS NULL)  имеет значение true. Однако для таких * строк в наборе изменений или * наборе исправлений хранится большой двоичный object нулевой длины (значение SQL X'') вместо значения NULL. Это позволяет * манипулировать такими наборами изменений с помощью устаревших реализаций sqlite3changeset_invert(), * concat() и им подобных. * * function sqlite3changeset_apply() автоматически преобразует * большой двоичный object нулевой длины обратно в значение NULL при обновлении * таблицы sqlite_stat1. Однако если приложение вызывает sqlite3changeset_new(), * sqlite3changeset_old() or sqlite3changeset_conflict непосредственно в iterator набора изменений * (в том числе в iterator набора изменений, переданном в callback * обработчика конфликтов), тогда возвращается значение X''. Приложение * должно само преобразовать X'' в NULL, если это необходимо. * * Устаревшие версии (версии модуля сеансов старше 3.22.0)  не могут * фиксировать изменения, внесенные в таблицу sqlite_stat1. Устаревшие версии function * sqlite3changeset_apply() молча игнорируют любые изменения в * таблице sqlite_stat1, которые являются частью набора изменений или набора исправлений.

  **Форма вызова [`sqlite3session_attach`](../../docs/core_catalog/bindings/db.lm2#L27287):**

  ```lm2
  db\sql\sqlite3\sqlite3session_attach(input_pSession input_zTab)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:237527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-237527)

  Источник: [sqlite3.h:11765](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11765) · [sqlite3.h:11823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11823)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_4626439567666dd2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3session_config`](../../docs/core_catalog/bindings/db.lm2#L25108)

  * CAPI3REF: Настройка глобальных parameter * * Интерфейс sqlite3session_config() используется для внесения глобальных конфигурационных * изменений в модуль сеансов с целью настройки его под конкретные нужды * приложения. * * Интерфейс sqlite3session_config() не является потокобезопасным. Если он вызывается * в то время, как любой другой thread находится внутри любого другого method сеанса, * результаты не определены. Более того, если он вызывается после создания любых object, связанных с сеансами *, результаты также не определены. * * Первый argument function sqlite3session_config() должен быть одной из * констант SQLITE_SESSION_CONFIG_XXX, определенных ниже. * Интерпретация значения (void*), передаваемого в качестве второго parameter, и * эффект вызова этой function зависит от значения * первого parameter. * * <dl> * <dt>SQLITE_SESSION_CONFIG_STRMSIZE<dd> * По умолчанию интерфейсы потоковой передачи модуля сеансов пытаются вводить * и выводить данные порциями примерно 1 KiB. Этот операнд может использоваться * для установки и запроса значения этого parameter конфигурации. pointer *, передаваемый в качестве второго argument, должен указывать на значение type (int). * Если это значение больше, чем 0, оно используется в качестве нового размера фрагмента * потоковых данных как для ввода, так и для вывода. Перед возвратом значение (int), * на которое указывает pArg, устанавливается на конечное значение размера фрагмента интерфейса потоковой передачи *. * </dl> * * Эта function возвращает SQLITE_OK в случае успеха или error code SQLite * в противном случае.

  **Форма вызова [`sqlite3session_config`](../../docs/core_catalog/bindings/db.lm2#L25108):**

  ```lm2
  db\sql\sqlite3\sqlite3session_config(input_op input_pArg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:242371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242371)

  Источник: [sqlite3.c:242368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242368) · [sqlite3.h:13415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13415)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_ec6ed651229c9f77).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3session_create`](../../docs/core_catalog/bindings/db.lm2#L26231)

  * CAPI3REF: Создать новый object сеанса * CONSTRUCTOR: sqlite3_session * * Создать новый object сеанса, прикрепленный к handle базы данных db. В случае успеха * pointer на новый object записывается в *ppSession и * возвращается SQLITE_OK. В случае возникновения ошибки для *ppSession устанавливается значение NULL и возвращается error code SQLite * (например, SQLITE_NOMEM). * * Возможно создание нескольких object сеанса, прикрепленных к одному * handle базы данных. * * object сеанса, созданные с помощью этой function, должны быть удалены с помощью function * [sqlite3session_delete()] до того, как handle базы данных, к которому они * присоединены, сам закроется. Если handle базы данных закрыт до * удаления object сеанса, то результаты вызова любой function модуля сеанса *, включая [sqlite3session_delete()] для object сеанса *, не определены. * * Поскольку модуль сеанса использует [sqlite3_preupdate_hook()] API, it *, приложение не может зарегистрировать ловушку предварительного обновления * для handle базы данных, к которому прикреплен один или несколько object сеанса. Также * невозможно создать object сеанса, прикрепленный к handle базы данных, * для которого уже определен крючок предварительного обновления. Результаты попытки * любой из этих вещей не определены. * * object сеанса будет использоваться для создания наборов изменений для таблиц в * базе данных zDb, где zDb — это либо "main", либо "temp", либо имя * присоединенной базы данных. Это не ошибка, если база данных zDb не присоединена * к базе данных при создании object сеанса.

  **Форма вызова [`sqlite3session_create`](../../docs/core_catalog/bindings/db.lm2#L26231):**

  ```lm2
  db\sql\sqlite3\sqlite3session_create(input_db input_zDb input_ppSession)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:237416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-237416)

  Источник: [sqlite3.h:11617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11617) · [sqlite3.h:11648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11648)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_7962fd7e9d2a92a1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3session_delete`](../../docs/core_catalog/bindings/db.lm2#L29279)

  * CAPI3REF: удалить object сеанса * DESTRUCTOR: sqlite3_session * * Удалить object сеанса, ранее выделенный с помощью * [sqlite3session_create()]. После удаления object сеанса * результаты попытки использования pSession с любой другой function модуля сеанса * не определены. * * object сеанса должны быть удалены до закрытия handle базы данных, к которому они * прикреплены. Подробности см. в документации * [sqlite3session_create()].

  **Форма вызова [`sqlite3session_delete`](../../docs/core_catalog/bindings/db.lm2#L29279):**

  ```lm2
  db\sql\sqlite3\sqlite3session_delete(input_pSession)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:237479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-237479)

  Источник: [sqlite3.c:237476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L237476) · [sqlite3.h:11654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11654)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_d2ffd7ed60140f23).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3session_diff`](../../docs/core_catalog/bindings/db.lm2#L27307)

  * CAPI3REF: загрузка разницы между таблицами в сеанс * METHOD: sqlite3_session * * Если он еще не прикреплен к object сеанса, переданному в качестве первого * argument, эта function присоединяет таблицу zTbl таким же образом, как * function [sqlite3session_attach()]. Если zTbl не существует или * не имеет первичного ключа, эта function неактивна (но не возвращает * ошибку). * * argument zFromDb должен быть именем базы данных ("main", "temp" etc.) * прикрепленным к тому же handle базы данных, что и object сеанса, который содержит * таблицу, совместимую с таблицей, прикрепленной к сеансу с помощью этой function. * Таблица считается совместимой, если она: * * <ul> * <li>  имеет одинаковое имя, * <li> имеет одинаковый набор столбцов, объявленных в том же порядке, и * <li> имеет одинаковое определение PRIMARY KEY . * </ul> * * Если таблицы несовместимы, возвращается SQLITE_SCHEMA. Если таблицы * совместимы, но не содержат столбцов PRIMARY KEY , это не является ошибкой, * но никакие изменения в object сеанса не добавляются. Как и в случае с другими сеансовыми * API, таблицы без ключей PRIMARY просто игнорируются. * * Эта function добавляет набор изменений к object сеанса, который можно * использовать для обновления таблицы в базе данных zFrom (назовем ее "from-table") * так, чтобы ее содержимое было таким же, как таблица, прикрепленная к object сеанса * (назовем ее "to-table"). В частности: * * <ul> * <li> Для каждой строки (первичного ключа), которая существует в таблице to, но не в * таблице from, к object сеанса добавляется record INSERT. * * <li> Для каждой строки (первичного ключа), которая существует в таблице to, но не в * таблице from, к object сеанса добавляется record DELETE. * * <li> Для каждой строки (первичного ключа), которая существует в обеих таблицах, но содержит * разные значения, отличные от PK, в * сеанс добавляется record UPDATE. * </ul> * * Чтобы уточнить: если эта function вызывается, а затем создается набор изменений * с использованием [sqlite3session_changeset()], то после применения этого набора изменений к * базе данных zFrom содержимое двух совместимых таблиц будет * идентичным. * * Если вызов этой function не является пустым, как описано выше, это * ошибка, если база данных zFrom не существует или не содержит требуемой * совместимой таблицы. * * Если операция прошла успешно, возвращается SQLITE_OK. В противном случае error code SQLite*. В этом случае, если argument pzErrMsg не равен NULL, *pzErrMsg * , можно установить его так, чтобы он указывал на buffer, содержащий * сообщение об ошибке на английском языке. Ответственность за освобождение этого buffer с помощью * sqlite3_free() лежит на вызывающем object.

  **Форма вызова [`sqlite3session_diff`](../../docs/core_catalog/bindings/db.lm2#L27307):**

  ```lm2
  db\sql\sqlite3\sqlite3session_diff(input_pSession input_zFromDb input_zTbl input_pzErrMsg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:237289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-237289)

  Источник: [sqlite3.h:11975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11975) · [sqlite3.h:12033](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12033)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_8bca689cbb705c6e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3session_enable`](../../docs/core_catalog/bindings/db.lm2#L27322)

  * CAPI3REF: включить или отключить object сеанса * METHOD: sqlite3_session * * Включить или отключить record изменений object сеанса. Если * включено, object сеанса записывает изменения, внесенные в базу данных. При * отключении - нет. Вновь созданный object сеанса включен. * Обратитесь к документации по [sqlite3session_changeset()] для получения более подробной * информации о том, как включение и отключение object сеанса влияет * на возможные наборы изменений. * * Передача нуля в эту function отключает сеанс. Передача значения * больше нуля включает это. Передача значения меньше нуля является * недействующей операцией и может использоваться для запроса текущего состояния сеанса. * * return value указывает окончательное состояние object сеанса: 0, если * сеанс отключен, или 1, если он включен.

  **Форма вызова [`sqlite3session_enable`](../../docs/core_catalog/bindings/db.lm2#L27322):**

  ```lm2
  db\sql\sqlite3\sqlite3session_enable(input_pSession input_bEnable)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:238352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238352)

  Источник: [sqlite3.c:238349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L238349) · [sqlite3.h:11715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11715)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_8144953da61c8de2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3session_indirect`](../../docs/core_catalog/bindings/db.lm2#L27337)

  * CAPI3REF: установка или снятие flag косвенного изменения * METHOD: sqlite3_session * * Каждое изменение, записанное object сеанса, помечается как прямое или * косвенное. Изменение помечается как косвенное, если: * * <ul> * <li> flag object сеанса "indirect" устанавливается при * внесении изменения, или * <li> Изменение вносится триггером SQL или действием внешнего ключа *, а не непосредственно в результате оператора SQL пользователя. * </ul> * * Если на одну строку влияет более чем одна операция в течение сеанса, * тогда изменение считается косвенным, если все операции соответствуют критериям * для косвенного изменения, указанным выше, или прямым в противном случае. * * Эта function используется для установки, очистки или запроса косвенного * flag object сеанса. Если второй argument, переданный в эту function, равен нулю, то косвенный flag * сбрасывается. Если оно больше нуля, устанавливается косвенный flag *. Передача значения меньше нуля не изменяет * текущее значение косвенного flag и может использоваться для запроса текущего состояния * косвенного flag для указанного object сеанса. * * return value указывает окончательное состояние косвенного flag: 0, если * он сброшен, или 1, если он установлен.

  **Форма вызова [`sqlite3session_indirect`](../../docs/core_catalog/bindings/db.lm2#L27337):**

  ```lm2
  db\sql\sqlite3\sqlite3session_indirect(input_pSession input_bIndirect)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:238366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238366)

  Источник: [sqlite3.c:238363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L238363) · [sqlite3.h:11735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11735)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_d54dc8c78a1edcd3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3session_isempty`](../../docs/core_catalog/bindings/db.lm2#L29247)

  * CAPI3REF: Проверьте, записаны ли в наборе изменений какие-либо изменения. * * Возвращает ненулевое значение, если никакие изменения в присоединенных таблицах не были записаны * object сеанса, переданным в качестве первого argument. В противном случае, если было записано одно или * несколько изменений, верните ноль. * * Даже если эта function возвращает ноль, возможно, что вызов * [sqlite3session_changeset()] для handle сеанса все равно может вернуть * набор изменений, не содержащий никаких изменений. Это может произойти, когда строка в * присоединенной таблице изменяется, а затем позднее * восстанавливаются исходные значения. Однако, если эта function возвращает ненулевое значение, то * гарантировано, что вызов sqlite3session_changeset() вернет * набор изменений, содержащий нулевые изменения.

  **Форма вызова [`sqlite3session_isempty`](../../docs/core_catalog/bindings/db.lm2#L29247):**

  ```lm2
  db\sql\sqlite3\sqlite3session_isempty(input_pSession)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:238381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238381)

  Источник: [sqlite3.c:238377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L238377) · [sqlite3.h:12076](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12076)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_cbcc6ec156c6ab6c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3session_memory_used`](../../docs/core_catalog/bindings/db.lm2#L29267)

  * CAPI3REF: Запрос объема динамической memory, используемой object сеанса. * * Этот API возвращает общий объем динамической memory в byte, * используемый в данный момент object сеанса, переданным в качестве единственного argument.

  **Форма вызова [`sqlite3session_memory_used`](../../docs/core_catalog/bindings/db.lm2#L29267):**

  ```lm2
  db\sql\sqlite3\sqlite3session_memory_used(input_pSession)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:238397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238397)

  Источник: [sqlite3.c:238394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L238394) · [sqlite3.h:12093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12093)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_bc6c53a119a941c5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3session_object_config`](../../docs/core_catalog/bindings/db.lm2#L27354)

  * CAPI3REF: Настройка object сеанса * METHOD: sqlite3_session * * Этот method используется для настройки object сеанса * после его создания. В настоящее время единственными допустимыми значениями второго parameter являются * [SQLITE_SESSION_OBJCONFIG_SIZE] и [SQLITE_SESSION_OBJCONFIG_ROWID]. *

  **Форма вызова [`sqlite3session_object_config`](../../docs/core_catalog/bindings/db.lm2#L27354):**

  ```lm2
  db\sql\sqlite3\sqlite3session_object_config(input_arg1 input_op input_pArg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:238404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238404)

  Источник: [sqlite3.c:238401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L238401) · [sqlite3.h:11669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11669)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_566fc9d9dd64a5f0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3session_patchset`](../../docs/core_catalog/bindings/db.lm2#L27389)

  * CAPI3REF: Создание набора исправлений из object сеанса * METHOD: sqlite3_session * *  Различия между набором исправлений и набором изменений заключаются в следующем: * * record <ul> * <li> DELETE  состоят только из field первичного ключа. * Исходные значения других field опускаются. * <li> Исходные значения всех измененных field исключаются из record * UPDATE. * </ul> * * Большой двоичный object набора исправлений может использоваться с актуальными версиями всех * sqlite3changeset_xxx API  function, за исключением sqlite3changeset_invert(), * которая возвращает SQLITE_CORRUPT, если ему передан набор исправлений. Аналогично, * попытка использовать большой двоичный object набора исправлений со старыми версиями API * sqlite3changeset_xxx также вызывает ошибку SQLITE_CORRUPT. * * Поскольку field "old.*", не относящиеся к первичному ключу, опущены, * конфликты SQLITE_CHANGESET_DATA не могут быть обнаружены или сообщены, если набор исправлений * передается в sqlite3changeset_apply() API. . Другие type конфликтов работают * так же, как и для наборов изменений. * * Изменения внутри патчсета упорядочиваются так же, как и для наборов изменений, * сгенерированных function sqlite3session_changeset() (т.е. все изменения для * одной таблицы группируются вместе, таблицы отображаются в том порядке, в котором * они были прикреплены к object сеанса).

  **Форма вызова [`sqlite3session_patchset`](../../docs/core_catalog/bindings/db.lm2#L27389):**

  ```lm2
  db\sql\sqlite3\sqlite3session_patchset(input_pSession input_pnPatchset input_ppPatchset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:238340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238340)

  Источник: [sqlite3.h:12041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12041) · [sqlite3.h:12070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12070)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_ebcad9c7f9975360).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3session_patchset_strm`](../../docs/core_catalog/bindings/db.lm2#L27419)

  * Потоковая версия sqlite3session_patchset().

  **Форма вызова [`sqlite3session_patchset_strm`](../../docs/core_catalog/bindings/db.lm2#L27419):**

  ```lm2
  db\sql\sqlite3\sqlite3session_patchset_strm(input_pSession input_xOutput input_pOut)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:238324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238324)

  Источник: [sqlite3.c:238321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L238321) · [sqlite3.h:13394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13394)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_faa40046c9489353).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3session_table_filter`](../../docs/core_catalog/bindings/db.lm2#L27436)

  * CAPI3REF: Установите фильтр таблицы для object сеанса. * METHOD: sqlite3_session * * Второй argument (xFilter) — это "filter callback". Для изменений строк * в таблицах, которые не привязаны к object Session, вызывается фильтр *, чтобы определить, следует ли отслеживать изменения в строках таблицы или нет. * Если xFilter возвращает 0, изменения не отслеживаются. Обратите внимание, что после * присоединения таблицы xFilter больше не будет вызываться.

  **Форма вызова [`sqlite3session_table_filter`](../../docs/core_catalog/bindings/db.lm2#L27436):**

  ```lm2
  db\sql\sqlite3\sqlite3session_table_filter(input_pSession input_xFilter input_pCtx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:237509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-237509)

  Источник: [sqlite3.h:11828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11828) · [sqlite3.h:11838](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11838)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_93208dd99399029e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)
