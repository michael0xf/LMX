# Результаты, строки и столбцы

Результаты, строки и столбцы — библиотеки Apache APR-util, libpq и SQLite.

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\sql`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SQLite | [Справка](../../docs/core_catalog/bindings/base_sqlite3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L24690) | Встраиваемые SQL-базы, подготовленные запросы, транзакции и расширения. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L21313) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libpq | [Справка](../../docs/core_catalog/bindings/postgresql_postgresql_libpq.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L21951) | Подключение к PostgreSQL, выполнение SQL-запросов и чтение результатов. |

<a id="purpose-results"></a>
## Результаты, строки и столбцы

Результат содержит строки и столбцы, их типы, длины и признаки NULL. Значения читают, пока жив владеющий ими результат или запрос; текстовое и двоичное представления различаются явно.

### Столбцы текущей строки

| Аргументы | Назначение и использование |
| --- | --- |
| `driver`, `pool` | Driver выбирает реализацию SQL-доступа APR; pool задаёт время жизни создаваемых объектов APR. |
| `arg1`, `iCol`, `arg2`, `row`, `N`, `pStmt`, `res`, `rownum` | В sqlite3_column_* arg1/pStmt — запрос на текущей строке, arg2/iCol — индекс столбца от 0. APR отдельно получает row по rownum, затем читает col. |

- [`db\sql\dbd_get_entry`](../../docs/core_catalog/bindings/db.lm2#L21472)

  apr_dbd_get_entry: получить запись из строки

  **Результат:** значение из строки или NULL, если столбец выходит за пределы.

  **Форма вызова [`apr_dbd_get_entry`](../../docs/core_catalog/bindings/db.lm2#L21472):**

  ```lm2
  db\sql\apr_util\dbd_get_entry(input_driver input_row input_col)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_dbd.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-342)

  Источник: [apr_dbd.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L323) · [apr_dbd.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L330)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_5a02ce0175e4c020).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_get_row`](../../docs/core_catalog/bindings/db.lm2#L21660)

  apr_dbd_get_row: получить строку из набора результатов.

  **Результат:** 0 — успех, -1 — число строк выходит за пределы допустимого диапазона или данные завершены.

  **Форма вызова [`apr_dbd_get_row`](../../docs/core_catalog/bindings/db.lm2#L21660):**

  ```lm2
  db\sql\apr_util\dbd_get_row(input_driver input_pool input_res input_row input_rownum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_dbd.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-334)

  Источник: [apr_dbd.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L309) · [apr_dbd.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L319)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_4f118a40cefee3cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\column_blob`](../../docs/core_catalog/bindings/db.lm2#L27898)

  * CAPI3REF: значения результатов запроса * KEYWORDS: {function доступа к столбцам} * METHOD: sqlite3_stmt * * Сводка: * <table border=0 cellpadding=0 cellspacing=0> * <tr><td> sqlite3_column_blob <td>→<td>BLOB result * <tr><td> sqlite3_column_double <td>→<td>REAL result * <tr><td> sqlite3_column_int <td>→<td>32-bit INTEGER результат * <tr><td> sqlite3_column_int64 <td>→<td>64-bit INTEGER результат * <tr><td> sqlite3_column_text <td>→<td>UTF-8 TEXT результат * <tr><td> sqlite3_column_text16 <td>→<td>UTF-16 TEXT result * <tr><td> sqlite3_column_value <td>→<td>Результат в виде * [sqlite3_value|незащищенного sqlite3_value] object. * <tr><td> <td> <td> * <tr><td> sqlite3_column_bytes <td>→<td>Размер BLOB * или UTF-8 TEXT результат в byte * <tr><td> sqlite3_column_bytes16 * <td>→ <td>Размер UTF-16 * TEXT в byte * <tr><td> sqlite3_column_type <td>→<td>Default * datatype результата * </table> * * Подробности: * * ^Эти процедуры возвращают информацию об одном столбце * текущей строки результата запроса. ^В каждом случае первый argument — это pointer * на [подготовленный оператор], который оценивается ([sqlite3_stmt*] *, который был возвращен из [sqlite3_prepare_v2()] или одного из его вариантов) *, а второй argument — это index столбца, для которого * должна быть возвращена информация. ^Крайний левый столбец набора результатов имеет index 0. * ^Количество столбцов в результате можно определить с помощью * [sqlite3_column_count()]. * * Если оператор SQL в данный момент не указывает на допустимую строку или если * index столбца выходит за пределы допустимого диапазона, результат не определен. * Эти подпрограммы могут быть вызваны только тогда, когда последний вызов * [sqlite3_step()] вернул [SQLITE_ROW] и ни * [sqlite3_reset()], ни [sqlite3_finalize()] впоследствии не вызывались. * Если какая-либо из этих подпрограмм вызывается после [sqlite3_reset()] или * [sqlite3_finalize()] или после того, как [sqlite3_step()] вернула * что-то отличное от [SQLITE_ROW], результаты не определены. * Если [sqlite3_step()] или [sqlite3_reset()] или [sqlite3_finalize()] * вызываются из другого thread, пока любая из этих подпрограмм * находится в состоянии ожидания, то результаты не определены. * * Первые шесть интерфейсов (_blob, _double, _int, _int64, _text и _text16) * каждый возвращают значение столбца результата в определенном format данных. Если * столбец результата изначально не соответствует запрошенному format (например, * если запрос возвращает integer, но для извлечения значения используется * интерфейс sqlite3_column_text()), то выполняется автоматическое преобразование type. * * ^Процедура sqlite3_column_type() возвращает * [SQLITE_INTEGER | код datatype] для исходного datatype * столбца результата. ^return value — одно из [SQLITE_INTEGER], * [SQLITE_FLOAT], [SQLITE_TEXT], [SQLITE_BLOB], или [SQLITE_NULL]. * return value sqlite3_column_type() может использоваться для решения, * какой из первых шести интерфейсов следует использовать для извлечения значения столбца. * Значение, возвращаемое function sqlite3_column_type(), имеет смысл только в том случае, если * для рассматриваемого значения не произошло никаких автоматических преобразований type. * После преобразования type результат вызова sqlite3_column_type() * не определен, хотя и безвреден. Будущие * версии SQLite могут изменить поведение sqlite3_column_type() * после преобразования type. * * Если результатом является строка BLOB или TEXT, то интерфейсы sqlite3_column_bytes() * или sqlite3_column_bytes16() могут использоваться для определения размера * этого BLOB или строки. * * ^Если результатом является строка BLOB или UTF-8 , то процедура sqlite3_column_bytes() * возвращает количество byte в этом BLOB или строке. * ^Если результатом является строка UTF-16 , то sqlite3_column_bytes() преобразует * строку в UTF-8  и затем возвращает количество byte. * ^Если результатом является числовое значение, то sqlite3_column_bytes() использует * [sqlite3_snprintf()] для преобразования этого значения в строку UTF-8  и возвращает * количество byte в этой строке. * ^Если результатом является NULL, то sqlite3_column_bytes() возвращает ноль. * * ^Если результатом является строка BLOB или UTF-16 , то процедура sqlite3_column_bytes16() * возвращает количество byte в этом BLOB или строке. * ^Если результатом является строка UTF-8 , то sqlite3_column_bytes16() преобразует * строку в UTF-16  и затем возвращает количество byte. * ^Если результатом является числовое значение, то sqlite3_column_bytes16() использует * [sqlite3_snprintf()] для преобразования этого значения в строку UTF-16  и возвращает * количество byte в этой строке. * ^Если результатом является NULL, то sqlite3_column_bytes16() возвращает ноль. * * ^Значения, возвращаемые function [sqlite3_column_bytes()] и * [sqlite3_column_bytes16()], не включают нулевые терминаторы в конце * строки. ^Для ясности: значения, возвращаемые * [sqlite3_column_bytes()] и [sqlite3_column_bytes16()] — это количество * byte в строке, а не количество символов. * * ^Строки, возвращаемые function sqlite3_column_text() и sqlite3_column_text16(), * даже пустые строки, всегда заканчиваются нулем. ^ Возвращаемое * значение из sqlite3_column_blob() для BLOB нулевой длины представляет собой pointer NULL. * * ^Строки, возвращаемые sqlite3_column_text16(), всегда имеют byte order *, который является родным для платформы, независимо от установленной * кодировки текста для базы данных. * * Внимание: ^object, возвращаемый function [sqlite3_column_value()], является * [незащищенным sqlite3_value]. В многопоточной среде * незащищенный object sqlite3_value можно безопасно использовать только с * [sqlite3_bind_value()] и [sqlite3_result_value()]. * Если object [незащищенный sqlite3_value], возвращаемый * [sqlite3_column_value()], используется каким-либо другим способом, включая вызовы * таких подпрограмм, как [sqlite3_value_int()], [sqlite3_value_text()], * or [sqlite3_value_bytes()], поведение не является потокобезопасным. * Следовательно, интерфейс sqlite3_column_value() * обычно полезен только в реализации * [определяемых приложением function SQL] или [виртуальных таблиц], а не в * коде приложения верхнего уровня. * * Эти процедуры могут пытаться преобразовать datatype результата. * ^Например, если внутреннее представление — FLOAT и запрашивается текстовый результат *, то [sqlite3_snprintf()] используется внутри для автоматического * преобразования. ^(В следующей таблице подробно описаны * применяемые преобразования: * * * <table border="1"> * <tr><th> Internal Type <th> Запрошенный type <th> Conversion * * <tr><td> NULL <td> INTEGER <td> Result — 0 * <tr><td> NULL <td> FLOAT <td> Result — 0.0 * <tr><td> NULL <td> TEXT <td> Result — pointer NULL * <tr><td> NULL <td> BLOB <td> Result — это pointer NULL * <tr><td> INTEGER <td> FLOAT <td> Преобразование integer в float * <tr><td> INTEGER <td> TEXT <td> ASCII Визуализация integer * <tr><td> INTEGER <td> BLOB <td> То же, что и INTEGER->TEXT * <tr><td> FLOAT <td> INTEGER <td> [CAST] to INTEGER * <tr><td> FLOAT <td> TEXT <td> ASCII Визуализация float * <tr><td> FLOAT <td> BLOB <td> [CAST] to BLOB * <tr><td> TEXT <td> INTEGER <td> [CAST] to INTEGER * <tr><td> TEXT <td> FLOAT <td> [CAST] to REAL * <tr><td> TEXT <td> BLOB <td> Без изменений * <tr><td> BLOB <td> INTEGER <td> [CAST] to INTEGER * <tr><td> BLOB <td> FLOAT <td> [CAST] to REAL * <tr><td> BLOB <td> TEXT <td> [CAST] to TEXT, убедитесь, что нулевой терминатор * </table> * )^ * * Обратите внимание, что при преобразовании type pointer, возвращенные предыдущими * вызовами sqlite3_column_blob(), sqlite3_column_text(),  и/или * sqlite3_column_text16(), могут быть признаны недействительными. * Преобразования type и недействительность pointer могут произойти * в следующих случаях: * * <ul> * <li> . Исходным содержимым является BLOB и вызывается sqlite3_column_text() или * sqlite3_column_text16(). Возможно, * к строке потребуется добавить нулевой терминатор. </li> * <li> Первоначальное содержимое — UTF-8 text и вызывается sqlite3_column_bytes16() или * sqlite3_column_text16(). Содержимое должно быть преобразовано * в UTF-16.</li> * <li> . Исходное содержимое — UTF-16 text и вызывается sqlite3_column_bytes() или * sqlite3_column_text(). Содержимое должно быть преобразовано * в UTF-8.</li> * </ul> * * ^Преобразования между UTF-16be и UTF-16le всегда выполняются на месте и * не делают недействительным предыдущий pointer, хотя, конечно, содержимое buffer, * на который ссылаются предыдущие pointer, будет изменено. Другие виды преобразования * выполняются на месте, когда это возможно, но иногда они * невозможны, и в таких случаях предыдущие pointer становятся недействительными. * * Самая безопасная политика — вызывать эти подпрограммы * одним из следующих способов: * * <ul> * <li>sqlite3_column_text() , за которым следует sqlite3_column_bytes()</li> * <li>sqlite3_column_blob() , за которым следует sqlite3_column_bytes()</li> * <li>sqlite3_column_text16() , за которым следует sqlite3_column_bytes16()</li> * </ul> * * . Другими словами, вам следует сначала вызвать sqlite3_column_text(), * sqlite3_column_blob(),  или sqlite3_column_text16(), чтобы принудительно получить результат. * в нужный format, затем вызовите sqlite3_column_bytes() или * sqlite3_column_bytes16(), чтобы узнать размер результата. Не смешивайте вызовы * sqlite3_column_text() или sqlite3_column_blob() с вызовами * sqlite3_column_bytes16() и не смешивайте вызовы sqlite3_column_text16() * с вызовами sqlite3_column_bytes(). * * ^Возвращенные pointer действительны до тех пор, пока не произойдет преобразование type, * описанное выше, или пока не будет вызвано [sqlite3_step()] или [sqlite3_reset()] или * [sqlite3_finalize()]. ^Область memory, используемая для хранения строк * и BLOB-object, освобождается автоматически. Не передавайте pointer, возвращенные * из [sqlite3_column_blob()], [sqlite3_column_text()], etc. в * [sqlite3_free()]. * * Пока входные parameter верны, эти процедуры * завершатся ошибкой только в том случае, если во время преобразования format возникает ошибка нехватки memory. * Только следующий подмножество интерфейсов подвержено ошибкам нехватки memory: * * <ul> * <li> sqlite3_column_blob() * <li> sqlite3_column_text() * <li> sqlite3_column_text16() * <li> sqlite3_column_bytes() * <li> sqlite3_column_bytes16() * </ul> * * Если возникает ошибка нехватки memory, то return value этих * процедур такое же, как если бы столбец содержал значение SQL NULL . * Действительные возвраты SQL NULL  можно отличить от ошибок нехватки memory * путем вызова [sqlite3_errcode()] сразу после получения подозрительного * return value и перед вызовом любого * другого интерфейса SQLite в том же [подключении к базе данных].

  **Форма вызова [`sqlite3_column_blob`](../../docs/core_catalog/bindings/db.lm2#L27898):**

  ```lm2
  db\sql\sqlite3\column_blob(input_arg1 input_iCol)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:94692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94692)

  Источник: [sqlite3.c:94688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94688) · [sqlite3.h:5416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5416)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_72d4037724e2cd70).

  **По теме:** [DevDocs: sqlite3_column_blob](https://devdocs.io/sqlite/c3ref/column_blob) · [Википедия: Объектная система хранения](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8A%D0%B5%D0%BA%D1%82%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%85%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_blob](https://www.sqlite.org/c3ref/column_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_bytes`](../../docs/core_catalog/bindings/db.lm2#L27929)

  **Форма вызова [`sqlite3_column_bytes`](../../docs/core_catalog/bindings/db.lm2#L27929):**

  ```lm2
  db\sql\sqlite3\column_bytes(input_arg1 input_iCol)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:94702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94702)

  Источник: [sqlite3.h:5636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5636) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_47549e91edd3301f).

  **По теме:** [DevDocs: sqlite3_column_bytes](https://devdocs.io/sqlite/c3ref/column_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_bytes](https://www.sqlite.org/c3ref/column_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_bytes16`](../../docs/core_catalog/bindings/db.lm2#L27936)

  **Форма вызова [`sqlite3_column_bytes16`](../../docs/core_catalog/bindings/db.lm2#L27936):**

  ```lm2
  db\sql\sqlite3\column_bytes16(input_arg1 input_iCol)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:94707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94707)

  Источник: [sqlite3.h:5637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5637) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3ca2f579b2a1b6dd).

  **По теме:** [DevDocs: sqlite3_column_bytes16](https://devdocs.io/sqlite/c3ref/column_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_bytes16](https://www.sqlite.org/c3ref/column_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_count`](../../docs/core_catalog/bindings/db.lm2#L29438)

  * CAPI3REF: количество столбцов в наборе результатов * METHOD: sqlite3_stmt * * ^Возвращает количество столбцов в наборе результатов, возвращенном * [подготовленным оператором]. ^Если эта подпрограмма возвращает 0, это означает, что * [подготовленный оператор] не возвращает никаких данных (например, [UPDATE]). * ^Однако тот факт, что эта процедура возвращает положительное число, * не означает, что будет возвращена одна или несколько строк данных. ^ Оператор SELECT * всегда будет иметь положительный результат sqlite3_column_count(), но в зависимости от * ограничений предложения WHERE и содержимого таблицы он может не возвращать строк. * * См. также: [sqlite3_data_count()]

  **Форма вызова [`sqlite3_column_count`](../../docs/core_catalog/bindings/db.lm2#L29438):**

  ```lm2
  db\sql\sqlite3\column_count(input_pStmt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:94577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94577)

  Источник: [sqlite3.c:94574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94574) · [sqlite3.h:5151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5151)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_ffb29a2550f6ac79).

  **По теме:** [DevDocs: sqlite3_column_count](https://devdocs.io/sqlite/c3ref/column_count) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_count](https://www.sqlite.org/c3ref/column_count.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_database_name`](../../docs/core_catalog/bindings/db.lm2#L27797)

  * CAPI3REF: источник данных в результате запроса * METHOD: sqlite3_stmt * * ^Эти процедуры предоставляют средства для определения базы данных, таблицы и * столбца таблицы, которые являются источником определенного столбца результата в * [SELECT] операторе. * ^Имя базы данных, таблицы или столбца может быть возвращено в виде * string UTF-8  или UTF-16 . ^Процедуры _database_ возвращают * имя базы данных, процедуры _table_ возвращают имя таблицы и * процедуры origin_ возвращают имя столбца. * ^Возвращённая string действительна до тех пор, пока [подготовленный оператор] не будет уничтожен * с помощью [sqlite3_finalize()] или пока оператор не будет автоматически * повторно подготовлен при первом вызове [sqlite3_step()] для конкретного запуска * или пока та же информация не будет запрошена * снова в другой кодировке. * * ^Возвращаемые имена являются исходными именами без псевдонимов * базы данных, таблицы и столбца. * * ^Первым argument этих интерфейсов является [подготовленный оператор]. * ^Эти function возвращают информацию о N-м столбце результата, * возвращенном оператором, где N — второй argument function. * ^Самый левый столбец для этих процедур — это столбец 0. * * ^Если N-й столбец, возвращаемый оператором, является выражением или * подзапросом и не является значением столбца, то все эти function возвращают * NULL. ^Эти процедуры могут также возвращать NULL, если возникает ошибка распределения memory *. ^В противном случае они возвращают имя подключенной базы данных, таблицы или столбца, из которого был извлечен столбец результатов запроса. * * ^Как и все другие API SQLite, те, чьи имена заканчиваются на "16", возвращают * UTF-16 кодированные string, а другие function возвращают UTF-8. * * ^Эти API доступны только в том случае, если библиотека была скомпилирована с * [SQLITE_ENABLE_COLUMN_METADATA] символом C-препроцессора. * * Если два или более thread вызывают один или несколько * [sqlite3_column_database_name | интерфейсы метаданных столбца] * для одного и того же [подготовленного оператора] и столбца результатов * одновременно, тогда результаты не определены.

  **Форма вызова [`sqlite3_column_database_name`](../../docs/core_catalog/bindings/db.lm2#L27797):**

  ```lm2
  db\sql\sqlite3\column_database_name(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:94900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94900)

  Источник: [sqlite3.c:94895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94895) · [sqlite3.h:5197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5197)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_80834bdae9546cd0).

  **По теме:** [DevDocs: sqlite3_column_database_name](https://devdocs.io/sqlite/c3ref/column_database_name) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_database_name](https://www.sqlite.org/c3ref/column_database_name.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_database_name16`](../../docs/core_catalog/bindings/db.lm2#L27838)

  **Форма вызова [`sqlite3_column_database_name16`](../../docs/core_catalog/bindings/db.lm2#L27838):**

  ```lm2
  db\sql\sqlite3\column_database_name16(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:94904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94904)

  Источник: [sqlite3.h:5240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5240) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_f46bbc5c8435d8e3).

  **По теме:** [DevDocs: sqlite3_column_database_name16](https://devdocs.io/sqlite/c3ref/column_database_name) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_database_name16](https://www.sqlite.org/c3ref/column_database_name.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_decltype`](../../docs/core_catalog/bindings/db.lm2#L27807)

  * CAPI3REF: Объявленный datatype результата запроса * METHOD: sqlite3_stmt * * ^(Первый parameter — [подготовленный оператор]. * Если этот оператор является оператором [SELECT] и N-й столбец * возвращаемого набора результатов этого [SELECT] является столбцом таблицы (а не * выражением или подзапросом), то объявленный type таблицы * возвращается столбец.)^ ^Если N-й столбец набора результатов является * выражением или подзапросом, то возвращается pointer NULL. * ^Возвращаемая string всегда имеет кодировку UTF-8 encoded. * * ^(Например, дана схема базы данных: * * CREATE TABLE t1(c1 VARIANT); * * и следующий оператор, который необходимо скомпилировать: * * SELECT c1 + 1, c1 FROM t1; * * эта подпрограмма вернет string "VARIANT" для второй столбец результата * (i==1) и pointer NULL для первого столбца результата (i==0).)^ * * ^SQLite использует динамическую типизацию во время выполнения. ^Поэтому тот факт, что столбец * объявлен как содержащий определенный type, не означает, что * данные, хранящиеся в этом столбце, имеют объявленный type. SQLite * строго типизирован, но типизация является динамической, а не статической. ^type * связан с отдельными значениями, а не с контейнерами, * используемыми для хранения этих значений.

  **Форма вызова [`sqlite3_column_decltype`](../../docs/core_catalog/bindings/db.lm2#L27807):**

  ```lm2
  db\sql\sqlite3\column_decltype(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:94884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94884)

  Источник: [sqlite3.c:94880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94880) · [sqlite3.h:5246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5246)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_cc85dc3763be6b5b).

  **По теме:** [DevDocs: sqlite3_column_decltype](https://devdocs.io/sqlite/c3ref/column_decltype) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_decltype](https://www.sqlite.org/c3ref/column_decltype.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_decltype16`](../../docs/core_catalog/bindings/db.lm2#L27845)

  **Форма вызова [`sqlite3_column_decltype16`](../../docs/core_catalog/bindings/db.lm2#L27845):**

  ```lm2
  db\sql\sqlite3\column_decltype16(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:94888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94888)

  Источник: [sqlite3.h:5277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5277) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_636d869264849513).

  **По теме:** [DevDocs: sqlite3_column_decltype16](https://devdocs.io/sqlite/c3ref/column_decltype) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_decltype16](https://www.sqlite.org/c3ref/column_decltype.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_double`](../../docs/core_catalog/bindings/db.lm2#L27917)

  **Форма вызова [`sqlite3_column_double`](../../docs/core_catalog/bindings/db.lm2#L27917):**

  ```lm2
  db\sql\sqlite3\column_double(input_arg1 input_iCol)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:94712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94712)

  Источник: [sqlite3.h:5630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5630) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_57cbf18afd047b90).

  **По теме:** [DevDocs: sqlite3_column_double](https://devdocs.io/sqlite/c3ref/column_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_double](https://www.sqlite.org/c3ref/column_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_int`](../../docs/core_catalog/bindings/db.lm2#L27943)

  **Форма вызова [`sqlite3_column_int`](../../docs/core_catalog/bindings/db.lm2#L27943):**

  ```lm2
  db\sql\sqlite3\column_int(input_arg1 input_iCol)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:94717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94717)

  Источник: [sqlite3.h:5631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5631) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_61418369c7dc0b0e).

  **По теме:** [DevDocs: sqlite3_column_int](https://devdocs.io/sqlite/c3ref/column_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_int](https://www.sqlite.org/c3ref/column_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_int64`](../../docs/core_catalog/bindings/db.lm2#L27974)

  **Форма вызова [`sqlite3_column_int64`](../../docs/core_catalog/bindings/db.lm2#L27974):**

  ```lm2
  db\sql\sqlite3\column_int64(input_arg1 input_iCol)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:94722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94722)

  Источник: [sqlite3.h:5632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5632) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_e0efa67849c4d3f5).

  **По теме:** [DevDocs: sqlite3_column_int64](https://devdocs.io/sqlite/c3ref/column_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_int64](https://www.sqlite.org/c3ref/column_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_name`](../../docs/core_catalog/bindings/db.lm2#L27759)

  * CAPI3REF: Имена столбцов в наборе результатов * METHOD: sqlite3_stmt * * ^Эти подпрограммы возвращают имя, присвоенное определенному столбцу * в наборе результатов оператора [SELECT]. ^Интерфейс sqlite3_column_name() * возвращает pointer на string UTF-8 , заканчивающуюся нулем *, а sqlite3_column_name16() возвращает pointer на string, заканчивающуюся нулем * UTF-16 . ^Первый parameter — это [подготовленный оператор] *, реализующий оператор [SELECT]. ^Второй parameter — * номер столбца. ^ Крайний левый столбец — номер 0. * * ^Возвращенный строковый pointer действителен до тех пор, пока [подготовленный оператор] * не будет уничтожен с помощью [sqlite3_finalize()] или пока оператор не будет автоматически * повторно подготовлен при первом вызове [sqlite3_step()] для конкретного запуска * или до следующего вызова * sqlite3_column_name() или sqlite3_column_name16() в том же столбце. * * ^Если sqlite3_malloc() завершается с ошибкой во время обработки любой процедуры * (например, во время преобразования из UTF-8  в UTF-16) , то возвращается pointer * NULL. * * ^Имя результирующего столбца является значением предложения "AS" для * этого столбца, если существует Предложение AS Если предложение AS * отсутствует, имя столбца не указано и может меняться от * одной версии SQLite к другой.

  **Форма вызова [`sqlite3_column_name`](../../docs/core_catalog/bindings/db.lm2#L27759):**

  ```lm2
  db\sql\sqlite3\column_name(input_arg1 input_N)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:94861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94861)

  Источник: [sqlite3.c:94857](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94857) · [sqlite3.h:5167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5167)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_b7a814dfb32052f7).

  **По теме:** [DevDocs: sqlite3_column_name](https://devdocs.io/sqlite/c3ref/column_name) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_name](https://www.sqlite.org/c3ref/column_name.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_name16`](../../docs/core_catalog/bindings/db.lm2#L27771)

  **Форма вызова [`sqlite3_column_name16`](../../docs/core_catalog/bindings/db.lm2#L27771):**

  ```lm2
  db\sql\sqlite3\column_name16(input_arg1 input_N)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:94865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94865)

  Источник: [sqlite3.h:5195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5195) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_0990cd1c1bfae190).

  **По теме:** [DevDocs: sqlite3_column_name16](https://devdocs.io/sqlite/c3ref/column_name) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_name16](https://www.sqlite.org/c3ref/column_name.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_origin_name`](../../docs/core_catalog/bindings/db.lm2#L27817)

  * Возвращает имя столбца таблицы, из которого получается столбец результата. * NULL возвращается, если столбец результата является выражением, константой или * чем-то еще, что не является однозначной ссылкой на столбец базы данных.

  **Форма вызова [`sqlite3_column_origin_name`](../../docs/core_catalog/bindings/db.lm2#L27817):**

  ```lm2
  db\sql\sqlite3\column_origin_name(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:94928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94928)

  Источник: [sqlite3.c:94923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94923) · [sqlite3.h:5243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5243)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_6b89285cac853d1b).

  **По теме:** [DevDocs: sqlite3_column_origin_name](https://devdocs.io/sqlite/c3ref/column_database_name) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_origin_name](https://www.sqlite.org/c3ref/column_database_name.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_origin_name16`](../../docs/core_catalog/bindings/db.lm2#L27852)

  **Форма вызова [`sqlite3_column_origin_name16`](../../docs/core_catalog/bindings/db.lm2#L27852):**

  ```lm2
  db\sql\sqlite3\column_origin_name16(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:94932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94932)

  Источник: [sqlite3.h:5244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5244) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3b6eb13f739f0b31).

  **По теме:** [DevDocs: sqlite3_column_origin_name16](https://devdocs.io/sqlite/c3ref/column_database_name) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_origin_name16](https://www.sqlite.org/c3ref/column_database_name.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_table_name`](../../docs/core_catalog/bindings/db.lm2#L27826)

  * Возвращает имя таблицы, из которой получается столбец результатов. * NULL возвращается, если столбец результата является выражением, константой или * чем-то еще, что не является однозначной ссылкой на столбец базы данных.

  **Форма вызова [`sqlite3_column_table_name`](../../docs/core_catalog/bindings/db.lm2#L27826):**

  ```lm2
  db\sql\sqlite3\column_table_name(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:94914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94914)

  Источник: [sqlite3.c:94909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94909) · [sqlite3.h:5241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5241)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_0c950e0eba145f54).

  **По теме:** [DevDocs: sqlite3_column_table_name](https://devdocs.io/sqlite/c3ref/column_database_name) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_table_name](https://www.sqlite.org/c3ref/column_database_name.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_table_name16`](../../docs/core_catalog/bindings/db.lm2#L27859)

  **Форма вызова [`sqlite3_column_table_name16`](../../docs/core_catalog/bindings/db.lm2#L27859):**

  ```lm2
  db\sql\sqlite3\column_table_name16(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:94918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94918)

  Источник: [sqlite3.h:5242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5242) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_06d442d90f15b0a0).

  **По теме:** [DevDocs: sqlite3_column_table_name16](https://devdocs.io/sqlite/c3ref/column_database_name) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_table_name16](https://www.sqlite.org/c3ref/column_database_name.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_text`](../../docs/core_catalog/bindings/db.lm2#L27883)

  **Форма вызова [`sqlite3_column_text`](../../docs/core_catalog/bindings/db.lm2#L27883):**

  ```lm2
  db\sql\sqlite3\column_text(input_arg1 input_iCol)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:94727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94727)

  Источник: [sqlite3.h:5633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5633) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_e7c2168a0941e6f9).

  **По теме:** [DevDocs: sqlite3_column_text](https://devdocs.io/sqlite/c3ref/column_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_text](https://www.sqlite.org/c3ref/column_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_text16`](../../docs/core_catalog/bindings/db.lm2#L27905)

  **Форма вызова [`sqlite3_column_text16`](../../docs/core_catalog/bindings/db.lm2#L27905):**

  ```lm2
  db\sql\sqlite3\column_text16(input_arg1 input_iCol)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:94742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94742)

  Источник: [sqlite3.h:5634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5634) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_84d4fe72f863306f).

  **По теме:** [DevDocs: sqlite3_column_text16](https://devdocs.io/sqlite/c3ref/column_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_text16](https://www.sqlite.org/c3ref/column_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_type`](../../docs/core_catalog/bindings/db.lm2#L27950)

  **Форма вызова [`sqlite3_column_type`](../../docs/core_catalog/bindings/db.lm2#L27950):**

  ```lm2
  db\sql\sqlite3\column_type(input_arg1 input_iCol)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:94748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94748)

  Источник: [sqlite3.h:5638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5638) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_752d4f8105100099).

  **По теме:** [DevDocs: sqlite3_column_type](https://devdocs.io/sqlite/c3ref/column_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_type](https://www.sqlite.org/c3ref/column_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\column_value`](../../docs/core_catalog/bindings/db.lm2#L27962)

  **Форма вызова [`sqlite3_column_value`](../../docs/core_catalog/bindings/db.lm2#L27962):**

  ```lm2
  db\sql\sqlite3\column_value(input_arg1 input_iCol)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:94732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94732)

  Источник: [sqlite3.h:5635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5635) · [sqlite3.h:4317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4317)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_d7c6ba696860c3e9).

  **По теме:** [DevDocs: sqlite3_column_value](https://devdocs.io/sqlite/c3ref/column_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_column_value](https://www.sqlite.org/c3ref/column_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

### Значения аргументов

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | arg1 — значение sqlite3_value, которое читают, копируют или освобождают. У sqlite3_value_pointer arg2 задаёт имя типа для проверки хранимого указателя. |

- [`db\sql\value_blob`](../../docs/core_catalog/bindings/db.lm2#L29578)

  * CAPI3REF: Получение значений SQL * METHOD: sqlite3_value * * Сводка: * <table border=0 cellpadding=0 cellspacing=0> * <tr><td> sqlite3_value_blob <td>→<td>BLOB значение * <tr><td> sqlite3_value_double <td>→<td>REAL значение * <tr><td> sqlite3_value_int <td>→<td>32-bit Значение INTEGER * <tr><td> sqlite3_value_int64 <td>→<td>64-bit Значение INTEGER * <tr><td> sqlite3_value_pointer <td>→<td>Значение pointer * <tr><td> sqlite3_value_text <td>→<td>UTF-8 TEXT значение * <tr><td> sqlite3_value_text16 <td>→<td>UTF-16 TEXT значение в * собственном порядке byte * <tr><td> sqlite3_value_text16be <td>→<td>UTF-16be TEXT значение * <tr><td> sqlite3_value_text16le <td>→<td>UTF-16le Значение TEXT * <tr><td> <td> <td> * <tr><td> sqlite3_value_bytes <td>→<td>Размер BLOB * или UTF-8 TEXT в byte * <tr><td> sqlite3_value_bytes16 * <td>→ <td>Размер UTF-16 * TEXT в byte * <tr><td> sqlite3_value_type <td>→<td>Default * datatype значения * <tr><td> sqlite3_value_numeric_type * <td>→ <td>Лучший числовой datatype значения * <tr><td> sqlite3_value_nochange * <td>→ <td>True если столбец не изменился в UPDATE * относительно виртуальной таблицы. * <tr><td> sqlite3_value_frombind * <td>→ <td>True, если значение получено из [привязанного parameter] * </table> * * Подробности: * * Эти процедуры извлекают информацию о type, размере и содержимом из * [защищенных sqlite3_value] object. Защищенные object sqlite3_value * используются для передачи информации о parameter в function, которые * реализуют [определяемые приложением function SQL] и [виртуальные таблицы]. * * Эти процедуры работают только с object [protected sqlite3_value]. * Любая попытка использовать эти процедуры на [незащищенном sqlite3_value] * не является потокобезопасной. * * ^Эти процедуры работают так же, как соответствующие [function доступа к столбцу] * за исключением того, что эти процедуры принимают один pointer на object [protected sqlite3_value] * вместо pointer [sqlite3_stmt*] и integer номер столбца. * * ^Интерфейс sqlite3_value_text16() извлекает string UTF-16 * в собственном порядке byte хост-машины. ^Интерфейсы * sqlite3_value_text16be() и sqlite3_value_text16le() * извлекают string UTF-16  как с прямым порядком byte, так и с прямым порядком byte соответственно. * * ^Если object V [sqlite3_value] был инициализирован * с использованием [sqlite3_bind_pointer(S,I,P,X,D)] или [sqlite3_result_pointer(C,P,X,D)] * и если X и Y являются string, которые сравниваются равными в соответствии с strcmp(X,Y), * тогда sqlite3_value_pointer(V,Y) будет верните pointer P. ^В противном случае * sqlite3_value_pointer(V,Y) вернет NULL. Процедура sqlite3_bind_pointer() * является частью [интерфейса передачи pointer], добавленного для SQLite 3.20.0. * * ^(Интерфейс sqlite3_value_type(V) возвращает * [SQLITE_INTEGER | код datatype] для исходного datatype * [sqlite3_value] object V. return value является одним из [SQLITE_INTEGER], * [SQLITE_FLOAT], [SQLITE_TEXT], [SQLITE_BLOB], or [SQLITE_NULL].)^ * Другие интерфейсы могут изменить datatype для object sqlite3_value. * Например, если datatype изначально SQLITE_INTEGER и * sqlite3_value_text(V) вызывается для извлечения текстового значения для этого * integer, то последующие вызовы sqlite3_value_type(V) могут вернуть * SQLITE_TEXT. Происходит ли * постоянное внутреннее преобразование datatype, не определено и может меняться от одной версии SQLite к другой. * * ^(Интерфейс sqlite3_value_numeric_type() пытается применить * числовое соответствие к значению. Это означает, что * предпринята попытка преобразовать значение в integer или с плавающей запятой. Если * такое преобразование возможно без потери информации (другими * словами, если значение представляет собой string, похожую на число) *, то преобразование выполняется. В противном случае преобразование не происходит. * [SQLITE_INTEGER | datatype] после преобразования.)^ * * ^В method [xUpdate] [виртуальной таблицы] интерфейс * sqlite3_value_nochange(X) возвращает true тогда и только тогда, когда * столбец, соответствующий X, не изменяется в результате операции UPDATE, * для реализации которого был вызван вызов method xUpdate, и если * предыдущий Вызов method [xColumn], который был вызван для извлечения * значения для этого столбца, возвращенного без установки результата (вероятно * потому, что он запросил [sqlite3_vtab_nochange()] и обнаружил, что столбец * не изменился). ^В method [xUpdate] любое значение, для которого * sqlite3_value_nochange(X) истинно, во всех других отношениях * будет отображаться как значение NULL. Если sqlite3_value_nochange(X) вызывается где-либо кроме * кроме вызова method [xUpdate] для оператора UPDATE, то * return value является произвольным и бессмысленным. * * ^Интерфейс sqlite3_value_frombind(X) возвращает ненулевое значение, если * значение X получено из одного из [sqlite3_bind_int|sqlite3_bind()] * interfaces. ^Если X происходит из буквального значения SQL, столбца таблицы, * или выражения, то sqlite3_value_frombind(X) возвращает ноль. * * Обратите особое внимание на то, что pointer, возвращаемый * из [sqlite3_value_blob()], [sqlite3_value_text()], or * [sqlite3_value_text16()], может быть признан недействительным при последующем вызове * [sqlite3_value_bytes()], [sqlite3_value_bytes16()], [sqlite3_value_text()], * or [sqlite3_value_text16()]. * * Эти процедуры должны вызываться из того же thread, что и * function SQL, которая предоставила parameter [sqlite3_value*]. * * Пока входной parameter правильный, эти процедуры могут * дать сбой только в случае возникновения ошибки нехватки memory при попытке * UTF8→UTF16 или UTF16→UTF8 преобразования. * Если возникает ошибка нехватки memory, то return value этих * процедур такое же, как если бы столбец содержал значение SQL NULL . * Если входные данные sqlite3_value не были получены из [sqlite3_value_dup()], * тогда действительные возвраты SQL NULL  также можно отличить от * ошибок нехватки memory после извлечения значения * путем вызова [sqlite3_errcode()] сразу после получения подозрительного * return value и до того, как какой-либо * другой интерфейс SQLite будет вызван в том же [подключении к базе данных]. * Если входные данные sqlite3_value были получены из sqlite3_value_dup(), то * они отключаются от соединения с базой данных и поэтому sqlite3_errcode() * не будет работать. * В этом случае единственный способ отличить состояние * нехватки memory от истинного SQL NULL  — это вызвать sqlite3_value_type() на входе *, чтобы проверить, является ли это NULL, прежде чем пытаться извлечь значение.

  **Форма вызова [`sqlite3_value_blob`](../../docs/core_catalog/bindings/db.lm2#L29578):**

  ```lm2
  db\sql\sqlite3\value_blob(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93432)

  Источник: [sqlite3.c:93428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93428) · [sqlite3.h:6061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6061)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_4c9fc04ef8337d24).

  **По теме:** [DevDocs: sqlite3_value_blob](https://devdocs.io/sqlite/c3ref/value_blob) · [Википедия: Объектная система хранения](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8A%D0%B5%D0%BA%D1%82%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%85%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_blob](https://www.sqlite.org/c3ref/value_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_bytes`](../../docs/core_catalog/bindings/db.lm2#L29616)

  **Форма вызова [`sqlite3_value_bytes`](../../docs/core_catalog/bindings/db.lm2#L29616):**

  ```lm2
  db\sql\sqlite3\value_bytes(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93445)

  Источник: [sqlite3.h:6194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6194) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_0c830145bc50ce2a).

  **По теме:** [DevDocs: sqlite3_value_bytes](https://devdocs.io/sqlite/c3ref/value_blob) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_bytes](https://www.sqlite.org/c3ref/value_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_bytes16`](../../docs/core_catalog/bindings/db.lm2#L29622)

  **Форма вызова [`sqlite3_value_bytes16`](../../docs/core_catalog/bindings/db.lm2#L29622):**

  ```lm2
  db\sql\sqlite3\value_bytes16(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93448)

  Источник: [sqlite3.h:6195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6195) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a58f462c3bb15762).

  **По теме:** [DevDocs: sqlite3_value_bytes16](https://devdocs.io/sqlite/c3ref/value_blob) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_bytes16](https://www.sqlite.org/c3ref/value_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_double`](../../docs/core_catalog/bindings/db.lm2#L29606)

  **Форма вызова [`sqlite3_value_double`](../../docs/core_catalog/bindings/db.lm2#L29606):**

  ```lm2
  db\sql\sqlite3\value_double(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93451)

  Источник: [sqlite3.h:6186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6186) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a1acf6f09bd68eb6).

  **По теме:** [DevDocs: sqlite3_value_double](https://devdocs.io/sqlite/c3ref/value_blob) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_double](https://www.sqlite.org/c3ref/value_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_dup`](../../docs/core_catalog/bindings/db.lm2#L28735)

  * CAPI3REF: копирование и освобождение значений SQL * METHOD: sqlite3_value * * ^Интерфейс sqlite3_value_dup(V) создает копию object [sqlite3_value] * V и возвращает pointer на эту копию. ^Возвращенный [sqlite3_value] * является [защищенным sqlite3_value] object, даже если входные данные не являются таковыми. * ^Интерфейс sqlite3_value_dup(V) возвращает NULL, если V равно NULL или если memory allocation * не удалось. ^Если V — это [значение pointer], то результатом * sqlite3_value_dup(V) будет значение NULL. * * ^Интерфейс sqlite3_value_free(V) освобождает object [sqlite3_value] *, ранее полученный из [sqlite3_value_dup()]. ^Если V — pointer NULL *, то sqlite3_value_free(V) — безвредный неактивный object.

  **Форма вызова [`sqlite3_value_dup`](../../docs/core_catalog/bindings/db.lm2#L28735):**

  ```lm2
  db\sql\sqlite3\value_dup(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93595)

  Источник: [sqlite3.c:93593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93593) · [sqlite3.h:6242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6242)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_4ca5611a12b0ba61).

  **По теме:** [DevDocs: sqlite3_value_dup](https://devdocs.io/sqlite/c3ref/value_dup) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_dup](https://www.sqlite.org/c3ref/value_dup.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_encoding`](../../docs/core_catalog/bindings/db.lm2#L29632)

  * CAPI3REF: сообщает о состоянии внутренней кодировки текста object sqlite3_value * METHOD: sqlite3_value * * ^(Интерфейс sqlite3_value_encoding(X) возвращает один из [SQLITE_UTF8], * [SQLITE_UTF16BE], or [SQLITE_UTF16LE] в соответствии с текущей кодировкой текста * значения X, предполагая, что X имеет type TEXT.)^ Если sqlite3_value_type(X) * возвращает что-то отличное от SQLITE_TEXT, то return value * sqlite3_value_encoding(X) не имеет смысла. ^Вызовы * [sqlite3_value_text(X)], [sqlite3_value_text16(X)], * [sqlite3_value_text16be(X)], * [sqlite3_value_text16le(X)], [sqlite3_value_bytes(X)] или * [sqlite3_value_bytes16(X)] могут изменить кодировку значений X и * таким образом измените возврат последующих вызовов на sqlite3_value_encoding(X). * * Эта процедура предназначена для использования приложениями, которые тестируют и проверяют * реализацию SQLite. Эта процедура запрашивает непрозрачное * внутреннее состояние object [sqlite3_value]. Обычным приложениям * не нужно знать, каково внутреннее состояние object sqlite3_value, и * следовательно, не нужно использовать этот интерфейс.

  **Форма вызова [`sqlite3_value_encoding`](../../docs/core_catalog/bindings/db.lm2#L29632):**

  ```lm2
  db\sql\sqlite3\value_encoding(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93579)

  Источник: [sqlite3.h:6201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6201) · [sqlite3.h:6222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6222)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_b4afd1ddbac6dbd2).

  **По теме:** [DevDocs: sqlite3_value_encoding](https://devdocs.io/sqlite/c3ref/value_encoding) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_encoding](https://www.sqlite.org/c3ref/value_encoding.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_free`](../../docs/core_catalog/bindings/db.lm2#L29703)

  Уничтожьте object sqlite3_value, ранее полученный из * sqlite3_value_dup().

  **Форма вызова [`sqlite3_value_free`](../../docs/core_catalog/bindings/db.lm2#L29703):**

  ```lm2
  db\sql\sqlite3\value_free(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93621)

  Источник: [sqlite3.c:93618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93618) · [sqlite3.h:6258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6258)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_11d9f3296cb4a257).

  **По теме:** [DevDocs: sqlite3_value_free](https://devdocs.io/sqlite/c3ref/value_dup) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_free](https://www.sqlite.org/c3ref/value_dup.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_int`](../../docs/core_catalog/bindings/db.lm2#L29645)

  **Форма вызова [`sqlite3_value_int`](../../docs/core_catalog/bindings/db.lm2#L29645):**

  ```lm2
  db\sql\sqlite3\value_int(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93454)

  Источник: [sqlite3.h:6187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6187) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3dad42fb439d7633).

  **По теме:** [DevDocs: sqlite3_value_int](https://devdocs.io/sqlite/c3ref/value_blob) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_int](https://www.sqlite.org/c3ref/value_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_int64`](../../docs/core_catalog/bindings/db.lm2#L29679)

  **Форма вызова [`sqlite3_value_int64`](../../docs/core_catalog/bindings/db.lm2#L29679):**

  ```lm2
  db\sql\sqlite3\value_int64(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93457)

  Источник: [sqlite3.h:6188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6188) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_63574890f61e7beb).

  **По теме:** [DevDocs: sqlite3_value_int64](https://devdocs.io/sqlite/c3ref/value_blob) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_int64](https://www.sqlite.org/c3ref/value_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_nochange`](../../docs/core_catalog/bindings/db.lm2#L29652)

  Возвращайте true, если parameter xUpdate представляет неизмененный столбец.

  **Форма вызова [`sqlite3_value_nochange`](../../docs/core_catalog/bindings/db.lm2#L29652):**

  ```lm2
  db\sql\sqlite3\value_nochange(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93584)

  Источник: [sqlite3.c:93583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93583) · [sqlite3.h:6198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6198)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_07db8a901037274f).

  **По теме:** [DevDocs: sqlite3_value_nochange](https://devdocs.io/sqlite/c3ref/value_blob) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_nochange](https://www.sqlite.org/c3ref/value_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_numeric_type`](../../docs/core_catalog/bindings/db.lm2#L29661)

  * Попробуйте преобразовать type argument function или столбца результата * в числовое представление. Используйте INTEGER или REAL, в зависимости от *, который подходит. Но выполняйте преобразование только в том случае, если это возможно * без потери информации и возвращайте измененный type argument.

  **Форма вызова [`sqlite3_value_numeric_type`](../../docs/core_catalog/bindings/db.lm2#L29661):**

  ```lm2
  db\sql\sqlite3\value_numeric_type(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:96712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-96712)

  Источник: [sqlite3.c:96706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L96706) · [sqlite3.h:6197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6197)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_dd480cc699a0199e).

  **По теме:** [DevDocs: sqlite3_value_numeric_type](https://devdocs.io/sqlite/c3ref/value_blob) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_numeric_type](https://www.sqlite.org/c3ref/value_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_pointer`](../../docs/core_catalog/bindings/db.lm2#L28402)

  **Форма вызова [`sqlite3_value_pointer`](../../docs/core_catalog/bindings/db.lm2#L28402):**

  ```lm2
  db\sql\sqlite3\value_pointer(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93464)

  Источник: [sqlite3.h:6189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6189) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_d59e308493721553).

  **По теме:** [DevDocs: sqlite3_value_pointer](https://devdocs.io/sqlite/c3ref/value_blob) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_pointer](https://www.sqlite.org/c3ref/value_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_subtype`](../../docs/core_catalog/bindings/db.lm2#L29693)

  * CAPI3REF: поиск подтипа значений SQL * METHOD: sqlite3_value * * function sqlite3_value_subtype(V) возвращает подтип для * argument V [определяемой приложением function SQL]. Информацию о подтипе * можно использовать для передачи * ограниченного объема context из одного SQL function в другую. Используйте процедуру [sqlite3_result_subtype()] *, чтобы установить подтип return value function SQL. * * Каждая [определяемая приложением function SQL], которая вызывает этот интерфейс, * должна включать свойство [SQLITE_SUBTYPE] в argument кодирования текста *, когда function [sqlite3_create_function|зарегистрирована]. * Если свойство [SQLITE_SUBTYPE] опущено, то sqlite3_value_subtype() * в некоторых крайних случаях может возвращать ноль вместо восходящего подтипа.

  **Форма вызова [`sqlite3_value_subtype`](../../docs/core_catalog/bindings/db.lm2#L29693):**

  ```lm2
  db\sql\sqlite3\value_subtype(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93460)

  Источник: [sqlite3.h:6224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6224) · [sqlite3.h:6240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6240)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_f77a4460e4219f95).

  **По теме:** [DevDocs: sqlite3_value_subtype](https://devdocs.io/sqlite/c3ref/value_subtype) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_subtype](https://www.sqlite.org/c3ref/value_subtype.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_text`](../../docs/core_catalog/bindings/db.lm2#L29564)

  **Форма вызова [`sqlite3_value_text`](../../docs/core_catalog/bindings/db.lm2#L29564):**

  ```lm2
  db\sql\sqlite3\value_text(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93477)

  Источник: [sqlite3.h:6190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6190) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3f4c3b5618e1b1bf).

  **По теме:** [DevDocs: sqlite3_value_text](https://devdocs.io/sqlite/c3ref/value_blob) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_text](https://www.sqlite.org/c3ref/value_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_text16`](../../docs/core_catalog/bindings/db.lm2#L29584)

  **Форма вызова [`sqlite3_value_text16`](../../docs/core_catalog/bindings/db.lm2#L29584):**

  ```lm2
  db\sql\sqlite3\value_text16(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93481)

  Источник: [sqlite3.h:6191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6191) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_563ec99176610652).

  **По теме:** [DevDocs: sqlite3_value_text16](https://devdocs.io/sqlite/c3ref/value_blob) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_text16](https://www.sqlite.org/c3ref/value_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_text16be`](../../docs/core_catalog/bindings/db.lm2#L29590)

  **Форма вызова [`sqlite3_value_text16be`](../../docs/core_catalog/bindings/db.lm2#L29590):**

  ```lm2
  db\sql\sqlite3\value_text16be(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93484)

  Источник: [sqlite3.h:6193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6193) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3b94f300e3207312).

  **По теме:** [DevDocs: sqlite3_value_text16be](https://devdocs.io/sqlite/c3ref/value_blob) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_text16be](https://www.sqlite.org/c3ref/value_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_text16le`](../../docs/core_catalog/bindings/db.lm2#L29596)

  **Форма вызова [`sqlite3_value_text16le`](../../docs/core_catalog/bindings/db.lm2#L29596):**

  ```lm2
  db\sql\sqlite3\value_text16le(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93487)

  Источник: [sqlite3.h:6192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6192) · [sqlite3.h:4854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4854)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_8bde025371599ded).

  **По теме:** [DevDocs: sqlite3_value_text16le](https://devdocs.io/sqlite/c3ref/value_blob) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_text16le](https://www.sqlite.org/c3ref/value_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\value_type`](../../docs/core_catalog/bindings/db.lm2#L29669)

  EVIDENCE-OF: R-12793-43283 Каждое значение в SQLite имеет один из пяти * основных datatype: 64-битное integer со знаком 64-bit IEEE string числа с плавающей * точкой BLOB NULL

  **Форма вызова [`sqlite3_value_type`](../../docs/core_catalog/bindings/db.lm2#L29669):**

  ```lm2
  db\sql\sqlite3\value_type(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93495)

  Источник: [sqlite3.c:93491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93491) · [sqlite3.h:6196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6196)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3d7f745a6a009229).

  **По теме:** [DevDocs: sqlite3_value_type](https://devdocs.io/sqlite/c3ref/value_blob) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_value_type](https://www.sqlite.org/c3ref/value_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

### Результат пользовательской функции

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `n`, `z`, `encoding` | arg1 — контекст пользовательской функции. Следующий аргумент задаёт результат; text/blob принимают данные, длину и правило освобождения. В text64 z/n — текст и число байтов, encoding — кодировка. |

- [`db\sql\result_blob`](../../docs/core_catalog/bindings/db.lm2#L26567)

  * CAPI3REF: Установка результата function SQL * METHOD: sqlite3_context * * Эти подпрограммы используются callback xFunc или xFinal, которые * реализуют function и агрегаты SQL. См. * [sqlite3_create_function()] и [sqlite3_create_function16()] * для получения дополнительной информации. * * Эти function очень похожи на семейство function [binding parameter], * используемых для binding значений к parameter хоста в подготовленных операторах. * Дополнительную информацию см. в документации [parameter SQL]. * * ^Интерфейс sqlite3_result_blob() устанавливает результат * определяемой приложением function как BLOB, на содержимое которого указывает * второй parameter и длина которого составляет N byte, где N — * третий parameter. * * ^Интерфейсы sqlite3_result_zeroblob(C,N) и sqlite3_result_zeroblob64(C,N) * устанавливают результат определяемой приложением function как * BLOB, содержащий все нулевые byte и N byte. Интерфейс * zeroblob64(C,N) возвращает [код результата], который обычно * [SQLITE_OK], но может быть и другим значением, если запрошенная операция * не может быть завершена, например, если недостаточно memory * или если значение N выходит за пределы допустимого диапазона. * * ^Интерфейс sqlite3_result_double() устанавливает результат * function, определяемой приложением, в виде значения с плавающей запятой, заданного * ее вторым argument. * * ^function sqlite3_result_error() и sqlite3_result_error16() * приводят к тому, что реализованная function SQL генерирует исключение. * ^SQLite использует string, на которую указывает * 2-й parameter sqlite3_result_error() или sqlite3_result_error16() *, в качестве текста сообщения об ошибке. ^SQLite * интерпретирует string сообщения об ошибке из sqlite3_result_error() как UTF-8. ^SQLite * интерпретирует string из sqlite3_result_error16() как UTF-16 , используя * те же [правила определения byte order], что и [sqlite3_bind_text16()]. * ^Если третий parameter sqlite3_result_error() * или sqlite3_result_error16() отрицательный, то SQLite принимает в качестве сообщения об ошибке * весь текст до первого нулевого символа. * ^Если третий parameter sqlite3_result_error() или * sqlite3_result_error16() неотрицательен, то SQLite принимает это количество * byte (не символов) из второго parameter в качестве сообщения об ошибке. * ^Процедуры sqlite3_result_error() и sqlite3_result_error16() * создают частную копию текста сообщения об ошибке перед * возвратом. Следовательно, вызывающая function может * освободить или изменить текст после возврата без вреда для себя. * ^function sqlite3_result_error_code() изменяет error code, * возвращаемый SQLite в результате ошибки в function. ^По умолчанию * error code — SQLITE_ERROR. ^Последующий вызов sqlite3_result_error() * или sqlite3_result_error16() сбрасывает error code на SQLITE_ERROR. * * ^Интерфейс sqlite3_result_error_toobig() заставляет SQLite выдавать * ошибку, указывающую, что string или BLOB слишком длинная для представления. * * ^Интерфейс sqlite3_result_error_nomem() заставляет SQLite выдавать ошибку *, указывающую, что memory allocation не удалось. * * ^Интерфейс sqlite3_result_int() устанавливает return value * определяемой приложением function в виде 32-битного integer со знаком *, заданного во втором argument. * ^Интерфейс sqlite3_result_int64() устанавливает return value * определяемой приложением function в виде 64-битного integer со знаком *, заданного во втором argument. * * ^Интерфейс sqlite3_result_null() устанавливает return value * определяемой приложением function как NULL. * * ^Интерфейсы sqlite3_result_text(), sqlite3_result_text16(), * sqlite3_result_text16le(),  и sqlite3_result_text16be() * устанавливают return value определяемой приложением function как * текстовую string, которая представлена ​​как UTF-8, UTF-16 собственный byte order, * UTF-16 little endian или UTF-16 big endian соответственно. * ^Интерфейс sqlite3_result_text64(C,Z,N,D,E) устанавливает return value * определяемой приложением function как текстовую string в кодировке * указанный parameter E, который должен быть одним * из [SQLITE_UTF8], [SQLITE_UTF8_ZT], [SQLITE_UTF16], [SQLITE_UTF16BE], * или [SQLITE_UTF16LE]. ^Специальное значение [SQLITE_UTF8_ZT] означает, что * текст результата имеет UTF-8  и заканчивается нулем. Другими словами, * SQLITE_UTF8_ZT означает, что array Z содержит не менее N+1 byte и что * Z[N] равен нулю. * ^SQLite берет текстовый результат из приложения из * второго parameter интерфейсов sqlite3_result_text*. * ^Если третий parameter любого из интерфейсов sqlite3_result_text*, * отличного от sqlite3_result_text64(), отрицательный, то SQLite вычисляет * длину string самостоятельно, ища во втором parameter первый * нулевой символ. * ^Если 3-й parameter интерфейсов sqlite3_result_text* * неотрицательен, то столько же byte (не символов) текста, * на который указывает 2-й parameter, принимается как результат function, определяемой * приложением. Если третий parameter неотрицательный, то он * должен быть offset в byte string, где символ конца NUL * появился бы, если бы string завершалась NUL. Если какие-либо символы NUL встречаются * в string со offset в byte, меньшим, чем значение третьего parameter *, то результирующая string будет содержать встроенные NUL, а * результат выражений, работающих со string со встроенными NUL, не определен. * ^Если 4-й parameter интерфейсов sqlite3_result_text* или sqlite3_result_blob является pointer, отличным от NULL, то SQLite вызывает эту * function как деструктор текста или результата BLOB, * когда он завершил использование этого результата. * ^Если 4-й parameter интерфейсов sqlite3_result_text* или * sqlite3_result_blob является специальной константой SQLITE_STATIC, то SQLite * предполагает, что текст или результат BLOB находится в константном пространстве, и не * копирует содержимое parameter и не вызывает деструктор содержимого * после завершения использования этого результата. * ^Если 4-й parameter интерфейсов sqlite3_result_text* или sqlite3_result_blob является специальной константой SQLITE_TRANSIENT *, то SQLite делает копию результата в пространстве, полученного * из [sqlite3_malloc()] перед возвратом. * * ^Для подпрограмм sqlite3_result_text16(), sqlite3_result_text16le(), и * sqlite3_result_text16be() и для sqlite3_result_text64() *, когда кодировка не UTF8, если входные данные UTF16 начинаются с * метки byte order (BOM, U+FEFF), тогда BOM удаляется из string *, а остальная часть string интерпретируется в соответствии с byte order *, указанным в BOM. ^byte order, указанный * BOM в начале текста, переопределяет byte order, * указанный процедурой интерфейса. ^Так, например, если * sqlite3_result_text16le() вызывается с текстом, * начинающимся с byte 0xfe, 0xff (метка byte order с обратным byte order), то * первые два byte ввода пропускаются, а оставшийся ввод * интерпретируется как текст UTF16BE. * * ^Для UTF16 входного текста в подпрограммы sqlite3_result_text16(), * sqlite3_result_text16be(), sqlite3_result_text16le(), и * sqlite3_result_text64(), если текст содержит недопустимые символы * UTF16, недопустимые символы могут быть преобразованы * в символ замены Юникода, U+FFFD. * * ^Интерфейс sqlite3_result_value() устанавливает результат * определяемой приложением function как копию * [незащищенного sqlite3_value] object, указанного вторым parameter. ^Интерфейс * sqlite3_result_value() создает копию [sqlite3_value] *, чтобы [sqlite3_value], указанный в parameter, мог измениться или * быть освобожден после возврата sqlite3_result_value() без ущерба. * ^object [защищенный sqlite3_value] всегда можно использовать там, где требуется * [незащищенный object sqlite3_value], поэтому с этим интерфейсом можно использовать любой * type object [sqlite3_value]. * * ^Интерфейс sqlite3_result_pointer(C,P,T,D) присваивает результату значение * SQL NULL , точно так же, как [sqlite3_result_null(C)], за исключением того, что он * также связывает pointer основного языка P или type T с этим * значением NULL так, что pointer можно получить в пределах * [определяемого приложением SQL] с помощью [sqlite3_value_pointer()]. * ^Если parameter D не NULL, то это pointer на деструктор * parameter P. ^SQLite вызывает D с P в качестве единственного argument *, когда SQLite завершает работу с P. parameter T должен быть статической * string и предпочтительно строковым литералом. Процедура sqlite3_result_pointer() * является частью [интерфейса передачи pointer], добавленного для SQLite 3.20.0. * * . Если эти процедуры вызываются из thread, * отличного от того, который содержит определяемую приложением function, которая получила * pointer [sqlite3_context], результаты не определены.

  **Форма вызова [`sqlite3_result_blob`](../../docs/core_catalog/bindings/db.lm2#L26567):**

  ```lm2
  db\sql\sqlite3\result_blob(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93704)

  Источник: [sqlite3.h:6481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6481) · [sqlite3.h:6636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6636)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_97b75aca47855b00).

  **По теме:** [DevDocs: sqlite3_result_blob](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: Объектная система хранения](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8A%D0%B5%D0%BA%D1%82%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%85%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_blob](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_blob64`](../../docs/core_catalog/bindings/db.lm2#L26631)

  **Форма вызова [`sqlite3_result_blob64`](../../docs/core_catalog/bindings/db.lm2#L26631):**

  ```lm2
  db\sql\sqlite3\result_blob64(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93720)

  Источник: [sqlite3.h:6637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6637) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_c4dc7955837f23dd).

  **По теме:** [DevDocs: sqlite3_result_blob64](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: Объектная система хранения](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8A%D0%B5%D0%BA%D1%82%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%85%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_blob64](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_double`](../../docs/core_catalog/bindings/db.lm2#L26643)

  **Форма вызова [`sqlite3_result_double`](../../docs/core_catalog/bindings/db.lm2#L26643):**

  ```lm2
  db\sql\sqlite3\result_double(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93740)

  Источник: [sqlite3.h:6639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6639) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_e80c9462b33f7e85).

  **По теме:** [DevDocs: sqlite3_result_double](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_double](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_error`](../../docs/core_catalog/bindings/db.lm2#L26499)

  **Форма вызова [`sqlite3_result_error`](../../docs/core_catalog/bindings/db.lm2#L26499):**

  ```lm2
  db\sql\sqlite3\result_error(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93747)

  Источник: [sqlite3.h:6640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6640) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_eb92d97ee242a7e3).

  **По теме:** [DevDocs: sqlite3_result_error](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_error](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_error16`](../../docs/core_catalog/bindings/db.lm2#L26547)

  **Форма вызова [`sqlite3_result_error16`](../../docs/core_catalog/bindings/db.lm2#L26547):**

  ```lm2
  db\sql\sqlite3\result_error16(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93756)

  Источник: [sqlite3.h:6641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6641) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_815b51400445b5c3).

  **По теме:** [DevDocs: sqlite3_result_error16](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_error16](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_error_code`](../../docs/core_catalog/bindings/db.lm2#L26671)

  **Форма вызова [`sqlite3_result_error_code`](../../docs/core_catalog/bindings/db.lm2#L26671):**

  ```lm2
  db\sql\sqlite3\result_error_code(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93937)

  Источник: [sqlite3.h:6644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6644) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_91c316ac1b1f8588).

  **По теме:** [DevDocs: sqlite3_result_error_code](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_error_code](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_error_nomem`](../../docs/core_catalog/bindings/db.lm2#L29148)

  Заставит function SQL вызвать ошибку SQLITE_NOMEM.

  **Форма вызова [`sqlite3_result_error_nomem`](../../docs/core_catalog/bindings/db.lm2#L29148):**

  ```lm2
  db\sql\sqlite3\result_error_nomem(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93963)

  Источник: [sqlite3.c:93962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93962) · [sqlite3.h:6643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6643)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_e95fc2f7a48d9282).

  **По теме:** [DevDocs: sqlite3_result_error_nomem](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_error_nomem](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_error_toobig`](../../docs/core_catalog/bindings/db.lm2#L29155)

  Заставит function SQL вызвать ошибку SQLITE_TOOBIG.

  **Форма вызова [`sqlite3_result_error_toobig`](../../docs/core_catalog/bindings/db.lm2#L29155):**

  ```lm2
  db\sql\sqlite3\result_error_toobig(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93952)

  Источник: [sqlite3.c:93951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93951) · [sqlite3.h:6642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6642)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_2b8baec4749031d4).

  **По теме:** [DevDocs: sqlite3_result_error_toobig](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_error_toobig](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_int`](../../docs/core_catalog/bindings/db.lm2#L26678)

  **Форма вызова [`sqlite3_result_int`](../../docs/core_catalog/bindings/db.lm2#L26678):**

  ```lm2
  db\sql\sqlite3\result_int(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93765)

  Источник: [sqlite3.h:6645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6645) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_d9f2317a210f83df).

  **По теме:** [DevDocs: sqlite3_result_int](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_int](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_int64`](../../docs/core_catalog/bindings/db.lm2#L26783)

  **Форма вызова [`sqlite3_result_int64`](../../docs/core_catalog/bindings/db.lm2#L26783):**

  ```lm2
  db\sql\sqlite3\result_int64(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93772)

  Источник: [sqlite3.h:6646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6646) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_eefb2f9a65d30cdd).

  **По теме:** [DevDocs: sqlite3_result_int64](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_int64](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_null`](../../docs/core_catalog/bindings/db.lm2#L29161)

  **Форма вызова [`sqlite3_result_null`](../../docs/core_catalog/bindings/db.lm2#L29161):**

  ```lm2
  db\sql\sqlite3\result_null(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93779)

  Источник: [sqlite3.h:6647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6647) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_fb631344c350c435).

  **По теме:** [DevDocs: sqlite3_result_null](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_null](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_pointer`](../../docs/core_catalog/bindings/db.lm2#L26741)

  **Форма вызова [`sqlite3_result_pointer`](../../docs/core_catalog/bindings/db.lm2#L26741):**

  ```lm2
  db\sql\sqlite3\result_pointer(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93786)

  Источник: [sqlite3.h:6655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6655) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_e1dbb4c8e0ebc9d5).

  **По теме:** [DevDocs: sqlite3_result_pointer](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_pointer](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_str`](../../docs/core_catalog/bindings/db.lm2#L26758)

  * CAPI3REF: Возврат динамической string из function SQL * * Интерфейс [sqlite3_result_str(C,S,F)] приводит к тому, что * [sqlite3_str|динамическая string] S становится return value для * определяемой приложением function или виртуальной таблицы, которая использует * [sqlite3_context] C. flag F может быть одним из [SQLITE_COPY] * или [SQLITE_XFER] или [SQLITE_FINISH]. * * Если динамическая string недействительна или неполна из-за нехватки memory * или ошибки слишком большого размера string, то эта процедура передает эту ошибку * в function SQL. * * Если argument F равен SQLITE_COPY, то создается копия содержимого динамической string *, а object динамической string не изменяется. * Если argument F равен SQLITE_XFER, то право собственности на содержимое * в динамике передается function SQL (через копию pointer *, а не копию string), и динамическая string * сбрасывается в пустую string. Значение SQLITE_FINISH для F работает аналогично SQLITE_RESET *, за исключением того, что оно также вызывает деструктор [sqlite3_str_free(S)] * для object динамической string.

  **Форма вызова [`sqlite3_result_str`](../../docs/core_catalog/bindings/db.lm2#L26758):**

  ```lm2
  db\sql\sqlite3\result_str(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93993)

  Источник: [sqlite3.c:93973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L93973) · [sqlite3.h:8896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8896)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_60e6226144e2e614).

  **По теме:** [DevDocs: sqlite3_result_str](https://devdocs.io/sqlite/c3ref/result_str) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_str](https://www.sqlite.org/c3ref/result_str.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_subtype`](../../docs/core_catalog/bindings/db.lm2#L26811)

  * CAPI3REF: установка подтипа function SQL * METHOD: sqlite3_context * * function sqlite3_result_subtype(C,T) приводит к тому, что подтип * результата из [определяемой приложением function SQL] с * [sqlite3_context] C принимает значение T. Только нижнее значение bit 8* подтипа T сохранены в текущих версиях SQLite; * bit более высокого порядка отбрасываются. * Количество byte подтипа, сохраняемых SQLite, может увеличиться * в будущих выпусках SQLite. * * Каждая [определяемая приложением function SQL], которая вызывает этот интерфейс, * должна включать свойство [SQLITE_RESULT_SUBTYPE] в свой * argument кодирования текста, если function SQL * [sqlite3_create_function|зарегистрирована]. Если свойство [SQLITE_RESULT_SUBTYPE] * опущено в function, вызывающей sqlite3_result_subtype(), * то в некоторых случаях sqlite3_result_subtype() может не * установить подтип результата. * * Если SQLite скомпилирован с параметром -DSQLITE_STRICT_SUBTYPE=1, , то любая * function SQL, вызывающая интерфейс sqlite3_result_subtype() * и не имеющая свойства SQLITE_RESULT_SUBTYPE, вызовет * ошибку. В будущих версиях SQLite может быть включено -DSQLITE_STRICT_SUBTYPE=1 *  по умолчанию.

  **Форма вызова [`sqlite3_result_subtype`](../../docs/core_catalog/bindings/db.lm2#L26811):**

  ```lm2
  db\sql\sqlite3\result_subtype(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93805)

  Источник: [sqlite3.h:6660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6660) · [sqlite3.h:6686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6686)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_3c72d569345577f0).

  **По теме:** [DevDocs: sqlite3_result_subtype](https://devdocs.io/sqlite/c3ref/result_subtype) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_subtype](https://www.sqlite.org/c3ref/result_subtype.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_text`](../../docs/core_catalog/bindings/db.lm2#L26515)

  **Форма вызова [`sqlite3_result_text`](../../docs/core_catalog/bindings/db.lm2#L26515):**

  ```lm2
  db\sql\sqlite3\result_text(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93827)

  Источник: [sqlite3.h:6648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6648) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_5993a485730327d5).

  **По теме:** [DevDocs: sqlite3_result_text](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_text](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_text16`](../../docs/core_catalog/bindings/db.lm2#L26583)

  **Форма вызова [`sqlite3_result_text16`](../../docs/core_catalog/bindings/db.lm2#L26583):**

  ```lm2
  db\sql\sqlite3\result_text16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93869)

  Источник: [sqlite3.h:6651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6651) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_b6044a90577f927a).

  **По теме:** [DevDocs: sqlite3_result_text16](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_text16](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_text16be`](../../docs/core_catalog/bindings/db.lm2#L26599)

  **Форма вызова [`sqlite3_result_text16be`](../../docs/core_catalog/bindings/db.lm2#L26599):**

  ```lm2
  db\sql\sqlite3\result_text16be(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93878)

  Источник: [sqlite3.h:6653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6653) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_8bfd08efd7f91f57).

  **По теме:** [DevDocs: sqlite3_result_text16be](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_text16be](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_text16le`](../../docs/core_catalog/bindings/db.lm2#L26615)

  **Форма вызова [`sqlite3_result_text16le`](../../docs/core_catalog/bindings/db.lm2#L26615):**

  ```lm2
  db\sql\sqlite3\result_text16le(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93887)

  Источник: [sqlite3.h:6652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6652) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_26242570c46250e7).

  **По теме:** [DevDocs: sqlite3_result_text16le](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_text16le](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_text64`](../../docs/core_catalog/bindings/db.lm2#L26533)

  **Форма вызова [`sqlite3_result_text64`](../../docs/core_catalog/bindings/db.lm2#L26533):**

  ```lm2
  db\sql\sqlite3\result_text64(input_arg1 input_z input_n input_arg4 input_encoding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93842)

  Источник: [sqlite3.h:6649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6649) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_ed09d4166cbbe12d).

  **По теме:** [DevDocs: sqlite3_result_text64](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_text64](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_value`](../../docs/core_catalog/bindings/db.lm2#L26771)

  **Форма вызова [`sqlite3_result_value`](../../docs/core_catalog/bindings/db.lm2#L26771):**

  ```lm2
  db\sql\sqlite3\result_value(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93897)

  Источник: [sqlite3.h:6654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6654) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_75620c0757c9efb1).

  **По теме:** [DevDocs: sqlite3_result_value](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_value](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_zeroblob`](../../docs/core_catalog/bindings/db.lm2#L26705)

  **Форма вызова [`sqlite3_result_zeroblob`](../../docs/core_catalog/bindings/db.lm2#L26705):**

  ```lm2
  db\sql\sqlite3\result_zeroblob(input_arg1 input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93915)

  Источник: [sqlite3.h:6656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6656) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_54f85e86632c5950).

  **По теме:** [DevDocs: sqlite3_result_zeroblob](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: Объектная система хранения](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8A%D0%B5%D0%BA%D1%82%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%85%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_zeroblob](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\result_zeroblob64`](../../docs/core_catalog/bindings/db.lm2#L26796)

  **Форма вызова [`sqlite3_result_zeroblob64`](../../docs/core_catalog/bindings/db.lm2#L26796):**

  ```lm2
  db\sql\sqlite3\result_zeroblob64(input_arg1 input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:93918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-93918)

  Источник: [sqlite3.h:6657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L6657) · [sqlite3.h:4898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L4898)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_85a128e7395bffbf).

  **По теме:** [DevDocs: sqlite3_result_zeroblob64](https://devdocs.io/sqlite/c3ref/result_blob) · [Википедия: Объектная система хранения](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8A%D0%B5%D0%BA%D1%82%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%85%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_result_zeroblob64](https://www.sqlite.org/c3ref/result_blob.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

### Объект результата запроса

| Аргументы | Назначение и использование |
| --- | --- |
| `conn` | Открытое соединение с базой данных, в котором выполняется операция. |
| `driver` | Driver выбирает реализацию SQL-доступа APR; pool задаёт время жизни создаваемых объектов APR. |
| `res`, `field_num`, `tup_num`, `result`, `row`, `col`, `field_name`, `fieldcode` | Объект результата и координаты ячейки; индексы строк и столбцов libpq начинаются с 0. Имя выбирает столбец, value/len задают значение при построении результата. |
| `proc`, `data`, `status`, `flags`, `src`, `nBytes`, `verbosity`, `show_context` | Статус/флаги результата, источник копирования и параметры диагностики. Proc/data задают обработчик сообщений сервера и его состояние. |

- [`db\sql\PQbinaryTuples`](../../docs/core_catalog/bindings/db.lm2#L24319)

  **Форма вызова [`PQbinaryTuples`](../../docs/core_catalog/bindings/db.lm2#L24319):**

  ```lm2
  db\sql\postgresql_libpq\PQbinaryTuples(input_res)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:3528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3528)

  Источник: [libpq-fe.h:591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L591)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_f8a2286951973cb0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQbinaryTuples](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQclear`](../../docs/core_catalog/bindings/db.lm2#L24111)

  Удалить PGresult

  **Фрагмент исходного примера:**

  ```c
  res = PQexec(conn,
                           "SELECT pg_catalog.set_config('search_path', '', false)");
  if (PQresultStatus(res) != PGRES_TUPLES_OK)
  {
          fprintf(stderr, "SET failed: %s", PQerrorMessage(conn));
          PQclear(res);
          exit_nicely(conn);
  }

  /*
   * Should PQclear PGresult whenever it is no longer needed to avoid memory
   * leaks
   */
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp). Пример не запускался (NOT_RUN). Условия запуска: PostgreSQL и conninfo в argv либо переменных окружения PG*; по умолчанию dbname=postgres.

  **Форма вызова [`PQclear`](../../docs/core_catalog/bindings/db.lm2#L24111):**

  ```lm2
  db\sql\postgresql_libpq\PQclear(input_res)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-727)

  Источник: [fe-exec.c:722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L722) · [libpq-fe.h:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L622)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_90fbffab2fd99ea4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQclear](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQcmdStatus`](../../docs/core_catalog/bindings/db.lm2#L24095)

  **Форма вызова [`PQcmdStatus`](../../docs/core_catalog/bindings/db.lm2#L24095):**

  ```lm2
  db\sql\postgresql_libpq\PQcmdStatus(input_res)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:3783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3783)

  Источник: [libpq-fe.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L600)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_e34dd28f18bfbe2f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcmdStatus](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-NONSELECT) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQcmdTuples`](../../docs/core_catalog/bindings/db.lm2#L24102)

  PQcmdTuples — если последней командой была INSERT/UPDATE/DELETE/MERGE/MOVE/FETCH/COPY, , верните string, содержащую количество вставленных/затронутых кортежей. Если нет, верните "".

  **Форма вызова [`PQcmdTuples`](../../docs/core_catalog/bindings/db.lm2#L24102):**

  ```lm2
  db\sql\postgresql_libpq\PQcmdTuples(input_res)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:3853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3853)

  Источник: [fe-exec.c:3844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3844) · [libpq-fe.h:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L603)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_7847128c5218b21a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcmdTuples](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-NONSELECT) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQcopyResult`](../../docs/core_catalog/bindings/db.lm2#L23656)

  PQcopyResult

  **Форма вызова [`PQcopyResult`](../../docs/core_catalog/bindings/db.lm2#L23656):**

  ```lm2
  db\sql\postgresql_libpq\PQcopyResult(input_src input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-319)

  Источник: [fe-exec.c:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L294) · [libpq-fe.h:637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L637)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_22661bdf1b8e0445).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcopyResult](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQfformat`](../../docs/core_catalog/bindings/db.lm2#L23591)

  **Форма вызова [`PQfformat`](../../docs/core_catalog/bindings/db.lm2#L23591):**

  ```lm2
  db\sql\postgresql_libpq\PQfformat(input_res input_field_num)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:3739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3739)

  Источник: [libpq-fe.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L596)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_a917453df7ad9830).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfformat](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQfireResultCreateEvents`](../../docs/core_catalog/bindings/db.lm2#L23331)

  Вызывает события RESULTCREATE для созданного приложением PGresult.

  **Форма вызова [`PQfireResultCreateEvents`](../../docs/core_catalog/bindings/db.lm2#L23331):**

  ```lm2
  db\sql\postgresql_libpq\PQfireResultCreateEvents(input_conn input_res)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [libpq-events.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=ru#line-185)

  Источник: [libpq-events.c:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.c#L179) · [libpq-events.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_52ce87fc84ba364c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfireResultCreateEvents](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQfmod`](../../docs/core_catalog/bindings/db.lm2#L23597)

  **Форма вызова [`PQfmod`](../../docs/core_catalog/bindings/db.lm2#L23597):**

  ```lm2
  db\sql\postgresql_libpq\PQfmod(input_res input_field_num)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:3772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3772)

  Источник: [libpq-fe.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L599)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_10e0f223877bcad8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfmod](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQfname`](../../docs/core_catalog/bindings/db.lm2#L23621)

  возвращает NULL, если field_num недействителен.

  **Фрагмент исходного примера:**

  ```c
  }

  /* first, print out the attribute names */
  nFields = PQnfields(res);
  for (i = 0; i < nFields; i++)
          printf("%-15s", PQfname(res, i));
  printf("\n\n");

  /* next, print out the rows */
  for (i = 0; i < PQntuples(res); i++)
  {
          for (j = 0; j < nFields; j++)
                  printf("%-15s", PQgetvalue(res, i, j));
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp). Пример не запускался (NOT_RUN). Условия запуска: PostgreSQL и conninfo в argv либо переменных окружения PG*; по умолчанию dbname=postgres.

  **Форма вызова [`PQfname`](../../docs/core_catalog/bindings/db.lm2#L23621):**

  ```lm2
  db\sql\postgresql_libpq\PQfname(input_res input_field_num)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:3598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3598)

  Источник: [fe-exec.c:3594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3594) · [libpq-fe.h:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L592)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_19121871f8b2c522).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfname](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQfnumber`](../../docs/core_catalog/bindings/db.lm2#L23562)

  PQfnumber: найти номер столбца по имени столбца

  **Фрагмент исходного примера:**

  ```c
  int			i_fnum,
                          t_fnum,
                          b_fnum;

  /* Use PQfnumber to avoid assumptions about field order in result */
  i_fnum = PQfnumber(res, "i");
  t_fnum = PQfnumber(res, "t");
  b_fnum = PQfnumber(res, "b");

  for (i = 0; i < PQntuples(res); i++)
  {
          char	   *iptr;
          char	   *tptr;
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp). Пример не запускался (NOT_RUN). Условия запуска: PostgreSQL; сначала выполните соседний testlibpq3.sql в отдельной тестовой БД.

  **Форма вызова [`PQfnumber`](../../docs/core_catalog/bindings/db.lm2#L23562):**

  ```lm2
  db\sql\postgresql_libpq\PQfnumber(input_res input_field_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:3620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3620)

  Источник: [fe-exec.c:3608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3608) · [libpq-fe.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L593)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_4678cef32a8d0a90).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfnumber](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQfsize`](../../docs/core_catalog/bindings/db.lm2#L23603)

  **Форма вызова [`PQfsize`](../../docs/core_catalog/bindings/db.lm2#L23603):**

  ```lm2
  db\sql\postgresql_libpq\PQfsize(input_res input_field_num)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:3761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3761)

  Источник: [libpq-fe.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L598)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_60d272bf93404955).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfsize](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQftype`](../../docs/core_catalog/bindings/db.lm2#L23580)

  **Форма вызова [`PQftype`](../../docs/core_catalog/bindings/db.lm2#L23580):**

  ```lm2
  db\sql\postgresql_libpq\PQftype(input_res input_field_num)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:3750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3750)

  Источник: [libpq-fe.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L597)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_14b0434ee9d70c48).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQftype](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgetisnull`](../../docs/core_catalog/bindings/db.lm2#L23671)

  PQgetisnull: возвращает нулевой статус значения field.

  **Форма вызова [`PQgetisnull`](../../docs/core_catalog/bindings/db.lm2#L23671):**

  ```lm2
  db\sql\postgresql_libpq\PQgetisnull(input_res input_tup_num input_field_num)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:3932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3932)

  Источник: [fe-exec.c:3928](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3928) · [libpq-fe.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L606)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_90da7a1ea658bc17).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetisnull](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgetlength`](../../docs/core_catalog/bindings/db.lm2#L23679)

  PQgetlength: возвращает фактическую длину значения field в byte.

  **Фрагмент исходного примера:**

  ```c
   * as a C string.
   *
   * The binary representation of BYTEA is a bunch of bytes, which could
   * include embedded nulls so we have to pay attention to field length.
   */
  blen = PQgetlength(res, i, b_fnum);

  printf("tuple %d: got\n", i);
  printf(" i = (%d bytes) %d\n",
             PQgetlength(res, i, i_fnum), ival);
  printf(" t = (%d bytes) '%s'\n",
             PQgetlength(res, i, t_fnum), tptr);
  printf(" b = (%d bytes) ", blen);
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp). Пример не запускался (NOT_RUN). Условия запуска: PostgreSQL; сначала выполните соседний testlibpq3.sql в отдельной тестовой БД.

  **Форма вызова [`PQgetlength`](../../docs/core_catalog/bindings/db.lm2#L23679):**

  ```lm2
  db\sql\postgresql_libpq\PQgetlength(input_res input_tup_num input_field_num)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:3918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3918)

  Источник: [fe-exec.c:3914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3914) · [libpq-fe.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L605)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_7901027b43865f89).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetlength](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgetvalue`](../../docs/core_catalog/bindings/db.lm2#L23693)

  PQgetvalue: возвращает значение field 'field_num' строки 'tup_num'.

  **Фрагмент исходного примера:**

  ```c

  /* next, print out the rows */
  for (i = 0; i < PQntuples(res); i++)
  {
          for (j = 0; j < nFields; j++)
                  printf("%-15s", PQgetvalue(res, i, j));
          printf("\n");
  }

  PQclear(res);

  /* close the portal ... we don't bother to check for errors ... */
  res = PQexec(conn, "CLOSE myportal");
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp). Пример не запускался (NOT_RUN). Условия запуска: PostgreSQL и conninfo в argv либо переменных окружения PG*; по умолчанию dbname=postgres.

  **Форма вызова [`PQgetvalue`](../../docs/core_catalog/bindings/db.lm2#L23693):**

  ```lm2
  db\sql\postgresql_libpq\PQgetvalue(input_res input_tup_num input_field_num)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:3907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3907)

  Источник: [fe-exec.c:3902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3902) · [libpq-fe.h:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L604)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_71f5881f91148b30).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetvalue](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQmakeEmptyPGresult`](../../docs/core_catalog/bindings/db.lm2#L22546)

  Создание и управление PGresults

  **Форма вызова [`PQmakeEmptyPGresult`](../../docs/core_catalog/bindings/db.lm2#L22546):**

  ```lm2
  db\sql\postgresql_libpq\PQmakeEmptyPGresult(input_conn input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-160)

  Источник: [fe-exec.c:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L149) · [libpq-fe.h:635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L635)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_5efa0868403e3496).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQmakeEmptyPGresult](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQnfields`](../../docs/core_catalog/bindings/db.lm2#L24324)

  **Фрагмент исходного примера:**

  ```c
          PQclear(res);
          exit_nicely(conn);
  }

  /* first, print out the attribute names */
  nFields = PQnfields(res);
  for (i = 0; i < nFields; i++)
          printf("%-15s", PQfname(res, i));
  printf("\n\n");

  /* next, print out the rows */
  for (i = 0; i < PQntuples(res); i++)
  {
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp). Пример не запускался (NOT_RUN). Условия запуска: PostgreSQL и conninfo в argv либо переменных окружения PG*; по умолчанию dbname=postgres.

  **Форма вызова [`PQnfields`](../../docs/core_catalog/bindings/db.lm2#L24324):**

  ```lm2
  db\sql\postgresql_libpq\PQnfields(input_res)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:3520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3520)

  Источник: [libpq-fe.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L590) · [testlibpq.c:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_8d25bcfd3a33d199).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQnfields](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQntuples`](../../docs/core_catalog/bindings/db.lm2#L24335)

  **Фрагмент исходного примера:**

  ```c
  for (i = 0; i < nFields; i++)
          printf("%-15s", PQfname(res, i));
  printf("\n\n");

  /* next, print out the rows */
  for (i = 0; i < PQntuples(res); i++)
  {
          for (j = 0; j < nFields; j++)
                  printf("%-15s", PQgetvalue(res, i, j));
          printf("\n");
  }

  PQclear(res);
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp). Пример не запускался (NOT_RUN). Условия запуска: PostgreSQL и conninfo в argv либо переменных окружения PG*; по умолчанию dbname=postgres.

  **Форма вызова [`PQntuples`](../../docs/core_catalog/bindings/db.lm2#L24335):**

  ```lm2
  db\sql\postgresql_libpq\PQntuples(input_res)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:3512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3512)

  Источник: [libpq-fe.h:589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L589) · [testlibpq.c:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/postgresql/src/test/examples/testlibpq.c#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_71abeabd8e94a5cd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQntuples](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQresultAlloc`](../../docs/core_catalog/bindings/db.lm2#L23466)

  pqResultAlloc — экспортированная процедура выделения локального storage в PGresult.

  **Форма вызова [`PQresultAlloc`](../../docs/core_catalog/bindings/db.lm2#L23466):**

  ```lm2
  db\sql\postgresql_libpq\PQresultAlloc(input_res input_nBytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-544)

  Источник: [fe-exec.c:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L537) · [libpq-fe.h:639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L639)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_6599626b902f959a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresultAlloc](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQresultErrorField`](../../docs/core_catalog/bindings/db.lm2#L23632)

  **Форма вызова [`PQresultErrorField`](../../docs/core_catalog/bindings/db.lm2#L23632):**

  ```lm2
  db\sql\postgresql_libpq\PQresultErrorField(input_res input_fieldcode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:3497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3497)

  Источник: [libpq-fe.h:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L588)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_086dd6fd63d07323).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresultErrorField](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQresultErrorMessage`](../../docs/core_catalog/bindings/db.lm2#L24350)

  **Форма вызова [`PQresultErrorMessage`](../../docs/core_catalog/bindings/db.lm2#L24350):**

  ```lm2
  db\sql\postgresql_libpq\PQresultErrorMessage(input_res)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:3458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3458)

  Источник: [libpq-fe.h:584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L584)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_d426753168b4a60d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresultErrorMessage](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQresultInstanceData`](../../docs/core_catalog/bindings/db.lm2#L23535)

  Получает данные instance PGresult для предоставленной процедуры.

  **Форма вызова [`PQresultInstanceData`](../../docs/core_catalog/bindings/db.lm2#L23535):**

  ```lm2
  db\sql\postgresql_libpq\PQresultInstanceData(input_result input_proc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [libpq-events.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=ru#line-165)

  Источник: [libpq-events.c:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.c#L161) · [libpq-events.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_f33a274741a4c5ab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresultInstanceData](https://www.postgresql.org/docs/18/libpq-events.html#LIBPQ-EVENTS-FUNCS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQresultMemorySize`](../../docs/core_catalog/bindings/db.lm2#L24360)

  PQresultMemorySize — возвращает общий объем пространства, выделенного для PGresult.

  **Форма вызова [`PQresultMemorySize`](../../docs/core_catalog/bindings/db.lm2#L24360):**

  ```lm2
  db\sql\postgresql_libpq\PQresultMemorySize(input_res)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-669)

  Источник: [fe-exec.c:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L664) · [libpq-fe.h:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L640)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_0c74532658c20014).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresultMemorySize](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQresultSetInstanceData`](../../docs/core_catalog/bindings/db.lm2#L23417)

  Устанавливает данные instance PGresult для предоставленной процедуры в data.

  **Форма вызова [`PQresultSetInstanceData`](../../docs/core_catalog/bindings/db.lm2#L23417):**

  ```lm2
  db\sql\postgresql_libpq\PQresultSetInstanceData(input_result input_proc input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [libpq-events.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=ru#line-142)

  Источник: [libpq-events.c:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.c#L137) · [libpq-events.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-events.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_25ba80f8b21d591c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresultSetInstanceData](https://www.postgresql.org/docs/18/libpq-events.html#LIBPQ-EVENTS-FUNCS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQresultStatus`](../../docs/core_catalog/bindings/db.lm2#L24300)

  function доступа для object PGresult

  **Фрагмент исходного примера:**

  ```c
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

  /*
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp). Пример не запускался (NOT_RUN). Условия запуска: PostgreSQL и conninfo в argv либо переменных окружения PG*; по умолчанию dbname=postgres.

  **Форма вызова [`PQresultStatus`](../../docs/core_catalog/bindings/db.lm2#L24300):**

  ```lm2
  db\sql\postgresql_libpq\PQresultStatus(input_res)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:3442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3442)

  Источник: [fe-exec.c:3439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3439) · [libpq-fe.h:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L581)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_7caee68362a66b3e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresultStatus](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQresultVerboseErrorMessage`](../../docs/core_catalog/bindings/db.lm2#L23549)

  **Форма вызова [`PQresultVerboseErrorMessage`](../../docs/core_catalog/bindings/db.lm2#L23549):**

  ```lm2
  db\sql\postgresql_libpq\PQresultVerboseErrorMessage(input_res input_verbosity input_show_context)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:3466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3466)

  Источник: [libpq-fe.h:585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L585)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_db30008ed106c43f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresultVerboseErrorMessage](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetvalue`](../../docs/core_catalog/bindings/db.lm2#L23438)

  Устанавливает значение для field кортежа. tup_num должен быть меньше или равен PQntuples(res). Если он равен, создается новый кортеж и добавляется к результату. Возвращает ненулевое значение в случае успеха и ноль в случае неудачи. (В случае сбоя мы сообщаем о конкретной проблеме через pqInternalNotice.)

  **Форма вызова [`PQsetvalue`](../../docs/core_catalog/bindings/db.lm2#L23438):**

  ```lm2
  db\sql\postgresql_libpq\PQsetvalue(input_res input_tup_num input_field_num input_value input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-453)

  Источник: [fe-exec.c:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L445) · [libpq-fe.h:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L641)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_a60a9700a3175403).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetvalue](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\dbd_datum_get`](../../docs/core_catalog/bindings/db.lm2#L21492)

  apr_dbd_datum_get: получить двоичную запись из строки

  **Результат:** APR_SUCCESS в случае успеха, APR_ENOENT, если данные NULL или APR_EGENERAL.

  **Форма вызова [`apr_dbd_datum_get`](../../docs/core_catalog/bindings/db.lm2#L21492):**

  ```lm2
  db\sql\apr_util\dbd_datum_get(input_driver input_row input_col input_type input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_dbd.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-568)

  Источник: [apr_dbd.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L530) · [apr_dbd.h:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L539)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_cd8bef857be86de5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_num_cols`](../../docs/core_catalog/bindings/db.lm2#L21432)

  apr_dbd_num_cols: получить количество столбцов в наборе результатов.

  **Результат:** количество столбцов

  **Форма вызова [`apr_dbd_num_cols`](../../docs/core_catalog/bindings/db.lm2#L21432):**

  ```lm2
  db\sql\apr_util\dbd_num_cols(input_driver input_res)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_dbd.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-322)

  Источник: [apr_dbd.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L290) · [apr_dbd.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L296)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_82aed1ebad0c77a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`db\sql\dbd_num_tuples`](../../docs/core_catalog/bindings/db.lm2#L21440)

  apr_dbd_num_tuples: получить количество строк в наборе результатов синхронного выбора.

  **Результат:** количество строк или -1, если результаты асинхронные

  **Форма вызова [`apr_dbd_num_tuples`](../../docs/core_catalog/bindings/db.lm2#L21440):**

  ```lm2
  db\sql\apr_util\dbd_num_tuples(input_driver input_res)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_dbd.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=ru#line-328)

  Источник: [apr_dbd.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L299) · [apr_dbd.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L306)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_d5a16780e10b13f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

### Получение и доставка результатов

| Аргументы | Назначение и использование |
| --- | --- |
| `conn`, `db` | Открытое соединение с базой данных, в котором выполняется операция. |
| `pIter`, `pIn`, `xInput`, `xFilter`, `xConflict`, `pCtx`, `pChangeset`, `nChangeset` | Итератор, сессия или changeset для переноса изменений. В потоковых вариантах xInput/xOutput читают и пишут порции через свои контексты; xFilter/xConflict обрабатывают таблицы и конфликты. |
| `buffer`, `ppValue`, `iOffset`, `pnCol`, `zDb`, `zTable`, `zColumn`, `iRow` | База, таблица, столбец и rowid выбирают blob; ppBlob получает дескриптор. Buffer/length и iOffset задают участок передачи; ppValue возвращает значение changeset. |
| `pnRebase`, `ppRebase`, `pnOut`, `ppOut`, `pnChangeset`, `ppChangeset` | При формировании changeset, patchset или rebase пары pp*/pn* возвращают буфер и его размер в байтах. Буфер освобождают через sqlite3_free. В sqlite3changeset_fk_conflicts pnOut получает число нарушений внешнего ключа. |
| `pp` | В sqlite3changeset_start* pp получает итератор набора изменений; после обхода его передают sqlite3changeset_finalize. |

- [`db\sql\PQgetAuthDataHook`](../../docs/core_catalog/bindings/db.lm2#L23739)

  **Форма вызова [`PQgetAuthDataHook`](../../docs/core_catalog/bindings/db.lm2#L23739):**

  ```lm2
  db\sql\postgresql_libpq\PQgetAuthDataHook()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [fe-auth.c:1591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=ru#line-1591)

  Источник: [libpq-fe.h:816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L816)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_264f89bca91ebd31).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetAuthDataHook](https://www.postgresql.org/docs/18/libpq-oauth.html#LIBPQ-OAUTH-AUTHDATA-HOOKS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgetCancel`](../../docs/core_catalog/bindings/db.lm2#L24023)

  запросить structure отмены

  **Форма вызова [`PQgetCancel`](../../docs/core_catalog/bindings/db.lm2#L24023):**

  ```lm2
  db\sql\postgresql_libpq\PQgetCancel(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-cancel.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-368)

  Источник: [fe-cancel.c:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-cancel.c#L358) · [libpq-fe.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L386)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_a1ffc3e6b9f7ebc7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetCancel](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-DEPRECATED) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgetCopyData`](../../docs/core_catalog/bindings/db.lm2#L23402)

  PQgetCopyData — чтение строки данных из серверной части во время COPY OUT  или COPY BOTH.

  **Форма вызова [`PQgetCopyData`](../../docs/core_catalog/bindings/db.lm2#L23402):**

  ```lm2
  db\sql\postgresql_libpq\PQgetCopyData(input_conn input_buffer input_async)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:2833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2833)

  Источник: [fe-exec.c:2822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2822) · [libpq-fe.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_3454c7dc13dfc011).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetCopyData](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-RECEIVE) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgetCurrentTimeUSec`](../../docs/core_catalog/bindings/db.lm2#L23778)

  Получите текущее время в форме, которую хочет PQsocketPoll.

  **Форма вызова [`PQgetCurrentTimeUSec`](../../docs/core_catalog/bindings/db.lm2#L23778):**

  ```lm2
  db\sql\postgresql_libpq\PQgetCurrentTimeUSec()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [fe-misc.c:1379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-1379)

  Источник: [fe-misc.c:1372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-misc.c#L1372) · [libpq-fe.h:715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L715)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_7d4abc4afccf6035).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetCurrentTimeUSec](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgetResult`](../../docs/core_catalog/bindings/db.lm2#L24054)

  PQgetResult Получите следующий результат PGresult, полученный в результате запроса. Возвращает NULL, если не осталось работы по запросу или произошла ошибка (например, нехватка memory).

  **Форма вызова [`PQgetResult`](../../docs/core_catalog/bindings/db.lm2#L24054):**

  ```lm2
  db\sql\postgresql_libpq\PQgetResult(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:2079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2079)

  Источник: [fe-exec.c:2067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2067) · [libpq-fe.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L530)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_9b5cc8aa80d5d156).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetResult](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgetSSLKeyPassHook_OpenSSL`](../../docs/core_catalog/bindings/db.lm2#L23748)

  Фиктивные версии function перехвата пароля ключа OpenSSL, созданные без OpenSSL.

  **Форма вызова [`PQgetSSLKeyPassHook_OpenSSL`](../../docs/core_catalog/bindings/db.lm2#L23748):**

  ```lm2
  db\sql\postgresql_libpq\PQgetSSLKeyPassHook_OpenSSL()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C — варианты исходников:** [fe-secure-openssl.c:1954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=ru#line-1954) · [fe-secure.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-485)

  Источник: [fe-secure.c:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-secure.c#L478) · [libpq-fe.h:829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L829)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_1387c16ef3c109e8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetSSLKeyPassHook_OpenSSL](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgetgssctx`](../../docs/core_catalog/bindings/db.lm2#L24006)

  Возвращает context GSSAPI, если GSSAPI используется.

  **Форма вызова [`PQgetgssctx`](../../docs/core_catalog/bindings/db.lm2#L24006):**

  ```lm2
  db\sql\postgresql_libpq\PQgetgssctx(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [fe-secure-gssapi.c:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-gssapi.c&lang=ru#line-766) · [fe-secure.c:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-507)

  Источник: [libpq-fe.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L443) · [libpq-fe.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L444)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_7e52e6cdc3070775).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgetline`](../../docs/core_catalog/bindings/db.lm2#L23387)

  Устаревшие процедуры для копирования и вывода

  **Результат:** EOF, если ошибка (например, заданы недопустимые argument) 0, если достигнут EOL (т. е. был прочитан \n) (это необходимо для обратной совместимости — эта процедура всегда возвращает EOF или 0, предполагая, что строка заканчивается внутри `length` byte.) 1 в других случаях (т. е. buffer был заполнен до достижения \n)

  **Форма вызова [`PQgetline`](../../docs/core_catalog/bindings/db.lm2#L23387):**

  ```lm2
  db\sql\postgresql_libpq\PQgetline(input_conn input_buffer input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:2871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2871)

  Источник: [fe-exec.c:2847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2847) · [libpq-fe.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L551)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_1b0657429fc20bba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetline](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-DEPRECATED) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgetlineAsync`](../../docs/core_catalog/bindings/db.lm2#L23370)

  PQgetlineAsync — получает строку данных COPY без блокировки.

  **Результат:** -1, если маркер конца данных копирования распознан. 0, если данные недоступны.
  >0 количество возвращенных byte.

  Возвращенные данные не выходят за пределы границы строки данных.  Если возможно, будет возвращена целая строка за один раз.  Но если buffer, предлагаемый вызывающей стороной, слишком мал для хранения строки, отправленной серверной частью, будет возвращена частичная строка данных.  В текстовом режиме это можно определить, проверив, является ли последний возвращенный byte '\n' или нет.

  Возвращенные данные *не* завершаются нулем.

  **Форма вызова [`PQgetlineAsync`](../../docs/core_catalog/bindings/db.lm2#L23370):**

  ```lm2
  db\sql\postgresql_libpq\PQgetlineAsync(input_conn input_buffer input_bufsize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:2918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2918)

  Источник: [fe-exec.c:2886](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L2886) · [libpq-fe.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L554)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_d9e4b02283e316a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetlineAsync](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-DEPRECATED) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQgetssl`](../../docs/core_catalog/bindings/db.lm2#L24013)

  Получите structure OpenSSL, связанную с соединением. Возвращает NULL для незашифрованных соединений или если используется какая-либо другая библиотека TLS.

  **Форма вызова [`PQgetssl`](../../docs/core_catalog/bindings/db.lm2#L24013):**

  ```lm2
  db\sql\postgresql_libpq\PQgetssl(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [fe-secure-openssl.c:1658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=ru#line-1658) · [fe-secure.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-452)

  Источник: [libpq-fe.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L430) · [libpq-fe.h:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L432)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_65f9a6d1b0e37570).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetssl](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQoidStatus`](../../docs/core_catalog/bindings/db.lm2#L24345)

  старый и уродливый

  **Форма вызова [`PQoidStatus`](../../docs/core_catalog/bindings/db.lm2#L24345):**

  ```lm2
  db\sql\postgresql_libpq\PQoidStatus(input_res)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:3796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3796)

  Источник: [fe-exec.c:3790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3790) · [libpq-fe.h:601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L601)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_b9e0d4879b63ac42).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQoidStatus](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-NONSELECT) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQoidValue`](../../docs/core_catalog/bindings/db.lm2#L24310)

  новый и улучшенный

  **Форма вызова [`PQoidValue`](../../docs/core_catalog/bindings/db.lm2#L24310):**

  ```lm2
  db\sql\postgresql_libpq\PQoidValue(input_res)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:3824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3824)

  Источник: [fe-exec.c:3818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L3818) · [libpq-fe.h:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L602)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_1b8dba7f43977f57).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQoidValue](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-NONSELECT) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetChunkedRowsMode`](../../docs/core_catalog/bindings/db.lm2#L23130)

  Выбор режима обработки результатов по частям

  **Форма вызова [`PQsetChunkedRowsMode`](../../docs/core_catalog/bindings/db.lm2#L23130):**

  ```lm2
  db\sql\postgresql_libpq\PQsetChunkedRowsMode(input_conn input_chunkSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:1982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1982)

  Источник: [fe-exec.c:1978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L1978) · [libpq-fe.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L529)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_27d2dc7177d1c7fd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetChunkedRowsMode](https://www.postgresql.org/docs/18/libpq-single-row-mode.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetResultAttrs`](../../docs/core_catalog/bindings/db.lm2#L23453)

  PQsetResultAttrs

  **Форма вызова [`PQsetResultAttrs`](../../docs/core_catalog/bindings/db.lm2#L23453):**

  ```lm2
  db\sql\postgresql_libpq\PQsetResultAttrs(input_res input_numAttributes input_attDescs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-250)

  Источник: [fe-exec.c:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L240) · [libpq-fe.h:638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L638)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_7d50885762e6316c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetResultAttrs](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\PQsetSingleRowMode`](../../docs/core_catalog/bindings/db.lm2#L23990)

  Выбор режима построчной обработки

  **Форма вызова [`PQsetSingleRowMode`](../../docs/core_catalog/bindings/db.lm2#L23990):**

  ```lm2
  db\sql\postgresql_libpq\PQsetSingleRowMode(input_conn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fe-exec.c:1965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1965)

  Источник: [fe-exec.c:1961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/fe-exec.c#L1961) · [libpq-fe.h:528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/postgresql/src/interfaces/libpq/libpq-fe.h#L528)

  [Полная справка](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#method-capi_08731f9fe29d51bf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetSingleRowMode](https://www.postgresql.org/docs/18/libpq-single-row-mode.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)

- [`db\sql\blob_bytes`](../../docs/core_catalog/bindings/db.lm2#L29045)

  * CAPI3REF: Возвращает размер открытого BLOB * METHOD: sqlite3_blob * * ^Возвращает размер в byte BLOB, доступного через * успешно открытый [handle BLOB] в своем единственном argument. ^Процедуры * инкрементного ввода-вывода больших двоичных объектов могут только читать или перезаписывать * существующее содержимое больших двоичных объектов; они не могут изменить размер капли. * * Эта процедура работает только с [BLOB handle], который был создан * предыдущим успешным вызовом [sqlite3_blob_open()] и который * не был закрыт с помощью [sqlite3_blob_close()]. Передача любого другого pointer в * этой подпрограмме приводит к неопределенному и, возможно, нежелательному поведению.

  **Форма вызова [`sqlite3_blob_bytes`](../../docs/core_catalog/bindings/db.lm2#L29045):**

  ```lm2
  db\sql\sqlite3\blob_bytes(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:106341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-106341)

  Источник: [sqlite3.c:106335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L106335) · [sqlite3.h:8278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8278)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_d1176af1cb7e4ccb).

  **По теме:** [DevDocs: sqlite3_blob_bytes](https://devdocs.io/sqlite/c3ref/blob_bytes) · [Википедия: Объектная система хранения](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8A%D0%B5%D0%BA%D1%82%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%85%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_blob_bytes](https://www.sqlite.org/c3ref/blob_bytes.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\blob_close`](../../docs/core_catalog/bindings/db.lm2#L29053)

  * CAPI3REF: Закрыть handle BLOB * DESTRUCTOR: sqlite3_blob * * ^Эта function закрывает открытый handle [BLOB]. ^(handle BLOB закрывается * безусловно. Даже если эта подпрограмма возвращает error code, * handle по-прежнему закрыт.)^ * * ^Если закрываемый handle большого двоичного объекта был открыт для доступа read-write, и если * база данных находится в режиме автоматической фиксации и нет других открытых handle больших двоичных объектов read-write или активных операторов записи, текущая транзакция * фиксируется. ^Если при совершении транзакции возникает ошибка, * возвращается error code и транзакция откатывается. * * Вызов этой function с argument, который не является pointer NULL или * handle открытого объекта, приводит к неопределенному поведению. ^Вызов этой подпрограммы * с null pointer (например, который был бы возвращен при неудачном вызове * [sqlite3_blob_open()]) является безвредным бездействием. ^В противном случае, если этой function * передан действительный handle открытого объекта, значения, возвращаемые function * sqlite3_errcode() и sqlite3_errmsg(), устанавливаются перед возвратом.

  **Форма вызова [`sqlite3_blob_close`](../../docs/core_catalog/bindings/db.lm2#L29053):**

  ```lm2
  db\sql\sqlite3\blob_close(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:106213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-106213)

  Источник: [sqlite3.c:106209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L106209) · [sqlite3.h:8255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8255)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_6b6977c05caba9d1).

  **По теме:** [DevDocs: sqlite3_blob_close](https://devdocs.io/sqlite/c3ref/blob_close) · [Википедия: Объектная система хранения](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8A%D0%B5%D0%BA%D1%82%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%85%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_blob_close](https://www.sqlite.org/c3ref/blob_close.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\blob_open`](../../docs/core_catalog/bindings/db.lm2#L25858)

  * CAPI3REF: открыть BLOB для инкрементального ввода-вывода * METHOD: sqlite3 * CONSTRUCTOR: sqlite3_blob * * ^(Этот интерфейс открывает [BLOB handle | handle] для BLOB, расположенного * в строке iRow, столбец zColumn, таблица zTable в базе данных zDb; * другими словами, тот же BLOB, который будет выбран по: * * * SELECT zColumn FROM zDb.zTable WHERE [rowid] = iRow * )^ * * ^(parameter zDb не является имя файла, содержащего базу данных, * а скорее символическое имя базы данных. Для подключенных баз данных это * имя, которое появляется после ключевого слова AS в операторе [ATTACH]. * Имя основного файла базы данных — "main". Для таблиц TEMP * имя базы данных — "temp".)^ * * ^Если parameter flags ненулевой, то BLOB открывается для чтения * и записи. ^Если parameter flags равен нулю, BLOB открывается * для доступа read-only. * * ^(В случае успеха возвращается [SQLITE_OK] и новый [handle BLOB] сохраняется * в *ppBlob. В противном случае возвращается [error code] и, если error code * не равен SQLITE_MISUSE, *ppBlob , устанавливается значение NULL.)^ ^Это означает, что при условии * API не используется неправильно, всегда безопасно вызвать [sqlite3_blob_close()] * для *ppBlob после возврата этой function. * * Эта function завершается с ошибкой SQLITE_ERROR, если выполняется любое из следующих условий: * <ul> * <li> ^(База данных zDb не существует)^, * <li> ^(Таблица zTable не существует в базе данных zDb)^, * <li> ^(Таблица zTable представляет собой таблицу WITHOUT ROWID )^, * <li> ^(Столбец zColumn не существует)^, * <li> ^(Строка iRow отсутствует в таблице)^, * <li> ^(Указанный столбец строки iRow содержит значение, которое не является * TEXT или BLOB value)^, * <li> ^(Столбец zColumn является частью index, ограничение PRIMARY KEY or UNIQUE * и большой двоичный объект открывается для доступа на чтение/запись)^, * <li> ^([ограничения внешнего ключа | ограничения внешнего ключа] включены, * столбец zColumn является частью определения [дочернего ключа], и большой двоичный объект * открывается для доступа для чтения/записи)^. * </ul> * * ^Если она не возвращает SQLITE_MISUSE, эта function устанавливает * error code и сообщение [подключение к базе данных], доступные через * [sqlite3_errcode()] и [sqlite3_errmsg()] и связанные function. * * BLOB, на который ссылается sqlite3_blob_open(), можно прочитать с помощью * интерфейса [sqlite3_blob_read()] и изменить с помощью * [sqlite3_blob_write()]. handle [BLOB] можно переместить в * другую строку той же таблицы с помощью интерфейса [sqlite3_blob_reopen()] *. Однако столбец, таблица или база данных [handle BLOB] * не могут быть изменены после открытия [handle BLOB]. * * ^(Если строка, на которую указывает handle BLOB, изменена с помощью * [UPDATE], [DELETE],  или [ON CONFLICT] side-effects *), то handle BLOB помечен как "expired". * Это верно, если изменен любой столбец строки, даже столбец *, отличный от того, в котором открыт handle BLOB.)^ * ^Вызовы [sqlite3_blob_read()] и [sqlite3_blob_write()] для * handle BLOB с истекшим сроком действия завершаются с ошибкой с кодом возврата [SQLITE_ABORT]. * ^(Изменения, записанные в BLOB до истечения срока действия BLOB, не * откатываются по истечении срока действия BLOB. Такие изменения в конечном итоге будут * зафиксированы, если транзакция продолжит завершаться.)^ * * ^Используйте интерфейс [sqlite3_blob_bytes()] для определения размера * открытого BLOB-объекта. ^Размер BLOB-объекта не может быть изменен этим * интерфейсом. Используйте команду [UPDATE] SQL , чтобы изменить размер * blob. * * ^Интерфейсы [sqlite3_bind_zeroblob()] и [sqlite3_result_zeroblob()] * и встроенная function [zeroblob] SQL могут использоваться для создания * заполненного нулями большого двоичного объекта для чтения или записи с использованием интерфейса инкрементных больших двоичных объектов. * * Чтобы избежать утечки ресурсов, каждый открытый [BLOB handle] должен в конечном итоге * быть освобожден вызовом [sqlite3_blob_close()]. * * См. также: [sqlite3_blob_close()], * [sqlite3_blob_reopen()], [sqlite3_blob_read()], * [sqlite3_blob_bytes()], [sqlite3_blob_write()].

  **Форма вызова [`sqlite3_blob_open`](../../docs/core_catalog/bindings/db.lm2#L25858):**

  ```lm2
  db\sql\sqlite3\blob_open(input_arg1 input_zDb input_zTable input_zColumn input_iRow input_flags input_ppBlob)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:105974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-105974)

  Источник: [sqlite3.h:8137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8137) · [sqlite3.h:8220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8220)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_26bbe51009b5a8bb).

  **По теме:** [DevDocs: sqlite3_blob_open](https://devdocs.io/sqlite/c3ref/blob_open) · [Википедия: Объектная система хранения](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8A%D0%B5%D0%BA%D1%82%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%85%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_blob_open](https://www.sqlite.org/c3ref/blob_open.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\blob_read`](../../docs/core_catalog/bindings/db.lm2#L25330)

  * CAPI3REF: инкрементальное чтение данных из A BLOB * METHOD: sqlite3_blob * * ^(Эта function используется для чтения данных из открытого [BLOB handle] в * buffer, предоставленный вызывающей стороной. N byte данных копируются в buffer Z * из открытого BLOB, начиная со offset. iOffset.)^ * * ^Если offset iOffset меньше N byte от конца BLOB, * [SQLITE_ERROR] , возвращается и данные не считываются. ^Если N или iOffset * меньше нуля, возвращается [SQLITE_ERROR] и данные не считываются. * ^Размер большого двоичного объекта (и, следовательно, максимальное значение N+iOffset) * можно определить с помощью интерфейса [sqlite3_blob_bytes()]. * * ^Попытка чтения из [BLOB handle] с истекшим сроком действия завершается неудачно с * error code [SQLITE_ABORT]. * * ^(В случае успеха sqlite3_blob_read() возвращает SQLITE_OK. * В противном случае возвращается [error code] или [расширенный error code].)^ * * Эта процедура работает только с [BLOB handle], который был создан * предыдущим успешным вызовом [sqlite3_blob_open()] и который * не был закрыт [sqlite3_blob_close()]. Передача любого другого pointer в * этой подпрограмме приводит к неопределенному и, возможно, нежелательному поведению. * * См. также: [sqlite3_blob_write()].

  **Форма вызова [`sqlite3_blob_read`](../../docs/core_catalog/bindings/db.lm2#L25330):**

  ```lm2
  db\sql\sqlite3\blob_read(input_arg1 input_Z input_N input_iOffset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:106324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-106324)

  Источник: [sqlite3.c:106321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L106321) · [sqlite3.h:8294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8294)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_01a859bea9f72ea4).

  **По теме:** [DevDocs: sqlite3_blob_read](https://devdocs.io/sqlite/c3ref/blob_read) · [Википедия: Объектная система хранения](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8A%D0%B5%D0%BA%D1%82%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%85%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_blob_read](https://www.sqlite.org/c3ref/blob_read.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\blob_reopen`](../../docs/core_catalog/bindings/db.lm2#L25346)

  * CAPI3REF: перемещение handle BLOB в новую строку * METHOD: sqlite3_blob * * ^Эта function используется для перемещения существующего [handle BLOB] так, чтобы он указывал * на другую строку той же таблицы базы данных. ^Новая строка идентифицируется * по значению rowid, переданному в качестве второго argument. Изменить можно * только строку. ^База данных, таблица и столбец, в которых открыт handle большого двоичного объекта *, остаются прежними. Перемещение существующего handle [BLOB] в новую строку происходит * быстрее, чем закрытие существующего handle и открытие нового. * * ^(Новая строка должна соответствовать тем же критериям, что и для [sqlite3_blob_open()] - * она должна существовать, и в * указанном столбце должно храниться либо BLOB-объект, либо текстовое значение.)^ ^Если новая строка отсутствует в таблице, или если * она не содержит BLOB-объекта или текстового значения, или если происходит другая ошибка, * возвращается error code SQLite, и handle BLOB-объекта считается прерванным. * ^Все последующие вызовы [sqlite3_blob_read()], [sqlite3_blob_write()] or * [sqlite3_blob_reopen()] для прерванного handle большого двоичного объекта немедленно возвращают * SQLITE_ABORT. ^Вызов [sqlite3_blob_bytes()] для прерванного handle BLOB-объекта * всегда возвращает ноль. * * ^Эта function устанавливает error code и сообщение handle базы данных.

  **Форма вызова [`sqlite3_blob_reopen`](../../docs/core_catalog/bindings/db.lm2#L25346):**

  ```lm2
  db\sql\sqlite3\blob_reopen(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:106356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-106356)

  Источник: [sqlite3.c:106346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L106346) · [sqlite3.h:8230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8230)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_880ee2c404ece78f).

  **По теме:** [DevDocs: sqlite3_blob_reopen](https://devdocs.io/sqlite/c3ref/blob_reopen) · [Википедия: Объектная система хранения](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8A%D0%B5%D0%BA%D1%82%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%85%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_blob_reopen](https://www.sqlite.org/c3ref/blob_reopen.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\blob_write`](../../docs/core_catalog/bindings/db.lm2#L25310)

  * CAPI3REF: запись данных в A BLOB инкрементно * METHOD: sqlite3_blob * * ^(Эта function используется для записи данных в открытый [BLOB handle] из * buffer, предоставленного вызывающей стороной. N byte данных копируются из buffer Z * в открытый BLOB, начиная со offset. iOffset.)^ * * ^(В случае успеха sqlite3_blob_write() возвращает SQLITE_OK. * В противном случае возвращается [error code] или [расширенный error code].)^ * ^Если не возвращается SQLITE_MISUSE, эта function устанавливает * error code [подключение к базе данных] и сообщение, доступное через * [sqlite3_errcode()] и [sqlite3_errmsg()] и связанные function. * * ^Если [BLOB handle], переданный в качестве первого argument, не был открыт для * записи (parameter flags для [sqlite3_blob_open()] был равен нулю), * эта function возвращает [SQLITE_READONLY]. * * Эта function может изменять только содержимое BLOB; * невозможно увеличить размер BLOB с помощью этого API. * ^Если offset iOffset меньше N byte от конца BLOB, * [SQLITE_ERROR] , возвращается и данные не записываются. Размер * BLOB (и, следовательно, максимальное значение N+iOffset) можно определить * с помощью интерфейса [sqlite3_blob_bytes()]. ^Если N или iOffset * меньше нуля, возвращается [SQLITE_ERROR] и данные не записываются. * * ^Попытка записи в истёкший [BLOB handle] завершается с * error code [SQLITE_ABORT]. ^Записи в BLOB, выполненные * до истечения [BLOB handle], не откатываются из-за * истечения handle, хотя эти изменения, конечно, могли * быть перезаписаны statement, из-за которого истёк BLOB handle, * либо другими независимыми statements. * * Эта процедура работает только с handle [BLOB], который был создан * предыдущим успешным вызовом [sqlite3_blob_open()] и который * не был закрыт с помощью [sqlite3_blob_close()]. Передача любого другого pointer в * этой подпрограмме приводит к неопределенному и, возможно, нежелательному поведению. * * См. также: [sqlite3_blob_read()].

  **Форма вызова [`sqlite3_blob_write`](../../docs/core_catalog/bindings/db.lm2#L25310):**

  ```lm2
  db\sql\sqlite3\blob_write(input_arg1 input_z input_n input_iOffset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:106331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-106331)

  Источник: [sqlite3.c:106328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L106328) · [sqlite3.h:8323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L8323)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_415e9e9544fde71e).

  **По теме:** [DevDocs: sqlite3_blob_write](https://devdocs.io/sqlite/c3ref/blob_write) · [Википедия: Объектная система хранения](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8A%D0%B5%D0%BA%D1%82%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%85%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_blob_write](https://www.sqlite.org/c3ref/blob_write.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\changes`](../../docs/core_catalog/bindings/db.lm2#L28808)

  * CAPI3REF: Подсчитать количество измененных строк * METHOD: sqlite3 * * ^Эти function возвращают количество строк, измененных, вставленных или * удаленных последним выполненным оператором INSERT, UPDATE or DELETE * при соединении с базой данных, указанном единственным parameter. * Эти две function идентичны, за исключением type return value * и того, что если количество строк, измененных самым последним INSERT, UPDATE, *  или DELETE, превышает максимальное значение, поддерживаемое type "int", то * return value sqlite3_changes() не определено. ^Выполнение любого другого * type оператора SQL не изменяет значение, возвращаемое этими function. * Для целей этого интерфейса оператор CREATE TABLE AS SELECT  * не считается оператором INSERT, UPDATE  или DELETE и, следовательно, строки, * добавленные в новую таблицу оператором CREATE TABLE AS SELECT , * не учитываются. * * ^Учитываются только изменения, сделанные непосредственно оператором INSERT, UPDATE  или DELETE - вспомогательные изменения, вызванные [CREATE TRIGGER | triggers], * [действиями внешнего ключа] или разрешением ограничения [REPLACE], не учитываются. * * Изменения в представлении, перехваченные * [INSTEAD OF trigger | INSTEAD OF триггеры] не учитываются. ^Значение *, возвращаемое function sqlite3_changes() сразу после выполнения оператора INSERT, UPDATE or * DELETE для представления, всегда равно нулю. Учитываются только изменения, внесенные в реальные * таблицы. * * Ситуация усложняется, если function sqlite3_changes() выполняется * во время работы триггерной программы. Это может произойти, если программа * использует function [changes() SQL] или если какая-либо другая callback * напрямую вызывает sqlite3_changes(). По сути: * * <ul> * <li> ^(Перед входом в программу-триггер сохраняется значение, возвращаемое function * sqlite3_changes(). После завершения программы триггера * восстанавливается исходное значение.)^ * * <li> ^(Внутри программы триггера каждый оператор INSERT, UPDATE  и DELETE * устанавливает значение, возвращаемое sqlite3_changes() * после завершения, как обычно. Конечно, это значение не будет включать * любые изменения, выполненные подтриггерами, поскольку sqlite3_changes() * значение будет сохраняться и восстанавливаться после запуска каждого подтриггера.)^ * </ul> * * ^Это означает, что если function Changes() SQL (или подобная) используется * первым оператором INSERT, UPDATE or DELETE внутри триггера, она * возвращает значение, установленное при запуске вызывающего оператора. выполнение. * ^Если он используется вторым или последующим таким оператором в программе триггера, * return value отражает количество строк, измененных * предыдущим оператором INSERT, UPDATE  или DELETE в том же триггере. * * Если отдельный thread вносит изменения в то же соединение с базой данных * во время работы [sqlite3_changes()], то return value * является непредсказуемым и бессмысленным. * * См. также: * <ul> * <li>  интерфейс [sqlite3_total_changes()] * <li> [прагма count_changes] * <li> function [changes() SQL] * <li> [data_version] прагма] * </ul>

  **Форма вызова [`sqlite3_changes`](../../docs/core_catalog/bindings/db.lm2#L28808):**

  ```lm2
  db\sql\sqlite3\changes(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:189530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-189530)

  Источник: [sqlite3.h:2807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2807) · [sqlite3.h:2870](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2870)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_4665cd5c4b862c8b).

  **По теме:** [DevDocs: sqlite3_changes](https://devdocs.io/sqlite/c3ref/changes) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_changes](https://www.sqlite.org/c3ref/changes.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\changes64`](../../docs/core_catalog/bindings/db.lm2#L28952)

  * Возвращает количество изменений в последнем выполненном операторе DML *.

  **Форма вызова [`sqlite3_changes64`](../../docs/core_catalog/bindings/db.lm2#L28952):**

  ```lm2
  db\sql\sqlite3\changes64(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:189517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-189517)

  Источник: [sqlite3.c:189513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L189513) · [sqlite3.h:2871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2871)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_1a440178baf1549a).

  **По теме:** [DevDocs: sqlite3_changes64](https://devdocs.io/sqlite/c3ref/changes) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_changes64](https://www.sqlite.org/c3ref/changes.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\data_count`](../../docs/core_catalog/bindings/db.lm2#L29447)

  * CAPI3REF: Количество столбцов в наборе результатов * METHOD: sqlite3_stmt * * ^Интерфейс sqlite3_data_count(P) возвращает количество столбцов в * текущей строке набора результатов [подготовленного оператора] P. * ^Если подготовленный оператор P не имеет результатов, готовых к возврату * (через вызовы [sqlite3_column_int | sqlite3_column()] семейства * интерфейсов), тогда sqlite3_data_count(P) возвращает 0. * ^Процедура sqlite3_data_count(P) также возвращает 0, если P является pointer NULL. * ^Подпрограмма sqlite3_data_count(P) возвращает 0, если предыдущий вызов * [sqlite3_step](P) вернул [SQLITE_DONE]. ^ sqlite3_data_count(P) * вернет ненулевое значение, если предыдущий вызов [sqlite3_step](P) вернул * [SQLITE_ROW], за исключением случая [PRAGMA incremental_vacuum] * , где он всегда возвращает ноль, поскольку каждый шаг этой многошаговой * прагмы возвращает 0 столбцов данных. * * См. также: [sqlite3_column_count()]

  **Форма вызова [`sqlite3_data_count`](../../docs/core_catalog/bindings/db.lm2#L29447):**

  ```lm2
  db\sql\sqlite3\data_count(input_pStmt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:94587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-94587)

  Источник: [sqlite3.c:94583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L94583) · [sqlite3.h:5363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L5363)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a92a59cf42644af1).

  **По теме:** [DevDocs: sqlite3_data_count](https://devdocs.io/sqlite/c3ref/data_count) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_data_count](https://www.sqlite.org/c3ref/data_count.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\extended_result_codes`](../../docs/core_catalog/bindings/db.lm2#L26894)

  * CAPI3REF: включение или отключение расширенных кодов результатов * METHOD: sqlite3 * * ^Процедура sqlite3_extended_result_codes() включает или отключает функцию * [расширенные коды результатов] SQLite. ^Расширенные коды результатов * по умолчанию отключены в целях исторической совместимости.

  **Форма вызова [`sqlite3_extended_result_codes`](../../docs/core_catalog/bindings/db.lm2#L26894):**

  ```lm2
  db\sql\sqlite3\extended_result_codes(input_arg1 input_onoff)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:192562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192562)

  Источник: [sqlite3.c:192559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L192559) · [sqlite3.h:2725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2725)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_42322fc334fe8ea4).

  **По теме:** [DevDocs: sqlite3_extended_result_codes](https://devdocs.io/sqlite/c3ref/extended_result_codes) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_extended_result_codes](https://www.sqlite.org/c3ref/extended_result_codes.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\last_insert_rowid`](../../docs/core_catalog/bindings/db.lm2#L28962)

  * CAPI3REF: идентификатор последней вставки * METHOD: sqlite3 * * ^Каждая запись в большинстве таблиц SQLite (за исключением [WITHOUT ROWID] tables) * имеет уникальный подписанный bit 64 * integer ключ, называемый [ROWID | "rowid"]. ^Идентификатор строки всегда доступен * как необъявленный столбец с именем ROWID, OID, или _ROWID_, если эти * имена также не используются явно объявленными столбцами. ^Если * в таблице есть столбец type [INTEGER PRIMARY KEY] , то этот столбец * является другим псевдонимом для идентификатора строки. * * ^Интерфейс sqlite3_last_insert_rowid(D) обычно возвращает [rowid] * самого последнего успешного [INSERT] в таблицу rowid или [виртуальную таблицу] * при подключении к базе данных D. ^Вставки в [WITHOUT ROWID] таблицы * не записываются. ^Если в соединении с базой данных D не было ни одного успешного ввода [INSERT] в таблицы rowid, то sqlite3_last_insert_rowid(D) возвращает * ноль. * * Значение, возвращаемое этой function, не только устанавливается автоматически при вставке строк в таблицы * базы данных, но и может быть установлено явно с помощью * [sqlite3_set_last_insert_rowid()] * * Некоторые реализации виртуальных таблиц могут INSERT добавлять строки в таблицы rowid как часть * фиксации транзакции (например, для сброса данных, накопленных в memory * на диск). В этом случае последующие вызовы этой function возвращают * идентификатор строки, связанный с этими внутренними операциями INSERT, что приводит * к неинтуитивным результатам. Реализации виртуальных таблиц, которые записывают * таблицы rowid таким образом, могут избежать этой проблемы, восстанавливая исходное * значение rowid с помощью [sqlite3_set_last_insert_rowid()] перед возвратом * управления пользователю. * * ^(Если в триггере возникает [INSERT], то эта процедура * вернет [rowid] вставленной строки, пока триггер * работает. После завершения программы-триггера значение, возвращаемое * этой подпрограммой, возвращается к тому, которое было до запуска триггера.)^ * * ^[INSERT], который завершается неудачно из-за нарушения ограничения, не является * успешным [INSERT] и не меняет значение, возвращаемое этой * подпрограммой. ^ Таким образом, INSERT OR FAIL, INSERT OR IGNORE, INSERT OR ROLLBACK, *  и INSERT OR ABORT  не вносят никаких изменений в return value этой * процедуры, если их вставка не удалась. ^(Когда INSERT OR REPLACE *  обнаруживает нарушение ограничения, он не завершается. * INSERT продолжает завершаться после удаления строк, вызвавших * проблему с ограничением, поэтому INSERT OR REPLACE  всегда будет * изменять * return value этого интерфейса.)^ * * ^Для целей этой процедуры [INSERT] считается * успешным, даже если он впоследствии повторяется назад. * * Эта function доступна для операторов SQL через * [last_insert_rowid() SQL function]. * * Если отдельный thread выполняет новую [INSERT] в том же * соединении с базой данных во время работы function [sqlite3_last_insert_rowid()] * и, таким образом, изменяет последнюю вставку [rowid], * тогда значение, возвращаемое [sqlite3_last_insert_rowid()] является * непредсказуемым и может не совпадать ни со старой, ни с новой * последней вставкой [rowid].

  **Форма вызова [`sqlite3_last_insert_rowid`](../../docs/core_catalog/bindings/db.lm2#L28962):**

  ```lm2
  db\sql\sqlite3\last_insert_rowid(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:189484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-189484)

  Источник: [sqlite3.c:189481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L189481) · [sqlite3.h:2735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2735)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_02f9f96f8b777502).

  **По теме:** [DevDocs: sqlite3_last_insert_rowid](https://devdocs.io/sqlite/c3ref/last_insert_rowid) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_last_insert_rowid](https://www.sqlite.org/c3ref/last_insert_rowid.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\preupdate_blobwrite`](../../docs/core_catalog/bindings/db.lm2#L28868)

  * Эта function предназначена для вызова только из callback * перед обновлением.

  **Форма вызова [`sqlite3_preupdate_blobwrite`](../../docs/core_catalog/bindings/db.lm2#L28868):**

  ```lm2
  db\sql\sqlite3\preupdate_blobwrite(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:95706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-95706)

  Источник: [sqlite3.c:95702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L95702) · [sqlite3.h:11004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11004)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_ddfbf9f3d5b9cbc2).

  **По теме:** [DevDocs: sqlite3_preupdate_blobwrite](https://devdocs.io/sqlite/c3ref/preupdate_blobwrite) · [Википедия: Объектная система хранения](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8A%D0%B5%D0%BA%D1%82%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%85%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_preupdate_blobwrite](https://www.sqlite.org/c3ref/preupdate_blobwrite.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\set_last_insert_rowid`](../../docs/core_catalog/bindings/db.lm2#L27508)

  * CAPI3REF: установите значение последней вставленной строки. * METHOD: sqlite3 * * method sqlite3_set_last_insert_rowid(D, R) позволяет приложению * устанавливать значение, возвращаемое вызовом sqlite3_last_insert_rowid(D) в R * без вставки строки в базу данных.

  **Форма вызова [`sqlite3_set_last_insert_rowid`](../../docs/core_catalog/bindings/db.lm2#L27508):**

  ```lm2
  db\sql\sqlite3\set_last_insert_rowid(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:189501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-189501)

  Источник: [sqlite3.c:189498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L189498) · [sqlite3.h:2797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2797)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_d88ef21591525e84).

  **По теме:** [DevDocs: sqlite3_set_last_insert_rowid](https://devdocs.io/sqlite/c3ref/set_last_insert_rowid) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_set_last_insert_rowid](https://www.sqlite.org/c3ref/set_last_insert_rowid.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\str_value`](../../docs/core_catalog/bindings/db.lm2#L29539)

  Вернуть текущее значение для p

  **Форма вызова [`sqlite3_str_value`](../../docs/core_catalog/bindings/db.lm2#L29539):**

  ```lm2
  db\sql\sqlite3\str_value(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:34125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-34125)

  Источник: [sqlite3.c:34124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L34124) · [sqlite3.h:9005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L9005)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_cb53f788c683bfe2).

  **По теме:** [DevDocs: sqlite3_str_value](https://devdocs.io/sqlite/c3ref/str_errcode) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_str_value](https://www.sqlite.org/c3ref/str_errcode.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\table_column_metadata`](../../docs/core_catalog/bindings/db.lm2#L25831)

  * CAPI3REF: Извлечение метаданных о столбце таблицы * METHOD: sqlite3 * * ^(Процедура sqlite3_table_column_metadata(X,D,T,C,....) возвращает * информацию о столбце C таблицы T в базе данных D * в [подключение к базе данных] X.)^ ^Интерфейс sqlite3_table_column_metadata() * возвращает SQLITE_OK и заполняет pointer, отличные от NULL, в * последних пяти argument соответствующими значениями, если указанный * столбец существует. ^Интерфейс sqlite3_table_column_metadata() возвращает * SQLITE_ERROR, если указанный столбец не существует. * ^Если parameter имя_столбца function sqlite3_table_column_metadata() является pointer * NULL, то эта процедура просто проверяет существование * таблицы и возвращает SQLITE_OK, если таблица существует, и SQLITE_ERROR, если * нет. Если parameter имени таблицы T при вызове * sqlite3_table_column_metadata(X,D,T,C,...) равен NULL, то результатом будет * неопределенное поведение. * * ^Столбец идентифицируется вторым, третьим и четвертым parameter * этой function. ^(Второй parameter — это либо имя базы данных * (т. е. "main", "temp",  или присоединенная база данных), содержащей указанную * таблицу, либо NULL.)^ ^Если это NULL, то во всех подключенных базах данных выполняется поиск * таблицы с использованием того же алгоритма, который используется ядром базы данных для * разрешения неполных ссылок на таблицы. * * ^Третий и четвертый parameter этой function — это имя таблицы и * столбца нужного столбца соответственно. * * ^Метаданные возвращаются путем записи в ячейки memory, переданные в качестве 5-го * и последующих parameter этой function. ^Любой из этих argument может быть * NULL, и в этом случае соответствующий элемент метаданных опускается. * * ^( * <table border="1"> * <tr><th> parameter <th> type вывода <th> Описание * * <tr><td> 5th <td> const char* <td> datatype * <tr><td> 6th <td> const char* <td> Имя последовательности сопоставления по умолчанию * <tr><td> 7th <td> int <td> True, если столбец имеет ограничение not NULL * <tr><td> 8th <td> int <td> True, если столбец является частью PRIMARY KEY * <tr><td> 9th <td> int <td> True, если столбец равен [AUTOINCREMENT] * </table> * )^ * * ^memory, на которую указывают pointer символов, возвращаемые для type объявления * и последовательности сопоставления, действительна до следующего * вызов любой function SQLite API. * * ^Если указанная таблица на самом деле является представлением, возвращается [error code]. * * ^Если указанный столбец — "rowid", "oid" или "_rowid_", а таблица * не является [WITHOUT ROWID] table и * [INTEGER PRIMARY KEY] column был явно объявлен, то выходные * parameter устанавливаются для явно объявленного столбца. ^(Если столбец * [INTEGER PRIMARY KEY] ] отсутствует, то выходные данные * для [rowid] устанавливаются следующим образом: * * * datatype: "INTEGER" * последовательность сопоставления: "BINARY" * ненулевое значение: 0 * первичный ключ: 1 * автоматическое увеличение: 0 * )^ * * ^Эта function заставляет все схемы базы данных считываться с диска и * анализироваться, если это еще не было сделано, и возвращает ошибку, если * обнаружены какие-либо ошибки при загрузке схемы.

  **Форма вызова [`sqlite3_table_column_metadata`](../../docs/core_catalog/bindings/db.lm2#L25831):**

  ```lm2
  db\sql\sqlite3\table_column_metadata(input_db input_zDbName input_zTableName input_zColumnName input_pzDataType input_pzCollSeq input_pNotNull input_pPrimaryKey input_pAutoinc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:192431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-192431)

  Источник: [sqlite3.h:7498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7498) · [sqlite3.h:7567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L7567)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a6263351cbaf2f47).

  **По теме:** [DevDocs: sqlite3_table_column_metadata](https://devdocs.io/sqlite/c3ref/table_column_metadata) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_table_column_metadata](https://www.sqlite.org/c3ref/table_column_metadata.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\total_changes`](../../docs/core_catalog/bindings/db.lm2#L28905)

  * CAPI3REF: Общее количество измененных строк * METHOD: sqlite3 * * ^Эти function возвращают общее количество строк, вставленных, измененных или * удаленных всеми операторами [INSERT], [UPDATE] or [DELETE], завершенными * с момента открытия соединения с базой данных, включая те, которые * выполняются как часть триггерных программ. Эти две function идентичны, за исключением type * return value и того, что если количество строк, * измененных соединением, превышает максимальное значение, поддерживаемое type "int", то * return value sqlite3_total_changes() не определено. ^Выполнение * любого другого type оператора SQL не влияет на значение, возвращаемое * sqlite3_total_changes(). * * ^Изменения, внесенные в рамках [действий внешнего ключа], * включаются в подсчет, а изменения, внесенные в рамках разрешения ограничения REPLACE, * нет. ^Изменения представления, перехваченные триггерами INSTEAD OF *, не учитываются. * * Интерфейс [sqlite3_total_changes(D)] сообщает только количество * строк, которые были изменены из-за выполнения оператора SQL для соединения * с базой данных D. Любые изменения, сделанные другими соединениями с базой данных, игнорируются. * Чтобы обнаружить изменения в файле базы данных из * других подключений к базе данных, используйте команду [PRAGMA data_version] ] или * [SQLITE_FCNTL_DATA_VERSION] [управление файлами]. * * Если отдельный thread вносит изменения в то же соединение с базой данных * во время работы [sqlite3_total_changes()], то return value * будет непредсказуемым и бессмысленным. * * См. также: * <ul> * <li>  интерфейс [sqlite3_changes()] * <li> [прагма count_changes] * <li> function [changes() SQL] * <li> [data_version] pragma] * <li> [SQLITE_FCNTL_DATA_VERSION] [управление файлами] * </ul>

  **Форма вызова [`sqlite3_total_changes`](../../docs/core_catalog/bindings/db.lm2#L28905):**

  ```lm2
  db\sql\sqlite3\total_changes(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:189550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-189550)

  Источник: [sqlite3.h:2873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2873) · [sqlite3.h:2912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2912)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_0b410960c3b003dc).

  **По теме:** [DevDocs: sqlite3_total_changes](https://devdocs.io/sqlite/c3ref/total_changes) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_total_changes](https://www.sqlite.org/c3ref/total_changes.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\total_changes64`](../../docs/core_catalog/bindings/db.lm2#L28969)

  * Возвращает количество изменений с момента открытия handle базы данных.

  **Форма вызова [`sqlite3_total_changes64`](../../docs/core_catalog/bindings/db.lm2#L28969):**

  ```lm2
  db\sql\sqlite3\total_changes64(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:189537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-189537)

  Источник: [sqlite3.c:189534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L189534) · [sqlite3.h:2913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L2913)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_5057742a6b982903).

  **По теме:** [DevDocs: sqlite3_total_changes64](https://devdocs.io/sqlite/c3ref/total_changes) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_total_changes64](https://www.sqlite.org/c3ref/total_changes.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\vtab_rhs_value`](../../docs/core_catalog/bindings/db.lm2#L26862)

  * CAPI3REF: Значения ограничений в xBestIndex() * METHOD: sqlite3_index_info * * . Этот API можно использовать только внутри [xBestIndex|xBestIndex method] * реализации [виртуальной таблицы]. Результат вызова этого интерфейса * извне method xBestIndex не определен и, вероятно, вреден. * * ^Когда интерфейс sqlite3_vtab_rhs_value(P,J,V) вызывается изнутри, * method [xBestIndex] реализации [виртуальной таблицы], где P является * копией pointer object [sqlite3_index_info], переданного в xBestIndex, а * J является index на основе 0 в P->aConstraint[], то эта процедура * пытается установить *V в значение правого операнда * этого ограничения, если правый операнд известен. ^Если правый операнд * неизвестен, то *V устанавливается на pointer NULL. * ^Интерфейс sqlite3_vtab_rhs_value(P,J,V) возвращает SQLITE_OK, если * и только если для *V установлено значение. ^Интерфейс sqlite3_vtab_rhs_value(P,J,V) * возвращает SQLITE_NOTFOUND, если правая часть J-го * ограничения недоступна. ^Интерфейс sqlite3_vtab_rhs_value() * может возвращать код результата, отличный от SQLITE_OK или SQLITE_NOTFOUND, если * что-то пойдет не так. * * Интерфейс sqlite3_vtab_rhs_value() обычно успешен, только если * правый операнд ограничения является литеральным значением в исходном * операторе SQL. Если правый операнд является выражением или ссылкой * на какой-либо другой столбец или [parameter хоста], то sqlite3_vtab_rhs_value() *, вероятно, вернет [SQLITE_NOTFOUND]. * * ^(Некоторые ограничения, например [SQLITE_INDEX_CONSTRAINT_ISNULL] и * [SQLITE_INDEX_CONSTRAINT_ISNOTNULL], не имеют правого операнда. Для таких * ограничений sqlite3_vtab_rhs_value() всегда возвращает SQLITE_NOTFOUND.)^ * * ^object [sqlite3_value], возвращаемый в *V, является защищенным sqlite3_value * и остается действительным на протяжении всего вызова method xBestIndex. * ^Когда xBestIndex возвращает значение, object sqlite3_value, возвращенный * sqlite3_vtab_rhs_value(), автоматически освобождается. * * "_rhs_" в названии этой процедуры является сокращением от * "Right-Hand Side".

  **Форма вызова [`sqlite3_vtab_rhs_value`](../../docs/core_catalog/bindings/db.lm2#L26862):**

  ```lm2
  db\sql\sqlite3\vtab_rhs_value(input_arg1 input_arg2 input_ppVal)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:174303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-174303)

  Источник: [sqlite3.h:10656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10656) · [sqlite3.h:10696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L10696)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_c4479588bfbd832e).

  **По теме:** [DevDocs: sqlite3_vtab_rhs_value](https://devdocs.io/sqlite/c3ref/vtab_rhs_value) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Документация: sqlite3_vtab_rhs_value](https://www.sqlite.org/c3ref/vtab_rhs_value.html) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changegroup_change_blob`](../../docs/core_catalog/bindings/db.lm2#L25427)

  * CAPI3REF: добавление объекта в группу изменений * * Эта function аналогична sqlite3changegroup_change_int64(). Он конфигурирует * текущие накопленные изменения с помощью значения blob вместо integer 64-bit *. parameter pVal указывает на buffer, содержащий большой двоичный объект. parameter * nVal — размер blob в byte.

  **Форма вызова [`sqlite3changegroup_change_blob`](../../docs/core_catalog/bindings/db.lm2#L25427):**

  ```lm2
  db\sql\sqlite3\sqlite3changegroup_change_blob(input_arg1 input_arg2 input_arg3 input_pVal input_nVal)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:242572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-242572)

  Источник: [sqlite3.c:242569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L242569) · [sqlite3.h:13614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13614)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_498376190cb29b1e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Объектная система хранения](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%8A%D0%B5%D0%BA%D1%82%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%85%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_apply`](../../docs/core_catalog/bindings/db.lm2#L27072)

  * CAPI3REF: применить набор изменений к базе данных * * Применить набор изменений или набор исправлений к базе данных. Эти function пытаются * обновить базу данных "main", подключенную к обработке базы данных, с изменениями, найденными в * наборе изменений, переданном через второй и третий argument. * * Все изменения, сделанные этими function, заключаются в транзакцию точки сохранения. * Если возникает какая-либо другая ошибка (кроме сбоя ограничения при попытке * записи в целевую базу данных), то транзакция точки сохранения * откатывается, восстанавливая целевую базу данных в ее исходное состояние, и возвращается * error code SQLite. Кроме того, начиная с версии 3.51.0, * an error code и сообщение об ошибке, доступ к которым можно получить с помощью API * [sqlite3_errcode()] и [sqlite3_errmsg()] *, остаются в handle базы данных. * * Четвертый argument (xFilter), передаваемый этим function, — это "filter * callback". Можно передать NULL, и в этом случае все изменения в * наборе изменений будут применены к базе данных. Для sqlite3changeset_apply() и * sqlite3_changeset_apply_v2(), если это не NULL, то он вызывается один раз * для каждой таблицы, на которую внесено хотя бы одно изменение в наборе изменений. В этом * случае имя таблицы передается в качестве второго argument, а копия * pointer context передается в качестве шестого argument для apply() или apply_v2() * в качестве первого. Если "filter callback" возвращает ноль, то попытка * применить какие-либо изменения к таблице не предпринимается. В противном случае, если return value * не равно нулю, будут предприняты все изменения, связанные с таблицей. * * Для sqlite3_changeset_apply_v3() callback xFilter вызывается один раз * для каждого изменения. Вторым argument в этом случае является sqlite3_changeset_iter *, который можно запросить с помощью обычных API для получения подробной * информации о текущем изменении. Если в этом случае "filter callback" возвращает ноль, то * попытка применить текущее изменение не предпринимается. Если возвращается ненулевое значение, применяется изменение *. * * Для каждой таблицы, которая не исключена callback фильтра, эта function * проверяет, содержит ли целевая база данных совместимую таблицу. Таблица * считается совместимой, если выполняются все следующие условия: * * <ul> * <li>  Таблица имеет то же имя, что и имя, записанное в * наборе изменений, и * <li> Таблица имеет по крайней мере столько столбцов, сколько записано в * наборе изменений, и * <li> Таблица имеет столбцы первичного ключа в той же позиции, что * записано в наборе изменений. * </ul> * * Если совместимой таблицы нет, это не является ошибкой, но никакие * изменения, связанные с таблицей, не применяются. Предупреждающее сообщение выдается * через механизм sqlite3_log() с error code SQLITE_SCHEMA. Для каждой таблицы в наборе изменений выдается не более * одного такого предупреждения. * * Для каждого изменения, для которого существует совместимая таблица, предпринимается попытка * изменить содержимое таблицы в соответствии с каждым изменением UPDATE, INSERT  или DELETE *, которое не исключено callback фильтра. Если изменение невозможно * применить чисто, может быть вызвана function обработчика конфликтов, переданная в качестве пятого argument * в sqlite3changeset_apply(). Описание того, * когда именно вызывается обработчик конфликтов для каждого type изменений, приведено ниже. * * В отличие от argument xFilter, xConflict не может быть передан NULL. Результаты * передачи чего-либо, кроме допустимого pointer function, в качестве argument xConflict * не определены. * * Каждый раз, когда вызывается function обработчика конфликтов, она должна возвращать один * из [SQLITE_CHANGESET_OMIT], [SQLITE_CHANGESET_ABORT] или * [SQLITE_CHANGESET_REPLACE]. SQLITE_CHANGESET_REPLACE может быть возвращен только * если второй argument, переданный в обработчик конфликта, * является либо SQLITE_CHANGESET_DATA, либо SQLITE_CHANGESET_CONFLICT. Если обработчик конфликтов * возвращает недопустимое значение, все уже сделанные изменения откатываются, и * вызов sqlite3changeset_apply() возвращает SQLITE_MISUSE. Различные * действия выполняются sqlite3changeset_apply() в зависимости от значения, * возвращаемого каждым вызовом function обработчика конфликтов. Обратитесь к * документации по трем * [SQLITE_CHANGESET_OMIT|доступным return value] для получения подробной информации. * * <dl> * <dt>DELETE Changes<dd> * Для каждого изменения DELETE function проверяет, содержит ли целевая база данных * строку с тем же значением (или значениями) первичного ключа, что и * исходные значения строк, хранящиеся в наборе изменений. Если это так, и значения, * хранящиеся во всех столбцах, не являющихся первичными ключами, также совпадают со значениями, хранящимися в * наборе изменений, строка удаляется из целевой базы данных. * * Если найдена строка с совпадающими значениями первичного ключа, но одно или несколько * field непервичного ключа содержат значение, отличное от исходного * значения строки, сохраненного в наборе изменений, * вызывается function обработчика конфликтов с [SQLITE_CHANGESET_DATA] в качестве второго argument. Если * таблица базы данных имеет больше столбцов, чем записано в наборе изменений, * только значения этих field, не являющихся первичными ключами, сравниваются с * текущим содержимым базы данных - любые конечные столбцы таблицы базы данных * игнорируются. * * Если в базе данных не найдена строка с совпадающими значениями первичного ключа, * вызывается function обработчика конфликтов с [SQLITE_CHANGESET_NOTFOUND] *, переданным в качестве второго argument. * * Если предпринята попытка операции DELETE, но SQLite возвращает SQLITE_CONSTRAINT * (что может произойти только в случае нарушения ограничения внешнего ключа), * вызывается function обработчика конфликтов с [SQLITE_CHANGESET_CONSTRAINT] *, переданным в качестве второго argument. Сюда входит случай, когда попытка операции DELETE * предпринимается, поскольку более ранний вызов function обработчика конфликтов * вернул [SQLITE_CHANGESET_REPLACE]. * * <dt>INSERT Changes<dd> * Для каждого изменения INSERT * делается попытка вставить новую строку в база данных. Если строка набора изменений содержит меньше field, чем * таблица базы данных, конечные field заполняются значениями * по умолчанию. * * Если попытка вставки строки не удалась, поскольку база данных уже * содержит строку с теми же значениями первичного ключа, вызывается function обработчика конфликтов * со вторым argument, установленным в * [SQLITE_CHANGESET_CONFLICT]. * * Если попытка вставить строку не удалась из-за нарушения какого-либо другого ограничения * (например, не NULL или UNIQUE), function обработчика конфликтов * вызывается со вторым argument, установленным в [SQLITE_CHANGESET_CONSTRAINT]. * Сюда входит случай, когда операция INSERT повторяется, поскольку * более ранний вызов function обработчика конфликтов вернул * [SQLITE_CHANGESET_REPLACE]. * * <dt>UPDATE Changes<dd> * Для каждого изменения UPDATE function проверяет, содержит ли целевая база данных * строку с тем же значением (или значениями) первичного ключа, что и * исходные значения строк, хранящиеся в наборе изменений. Если это так, и значения *, хранящиеся во всех измененных столбцах непервичного ключа, также совпадают со значениями, * хранящимися в наборе изменений, строка обновляется в целевой базе данных. * * Если найдена строка с совпадающими значениями первичного ключа, но одно или несколько * измененных field непервичного ключа содержат значение, отличное от * исходного значения строки, хранящегося в наборе изменений, вызывается function обработчика конфликтов * с [SQLITE_CHANGESET_DATA] в качестве второго argument. Поскольку * изменения UPDATE содержат только значения для field, не являющихся первичными ключами, которые * подлежат изменению, только эти field должны соответствовать исходным значениям, * чтобы избежать callback обработчика конфликтов SQLITE_CHANGESET_DATA. * * Если в базе данных не найдена строка с совпадающими значениями первичного ключа, * вызывается function обработчика конфликтов с [SQLITE_CHANGESET_NOTFOUND] *, переданным в качестве второго argument. * * Если предпринята попытка операции UPDATE, но SQLite возвращает * SQLITE_CONSTRAINT, вызывается function обработчика конфликтов с * [SQLITE_CHANGESET_CONSTRAINT], переданным в качестве второго argument. * Сюда входит случай, когда операция UPDATE предпринята после * возврата более раннего вызова function обработчика конфликтов * [SQLITE_CHANGESET_REPLACE]. * </dl> * * . Безопасно выполнять операторы SQL, включая те, которые записывают * таблицу, к которой относится callback, из callback xConflict. * Это можно использовать для дальнейшей настройки стратегии разрешения * конфликтов приложения. * * Если выходные parameter (ppRebase) и (pnRebase) не NULL и * входные данные представляют собой набор изменений (а не набор исправлений), то sqlite3changeset_apply_v2() * может установить (*ppRebase) так, чтобы он указывал на "rebase", который можно использовать с * sqlite3_rebaser buffer API перед возвратом. В этом случае (*pnRebase)* устанавливается размер buffer в byte. Вызывающая сторона * несет ответственность за освобождение любого такого buffer с помощью sqlite3_free(). buffer * выделяется и заполняется только в том случае, если при применении набора исправлений * возник один или несколько конфликтов. Дополнительную информацию см. в комментариях к API sqlite3_rebaser *. * * Поведение sqlite3changeset_apply_v2() и его потокового эквивалента * можно изменить, передав комбинацию * [SQLITE_CHANGESETAPPLY_NOSAVEPOINT | поддерживаемые flag] в качестве девятого parameter. * * Обратите внимание, что sqlite3changeset_apply_v2() API  все еще является экспериментальным * и поэтому может быть изменен.

  **Форма вызова [`sqlite3changeset_apply`](../../docs/core_catalog/bindings/db.lm2#L27072):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_apply(input_db input_nChangeset input_pChangeset input_xFilter input_xConflict input_pCtx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:241091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241091)

  Источник: [sqlite3.h:12697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12697) · [sqlite3.h:12867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12867)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a391710a1a3d9a07).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_apply_strm`](../../docs/core_catalog/bindings/db.lm2#L27673)

  * CAPI3REF: Потоковые версии function API. * * Шесть потоковых function API xxx_strm()  служат целям, аналогичным * соответствующим непотоковым function API: * * <table border=1 style="margin-left:8ex;margin-right:8ex"> * <tr><th>Потоковая function<th>Непоточный эквивалент</th> * <tr><td>sqlite3changeset_apply_strm<td>[sqlite3changeset_apply] * <tr><td>sqlite3changeset_apply_strm_v2<td>[sqlite3changeset_apply_v2] * <tr><td>sqlite3changeset_concat_strm<td>[sqlite3changeset_concat] * <tr><td>sqlite3changeset_invert_strm<td>[sqlite3changeset_invert] * <tr><td>sqlite3changeset_start_strm<td>[sqlite3changeset_start] * <tr><td>sqlite3session_changeset_strm<td>[sqlite3session_changeset] * <tr><td>sqlite3session_patchset_strm<td>[sqlite3session_patchset] * </table> * * Непотоковые function, которые принимают наборы изменений (или наборы исправлений) в качестве входных данных * требуют, чтобы весь набор изменений хранился в одном buffer в memory. * Аналогично, те, которые возвращают набор изменений или патчей, делают это, * возвращая pointer на один большой buffer, выделенный с помощью sqlite3_malloc(). * Обычно это удобно. Однако если приложению, работающему в * среде с малым объемом memory, требуется обрабатывать очень большие наборы изменений, * большие непрерывные выделения memory могут стать обременительными. * * Чтобы избежать этой проблемы, вместо одного большого buffer входные данные * передаются потоковым function API посредством callback, которую * вызывает модуль сеансов для постепенного запроса входных данных * по мере необходимости. Во всех случаях пара parameter function API, таких как * * * int nChangeset, * void *pChangeset, * * * , заменяется на: * * * int (*xInput)(void *pIn, void *pData, int *pnData), * void *pIn, * * * Каждый раз, когда модуль сеансов вызывает callback xInput, первый передаваемый argument * является копией предоставленного pointer context pIn. Второй argument *, pData, указывает на размер buffer (*pnData) в byte. Предполагая, что ошибка * не возникает, method xInput должен скопировать до (*pnData) byte данных * в buffer и установить (*pnData) фактическое количество скопированных * byte перед возвратом SQLITE_OK. Если вход полностью исчерпан, (*pnData) * должен быть установлен в ноль, чтобы указать это. Или, в случае возникновения ошибки, должен быть возвращен error code SQLite*. Во всех случаях, если callback xInput возвращает * ошибку, вся обработка прекращается, и потоковая function API * возвращает копию error code вызывающему объекту. * * В случае sqlite3changeset_start_strm() callback xInput может быть * вызван модулем сеансов в любой момент времени существования * iterator. Если такой callback xInput возвращает ошибку, iterator * входит в состояние ошибки, в результате чего все последующие вызовы function iterator * немедленно завершаются с ошибкой с тем же error code, который был возвращен xInput. * * Аналогично, потоковые function API, которые возвращают наборы изменений (или наборы исправлений), * возвращают их частями с помощью callback, а не через * pointer на один большой buffer. В этом случае пара parameter, * таких как: * * * int *pnChangeset, * void **ppChangeset, * * * , заменяется на: * * * int (*xOutput)(void *pOut, const void *pData, int nData), * void *pOut * * *  callback xOutput вызывается ноль или более раз для возврата * данных в приложение. Первый parameter, передаваемый каждому вызову, представляет собой копию pointer * pOut, предоставленного приложением. Второй parameter, pData, * указывает на buffer размером nData в byte, содержащий фрагмент возвращаемых * выходных данных. Если callback xOutput успешно обрабатывает * предоставленные данные, он должен вернуть SQLITE_OK, указывая на успех. В противном случае * он должен вернуть какой-либо другой error code SQLite. В этом случае обработка * немедленно прекращается, и потоковая function API возвращает копию * error code xOutput приложению. * * Модуль сеансов никогда не вызывает callback xOutput, если для третьего parameter * установлено значение меньше или равное нулю. Кроме этого, * не предоставляется никаких гарантий относительно размера возвращаемых фрагментов данных.

  **Форма вызова [`sqlite3changeset_apply_strm`](../../docs/core_catalog/bindings/db.lm2#L27673):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_apply_strm(input_db input_xInput input_pIn input_xFilter input_xConflict input_pCtx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:241164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241164)

  Источник: [sqlite3.h:13225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13225) · [sqlite3.h:13315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13315)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_fb4bab4136f11582).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_apply_v2`](../../docs/core_catalog/bindings/db.lm2#L27022)

  **Форма вызова [`sqlite3changeset_apply_v2`](../../docs/core_catalog/bindings/db.lm2#L27022):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_apply_v2(input_db input_nChangeset input_pChangeset input_xFilter input_xConflict input_pCtx input_ppRebase input_pnRebase input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:241034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241034)

  Источник: [sqlite3.h:12882](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12882) · [sqlite3.c:13204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13204)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_9715fb4863f9bb44).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_apply_v2_strm`](../../docs/core_catalog/bindings/db.lm2#L27699)

  **Форма вызова [`sqlite3changeset_apply_v2_strm`](../../docs/core_catalog/bindings/db.lm2#L27699):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_apply_v2_strm(input_db input_xInput input_pIn input_xFilter input_xConflict input_pCtx input_ppRebase input_pnRebase input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:241141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241141)

  Источник: [sqlite3.h:13330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13330) · [sqlite3.c:13652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13652)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_b9b94555b853dfc4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_apply_v3`](../../docs/core_catalog/bindings/db.lm2#L27048)

  **Форма вызова [`sqlite3changeset_apply_v3`](../../docs/core_catalog/bindings/db.lm2#L27048):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_apply_v3(input_db input_nChangeset input_pChangeset input_xFilter input_xConflict input_pCtx input_ppRebase input_pnRebase input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:241062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241062)

  Источник: [sqlite3.h:12899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12899) · [sqlite3.c:13221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13221)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_72c0973cb270bed6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_apply_v3_strm`](../../docs/core_catalog/bindings/db.lm2#L27725)

  **Форма вызова [`sqlite3changeset_apply_v3_strm`](../../docs/core_catalog/bindings/db.lm2#L27725):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_apply_v3_strm(input_db input_xInput input_pIn input_xFilter input_xConflict input_pCtx input_ppRebase input_pnRebase input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:241118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241118)

  Источник: [sqlite3.h:13347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13347) · [sqlite3.c:13669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L13669)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_595edb9f3f6503cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_concat`](../../docs/core_catalog/bindings/db.lm2#L25131)

  * CAPI3REF: Объединение двух object набора изменений * * Эта function используется для объединения двух наборов изменений, A и B, в * один набор изменений. Результатом является набор изменений, эквивалентный применению * набора изменений A с последующим набором изменений B. * * Эта function объединяет два входных набора изменений с помощью * object sqlite3_changegroup. Его вызов дает такие же результаты, как и следующий фрагмент кода: * * * sqlite3_changegroup *pGrp; * rc = sqlite3_changegroup_new(&pGrp); * if( rc==SQLITE_OK ) rc = sqlite3changegroup_add(pGrp, nA, pA); * if( rc==SQLITE_OK ) rc = sqlite3changegroup_add(pGrp, nB, pB); * if( rc==SQLITE_OK ){ * rc = sqlite3changegroup_output(pGrp, pnOut, ppOut); * }else{ * *ppOut = 0; * *pnOut = 0; * } * * * Подробности см. в документации sqlite3_changegroup ниже.

  **Форма вызова [`sqlite3changeset_concat`](../../docs/core_catalog/bindings/db.lm2#L25131):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_concat(input_nA input_pA input_nB input_pB input_pnOut input_ppOut)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:241965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241965)

  Источник: [sqlite3.h:12440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12440) · [sqlite3.h:12466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12466)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a5b97924f2735d66).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_concat_strm`](../../docs/core_catalog/bindings/db.lm2#L28534)

  * Потоковая версия sqlite3changeset_concat().

  **Форма вызова [`sqlite3changeset_concat_strm`](../../docs/core_catalog/bindings/db.lm2#L28534):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_concat_strm(input_xInputA input_pInA input_xInputB input_pInB input_xOutput input_pOut)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:241994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-241994)

  Источник: [sqlite3.c:241991](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L241991) · [sqlite3.h:13364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13364)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_40efc865792e0cf3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_conflict`](../../docs/core_catalog/bindings/db.lm2#L25640)

  * CAPI3REF: получение конфликтующих значений строк из iterator набора изменений * METHOD: sqlite3_changeset_iter * *  Эту function следует использовать только с object iterator, переданными * callback обработчика конфликтов с помощью [sqlite3changeset_apply()] с помощью * [SQLITE_CHANGESET_DATA] или [SQLITE_CHANGESET_CONFLICT]. Если эта function * вызывается на любом другом iterator, возвращается [SQLITE_MISUSE], а *ppValue * устанавливается в NULL. * * argument iVal должен быть больше или равен 0 и меньше числа * столбцов в таблице, на которые влияет текущее изменение. В противном случае возвращается * [SQLITE_RANGE], а для *ppValue устанавливается значение NULL. * * В случае успеха эта function устанавливает *ppValue так, чтобы он указывал на защищенный * object sqlite3_value, содержащий значение iVal из * "conflicting row", связанного с текущим callback обработчика конфликтов *, и возвращает SQLITE_OK. * * Если возникает какая-либо другая ошибка (например, условие OOM), возвращается error code SQLite *, а для *ppValue устанавливается значение NULL.

  **Форма вызова [`sqlite3changeset_conflict`](../../docs/core_catalog/bindings/db.lm2#L25640):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_conflict(input_pIter input_iVal input_ppValue)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:239168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-239168)

  Источник: [sqlite3.h:12330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12330) · [sqlite3.h:12352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12352)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_f3e87d405b3a6145).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_finalize`](../../docs/core_catalog/bindings/db.lm2#L29077)

  * CAPI3REF: Завершение iterator набора изменений * METHOD: sqlite3_changeset_iter * * Эта function используется для финализации iterator, выделенного с помощью * [sqlite3changeset_start()]. * * Эту function следует вызывать только для iterator, созданных с помощью function * [sqlite3changeset_start()]. Если приложение вызывает эту * function с iterator, переданным обработчику конфликтов * [sqlite3changeset_apply()], [SQLITE_MISUSE] , это немедленно возвращается, и * вызов не имеет никакого эффекта. * * Если при вызове function sqlite3changeset_xxx() * возникла ошибка (например, [SQLITE_CORRUPT] в [sqlite3changeset_next()] или * [SQLITE_NOMEM] в [sqlite3changeset_new()]), то эта function возвращает error code, * соответствующий этой ошибке. В противном случае * возвращается SQLITE_OK. Это сделано для того, чтобы разрешить следующий шаблон (псевдокод): * * * sqlite3changeset_start(); * while( SQLITE_ROW==sqlite3changeset_next() ){ * // Сделайте что-нибудь с изменением. * } * rc = sqlite3changeset_finalize(); * if( rc!=SQLITE_OK ){ * // Произошла ошибка * } *

  **Форма вызова [`sqlite3changeset_finalize`](../../docs/core_catalog/bindings/db.lm2#L29077):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_finalize(input_pIter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:239209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-239209)

  Источник: [sqlite3.c:239203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L239203) · [sqlite3.h:12375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12375)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_0aed3cbcfdb4f057).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_fk_conflicts`](../../docs/core_catalog/bindings/db.lm2#L25678)

  * CAPI3REF: определение количества нарушений ограничений внешнего ключа * METHOD: sqlite3_changeset_iter * * Эта function может быть вызвана только с iterator, переданным в callback обработчика конфликтов * SQLITE_CHANGESET_FOREIGN_KEY. В этом случае * она устанавливает выходную переменную в общее количество известных * нарушений внешнего ключа в целевой базе данных и возвращает SQLITE_OK. * * Во всех остальных случаях эта function возвращает SQLITE_MISUSE.

  **Форма вызова [`sqlite3changeset_fk_conflicts`](../../docs/core_catalog/bindings/db.lm2#L25678):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_fk_conflicts(input_pIter input_pnOut)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:239191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-239191)

  Источник: [sqlite3.h:12358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12358) · [sqlite3.h:12369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12369)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_8c73455c3306ad9a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_invert`](../../docs/core_catalog/bindings/db.lm2#L25078)

  * CAPI3REF: инвертировать набор изменений * * Эта function используется для "invert" object набора изменений. Применение инвертированного * набора изменений к базе данных отменяет эффект применения неинвертированного * набора изменений. В частности: * * <ul> * <li> Каждое изменение DELETE заменяется на INSERT, и * <li> Каждое изменение INSERT заменяется на DELETE, и * <li> Для каждого изменения UPDATE значения old.* и new.* меняются местами. * </ul> * * Эта function не меняет порядок появления изменений в * наборе изменений. Оно просто меняет смысл каждого отдельного изменения. * * В случае успеха pointer на buffer, содержащий инвертированный набор изменений, * сохраняется в *ppOut, размер того же buffer сохраняется в *pnOut, и * возвращается SQLITE_OK. В случае возникновения ошибки *pnOut и *ppOut * обнуляются и возвращается error code SQLite. * * Вызывающая сторона несет ответственность за вызов sqlite3_free() * по pointer *ppOut, чтобы освободить выделение buffer после успешного * вызова этой function. * * предупреждение/TODO: В настоящее время эта function предполагает, что входные данные являются действительным * набором изменений. Если это не так, результаты не определены.

  **Форма вызова [`sqlite3changeset_invert`](../../docs/core_catalog/bindings/db.lm2#L25078):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_invert(input_nIn input_pIn input_pnOut input_ppOut)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:239389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-239389)

  Источник: [sqlite3.h:12407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12407) · [sqlite3.h:12435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12435)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_96d4744114fe1b7c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_invert_strm`](../../docs/core_catalog/bindings/db.lm2#L28551)

  * Потоковая версия sqlite3changeset_invert().

  **Форма вызова [`sqlite3changeset_invert_strm`](../../docs/core_catalog/bindings/db.lm2#L28551):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_invert_strm(input_xInput input_pIn input_xOutput input_pOut)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:239408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-239408)

  Источник: [sqlite3.c:239405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L239405) · [sqlite3.h:13372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13372)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_093543dbe7a05d04).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_new`](../../docs/core_catalog/bindings/db.lm2#L25651)

  * CAPI3REF: Получить новые.* Значения из iterator набора изменений * METHOD: sqlite3_changeset_iter * * argument pIter, передаваемый этой function, может быть либо iterator, * переданным обработчику конфликтов с помощью [sqlite3changeset_apply()], либо iterator, * созданным с помощью [sqlite3changeset_start()]. В последнем случае последний * вызов [sqlite3changeset_next()] должен был вернуть SQLITE_ROW. * Более того, его можно вызвать только в том случае, если type изменения, на который в данный момент * указывает iterator, — это [SQLITE_UPDATE] или [SQLITE_INSERT]. В противном случае * эта function возвращает [SQLITE_MISUSE] и устанавливает для *ppValue значение NULL. * * argument iVal должен быть больше или равен 0 и меньше числа * столбцов в таблице, на которые влияет текущее изменение. В противном случае возвращается * [SQLITE_RANGE], а для *ppValue устанавливается значение NULL. * * В случае успеха эта function устанавливает *ppValue так, чтобы он указывал на защищенный * object sqlite3_value, содержащий значение iVal из вектора * новых значений строк, сохраненных как часть изменения UPDATE или INSERT, и * возвращает SQLITE_OK. Если изменение представляет собой UPDATE и не включает * новое значение для запрошенного столбца, для *ppValue устанавливается значение NULL и возвращается * SQLITE_OK. Название function происходит от того, что * это похоже на столбцы "new.*", доступные для обновления или удаления * триггеров. * * Если возникает какая-либо другая ошибка (например, условие OOM), возвращается error code SQLite *, а для *ppValue устанавливается значение NULL.

  **Форма вызова [`sqlite3changeset_new`](../../docs/core_catalog/bindings/db.lm2#L25651):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_new(input_pIter input_iVal input_ppValue)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:239134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-239134)

  Источник: [sqlite3.h:12296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12296) · [sqlite3.h:12324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12324)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_0d910832d2763d2b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_next`](../../docs/core_catalog/bindings/db.lm2#L29086)

  * CAPI3REF: Улучшенный iterator набора изменений * METHOD: sqlite3_changeset_iter * * Эту function можно использовать только с iterator, созданными function * [sqlite3changeset_start()]. Если он вызывается на iterator, переданном *, возвращается callback обработчика конфликтов с помощью [sqlite3changeset_apply()], SQLITE_MISUSE * ], и вызов не имеет никакого эффекта. * * Сразу после того, как iterator создан sqlite3changeset_start(), он * не указывает на какие-либо изменения в наборе изменений. Предполагая, что набор изменений * не пуст, первый вызов этой function перемещает iterator так, чтобы он * указывал на первое изменение в наборе изменений. Каждый последующий вызов * продвигает iterator, указывая на следующее изменение в наборе изменений (если таковое имеется). Если * ошибок не происходит и iterator указывает на допустимое изменение после того, как вызов * sqlite3changeset_next() продвинул его вперед, возвращается SQLITE_ROW. * В противном случае, если все изменения в наборе изменений уже были посещены, * возвращается SQLITE_DONE. * * При возникновении ошибки возвращается error code SQLite. Возможные error code * включают SQLITE_CORRUPT (если buffer набора изменений поврежден) или * SQLITE_NOMEM.

  **Форма вызова [`sqlite3changeset_next`](../../docs/core_catalog/bindings/db.lm2#L29086):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_next(input_pIter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:239054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-239054)

  Источник: [sqlite3.c:239046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L239046) · [sqlite3.h:12168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12168)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_4cdd98d5f127deb5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_old`](../../docs/core_catalog/bindings/db.lm2#L25662)

  * CAPI3REF: Получить старые значения.* Значения из iterator набора изменений * METHOD: sqlite3_changeset_iter * * argument pIter, передаваемый этой function, может быть либо iterator, * переданным обработчику конфликтов с помощью [sqlite3changeset_apply()], либо iterator, * созданным с помощью [sqlite3changeset_start()]. В последнем случае последний * вызов [sqlite3changeset_next()] должен был вернуть SQLITE_ROW. * Более того, его можно вызвать только в том случае, если type изменения, на который в данный момент * указывает iterator, — это [SQLITE_DELETE] или [SQLITE_UPDATE]. В противном случае * эта function возвращает [SQLITE_MISUSE] и устанавливает для *ppValue значение NULL. * * argument iVal должен быть больше или равен 0 и меньше числа * столбцов в таблице, на которые влияет текущее изменение. В противном случае возвращается * [SQLITE_RANGE], а для *ppValue устанавливается значение NULL. * * В случае успеха эта function устанавливает *ppValue так, чтобы он указывал на защищенный * object sqlite3_value, содержащий значение iVal из вектора * исходных значений строк, сохраненных как часть изменения UPDATE или DELETE, и * возвращает SQLITE_OK. Название function связано с тем, что этот * похож на столбцы "old.*", доступные для обновления или удаления триггеров. * * Если возникает какая-либо другая ошибка (например, условие OOM), возвращается error code SQLite *, а для *ppValue устанавливается значение NULL.

  **Форма вызова [`sqlite3changeset_old`](../../docs/core_catalog/bindings/db.lm2#L25662):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_old(input_pIter input_iVal input_ppValue)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:239106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-239106)

  Источник: [sqlite3.h:12265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12265) · [sqlite3.h:12290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12290)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_2f9dc49f665bcca0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_op`](../../docs/core_catalog/bindings/db.lm2#L25622)

  * CAPI3REF: получение текущей операции из iterator набора изменений * METHOD: sqlite3_changeset_iter * * argument pIter, передаваемый этой function, может быть либо iterator, * переданным обработчику конфликтов с помощью [sqlite3changeset_apply()], либо iterator, * созданным с помощью [sqlite3changeset_start()]. В последнем случае последний * вызов [sqlite3changeset_next()] должен был вернуть [SQLITE_ROW]. Если это * не так, эта function возвращает [SQLITE_MISUSE]. * * argument pOp, pnCol  и pzTab не могут быть NULL. При возврате три * выходных значения устанавливаются с помощью этих pointer: * * *pOp устанавливается в одно из [SQLITE_INSERT], [SQLITE_DELETE] or [SQLITE_UPDATE] * в зависимости от type изменения, на которое в данный момент указывает iterator; * * *pnCol устанавливает количество столбцов в таблице, на которые повлияло изменение; и * * *pzTab указывает на завершающуюся нулем string в кодировке utf-8, содержащую * имя таблицы, на которую влияет текущее изменение. buffer остается * действительным до тех пор, пока на iterator не будет вызвана sqlite3changeset_next() или пока не вернется function обработчика конфликтов. * * Если pbIndirect не является NULL, то для *pbIndirect устанавливается значение true (1), если изменение * является косвенным изменением, или false (0) в противном случае. См. документацию * [sqlite3session_indirect()] для описания прямых и косвенных * изменений. * * Если ошибок не происходит, возвращается SQLITE_OK. Если ошибка все же возникает, возвращается error code * SQLite. В этом случае значениям выходных переменных * нельзя доверять.

  **Форма вызова [`sqlite3changeset_op`](../../docs/core_catalog/bindings/db.lm2#L25622):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_op(input_pIter input_pzTab input_pnCol input_pOp input_pbIndirect)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:239063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-239063)

  Источник: [sqlite3.h:12193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12193) · [sqlite3.h:12225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12225)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_f38f3cbff0d2debf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_pk`](../../docs/core_catalog/bindings/db.lm2#L25695)

  * CAPI3REF: получение определения первичного ключа таблицы * METHOD: sqlite3_changeset_iter * * Для каждой измененной таблицы набор изменений включает следующее: * * <ul> * <li> Количество столбцов в таблице и * <li> Какие из этих столбцов составляют таблицы PRIMARY KEY. * </ul> * * Эта function используется для определения того, какие столбцы составляют PRIMARY KEY of * таблица, измененная изменением, на которое в данный момент указывает iterator pIter. * В случае успеха *pabPK будет указывать на array записей nCol, где * nCol — количество столбцов в таблице. Элементам *pabPK присваивается значение * 0x01, если соответствующий столбец является частью первичного ключа таблицы, или * 0x00, если это не так. * * Если argument pnCol не равен NULL, то *pnCol устанавливается равным количеству столбцов * в таблице. * * Если эта function вызывается, когда iterator не указывает на допустимую * запись, возвращается SQLITE_MISUSE и выходные переменные обнуляются. В противном случае возвращается * SQLITE_OK и выходные переменные заполняются, как описано * выше.

  **Форма вызова [`sqlite3changeset_pk`](../../docs/core_catalog/bindings/db.lm2#L25695):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_pk(input_pIter input_pabPK input_pnCol)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:239083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-239083)

  Источник: [sqlite3.h:12233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12233) · [sqlite3.h:12259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12259)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_5af7c2d3301e164d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_start`](../../docs/core_catalog/bindings/db.lm2#L25232)

  * CAPI3REF: Создайте iterator для обхода набора изменений. * CONSTRUCTOR: sqlite3_changeset_iter * * Создайте iterator, используемый для перебора содержимого набора изменений. * В случае успеха *pp устанавливается так, чтобы указывать на handle iterator, и возвращается SQLITE_OK *. В противном случае, если возникает ошибка, *pp устанавливается в ноль и возвращается error code * SQLite. * * Следующие function могут использоваться для продвижения и запроса * iterator набора изменений, созданного этой function: * * <ul> * <li> [sqlite3changeset_next()] * <li> [sqlite3changeset_op()] * <li> [sqlite3changeset_new()] * <li> [sqlite3changeset_old()] * </ul> * *  В конечном итоге вызывающая сторона несет ответственность за уничтожение iterator * путем его передачи в [sqlite3changeset_finalize()]. buffer, содержащий * набор изменений (pChangeset), должен оставаться действительным до тех пор, пока * iterator не будет уничтожен. * * Предполагая, что большой двоичный объект набора изменений был создан одной из function * [sqlite3session_changeset()], [sqlite3changeset_concat()] or * [sqlite3changeset_invert()], все изменения в наборе изменений *, применимые к одной таблице, группируются вместе. Это означает, что когда * приложение выполняет итерацию по набору изменений, используя iterator, созданный * этой function, все изменения, относящиеся к одной таблице, посещаются * последовательно. Нет никаких шансов, что iterator посетит изменение *, которое применяется к таблице X, затем одно для таблицы Y, а затем посетит * другое изменение для таблицы X. * * Поведение sqlite3changeset_start_v2() и его потокового эквивалента * можно изменить, передав комбинацию * [SQLITE_CHANGESETSTART_INVERT | поддерживаемые flag] в качестве четвертого parameter. * * Обратите внимание, что sqlite3changeset_start_v2() API  все еще является экспериментальным * и поэтому может быть изменен.

  **Форма вызова [`sqlite3changeset_start`](../../docs/core_catalog/bindings/db.lm2#L25232):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_start(input_pp input_nChangeset input_pChangeset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:238488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238488)

  Источник: [sqlite3.h:12101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12101) · [sqlite3.h:12142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12142)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a616881b876f3ef7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_start_strm`](../../docs/core_catalog/bindings/db.lm2#L25262)

  **Форма вызова [`sqlite3changeset_start_strm`](../../docs/core_catalog/bindings/db.lm2#L25262):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_start_strm(input_pp input_xInput input_pIn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:238508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238508)

  Источник: [sqlite3.h:13378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13378) · [sqlite3.c:238509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L238509)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_74ecb37d53d2478e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_start_v2`](../../docs/core_catalog/bindings/db.lm2#L25248)

  **Форма вызова [`sqlite3changeset_start_v2`](../../docs/core_catalog/bindings/db.lm2#L25248):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_start_v2(input_pp input_nChangeset input_pChangeset input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:238495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238495)

  Источник: [sqlite3.h:12147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L12147) · [sqlite3.c:12472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L12472)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_7beb97cc4d50636a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3changeset_start_v2_strm`](../../docs/core_catalog/bindings/db.lm2#L25278)

  **Форма вызова [`sqlite3changeset_start_v2_strm`](../../docs/core_catalog/bindings/db.lm2#L25278):**

  ```lm2
  db\sql\sqlite3\sqlite3changeset_start_v2_strm(input_pp input_xInput input_pIn input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:238515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238515)

  Источник: [sqlite3.h:13383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13383) · [sqlite3.c:238516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L238516)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_59fcfe3a3f1a6abd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3session_changeset`](../../docs/core_catalog/bindings/db.lm2#L27372)

  * CAPI3REF: создать набор изменений из object сеанса * METHOD: sqlite3_session * * Получить набор изменений, содержащий изменения в таблицах, прикрепленных к * object сеанса, переданному в качестве первого argument. В случае успеха * установите *ppChangeset для указания на buffer, содержащий набор изменений * и *pnChangeset для размера набора изменений в byte перед возвратом * SQLITE_OK. В случае возникновения ошибки установите для *ppChangeset и *pnChangeset значение * ноль и верните error code SQLite. * * Набор изменений состоит из нуля или более изменений INSERT, UPDATE  и/или DELETE, * каждое из которых представляет собой изменение отдельной строки прикрепленной таблицы. Изменение INSERT * содержит значения каждого field новой строки базы данных. DELETE * содержит исходные значения каждого field удаленной строки базы данных. Изменение * UPDATE содержит исходные значения каждого field обновленной * строки базы данных, а также обновленные значения для каждого обновленного * столбца, не являющегося первичным ключом. Изменение UPDATE не может представлять изменение, которое * изменяет значения столбцов первичного ключа. Если такое изменение сделано, оно * представлено в наборе изменений как DELETE, за которым следует INSERT. * * Изменения не записываются для строк, значения NULL которых хранятся в одном или * нескольких столбцах PRIMARY KEY . Если такая строка вставлена ​​или удалена, * соответствующее изменение не присутствует в наборах изменений, возвращаемых этой * function. Если существующая строка с одним или несколькими значениями NULL, хранящимися в * PRIMARY KEY columns, обновляется так, что все столбцы PRIMARY KEY  не являются NULL, * в наборе изменений появляется только INSERT. Аналогично, если существующая строка * со значениями, отличными от NULL PRIMARY KEY , обновляется так, что для одного или нескольких ее столбцов * PRIMARY KEY  установлено значение NULL, результирующий набор изменений содержит только * DELETE изменение. * * Содержимое набора изменений можно просмотреть с помощью iterator, созданного * с помощью [sqlite3changeset_start()] API. A. Набор изменений может быть применен * к базе данных с совместимой схемой с помощью [sqlite3changeset_apply()] * API. * * . В наборе изменений, сгенерированном этой function, все изменения, * относящиеся к одной таблице, группируются вместе. Другими словами, при итерации * набора изменений или при применении набора изменений к базе данных все изменения, * относящиеся к одной таблице, обрабатываются перед переходом к следующей таблице. Таблицы * сортируются в том же порядке, в котором они были прикреплены (или автоматически прикреплены) * к object sqlite3_session. Порядок, в котором сохраняются изменения, * относящиеся к одной таблице, не определен. * * После успешного вызова этой function * вызывающая сторона несет ответственность за освобождение buffer, который *ppChangeset указывает на использование * [sqlite3_free()]. * * <h3>Changeset Generation</h3> * * После того, как таблица присоединена к object сеанса, object сеанса * записывает значения первичного ключа всех новых строк, вставленных в таблицу. * Он также записывает исходный первичный ключ и другие значения столбцов всех * удаленных или обновленных строк. Для каждого уникального значения первичного ключа данные * записываются только один раз — при первой вставке строки с указанным первичным ключом, * обновлении или удалении за время существования сеанса. * * Из предыдущего абзаца есть одно исключение: при вставке, * обновлении или удалении строки, если один или несколько столбцов ее первичного ключа содержат * значение NULL, запись об изменении не производится. * * Таким образом, object сеанса накапливает два type записей - те, которые * состоят только из значений первичного ключа (создаются, когда пользователь вставляет * новую запись), и те, которые состоят из значений первичного ключа и * исходных значений других столбцов таблицы (создаются, когда пользователи удаляют * или обновляют запись). * * При вызове этой function запрошенный набор изменений создается с использованием * как накопленных записей, так и текущего содержимого файла базы данных. В частности: * * <ul> * <li> Для каждой записи, сгенерированной вставкой, в базе данных * запрашивается строка с совпадающим первичным ключом. Если он найден, в набор изменений добавляется изменение INSERT *. Если такая строка не найдена, в набор изменений не добавляется * изменение. * * <li> Для каждой записи, созданной в результате обновления или удаления, в базе данных * запрашивается строка с совпадающим первичным ключом. Если такая строка * найдена и одно или несколько field, не являющихся первичными ключами, были * изменены по сравнению с их исходными значениями, в * набор изменений добавляется изменение UPDATE. Или, если такая строка не найдена в таблице, в набор изменений добавляется изменение DELETE *. Если в базе данных есть строка с совпадающим * первичным ключом, но все field содержат исходные * значения, в набор изменений не добавляется никаких изменений. * </ul> * * Это означает, среди прочего, что если строка вставлена, а затем * удалена, пока object сеанса активен, ни вставка, ни удаление * не будут присутствовать в наборе изменений. Или, если строка удалена, а затем * строка с теми же значениями первичного ключа вставлена, пока object сеанса * активен, результирующий набор изменений будет содержать изменение UPDATE вместо * DELETE и INSERT. * * Когда object сеанса отключен (см. [sqlite3session_enable()] API), * it) не накапливает записи при вставке, обновлении или удалении строк. * Это может иметь некоторые нелогичные последствия, если в одну строку * записывается более одного раза во время сеанса. Например, если строка * вставлена, когда object сеанса включен, а затем удалена, пока * тот же object сеанса отключен, запись INSERT не появится в * наборе изменений, даже если удаление произошло, пока сеанс был отключен. * Или, если одно field строки обновляется при включенном сеансе, а * затем другое field той же строки обновляется при отключенном сеансе, * результирующий набор изменений будет содержать изменение UPDATE, которое обновляет * оба field.

  **Форма вызова [`sqlite3session_changeset`](../../docs/core_catalog/bindings/db.lm2#L27372):**

  ```lm2
  db\sql\sqlite3\sqlite3session_changeset(input_pSession input_pnChangeset input_ppChangeset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:238294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238294)

  Источник: [sqlite3.h:11847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11847) · [sqlite3.h:11953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11953)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_089aeb07975260ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3session_changeset_size`](../../docs/core_catalog/bindings/db.lm2#L29260)

  * CAPI3REF: возвращает верхний предел размера набора изменений * METHOD: sqlite3_session * * По умолчанию эта function всегда возвращает 0. Чтобы он возвращал * полезный результат, object sqlite3_session должен быть сконфигурирован * для включения этого API с помощью sqlite3session_object_config() с * глаголом SQLITE_SESSION_OBJCONFIG_SIZE. * * Если эта function включена, она возвращает верхний предел в byte для размера * набора изменений, который мог бы быть создан, если бы был * вызван sqlite3session_changeset(). Окончательный размер набора изменений может быть равен или меньше размера * в byte, возвращаемого этой function.

  **Форма вызова [`sqlite3session_changeset_size`](../../docs/core_catalog/bindings/db.lm2#L29260):**

  ```lm2
  db\sql\sqlite3\sqlite3session_changeset_size(input_pSession)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:238443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238443)

  Источник: [sqlite3.c:238440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L238440) · [sqlite3.h:11959](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L11959)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_a1d51bebcc7916a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

- [`db\sql\sqlite3session_changeset_strm`](../../docs/core_catalog/bindings/db.lm2#L27404)

  * Потоковая версия sqlite3session_changeset().

  **Форма вызова [`sqlite3session_changeset_strm`](../../docs/core_catalog/bindings/db.lm2#L27404):**

  ```lm2
  db\sql\sqlite3\sqlite3session_changeset_strm(input_pSession input_xOutput input_pOut)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sqlite3.c:238312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite3%2Fsqlite3.c&lang=ru#line-238312)

  Источник: [sqlite3.c:238309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c#L238309) · [sqlite3.h:13389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h#L13389)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sqlite3.ru.md#method-capi_8a43cb2b277f5b6a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQLite](https://ru.wikipedia.org/wiki/SQLite) · [Репозиторий: sqlite3](https://www.sqlite.org/src/)

[Все группы операторов](../operators.ru.md) · [Базы данных SQL](db-sql.ru.md)
