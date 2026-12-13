# postgresql:postgresql-libpq — справка по методам

Закреплённая версия исходников: `18.7`. Лицензия: PostgreSQL AND BSD-3-Clause (поддержка SHA1/SHA2/MD5/snprintf) AND ISC (inet_net_ntop/timingsafe_bcmp).

<a id="example"></a>
## Пример на LMX · `PQmblen`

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

[`PQmblen`](#method-capi_167abcbd36f69441)

## Практические примеры

- [Проверить параметры PostgreSQL без соединения](#scenario-more_data_libpq_conninfo)

## Примеры вызовов

[`PQfullProtocolVersion`](#worked-capi_020b185303706717) · [`PQinitSSL`](#worked-capi_6c1fe25e5e449290) · [`PQnotifies`](#worked-capi_1c54b57dc0028e9e) · [`PQresultMemorySize`](#worked-capi_0c74532658c20014)

[`PQsendClosePortal`](#worked-capi_1574e6bb85dda079) · [`PQsendDescribePortal`](#worked-capi_5769a7bbf6a50c23) · [`PQsendQuery`](#worked-capi_21d3c3e6b8fb80da) · [`lo_tell`](#worked-capi_41757a893ccf2860)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_5107febc49b524a0"></a>
## `PQbackendPID`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `const: @PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQbackendPID ( const PGconn * conn )
```

**Нативный результат:** `int`.

**Форма вызова [`PQbackendPID`](../db.lm2#L24426):**

```lm2
db\sql\postgresql_libpq\PQbackendPID(input_conn)
```

**Реализация C:** [fe-connect.c:7680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7680)

Источник: [libpq-fe.h:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-416) · [Адаптер LMX: db.lm2:24421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24421)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQbackendPID](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_f8a2286951973cb0"></a>
## `PQbinaryTuples`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `const: @PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |

**Тип результата LMX:** `int`.

```c
extern int PQbinaryTuples ( const PGresult * res )
```

**Нативный результат:** `int`.

**Форма вызова [`PQbinaryTuples`](../db.lm2#L24556):**

```lm2
db\sql\postgresql_libpq\PQbinaryTuples(input_res)
```

**Реализация C:** [fe-exec.c:3528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3528)

Источник: [libpq-fe.h:591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-591) · [Адаптер LMX: db.lm2:24551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24551)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQbinaryTuples](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_fa9c4e69f0a819e8"></a>
## `PQcancel`

устаревшая версия PQcancelBlocking, но безопасная для сигналов

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cancel` | `@PGcancel` | Дескриптор отмены запроса PostgreSQL. † |
| `errbuf` | `@char` | Место записи сообщения об ошибке при неудачной отправке отмены запроса. † |
| `errbufsize` | `int` | Длина или размер данных, на которые ссылается `errbuf`. † |

**Тип результата LMX:** `int`.

```c
extern int PQcancel ( PGcancel * cancel , char * errbuf , int errbufsize )
```

**Нативный результат:** `int`.

**Форма вызова [`PQcancel`](../db.lm2#L22768):**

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

**Реализация C:** [fe-cancel.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-548)

Источник: [fe-cancel.c:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-527) · [libpq-fe.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-392) · [Адаптер LMX: db.lm2:22758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22758) · [libpq-fe.h:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-393) · [Адаптер LMX: db.lm2:22758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22758)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancel](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-DEPRECATED) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_70eae5f8c63379e6"></a>
## `PQcancelBlocking`

отправить запрос на отмену блокировки

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cancelConn` | `@PGcancelConn` | Дескриптор отмены запроса PostgreSQL. † |

**Тип результата LMX:** `int`.

```c
extern int PQcancelBlocking ( PGcancelConn * cancelConn )
```

**Нативный результат:** `int`.

**Форма вызова [`PQcancelBlocking`](../db.lm2#L24095):**

```lm2
db\sql\postgresql_libpq\PQcancelBlocking(input_cancelConn)
```

<details>
<summary>Подробности из документации библиотеки</summary>

PQcancelBlocking

Отправьте запрос на отмену в режиме блокировки.
Возвращает 1 в случае успеха, 0 в противном случае.

</details>

**Реализация C:** [fe-cancel.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-190)

Источник: [fe-cancel.c:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-183) · [libpq-fe.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-374) · [Адаптер LMX: db.lm2:24089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24089) · [libpq-fe.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-375) · [Адаптер LMX: db.lm2:24089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24089)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancelBlocking](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_9f97df9e67db915e"></a>
## `PQcancelCreate`

Создайте PGcancelConn, который будет использоваться для отмены запроса к данному PGconn.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `@PGcancelConn`.

```c
extern PGcancelConn * PQcancelCreate ( PGconn * conn )
```

**Нативный результат:** `PGcancelConn *`.

**Форма вызова [`PQcancelCreate`](../db.lm2#L24270):**

```lm2
db\sql\postgresql_libpq\PQcancelCreate(input_conn)
```

<details>
<summary>Подробности из документации библиотеки</summary>

PQcancelCreate

Создайте и верните PGcancelConn, который можно использовать для безопасной отмены запроса по данному соединению.

Для этого необходимо либо следовать неблокирующему потоку через PQcancelStart() и PQcancelPoll(), либо блокировать PQcancelBlocking().

</details>

**Реализация C:** [fe-cancel.c:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-68)

Источник: [fe-cancel.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-58) · [libpq-fe.h:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-368) · [Адаптер LMX: db.lm2:24264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24264) · [libpq-fe.h:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-369) · [Адаптер LMX: db.lm2:24264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24264)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancelCreate](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_c6fb27c4eff24317"></a>
## `PQcancelErrorMessage`

PQcancelErrorMessage

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cancelConn` | `const: @PGcancelConn` | Дескриптор отмены запроса PostgreSQL. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQcancelErrorMessage ( const PGcancelConn * cancelConn )
```

**Нативный результат:** `char *`.

**Форма вызова [`PQcancelErrorMessage`](../db.lm2#L24389):**

```lm2
db\sql\postgresql_libpq\PQcancelErrorMessage(input_cancelConn)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает сообщение об ошибке, сгенерированное последней операцией отмены соединения.

</details>

**Реализация C:** [fe-cancel.c:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-325)

Источник: [fe-cancel.c:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-318) · [libpq-fe.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-381) · [Адаптер LMX: db.lm2:24383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24383)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancelErrorMessage](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_3e0829bd7543e63f"></a>
## `PQcancelFinish`

PQcancelFinish

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cancelConn` | `@PGcancelConn` | Дескриптор отмены запроса PostgreSQL. † |

```c
extern void PQcancelFinish ( PGcancelConn * cancelConn )
```

**Нативный результат:** `void`.

**Форма вызова [`PQcancelFinish`](../db.lm2#L24110):**

```lm2
db\sql\postgresql_libpq\PQcancelFinish(input_cancelConn)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Закрывает и освобождает отмену соединения.

</details>

**Реализация C:** [fe-cancel.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-353)

Источник: [fe-cancel.c:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-347) · [libpq-fe.h:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-383) · [Адаптер LMX: db.lm2:24105](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24105)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancelFinish](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_8994332913ba2743"></a>
## `PQcancelPoll`

опросить неблокирующий запрос на отмену

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cancelConn` | `@PGcancelConn` | Дескриптор отмены запроса PostgreSQL. † |

**Тип результата LMX:** `PostgresPollingStatusType`.

```c
extern PostgresPollingStatusType PQcancelPoll ( PGcancelConn * cancelConn )
```

**Нативный результат:** `PostgresPollingStatusType`.

**Форма вызова [`PQcancelPoll`](../db.lm2#L24085):**

```lm2
db\sql\postgresql_libpq\PQcancelPoll(input_cancelConn)
```

<details>
<summary>Подробности из документации библиотеки</summary>

PQcancelPoll

Опрос отмены соединения. Подробности использования см. в PQconnectPoll.

</details>

**Реализация C:** [fe-cancel.c:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-226)

Источник: [fe-cancel.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-220) · [libpq-fe.h:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-377) · [Адаптер LMX: db.lm2:24079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24079) · [libpq-fe.h:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-378) · [Адаптер LMX: db.lm2:24079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24079)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancelPoll](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_607ebb38b6676160"></a>
## `PQcancelReset`

PQcancelReset

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cancelConn` | `@PGcancelConn` | Дескриптор отмены запроса PostgreSQL. † |

```c
extern void PQcancelReset ( PGcancelConn * cancelConn )
```

**Нативный результат:** `void`.

**Форма вызова [`PQcancelReset`](../db.lm2#L24116):**

```lm2
db\sql\postgresql_libpq\PQcancelReset(input_cancelConn)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Сбрасывает соединение отмены, чтобы его можно было повторно использовать для отправки нового запроса на отмену.

</details>

**Реализация C:** [fe-cancel.c:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-337)

Источник: [fe-cancel.c:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-330) · [libpq-fe.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-382) · [Адаптер LMX: db.lm2:24105](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24105)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancelReset](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_4968037a8dbc9cbd"></a>
## `PQcancelSocket`

PQcancelSocket

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cancelConn` | `const: @PGcancelConn` | Дескриптор отмены запроса PostgreSQL. † |

**Тип результата LMX:** `int`.

```c
extern int PQcancelSocket ( const PGcancelConn * cancelConn )
```

**Нативный результат:** `int`.

**Форма вызова [`PQcancelSocket`](../db.lm2#L24379):**

```lm2
db\sql\postgresql_libpq\PQcancelSocket(input_cancelConn)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Получите socket отмены соединения.

</details>

**Реализация C:** [fe-cancel.c:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-313)

Источник: [fe-cancel.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-307) · [libpq-fe.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-380) · [Адаптер LMX: db.lm2:24373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24373)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancelSocket](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_fa5e0b3a6fa019d3"></a>
## `PQcancelStart`

выдать запрос на отмену неблокирующим способом

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cancelConn` | `@PGcancelConn` | Дескриптор отмены запроса PostgreSQL. † |

**Тип результата LMX:** `int`.

```c
extern int PQcancelStart ( PGcancelConn * cancelConn )
```

**Нативный результат:** `int`.

**Форма вызова [`PQcancelStart`](../db.lm2#L24101):**

```lm2
db\sql\postgresql_libpq\PQcancelStart(input_cancelConn)
```

<details>
<summary>Подробности из документации библиотеки</summary>

PQcancelStart

Начинает отправку запроса на отмену в неблокирующем режиме. Возвращает 1 в случае успеха, 0 в противном случае.

</details>

**Реализация C:** [fe-cancel.c:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-204)

Источник: [fe-cancel.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-197) · [libpq-fe.h:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-371) · [Адаптер LMX: db.lm2:24089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24089) · [libpq-fe.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-372) · [Адаптер LMX: db.lm2:24089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24089)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancelStart](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_977960365a229020"></a>
## `PQcancelStatus`

PQcancelStatus

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cancelConn` | `const: @PGcancelConn` | Дескриптор отмены запроса PostgreSQL. † |

**Тип результата LMX:** `ConnStatusType`.

```c
extern ConnStatusType PQcancelStatus ( const PGcancelConn * cancelConn )
```

**Нативный результат:** `ConnStatusType`.

**Форма вызова [`PQcancelStatus`](../db.lm2#L24369):**

```lm2
db\sql\postgresql_libpq\PQcancelStatus(input_cancelConn)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Получите статус отмены соединения.

</details>

**Реализация C:** [fe-cancel.c:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-302)

Источник: [fe-cancel.c:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-296) · [libpq-fe.h:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-379) · [Адаптер LMX: db.lm2:24363](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24363)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcancelStatus](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_e10be9994d432cd9"></a>
## `PQchangePassword`

PQchangePassword — экспортированная процедура смены пароля.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `user` | `const: @char` | Имя роли или пользователя PostgreSQL для аутентификации либо обработки пароля. † |
| `passwd` | `const: @char` | Пароль для аутентификации или выработки ключа. † |

**Тип результата LMX:** `@PGresult`.

```c
extern PGresult * PQchangePassword ( PGconn * conn , const char * user , const char * passwd )
```

**Нативный результат:** `PGresult *`.

**Форма вызова [`PQchangePassword`](../db.lm2#L23128):**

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

**Реализация C:** [fe-auth.c:1533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=ru#line-1533)

Источник: [fe-auth.c:1507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=ru#line-1507) · [libpq-fe.h:812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-812) · [Адаптер LMX: db.lm2:23119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23119)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQchangePassword](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_90fbffab2fd99ea4"></a>
## `PQclear`

Удалить PGresult

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |

```c
extern void PQclear ( PGresult * res )
```

**Нативный результат:** `void`.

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

Передайте строку подключения к PostgreSQL в аргументах или переменных окружения PG*. По умолчанию выбрана база postgres. Лицензия примера — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

**Форма вызова [`PQclear`](../db.lm2#L24348):**

```lm2
db\sql\postgresql_libpq\PQclear(input_res)
```

<details>
<summary>Подробности из документации библиотеки</summary>

PQclear — освобождает memory, связанную с PGresult.

</details>

**Реализация C:** [fe-exec.c:727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-727)

Источник: [fe-exec.c:722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-722) · [libpq-fe.h:622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-622) · [Адаптер LMX: db.lm2:24343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24343) · [libpq-fe.h:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-623) · [Адаптер LMX: db.lm2:24343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24343) · [testlibpq.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq.c&lang=ru#line-56)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQclear](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_8dde6bdd53981b7c"></a>
## `PQclientEncoding`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `const: @PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQclientEncoding ( const PGconn * conn )
```

**Нативный результат:** `int`.

**Форма вызова [`PQclientEncoding`](../db.lm2#L24431):**

```lm2
db\sql\postgresql_libpq\PQclientEncoding(input_conn)
```

**Реализация C:** [fe-connect.c:7734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7734)

Источник: [libpq-fe.h:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-421) · [Адаптер LMX: db.lm2:24421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24421)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQclientEncoding](https://www.postgresql.org/docs/18/libpq-control.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a0999f2735e6cf5f"></a>
## `PQclosePortal`

PQclosePortal Закрыть ранее созданный портал.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `portal` | `const: @char` | Имя серверного портала, обозначающего выполнение запроса или курсор. † |

**Тип результата LMX:** `@PGresult`.

```c
extern PGresult * PQclosePortal ( PGconn * conn , const char * portal )
```

**Нативный результат:** `PGresult *`.

**Форма вызова [`PQclosePortal`](../db.lm2#L23003):**

```lm2
db\sql\postgresql_libpq\PQclosePortal(input_conn input_portal)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это то же самое, что и PQclosePrepared, но для порталов.  Обратите внимание, что на данный момент libpq на самом деле не предоставляет клиенту порталы; но это можно использовать с порталом, созданным командой SQL DECLARE CURSOR .

</details>

**Реализация C:** [fe-exec.c:2556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2556)

Источник: [fe-exec.c:2547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2547) · [libpq-fe.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-618) · [Адаптер LMX: db.lm2:22995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22995)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQclosePortal](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7fb238ddd3fa4ec1"></a>
## `PQclosePrepared`

Закрыть подготовленные заявления и порталы

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `stmt` | `const: @char` | Имя подготовленного оператора на сервере; пустое имя выбирает безымянный оператор. † |

**Тип результата LMX:** `@PGresult`.

```c
extern PGresult * PQclosePrepared ( PGconn * conn , const char * stmt )
```

**Нативный результат:** `PGresult *`.

**Форма вызова [`PQclosePrepared`](../db.lm2#L23069):**

```lm2
db\sql\postgresql_libpq\PQclosePrepared(input_conn input_stmt)
```

<details>
<summary>Подробности из документации библиотеки</summary>

PQclosePrepared Закрыть ранее подготовленный оператор.

Если запрос даже не был отправлен, верните NULL; conn->errorMessage установлено на соответствующее сообщение.
Если запрос был отправлен, возвращается новый PGresult (который может указывать либо на успех, либо на неудачу).  В случае успеха PGresult содержит статус PGRES_COMMAND_OK. Пользователь несет ответственность за освобождение PGresult с помощью PQclear() после завершения работы с ним.

</details>

**Реализация C:** [fe-exec.c:2538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2538)

Источник: [fe-exec.c:2526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2526) · [libpq-fe.h:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-616) · [Адаптер LMX: db.lm2:23061](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23061) · [libpq-fe.h:617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-617) · [Адаптер LMX: db.lm2:23061](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23061)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQclosePrepared](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_e34dd28f18bfbe2f"></a>
## `PQcmdStatus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQcmdStatus ( PGresult * res )
```

**Нативный результат:** `char *`.

**Форма вызова [`PQcmdStatus`](../db.lm2#L24332):**

```lm2
db\sql\postgresql_libpq\PQcmdStatus(input_res)
```

**Реализация C:** [fe-exec.c:3783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3783)

Источник: [libpq-fe.h:600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-600) · [Адаптер LMX: db.lm2:24327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24327)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcmdStatus](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-NONSELECT) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7847128c5218b21a"></a>
## `PQcmdTuples`

PQcmdTuples — если последней командой была INSERT/UPDATE/DELETE/MERGE/MOVE/FETCH/COPY, , верните string, содержащую количество вставленных/затронутых кортежей. Если нет, верните "".

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQcmdTuples ( PGresult * res )
```

**Нативный результат:** `char *`.

**Форма вызова [`PQcmdTuples`](../db.lm2#L24339):**

```lm2
db\sql\postgresql_libpq\PQcmdTuples(input_res)
```

<details>
<summary>Подробности из документации библиотеки</summary>

XXX: вероятно, это должно вернуть int.

</details>

**Реализация C:** [fe-exec.c:3853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3853)

Источник: [fe-exec.c:3844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3844) · [libpq-fe.h:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-603) · [Адаптер LMX: db.lm2:24327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24327)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcmdTuples](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-NONSELECT) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_9a1e18835fd02f0a"></a>
## `PQconndefaults`

получить информацию о вариантах подключения, известных PQconnectdb

### Аргументы

Без аргументов.

**Тип результата LMX:** `@PQconninfoOption`.

```c
extern PQconninfoOption * PQconndefaults ( void )
```

**Нативный результат:** `PQconninfoOption *`.

**Форма вызова [`PQconndefaults`](../db.lm2#L24019):**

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

**Реализация C:** [fe-connect.c:2193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-2193)

Источник: [fe-connect.c:2176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-2176) · [libpq-fe.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-345) · [Адаптер LMX: db.lm2:24013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24013) · [libpq-fe.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-346) · [Адаптер LMX: db.lm2:24013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24013)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconndefaults](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_40aedac9b316bbf2"></a>
## `PQconnectPoll`

---------------- PQconnectPoll

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `PostgresPollingStatusType`.

```c
extern PostgresPollingStatusType PQconnectPoll ( PGconn * conn )
```

**Нативный результат:** `PostgresPollingStatusType`.

**Форма вызова [`PQconnectPoll`](../db.lm2#L24127):**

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

**Реализация C:** [fe-connect.c:2908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-2908)

Источник: [fe-connect.c:2880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-2880) · [libpq-fe.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-328) · [Адаптер LMX: db.lm2:24121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24121)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconnectPoll](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_eef84ccdc21c5c80"></a>
## `PQconnectStart`

Асинхронный (неблокирующий)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conninfo` | `const: @char` | Спецификация соединения с параметрами подключения PostgreSQL или URI соединения. † |

**Тип результата LMX:** `@PGconn`.

```c
extern PGconn * PQconnectStart ( const char * conninfo )
```

**Нативный результат:** `PGconn *`.

**Форма вызова [`PQconnectStart`](../db.lm2#L22521):**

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

**Реализация C:** [fe-connect.c:948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-948)

Источник: [fe-connect.c:928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-928) · [libpq-fe.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-324) · [Адаптер LMX: db.lm2:22514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22514) · [libpq-fe.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-325) · [Адаптер LMX: db.lm2:22514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22514)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconnectStart](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_4b1e62b8ab47b6d0"></a>
## `PQconnectStartParams`

PQconnectStartParams

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `keywords` | `const_char_ptr_const_ptr` | Массив имён параметров подключения PostgreSQL с завершающим NULL. † |
| `values` | `const_char_ptr_const_ptr` | Значения параметров подключения, соответствующие массиву keywords. † |
| `expand_dbname` | `int` | Признак разрешения развёртывания первого значения dbname как строки или URI подключения. † |

**Тип результата LMX:** `@PGconn`.

```c
extern PGconn * PQconnectStartParams ( const char * const * keywords , const char * const * values , int expand_dbname )
```

**Нативный результат:** `PGconn *`.

**Форма вызова [`PQconnectStartParams`](../db.lm2#L22644):**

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

**Реализация C:** [fe-connect.c:867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-867)

Источник: [fe-connect.c:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-847) · [libpq-fe.h:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-326) · [Адаптер LMX: db.lm2:22635](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22635)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconnectStartParams](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_2ddfc3605fd1818d"></a>
## `PQconnectdb`

Синхронный (блокирующий)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conninfo` | `const: @char` | Спецификация соединения с параметрами подключения PostgreSQL или URI соединения. † |

**Тип результата LMX:** `@PGconn`.

```c
extern PGconn * PQconnectdb ( const char * conninfo )
```

**Нативный результат:** `PGconn *`.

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

**Форма вызова [`PQconnectdb`](../db.lm2#L22528):**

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

**Реализация C:** [fe-connect.c:820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-820)

Источник: [fe-connect.c:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-796) · [libpq-fe.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-330) · [Адаптер LMX: db.lm2:22514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22514) · [libpq-fe.h:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-331) · [Адаптер LMX: db.lm2:22514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22514) · [testlibpq.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq.c&lang=ru#line-41)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconnectdb](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_c898e74dc9435a92"></a>
## `PQconnectdbParams`

PQconnectdbParams

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `keywords` | `const_char_ptr_const_ptr` | Массив имён параметров подключения PostgreSQL с завершающим NULL. † |
| `values` | `const_char_ptr_const_ptr` | Значения параметров подключения, соответствующие массиву keywords. † |
| `expand_dbname` | `int` | Признак разрешения развёртывания первого значения dbname как строки или URI подключения. † |

**Тип результата LMX:** `@PGconn`.

```c
extern PGconn * PQconnectdbParams ( const char * const * keywords , const char * const * values , int expand_dbname )
```

**Нативный результат:** `PGconn *`.

**Форма вызова [`PQconnectdbParams`](../db.lm2#L22652):**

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

**Реализация C:** [fe-connect.c:765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-765)

Источник: [fe-connect.c:742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-742) · [libpq-fe.h:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-332) · [Адаптер LMX: db.lm2:22635](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22635)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconnectdbParams](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_c3a619e8250a7eeb"></a>
## `PQconnectionNeedsPassword`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `const: @PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQconnectionNeedsPassword ( const PGconn * conn )
```

**Нативный результат:** `int`.

**Форма вызова [`PQconnectionNeedsPassword`](../db.lm2#L24436):**

```lm2
db\sql\postgresql_libpq\PQconnectionNeedsPassword(input_conn)
```

**Реализация C:** [fe-connect.c:7697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7697)

Источник: [libpq-fe.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-418) · [Адаптер LMX: db.lm2:24421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24421)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconnectionNeedsPassword](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_3567d8859dfc4107"></a>
## `PQconnectionUsedGSSAPI`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `const: @PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQconnectionUsedGSSAPI ( const PGconn * conn )
```

**Нативный результат:** `int`.

**Форма вызова [`PQconnectionUsedGSSAPI`](../db.lm2#L24441):**

```lm2
db\sql\postgresql_libpq\PQconnectionUsedGSSAPI(input_conn)
```

**Реализация C:** [fe-connect.c:7723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7723)

Источник: [libpq-fe.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-420) · [Адаптер LMX: db.lm2:24421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24421)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconnectionUsedGSSAPI](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_fd90d2e5a36024f0"></a>
## `PQconnectionUsedPassword`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `const: @PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQconnectionUsedPassword ( const PGconn * conn )
```

**Нативный результат:** `int`.

**Форма вызова [`PQconnectionUsedPassword`](../db.lm2#L24446):**

```lm2
db\sql\postgresql_libpq\PQconnectionUsedPassword(input_conn)
```

**Реализация C:** [fe-connect.c:7712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7712)

Источник: [libpq-fe.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-419) · [Адаптер LMX: db.lm2:24421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24421)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconnectionUsedPassword](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_6cf3398d17f83664"></a>
## `PQconninfo`

вернуть параметры подключения, используемые при реальном соединении

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `@PQconninfoOption`.

```c
extern PQconninfoOption * PQconninfo ( PGconn * conn )
```

**Нативный результат:** `PQconninfoOption *`.

**Форма вызова [`PQconninfo`](../db.lm2#L24301):**

```lm2
db\sql\postgresql_libpq\PQconninfo(input_conn)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Вернуть параметры подключения, используемые для подключения

</details>

**Реализация C:** [fe-connect.c:7421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7421)

Источник: [fe-connect.c:7417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7417) · [libpq-fe.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-351) · [Адаптер LMX: db.lm2:24295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24295) · [libpq-fe.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-352) · [Адаптер LMX: db.lm2:24295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24295)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconninfo](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_52121c86e83cf04b"></a>
## `PQconninfoFree`

освободить structure данных, возвращаемую PQconndefaults() или PQconninfoParse()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `connOptions` | `@PQconninfoOption` | Освобождаемый массив разобранных параметров подключения. † |

```c
extern void PQconninfoFree ( PQconninfoOption * connOptions )
```

**Нативный результат:** `void`.

**Форма вызова [`PQconninfoFree`](../db.lm2#L24358):**

```lm2
db\sql\postgresql_libpq\PQconninfoFree(input_connOptions)
```

**Реализация C:** [fe-connect.c:7465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7465)

Источник: [libpq-fe.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-354) · [Адаптер LMX: db.lm2:24353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24353) · [libpq-fe.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-355) · [Адаптер LMX: db.lm2:24353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24353)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconninfoFree](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_40dd27759e00f603"></a>
## `PQconninfoParse`

проанализировать параметры подключения так же, как PQconnectdb

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conninfo` | `const: @char` | Спецификация соединения с параметрами подключения PostgreSQL или URI соединения. † |
| `errmsg` | `@@char` | Принимает выделенный диагностический текст при ошибке разбора строки подключения. † |

**Тип результата LMX:** `@PQconninfoOption`.

```c
extern PQconninfoOption * PQconninfoParse ( const char * conninfo , char * * errmsg )
```

**Нативный результат:** `PQconninfoOption *`.

**Форма вызова [`PQconninfoParse`](../db.lm2#L22693):**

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

**Реализация C:** [fe-connect.c:6181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-6181)

Источник: [fe-connect.c:6165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-6165) · [libpq-fe.h:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-348) · [Адаптер LMX: db.lm2:22684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22684) · [libpq-fe.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-349) · [Адаптер LMX: db.lm2:22684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22684)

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

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_libpq_conninfo.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_libpq_conninfo.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_821206aeb06f01c3"></a>
## `PQconsumeInput`

Потребляйте все доступные входные данные из серверной части. 0 возврат: какая-то проблема. 1 возврат: нет проблем.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQconsumeInput ( PGconn * conn )
```

**Нативный результат:** `int`.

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

**Форма вызова [`PQconsumeInput`](../db.lm2#L24152):**

```lm2
db\sql\postgresql_libpq\PQconsumeInput(input_conn)
```

**Реализация C:** [fe-exec.c:2001](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2001)

Источник: [fe-exec.c:1995](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1995) · [libpq-fe.h:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-534) · [Адаптер LMX: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24146) · [testlibpq2.c:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq2.c&lang=ru#line-132)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQconsumeInput](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_22661bdf1b8e0445"></a>
## `PQcopyResult`

PQcopyResult

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `flags` | `int` | Битовая маска выбора копируемого содержимого результата либо деталей трассировки протокола согласно этой операции. † |

**Тип результата LMX:** `@PGresult`.

```c
extern PGresult * PQcopyResult ( const PGresult * src , int flags )
```

**Нативный результат:** `PGresult *`.

**Форма вызова [`PQcopyResult`](../db.lm2#L23893):**

```lm2
db\sql\postgresql_libpq\PQcopyResult(input_src input_flags)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает глубокую копию предоставленного 'src' PGresult, которая не может быть NULL.
argument 'flags' определяет, какие части результата будут скопированы, а какие нет.  Созданному результату всегда присваивается статус PGRES_TUPLES_OK.  Сообщение об ошибке исходного результата не копируется, хотя cmdStatus копируется.

Чтобы установить пользовательские атрибуты, используйте PQsetResultAttrs.  Эта function требует, чтобы в результате не было атрибутов, поэтому для ее использования
с этой function нельзя использовать опции PG_COPYRES_ATTRS или PG_COPYRES_TUPLES.

Опции:
PG_COPYRES_ATTRS — скопировать атрибуты исходного результата.

PG_COPYRES_TUPLES — скопировать кортежи исходного результата.  Это подразумевает копирование атрибутов и понимание того, насколько атрибуты нужны кортежам.

PG_COPYRES_EVENTS — скопировать события исходного результата.

PG_COPYRES_NOTICEHOOKS — скопируйте перехватчики уведомлений исходного результата.

</details>

**Реализация C:** [fe-exec.c:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-319)

Источник: [fe-exec.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-294) · [libpq-fe.h:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-637) · [Адаптер LMX: db.lm2:23884](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23884)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQcopyResult](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_800110ccae66107f"></a>
## `PQdb`

function доступа для object PGconn

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `const: @PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQdb ( const PGconn * conn )
```

**Нативный результат:** `char *`.

**Форма вызова [`PQdb`](../db.lm2#L24485):**

```lm2
db\sql\postgresql_libpq\PQdb(input_conn)
```

<details>
<summary>Подробности из документации библиотеки</summary>

=========== function доступа для PGconn =========

</details>

**Реализация C:** [fe-connect.c:7478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7478)

Источник: [fe-connect.c:7476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7476) · [libpq-fe.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-398) · [Адаптер LMX: db.lm2:24479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24479) · [libpq-fe.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-399) · [Адаптер LMX: db.lm2:24479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24479)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQdb](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_fa7bfa6a51611c31"></a>
## `PQdefaultAuthDataHook`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `PGauthData` | Вид запроса данных аутентификации, определяющий интерпретацию data. † |
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `data` | `@` | Структура данных конкретного запроса аутентификации, интерпретируемая согласно type. † |

**Тип результата LMX:** `int`.

```c
extern int PQdefaultAuthDataHook ( PGauthData type , PGconn * conn , void * data )
```

**Нативный результат:** `int`.

**Форма вызова [`PQdefaultAuthDataHook`](../db.lm2#L22617):**

```lm2
db\sql\postgresql_libpq\PQdefaultAuthDataHook(input_type input_conn input_data)
```

**Реализация C:** [fe-auth.c:1603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=ru#line-1603)

Источник: [libpq-fe.h:817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-817) · [Адаптер LMX: db.lm2:22608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22608)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1848d80ca12651af"></a>
## `PQdefaultSSLKeyPassHook_OpenSSL`

Это обработчик по умолчанию, возвращающий пароль сертификата клиента из conn->sslpassword. Приложения могут установить его явно, если они хотят запретить openssl когда-либо запрашивать стандартный ввод.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@char` | Место записи пароля расшифрования закрытого ключа клиента TLS. † |
| `size` | `int` | Вместимость выходного буфера пароля в байтах. † |
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQdefaultSSLKeyPassHook_OpenSSL ( char * buf , int size , PGconn * conn )
```

**Нативный результат:** `int`.

**Форма вызова [`PQdefaultSSLKeyPassHook_OpenSSL`](../db.lm2#L23733):**

```lm2
db\sql\postgresql_libpq\PQdefaultSSLKeyPassHook_OpenSSL(input_buf input_size input_conn)
```

**Реализация C — варианты исходников:** [fe-secure-openssl.c:1936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=ru#line-1936) · [fe-secure.c:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-497)

Источник: [fe-secure-openssl.c:1930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=ru#line-1930) · [libpq-fe.h:831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-831) · [Адаптер LMX: db.lm2:23722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23722)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_32b4f45076d1bcd4"></a>
## `PQdescribePortal`

PQdescribePortal Получить информацию о ранее созданном портале.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `portal` | `const: @char` | Имя серверного портала, обозначающего выполнение запроса или курсор. † |

**Тип результата LMX:** `@PGresult`.

```c
extern PGresult * PQdescribePortal ( PGconn * conn , const char * portal )
```

**Нативный результат:** `PGresult *`.

**Форма вызова [`PQdescribePortal`](../db.lm2#L23010):**

```lm2
db\sql\postgresql_libpq\PQdescribePortal(input_conn input_portal)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это очень похоже на PQdescribePrepared, за исключением того, что информация о parameter не возвращается.  Обратите внимание, что на данный момент libpq на самом деле не предоставляет клиенту порталы; но это можно использовать с порталом, созданным командой SQL
DECLARE CURSOR .

</details>

**Реализация C:** [fe-exec.c:2491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2491)

Источник: [fe-exec.c:2481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2481) · [libpq-fe.h:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-612) · [Адаптер LMX: db.lm2:22995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22995)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQdescribePortal](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_3017c31eab3c2758"></a>
## `PQdescribePrepared`

Описать подготовленные заявления и порталы

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `stmt` | `const: @char` | Имя подготовленного оператора на сервере; пустое имя выбирает безымянный оператор. † |

**Тип результата LMX:** `@PGresult`.

```c
extern PGresult * PQdescribePrepared ( PGconn * conn , const char * stmt )
```

**Нативный результат:** `PGresult *`.

**Форма вызова [`PQdescribePrepared`](../db.lm2#L23076):**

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

**Реализация C:** [fe-exec.c:2472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2472)

Источник: [fe-exec.c:2458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2458) · [libpq-fe.h:610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-610) · [Адаптер LMX: db.lm2:23061](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23061) · [libpq-fe.h:611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-611) · [Адаптер LMX: db.lm2:23061](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23061)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQdescribePrepared](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_edd8067cef09edd5"></a>
## `PQdisplayTuples`

очень старые процедуры печати

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `const: @PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `fp` | `@FILE` | Куда направлять вывод. |
| `fillAlign` | `int` | Дополнять поля пробелами. |
| `fieldSep` | `const: @char` | Разделитель полей. |
| `printHeader` | `int` | Выводить ли headers. |
| `quiet` | `int` | Признак подавления заключительного сообщения о числе строк запроса старым средством печати таблиц. † |

```c
extern void PQdisplayTuples ( const PGresult * res , FILE * fp , int fillAlign , const char * fieldSep , int printHeader , int quiet )
```

**Нативный результат:** `void`.

**Форма вызова [`PQdisplayTuples`](../db.lm2#L23947):**

```lm2
db\sql\postgresql_libpq\PQdisplayTuples(input_res input_fp input_fillAlign input_fieldSep input_printHeader input_quiet)
```

**Реализация C:** [fe-print.c:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=ru#line-605)

Источник: [libpq-fe.h:668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-668) · [Адаптер LMX: db.lm2:23933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23933) · [libpq-fe.h:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-671) · [Адаптер LMX: db.lm2:23933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23933) · [fe-print.c:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=ru#line-608) · [fe-print.c:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=ru#line-607) · [fe-print.c:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=ru#line-606) · [fe-print.c:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=ru#line-609)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_05556c4ba271a7d9"></a>
## `PQdsplen`

Определить длину отображения многобайтовой кодировки char в *s

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Начало закодированного символа, длина в байтах или ширина отображения которого запрашивается. † |
| `encoding` | `int` | Идентификатор кодировки PostgreSQL для трактовки текста. † |

**Тип результата LMX:** `int`.

```c
extern int PQdsplen ( const char * s , int encoding )
```

**Нативный результат:** `int`.

**Форма вызова [`PQdsplen`](../db.lm2#L22665):**

```lm2
db\sql\postgresql_libpq\PQdsplen(input_s input_encoding)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает отображаемую длину символа, начинающегося с s, используя указанную кодировку.

</details>

**Реализация C:** [fe-misc.c:1420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-1420)

Источник: [fe-misc.c:1415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-1415) · [libpq-fe.h:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-724) · [Адаптер LMX: db.lm2:22657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22657) · [libpq-fe.h:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-725) · [Адаптер LMX: db.lm2:22657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22657)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_5023225378f32410"></a>
## `PQencryptPassword`

PQencryptPassword — экспортированная процедура шифрования пароля с помощью MD5.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `passwd` | `const: @char` | Пароль для аутентификации или выработки ключа. † |
| `user` | `const: @char` | Имя роли или пользователя PostgreSQL для аутентификации либо обработки пароля. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQencryptPassword ( const char * passwd , const char * user )
```

**Нативный результат:** `char *`.

**Форма вызова [`PQencryptPassword`](../db.lm2#L22549):**

```lm2
db\sql\postgresql_libpq\PQencryptPassword(input_passwd input_user)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function эквивалентна вызову PQencryptPasswordConn с "md5" в качестве method шифрования, за исключением того, что для этого не требуется object соединения.  Эта function устарела, вместо нее используйте PQencryptPasswordConn.

</details>

**Реализация C:** [fe-auth.c:1365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=ru#line-1365)

Источник: [fe-auth.c:1356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=ru#line-1356) · [libpq-fe.h:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-810) · [Адаптер LMX: db.lm2:22542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22542)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQencryptPassword](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1d7460c4d5ff70c6"></a>
## `PQencryptPasswordConn`

PQencryptPasswordConn — экспортированная процедура шифрования пароля.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `passwd` | `const: @char` | Пароль для аутентификации или выработки ключа. † |
| `user` | `const: @char` | Имя роли или пользователя PostgreSQL для аутентификации либо обработки пароля. † |
| `algorithm` | `const: @char` | Запрошенный алгоритм шифрования пароля роли PostgreSQL. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQencryptPasswordConn ( PGconn * conn , const char * passwd , const char * user , const char * algorithm )
```

**Нативный результат:** `char *`.

**Форма вызова [`PQencryptPasswordConn`](../db.lm2#L23143):**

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

**Реализация C:** [fe-auth.c:1408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=ru#line-1408)

Источник: [fe-auth.c:1383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=ru#line-1383) · [libpq-fe.h:811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-811) · [Адаптер LMX: db.lm2:23133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23133)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQencryptPasswordConn](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a9b3bd3df47a365c"></a>
## `PQendcopy`

PQendcopy После завершения части передачи данных при копировании приложение должно вызвать эту процедуру, чтобы завершить командный протокол.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQendcopy ( PGconn * conn )
```

**Результат:** 0 в случае успеха 1 в случае неудачи

**Форма вызова [`PQendcopy`](../db.lm2#L24160):**

```lm2
db\sql\postgresql_libpq\PQendcopy(input_conn)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это устарело; проще использовать PQgetResult для получения статуса передачи.

</details>

**Реализация C:** [fe-exec.c:2966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2966)

Источник: [fe-exec.c:2953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2953) · [libpq-fe.h:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-556) · [Адаптер LMX: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24146)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQendcopy](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-DEPRECATED) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_ffdc75db7ebfe1a4"></a>
## `PQenterPipelineMode`

Подпрограммы для управления режимом конвейера

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQenterPipelineMode ( PGconn * conn )
```

**Нативный результат:** `int`.

**Форма вызова [`PQenterPipelineMode`](../db.lm2#L24166):**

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

**Реализация C:** [fe-exec.c:3073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3073)

Источник: [fe-exec.c:3053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3053) · [libpq-fe.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-536) · [Адаптер LMX: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24146) · [libpq-fe.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-537) · [Адаптер LMX: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24146)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQenterPipelineMode](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_420d04f9146dce18"></a>
## `PQenv2encoding`

Получить идентификатор кодировки из переменной среды PGCLIENTENCODING.

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
extern int PQenv2encoding ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`PQenv2encoding`](../db.lm2#L23989):**

```lm2
db\sql\postgresql_libpq\PQenv2encoding()
```

<details>
<summary>Подробности из документации библиотеки</summary>

Получите идентификатор кодировки из переменной среды PGCLIENTENCODING.

</details>

**Реализация C:** [fe-misc.c:1429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-1429)

Источник: [fe-misc.c:1425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-1425) · [libpq-fe.h:727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-727) · [Адаптер LMX: db.lm2:23983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23983) · [libpq-fe.h:728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-728) · [Адаптер LMX: db.lm2:23983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23983)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_54127c46fd5b2190"></a>
## `PQerrorMessage`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `const: @PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQerrorMessage ( const PGconn * conn )
```

**Нативный результат:** `char *`.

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

**Форма вызова [`PQerrorMessage`](../db.lm2#L24490):**

```lm2
db\sql\postgresql_libpq\PQerrorMessage(input_conn)
```

**Реализация C:** [fe-connect.c:7644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7644)

Источник: [libpq-fe.h:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-414) · [Адаптер LMX: db.lm2:24479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24479) · [testlibpq.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq.c&lang=ru#line-46)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQerrorMessage](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_4801a5bb6dee5f76"></a>
## `PQescapeBytea`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `from` | `const: @uchar` | Исходный текст или двоичное содержимое bytea для экранирования в SQL-представление. † |
| `from_length` | `size_t` | Длина или размер данных, на которые ссылается `from`. † |
| `to_length` | `@size_t` | Принимает длину экранированного представления bytea, включая завершающий ноль. † |

**Тип результата LMX:** `@uchar`.

```c
extern unsigned char * PQescapeBytea ( const unsigned char * from , size_t from_length , size_t * to_length )
```

**Нативный результат:** `unsigned char *`.

**Форма вызова [`PQescapeBytea`](../db.lm2#L22722):**

```lm2
db\sql\postgresql_libpq\PQescapeBytea(input_from input_from_length input_to_length)
```

**Реализация C:** [fe-exec.c:4606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4606)

Источник: [libpq-fe.h:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-657) · [Адаптер LMX: db.lm2:22713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22713)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQescapeBytea](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_2dcf6f0593c42d6d"></a>
## `PQescapeByteaConn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `from` | `const: @uchar` | Исходный текст или двоичное содержимое bytea для экранирования в SQL-представление. † |
| `from_length` | `size_t` | Длина или размер данных, на которые ссылается `from`. † |
| `to_length` | `@size_t` | Принимает длину экранированного представления bytea, включая завершающий ноль. † |

**Тип результата LMX:** `@uchar`.

```c
extern unsigned char * PQescapeByteaConn ( PGconn * conn , const unsigned char * from , size_t from_length , size_t * to_length )
```

**Нативный результат:** `unsigned char *`.

**Форма вызова [`PQescapeByteaConn`](../db.lm2#L23343):**

```lm2
db\sql\postgresql_libpq\PQescapeByteaConn(input_conn input_from input_from_length input_to_length)
```

**Реализация C:** [fe-exec.c:4590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4590)

Источник: [libpq-fe.h:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-649) · [Адаптер LMX: db.lm2:23332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23332)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQescapeByteaConn](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_fb072368b8ed0801"></a>
## `PQescapeIdentifier`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `len` | `size_t` | Длина исходного текста или двоичного значения для экранирования в байтах. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQescapeIdentifier ( PGconn * conn , const char * str , size_t len )
```

**Нативный результат:** `char *`.

**Форма вызова [`PQescapeIdentifier`](../db.lm2#L23320):**

```lm2
db\sql\postgresql_libpq\PQescapeIdentifier(input_conn input_str input_len)
```

**Реализация C:** [fe-exec.c:4419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4419)

Источник: [libpq-fe.h:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-648) · [Адаптер LMX: db.lm2:23311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23311)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQescapeIdentifier](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_755f7e79098d9688"></a>
## `PQescapeLiteral`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `len` | `size_t` | Длина исходного текста или двоичного значения для экранирования в байтах. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQescapeLiteral ( PGconn * conn , const char * str , size_t len )
```

**Нативный результат:** `char *`.

**Форма вызова [`PQescapeLiteral`](../db.lm2#L23327):**

```lm2
db\sql\postgresql_libpq\PQescapeLiteral(input_conn input_str input_len)
```

**Реализация C:** [fe-exec.c:4413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4413)

Источник: [libpq-fe.h:647](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-647) · [Адаптер LMX: db.lm2:23311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23311)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQescapeLiteral](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_cb809d9831100d05"></a>
## `PQescapeString`

Эти формы устарели!

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `to` | `@char` | Целевой буфер для SQL-экранированного текста. † |
| `from` | `const: @char` | Исходный текст или двоичное содержимое bytea для экранирования в SQL-представление. † |
| `length` | `size_t` | Длина исходного текста или двоичного значения для экранирования в байтах. † |

**Тип результата LMX:** `size_t`.

```c
extern size_t PQescapeString ( char * to , const char * from , size_t length )
```

**Нативный результат:** `size_t`.

**Форма вызова [`PQescapeString`](../db.lm2#L23717):**

```lm2
db\sql\postgresql_libpq\PQescapeString(input_to input_from input_length)
```

**Реализация C:** [fe-exec.c:4230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4230)

Источник: [libpq-fe.h:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-655) · [Адаптер LMX: db.lm2:23707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23707) · [libpq-fe.h:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-656) · [Адаптер LMX: db.lm2:23707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23707)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQescapeString](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7a104d6b4d9c65ba"></a>
## `PQescapeStringConn`

Заключение string в кавычки перед включением в запросы.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `to` | `@char` | Целевой буфер для SQL-экранированного текста. † |
| `from` | `const: @char` | Исходный текст или двоичное содержимое bytea для экранирования в SQL-представление. † |
| `length` | `size_t` | Длина исходного текста или двоичного значения для экранирования в байтах. † |
| `error` | `@int` | Принимает признак некорректного ввода для кодировки соединения при экранировании. † |

**Тип результата LMX:** `size_t`.

```c
extern size_t PQescapeStringConn ( PGconn * conn , char * to , const char * from , size_t length , int * error )
```

**Нативный результат:** `size_t`.

**Форма вызова [`PQescapeStringConn`](../db.lm2#L23586):**

```lm2
db\sql\postgresql_libpq\PQescapeStringConn(input_conn input_to input_from input_length input_error)
```

**Реализация C:** [fe-exec.c:4208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4208)

Источник: [libpq-fe.h:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-643) · [Адаптер LMX: db.lm2:23572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23572) · [libpq-fe.h:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-644) · [Адаптер LMX: db.lm2:23572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23572)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQescapeStringConn](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_d8646e2ff435cf8c"></a>
## `PQexec`

Простой синхронный запрос

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `query` | `const: @char` | Текст SQL-команды, передаваемый PostgreSQL для подготовки или выполнения. † |

**Тип результата LMX:** `@PGresult`.

```c
extern PGresult * PQexec ( PGconn * conn , const char * query )
```

**Нативный результат:** `PGresult *`.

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

**Форма вызова [`PQexec`](../db.lm2#L23036):**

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

**Реализация C:** [fe-exec.c:2279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2279)

Источник: [fe-exec.c:2267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2267) · [libpq-fe.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-485) · [Адаптер LMX: db.lm2:23028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23028) · [libpq-fe.h:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-486) · [Адаптер LMX: db.lm2:23028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23028) · [testlibpq.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq.c&lang=ru#line-51)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQexec](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7cca44c86807a073"></a>
## `PQexecParams`

PQexecParams Как и PQexec, но использует расширенный протокол запросов, чтобы мы могли передавать parameter.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `command` | `const: @char` | Текст SQL-команды, передаваемый PostgreSQL для подготовки или выполнения. † |
| `nParams` | `int` | Число SQL-параметров, описанных сопровождающими массивами параметров. † |
| `paramTypes` | `const: @Oid` | Массив OID типов PostgreSQL для SQL-параметров; неуказанный тип определяется сервером. † |
| `paramValues` | `const_char_ptr_const_ptr` | Массив адресов значений параметров; элемент NULL означает SQL NULL, остальные значения имеют соответствующий текстовый или двоичный формат. † |
| `paramLengths` | `const: @int` | Длины двоичных значений SQL-параметров в байтах; текстовые параметры используют строки с завершающим нулём. † |
| `paramFormats` | `const: @int` | Коды формата каждого параметра: 0 — текстовый, 1 — двоичный. † |
| `resultFormat` | `int` | Запрошенный формат полей результата: 0 — текстовый, 1 — двоичный. † |

**Тип результата LMX:** `@PGresult`.

```c
extern PGresult * PQexecParams ( PGconn * conn , const char * command , int nParams , const Oid * paramTypes , const char * const * paramValues , const int * paramLengths , const int * paramFormats , int resultFormat )
```

**Нативный результат:** `PGresult *`.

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

**Форма вызова [`PQexecParams`](../db.lm2#L23306):**

```lm2
db\sql\postgresql_libpq\PQexecParams(input_conn input_command input_nParams input_paramTypes input_paramValues input_paramLengths input_paramFormats input_resultFormat)
```

**Реализация C:** [fe-exec.c:2293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2293)

Источник: [fe-exec.c:2288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2288) · [libpq-fe.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-487) · [Адаптер LMX: db.lm2:23284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23284) · [testlibpq3.c:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq3.c&lang=ru#line-169)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQexecParams](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_bb1789318fb9f97d"></a>
## `PQexecPrepared`

PQexecPrepared Как и PQexec, но выполняет заранее подготовленный оператор, используя расширенный протокол запросов, чтобы мы могли передавать parameter.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `stmtName` | `const: @char` | Имя подготовленного оператора на сервере; пустое имя выбирает безымянный оператор. † |
| `nParams` | `int` | Число SQL-параметров, описанных сопровождающими массивами параметров. † |
| `paramValues` | `const_char_ptr_const_ptr` | Массив адресов значений параметров; элемент NULL означает SQL NULL, остальные значения имеют соответствующий текстовый или двоичный формат. † |
| `paramLengths` | `const: @int` | Длины двоичных значений SQL-параметров в байтах; текстовые параметры используют строки с завершающим нулём. † |
| `paramFormats` | `const: @int` | Коды формата каждого параметра: 0 — текстовый, 1 — двоичный. † |
| `resultFormat` | `int` | Запрошенный формат полей результата: 0 — текстовый, 1 — двоичный. † |

**Тип результата LMX:** `@PGresult`.

```c
extern PGresult * PQexecPrepared ( PGconn * conn , const char * stmtName , int nParams , const char * const * paramValues , const int * paramLengths , const int * paramFormats , int resultFormat )
```

**Нативный результат:** `PGresult *`.

**Форма вызова [`PQexecPrepared`](../db.lm2#L23253):**

```lm2
db\sql\postgresql_libpq\PQexecPrepared(input_conn input_stmtName input_nParams input_paramValues input_paramLengths input_paramFormats input_resultFormat)
```

**Реализация C:** [fe-exec.c:2340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2340)

Источник: [fe-exec.c:2334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2334) · [libpq-fe.h:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-498) · [Адаптер LMX: db.lm2:23233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23233)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQexecPrepared](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_70379624e079ade6"></a>
## `PQexitPipelineMode`

PQexitPipelineMode Завершить режим конвейера и вернуться в обычный командный режим.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQexitPipelineMode ( PGconn * conn )
```

**Нативный результат:** `int`.

**Форма вызова [`PQexitPipelineMode`](../db.lm2#L24172):**

```lm2
db\sql\postgresql_libpq\PQexitPipelineMode(input_conn)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает 1 в случае успеха (режим конвейера успешно завершен или не в режиме конвейера).

Возвращает 0, если он находится в конвейерном режиме и его еще нельзя завершить.  Будет установлено сообщение об ошибке.

</details>

**Реализация C:** [fe-exec.c:3104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3104)

Источник: [fe-exec.c:3093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3093) · [libpq-fe.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-538) · [Адаптер LMX: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24146)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQexitPipelineMode](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a917453df7ad9830"></a>
## `PQfformat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `const: @PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `field_num` | `int` | Индекс столбца результата запроса, начиная с нуля. † |

**Тип результата LMX:** `int`.

```c
extern int PQfformat ( const PGresult * res , int field_num )
```

**Нативный результат:** `int`.

**Форма вызова [`PQfformat`](../db.lm2#L23827):**

```lm2
db\sql\postgresql_libpq\PQfformat(input_res input_field_num)
```

**Реализация C:** [fe-exec.c:3739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3739)

Источник: [libpq-fe.h:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-596) · [Адаптер LMX: db.lm2:23820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23820)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfformat](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_135fd64ce24116bc"></a>
## `PQfinish`

закройте текущее соединение и освободите structure данных PGconn

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

```c
extern void PQfinish ( PGconn * conn )
```

**Нативный результат:** `void`.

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

**Форма вызова [`PQfinish`](../db.lm2#L24310):**

```lm2
db\sql\postgresql_libpq\PQfinish(input_conn)
```

<details>
<summary>Подробности из документации библиотеки</summary>

PQfinish: правильно закройте соединение с серверной частью. Также освобождается structure данных PGconn, поэтому ее нельзя использовать повторно после этого.

</details>

**Реализация C:** [fe-connect.c:5307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-5307)

Источник: [fe-connect.c:5302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-5302) · [libpq-fe.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-342) · [Адаптер LMX: db.lm2:24305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24305) · [libpq-fe.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-343) · [Адаптер LMX: db.lm2:24305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24305) · [testlibpq.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq.c&lang=ru#line-16)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfinish](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_52ce87fc84ba364c"></a>
## `PQfireResultCreateEvents`

Вызывает события RESULTCREATE для созданного приложением PGresult.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `res` | `@PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |

**Тип результата LMX:** `int`.

```c
extern int PQfireResultCreateEvents ( PGconn * conn , PGresult * res )
```

**Нативный результат:** `int`.

**Форма вызова [`PQfireResultCreateEvents`](../db.lm2#L23567):**

```lm2
db\sql\postgresql_libpq\PQfireResultCreateEvents(input_conn input_res)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Вызов событий RESULTCREATE для созданного приложением PGresult.

argument conn может быть NULL, если процедуры обработки событий не будут его использовать.

</details>

**Реализация C:** [libpq-events.c:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=ru#line-185)

Источник: [libpq-events.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=ru#line-179) · [libpq-events.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.h&lang=ru#line-87) · [Адаптер LMX: db.lm2:23559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23559) · [libpq-events.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.h&lang=ru#line-88) · [Адаптер LMX: db.lm2:23559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23559)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfireResultCreateEvents](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_ce7407ccb78bc59e"></a>
## `PQflush`

Принудительно записать buffer записи (или хотя бы попробовать)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQflush ( PGconn * conn )
```

**Нативный результат:** `int`.

**Форма вызова [`PQflush`](../db.lm2#L24178):**

```lm2
db\sql\postgresql_libpq\PQflush(input_conn)
```

<details>
<summary>Подробности из документации библиотеки</summary>

попробуйте принудительно удалить данные, это действительно полезно только для неблокирующих пользователей

</details>

**Реализация C:** [fe-exec.c:4031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4031)

Источник: [fe-exec.c:4029](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4029) · [libpq-fe.h:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-566) · [Адаптер LMX: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24146) · [libpq-fe.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-567) · [Адаптер LMX: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24146)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQflush](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_10e0f223877bcad8"></a>
## `PQfmod`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `const: @PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `field_num` | `int` | Индекс столбца результата запроса, начиная с нуля. † |

**Тип результата LMX:** `int`.

```c
extern int PQfmod ( const PGresult * res , int field_num )
```

**Нативный результат:** `int`.

**Форма вызова [`PQfmod`](../db.lm2#L23833):**

```lm2
db\sql\postgresql_libpq\PQfmod(input_res input_field_num)
```

**Реализация C:** [fe-exec.c:3772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3772)

Источник: [libpq-fe.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-599) · [Адаптер LMX: db.lm2:23820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23820)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfmod](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1ed84f44e7849762"></a>
## `PQfn`

Интерфейс "Fast path" --- не рекомендуется для использования в приложениях.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с backend. |
| `fnid` | `int` | OID вызываемой function. |
| `result_buf` | `@int` | Pointer на result buffer. |
| `result_len` | `@int` | Сюда записывается фактическая length результата. |
| `result_is_int` | `int` | Если result — integer, должно быть 1; иначе — 0. |
| `args` | `const: @PQArgBlock` | Pointer на array arguments function; каждый содержит length, признак integer и value/pointer. |
| `nargs` | `int` | Число arguments в array args. |

**Тип результата LMX:** `@PGresult`.

```c
extern PGresult * PQfn ( PGconn * conn , int fnid , int * result_buf , int * result_len , int result_is_int , const PQArgBlock * args , int nargs )
```

**Нативный результат:** `PGresult *`.

**Форма вызова [`PQfn`](../db.lm2#L23527):**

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

**Реализация C:** [fe-exec.c:2997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2997)

Источник: [fe-exec.c:2975](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2975) · [libpq-fe.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-569) · [Адаптер LMX: db.lm2:23509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23509) · [libpq-fe.h:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-573) · [Адаптер LMX: db.lm2:23509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23509) · [fe-exec.c:2984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2984) · [fe-exec.c:2978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2978) · [fe-exec.c:2979](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2979) · [fe-exec.c:2986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2986) · [fe-exec.c:2980](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2980) · [fe-exec.c:2982](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2982) · [fe-exec.c:2981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2981)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfn](https://www.postgresql.org/docs/18/libpq-fastpath.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_19121871f8b2c522"></a>
## `PQfname`

возвращает NULL, если field_num недействителен.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `const: @PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `field_num` | `int` | Индекс столбца результата запроса, начиная с нуля. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQfname ( const PGresult * res , int field_num )
```

**Нативный результат:** `char *`.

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

Передайте строку подключения к PostgreSQL в аргументах или переменных окружения PG*. По умолчанию выбрана база postgres. Лицензия примера — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

**Форма вызова [`PQfname`](../db.lm2#L23857):**

```lm2
db\sql\postgresql_libpq\PQfname(input_res input_field_num)
```

**Реализация C:** [fe-exec.c:3598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3598)

Источник: [fe-exec.c:3594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3594) · [libpq-fe.h:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-592) · [Адаптер LMX: db.lm2:23849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23849) · [testlibpq.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq.c&lang=ru#line-106)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfname](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_4678cef32a8d0a90"></a>
## `PQfnumber`

PQfnumber: найти номер столбца по имени столбца

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `const: @PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `field_name` | `const: @char` | Имя столбца результата, индекс которого запрашивается. † |

**Тип результата LMX:** `int`.

```c
extern int PQfnumber ( const PGresult * res , const char * field_name )
```

**Нативный результат:** `int`.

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

Сначала выполните `testlibpq3.sql` в отдельной базе PostgreSQL для примеров. Лицензия примера — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

**Форма вызова [`PQfnumber`](../db.lm2#L23798):**

```lm2
db\sql\postgresql_libpq\PQfnumber(input_res input_field_name)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Имя столбца анализируется так же, как если бы оно было в инструкции SQL, включая свертывание регистра и обработку кавычек double.  Но обратите внимание на возможную ошибку:
уменьшение регистра во внешнем интерфейсе может соответствовать другим правилам локали, чем уменьшение регистра во внутреннем интерфейсе...

Возвращает -1, если совпадений нет.  В нынешнем бэкэнде также возможно иметь несколько совпадений, и в этом случае будет найдено первое из них.

</details>

**Реализация C:** [fe-exec.c:3620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3620)

Источник: [fe-exec.c:3608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3608) · [libpq-fe.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-593) · [Адаптер LMX: db.lm2:23790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23790) · [testlibpq3.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq3.c&lang=ru#line-69)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfnumber](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_36b664606c5510c8"></a>
## `PQfreeCancel`

освободить structure отмены

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cancel` | `@PGcancel` | Дескриптор отмены запроса PostgreSQL. † |

```c
extern void PQfreeCancel ( PGcancel * cancel )
```

**Нативный результат:** `void`.

**Форма вызова [`PQfreeCancel`](../db.lm2#L24074):**

```lm2
db\sql\postgresql_libpq\PQfreeCancel(input_cancel)
```

<details>
<summary>Подробности из документации библиотеки</summary>

PQfreeCancel: освободить structure отмены

</details>

**Реализация C:** [fe-cancel.c:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-502)

Источник: [fe-cancel.c:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-500) · [libpq-fe.h:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-389) · [Адаптер LMX: db.lm2:24069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24069) · [libpq-fe.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-390) · [Адаптер LMX: db.lm2:24069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24069)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfreeCancel](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-DEPRECATED) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_0deeb3a8e58729c6"></a>
## `PQfreemem`

Для освобождения других выделенных результатов, таких как структуры PGnotify.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ptr` | `@` | Память, ранее возвращённая libpq и теперь освобождаемая. † |

```c
extern void PQfreemem ( void * ptr )
```

**Нативный результат:** `void`.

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

**Форма вызова [`PQfreemem`](../db.lm2#L24064):**

```lm2
db\sql\postgresql_libpq\PQfreemem(input_ptr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

PQfreemem — безопасно освобождает выделенную memory

Требуется в основном для Win32, кроме многопоточного DLL (/MD in VC6) Используется для освобождения memory из PQescapeBytea()/PQunescapeBytea().

</details>

**Реализация C:** [fe-exec.c:4063](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4063)

Источник: [fe-exec.c:4056](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4056) · [libpq-fe.h:625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-625) · [Адаптер LMX: db.lm2:24059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24059) · [libpq-fe.h:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-626) · [Адаптер LMX: db.lm2:24059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24059) · [testlibpq2.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq2.c&lang=ru#line-138)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfreemem](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_60d272bf93404955"></a>
## `PQfsize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `const: @PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `field_num` | `int` | Индекс столбца результата запроса, начиная с нуля. † |

**Тип результата LMX:** `int`.

```c
extern int PQfsize ( const PGresult * res , int field_num )
```

**Нативный результат:** `int`.

**Форма вызова [`PQfsize`](../db.lm2#L23839):**

```lm2
db\sql\postgresql_libpq\PQfsize(input_res input_field_num)
```

**Реализация C:** [fe-exec.c:3761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3761)

Источник: [libpq-fe.h:598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-598) · [Адаптер LMX: db.lm2:23820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23820)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfsize](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_ab2114117f8cbff1"></a>
## `PQftable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `const: @PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `field_num` | `int` | Индекс столбца результата запроса, начиная с нуля. † |

**Тип результата LMX:** `Oid`.

```c
extern Oid PQftable ( const PGresult * res , int field_num )
```

**Нативный результат:** `Oid`.

**Форма вызова [`PQftable`](../db.lm2#L23810):**

```lm2
db\sql\postgresql_libpq\PQftable(input_res input_field_num)
```

**Реализация C:** [fe-exec.c:3717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3717)

Источник: [libpq-fe.h:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-594) · [Адаптер LMX: db.lm2:23803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23803)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQftable](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_2c16cd2c65ad2d13"></a>
## `PQftablecol`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `const: @PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `field_num` | `int` | Индекс столбца результата запроса, начиная с нуля. † |

**Тип результата LMX:** `int`.

```c
extern int PQftablecol ( const PGresult * res , int field_num )
```

**Нативный результат:** `int`.

**Форма вызова [`PQftablecol`](../db.lm2#L23845):**

```lm2
db\sql\postgresql_libpq\PQftablecol(input_res input_field_num)
```

**Реализация C:** [fe-exec.c:3728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3728)

Источник: [libpq-fe.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-595) · [Адаптер LMX: db.lm2:23820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23820)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQftablecol](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_14b0434ee9d70c48"></a>
## `PQftype`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `const: @PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `field_num` | `int` | Индекс столбца результата запроса, начиная с нуля. † |

**Тип результата LMX:** `Oid`.

```c
extern Oid PQftype ( const PGresult * res , int field_num )
```

**Нативный результат:** `Oid`.

**Форма вызова [`PQftype`](../db.lm2#L23816):**

```lm2
db\sql\postgresql_libpq\PQftype(input_res input_field_num)
```

**Реализация C:** [fe-exec.c:3750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3750)

Источник: [libpq-fe.h:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-597) · [Адаптер LMX: db.lm2:23803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23803)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQftype](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_020b185303706717"></a>
## `PQfullProtocolVersion`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `const: @PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQfullProtocolVersion ( const PGconn * conn )
```

**Нативный результат:** `int`.

**Форма вызова [`PQfullProtocolVersion`](../db.lm2#L24451):**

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

**Реализация C:** [fe-connect.c:7624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7624)

Источник: [libpq-fe.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-412) · [Адаптер LMX: db.lm2:24421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24421)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQfullProtocolVersion](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_264f89bca91ebd31"></a>
## `PQgetAuthDataHook`

### Аргументы

Без аргументов.

**Тип результата LMX:** `PQauthDataHook_type`.

```c
extern PQauthDataHook_type PQgetAuthDataHook ( void )
```

**Нативный результат:** `PQauthDataHook_type`.

**Форма вызова [`PQgetAuthDataHook`](../db.lm2#L23971):**

```lm2
db\sql\postgresql_libpq\PQgetAuthDataHook()
```

**Реализация C:** [fe-auth.c:1591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=ru#line-1591)

Источник: [libpq-fe.h:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-816) · [Адаптер LMX: db.lm2:23966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23966)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetAuthDataHook](https://www.postgresql.org/docs/18/libpq-oauth.html#LIBPQ-OAUTH-AUTHDATA-HOOKS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a1ffc3e6b9f7ebc7"></a>
## `PQgetCancel`

запросить structure отмены

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `@PGcancel`.

```c
extern PGcancel * PQgetCancel ( PGconn * conn )
```

**Нативный результат:** `PGcancel *`.

**Форма вызова [`PQgetCancel`](../db.lm2#L24260):**

```lm2
db\sql\postgresql_libpq\PQgetCancel(input_conn)
```

<details>
<summary>Подробности из документации библиотеки</summary>

PQgetCancel: получить structure PGcancel, соответствующую соединению.

Копия необходима, чтобы иметь возможность отменить выполняющийся запрос из другого thread. Если используется одна и та же structure, все member structure должны быть заблокированы по отдельности (если бы вся structure была заблокирована, было бы невозможно отменить синхронный запрос, поскольку structure должна была бы оставаться заблокированной на протяжении всего запроса).

</details>

**Реализация C:** [fe-cancel.c:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-368)

Источник: [fe-cancel.c:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-358) · [libpq-fe.h:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-386) · [Адаптер LMX: db.lm2:24254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24254) · [libpq-fe.h:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-387) · [Адаптер LMX: db.lm2:24254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24254)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetCancel](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-DEPRECATED) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_3454c7dc13dfc011"></a>
## `PQgetCopyData`

PQgetCopyData — чтение строки данных из серверной части во время COPY OUT  или COPY BOTH.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `buffer` | `@@char` | Принимает очередной блок данных COPY от PostgreSQL. † |
| `async` | `int` | Признак немедленного возврата, если блок данных COPY пока недоступен. † |

**Тип результата LMX:** `int`.

```c
extern int PQgetCopyData ( PGconn * conn , char * * buffer , int async )
```

**Нативный результат:** `int`.

**Форма вызова [`PQgetCopyData`](../db.lm2#L23638):**

```lm2
db\sql\postgresql_libpq\PQgetCopyData(input_conn input_buffer input_async)
```

<details>
<summary>Подробности из документации библиотеки</summary>

В случае успеха устанавливает *buffer так, чтобы он указывал на выделенную строку данных, и в качестве результата возвращает длину строки (всегда > 0).
Возвращает 0, если строка еще не доступна (возможно, только если асинхронное значение истинно), -1, если конец копии (см. PQgetResult), или -2, если ошибка (см. PQerrorMessage).

</details>

**Реализация C:** [fe-exec.c:2833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2833)

Источник: [fe-exec.c:2822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2822) · [libpq-fe.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-549) · [Адаптер LMX: db.lm2:23628](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23628)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetCopyData](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-RECEIVE) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7d4abc4afccf6035"></a>
## `PQgetCurrentTimeUSec`

Получите текущее время в форме, которую хочет PQsocketPoll.

### Аргументы

Без аргументов.

**Тип результата LMX:** `pg_usec_time_t`.

```c
extern pg_usec_time_t PQgetCurrentTimeUSec ( void )
```

**Нативный результат:** `pg_usec_time_t`.

**Форма вызова [`PQgetCurrentTimeUSec`](../db.lm2#L24010):**

```lm2
db\sql\postgresql_libpq\PQgetCurrentTimeUSec()
```

<details>
<summary>Подробности из документации библиотеки</summary>

PQgetCurrentTimeUSec: получить текущее время с точностью до микросекунды.

Это обеспечивает независимый от платформы способ создания эталонного значения для parameter timeout PQsocketPoll.

</details>

**Реализация C:** [fe-misc.c:1379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-1379)

Источник: [fe-misc.c:1372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-1372) · [libpq-fe.h:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-715) · [Адаптер LMX: db.lm2:24004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24004) · [libpq-fe.h:716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-716) · [Адаптер LMX: db.lm2:24004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24004)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetCurrentTimeUSec](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_9b5cc8aa80d5d156"></a>
## `PQgetResult`

PQgetResult Получите следующий результат PGresult, полученный в результате запроса. Возвращает NULL, если не осталось работы по запросу или произошла ошибка (например, нехватка memory).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `@PGresult`.

```c
extern PGresult * PQgetResult ( PGconn * conn )
```

**Нативный результат:** `PGresult *`.

**Форма вызова [`PQgetResult`](../db.lm2#L24291):**

```lm2
db\sql\postgresql_libpq\PQgetResult(input_conn)
```

<details>
<summary>Подробности из документации библиотеки</summary>

В режиме конвейера после возврата всех результатов запроса PQgetResult возвращает NULL, чтобы сообщить пользователю, что следующий запрос обрабатывается.  В конце конвейера возвращает результат с PQresultStatus(result) == PGRES_PIPELINE_SYNC.

</details>

**Реализация C:** [fe-exec.c:2079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2079)

Источник: [fe-exec.c:2067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2067) · [libpq-fe.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-530) · [Адаптер LMX: db.lm2:24284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24284)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetResult](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1387c16ef3c109e8"></a>
## `PQgetSSLKeyPassHook_OpenSSL`

Фиктивные версии function перехвата пароля ключа OpenSSL, созданные без OpenSSL.

### Аргументы

Без аргументов.

**Тип результата LMX:** `PQsslKeyPassHook_OpenSSL_type`.

```c
extern PQsslKeyPassHook_OpenSSL_type PQgetSSLKeyPassHook_OpenSSL ( void )
```

**Нативный результат:** `PQsslKeyPassHook_OpenSSL_type`.

**Форма вызова [`PQgetSSLKeyPassHook_OpenSSL`](../db.lm2#L23980):**

```lm2
db\sql\postgresql_libpq\PQgetSSLKeyPassHook_OpenSSL()
```

**Реализация C — варианты исходников:** [fe-secure-openssl.c:1954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=ru#line-1954) · [fe-secure.c:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-485)

Источник: [fe-secure.c:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-478) · [libpq-fe.h:829](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-829) · [Адаптер LMX: db.lm2:23974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23974)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetSSLKeyPassHook_OpenSSL](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7e52e6cdc3070775"></a>
## `PQgetgssctx`

Возвращает context GSSAPI, если GSSAPI используется.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `@`.

```c
extern void * PQgetgssctx ( PGconn * conn )
```

**Нативный результат:** `void *`.

**Форма вызова [`PQgetgssctx`](../db.lm2#L24243):**

```lm2
db\sql\postgresql_libpq\PQgetgssctx(input_conn)
```

**Реализация C — варианты исходников:** [fe-secure-gssapi.c:766](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-gssapi.c&lang=ru#line-766) · [fe-secure.c:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-507)

Источник: [libpq-fe.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-443) · [Адаптер LMX: db.lm2:24237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24237) · [libpq-fe.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-444) · [Адаптер LMX: db.lm2:24237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24237)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_90da7a1ea658bc17"></a>
## `PQgetisnull`

PQgetisnull: возвращает нулевой статус значения field.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `const: @PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `tup_num` | `int` | Индекс строки результата запроса, начиная с нуля. † |
| `field_num` | `int` | Индекс столбца результата запроса, начиная с нуля. † |

**Тип результата LMX:** `int`.

```c
extern int PQgetisnull ( const PGresult * res , int tup_num , int field_num )
```

**Нативный результат:** `int`.

**Форма вызова [`PQgetisnull`](../db.lm2#L23907):**

```lm2
db\sql\postgresql_libpq\PQgetisnull(input_res input_tup_num input_field_num)
```

**Реализация C:** [fe-exec.c:3932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3932)

Источник: [fe-exec.c:3928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3928) · [libpq-fe.h:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-606) · [Адаптер LMX: db.lm2:23898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23898)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetisnull](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7901027b43865f89"></a>
## `PQgetlength`

PQgetlength: возвращает фактическую длину значения field в byte.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `const: @PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `tup_num` | `int` | Индекс строки результата запроса, начиная с нуля. † |
| `field_num` | `int` | Индекс столбца результата запроса, начиная с нуля. † |

**Тип результата LMX:** `int`.

```c
extern int PQgetlength ( const PGresult * res , int tup_num , int field_num )
```

**Нативный результат:** `int`.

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

Сначала выполните `testlibpq3.sql` в отдельной базе PostgreSQL для примеров. Лицензия примера — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

**Форма вызова [`PQgetlength`](../db.lm2#L23915):**

```lm2
db\sql\postgresql_libpq\PQgetlength(input_res input_tup_num input_field_num)
```

**Реализация C:** [fe-exec.c:3918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3918)

Источник: [fe-exec.c:3914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3914) · [libpq-fe.h:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-605) · [Адаптер LMX: db.lm2:23898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23898) · [testlibpq3.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq3.c&lang=ru#line-100)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetlength](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1b0657429fc20bba"></a>
## `PQgetline`

Устаревшие процедуры для копирования и вывода

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `buffer` | `@char` | Целевой буфер для текста, полученного из потока COPY. † |
| `length` | `int` | Вместимость целевого буфера приёма COPY в байтах. † |

**Тип результата LMX:** `int`.

```c
extern int PQgetline ( PGconn * conn , char * buffer , int length )
```

**Результат:** EOF, если ошибка (например, заданы недопустимые argument) 0, если достигнут EOL (т. е. был прочитан \n) (это необходимо для обратной совместимости — эта процедура всегда возвращает EOF или 0, предполагая, что строка заканчивается внутри `length` byte.) 1 в других случаях (т. е. buffer был заполнен до достижения \n)

**Форма вызова [`PQgetline`](../db.lm2#L23623):**

```lm2
db\sql\postgresql_libpq\PQgetline(input_conn input_buffer input_length)
```

<details>
<summary>Подробности из документации библиотеки</summary>

PQgetline — получает строку, завершающуюся новой строкой, из серверной части.

В основном здесь, чтобы приложения могли использовать "COPY <rel> to stdout" и читать выходную строку.  Возвращает строку с нулевым завершением в `buffer`.

XXX . Эта процедура теперь устарела, поскольку не может обрабатывать двоичные данные.
Если вызывается во время COPY BINARY , мы возвращаем EOF.

PQgetline считывает символы до `length`-1  (например, fgets(3)), но удаляет завершающий \n (например,gets(3)).

Внимание: вызывающая сторона несет ответственность за обнаружение сигнала конца копирования (строка, содержащая только "\.") при использовании этой процедуры.

</details>

**Реализация C:** [fe-exec.c:2871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2871)

Источник: [fe-exec.c:2847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2847) · [libpq-fe.h:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-551) · [Адаптер LMX: db.lm2:23610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23610) · [libpq-fe.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-552) · [Адаптер LMX: db.lm2:23610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23610)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetline](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-DEPRECATED) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_d9e4b02283e316a6"></a>
## `PQgetlineAsync`

PQgetlineAsync — получает строку данных COPY без блокировки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `buffer` | `@char` | Целевой буфер для текста, полученного из потока COPY. † |
| `bufsize` | `int` | Вместимость целевого буфера приёма COPY в байтах. † |

**Тип результата LMX:** `int`.

```c
extern int PQgetlineAsync ( PGconn * conn , char * buffer , int bufsize )
```

**Результат:** -1, если маркер конца данных копирования распознан. 0, если данные недоступны.
>0 количество возвращенных byte.

Возвращенные данные не выходят за пределы границы строки данных.  Если возможно, будет возвращена целая строка за один раз.  Но если buffer, предлагаемый вызывающей стороной, слишком мал для хранения строки, отправленной серверной частью, будет возвращена частичная строка данных.  В текстовом режиме это можно определить, проверив, является ли последний возвращенный byte '\n' или нет.

Возвращенные данные *не* завершаются нулем.

**Форма вызова [`PQgetlineAsync`](../db.lm2#L23606):**

```lm2
db\sql\postgresql_libpq\PQgetlineAsync(input_conn input_buffer input_bufsize)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта процедура предназначена для приложений, которые хотят выполнять "COPY <rel> to stdout" асинхронно, то есть без блокировки.  Выдав команду COPY и получив ответ PGRES_COPY_OUT, приложение должно вызывать PQconsumeInput и эту процедуру до тех пор, пока не будет обнаружен сигнал конца данных.  В отличие от PQgetline, эта процедура берет на себя ответственность за обнаружение конца данных.

При каждом вызове PQgetlineAsync будет возвращать данные, если во input buffer libpq доступна полная строка данных.  В противном случае данные не возвращаются до тех пор, пока не будет получена остальная часть строки.

Если возвращается -1, сигнал конца данных распознан (и удален из input buffer libpq).  Вызывающая сторона *должна* затем вызвать PQendcopy и затем вернуться к нормальной обработке.

</details>

**Реализация C:** [fe-exec.c:2918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2918)

Источник: [fe-exec.c:2886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2886) · [libpq-fe.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-554) · [Адаптер LMX: db.lm2:23591](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23591)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetlineAsync](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-DEPRECATED) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_65f9a6d1b0e37570"></a>
## `PQgetssl`

Получите structure OpenSSL, связанную с соединением. Возвращает NULL для незашифрованных соединений или если используется какая-либо другая библиотека TLS.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `@`.

```c
extern void * PQgetssl ( PGconn * conn )
```

**Нативный результат:** `void *`.

**Форма вызова [`PQgetssl`](../db.lm2#L24250):**

```lm2
db\sql\postgresql_libpq\PQgetssl(input_conn)
```

**Реализация C — варианты исходников:** [fe-secure-openssl.c:1658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=ru#line-1658) · [fe-secure.c:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-452)

Источник: [libpq-fe.h:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-430) · [Адаптер LMX: db.lm2:24237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24237) · [libpq-fe.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-432) · [Адаптер LMX: db.lm2:24237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24237)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetssl](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_71f5881f91148b30"></a>
## `PQgetvalue`

PQgetvalue: возвращает значение field 'field_num' строки 'tup_num'.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `const: @PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `tup_num` | `int` | Индекс строки результата запроса, начиная с нуля. † |
| `field_num` | `int` | Индекс столбца результата запроса, начиная с нуля. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQgetvalue ( const PGresult * res , int tup_num , int field_num )
```

**Нативный результат:** `char *`.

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

Передайте строку подключения к PostgreSQL в аргументах или переменных окружения PG*. По умолчанию выбрана база postgres. Лицензия примера — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

**Форма вызова [`PQgetvalue`](../db.lm2#L23928):**

```lm2
db\sql\postgresql_libpq\PQgetvalue(input_res input_tup_num input_field_num)
```

**Реализация C:** [fe-exec.c:3907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3907)

Источник: [fe-exec.c:3902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3902) · [libpq-fe.h:604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-604) · [Адаптер LMX: db.lm2:23919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23919) · [testlibpq.c:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq.c&lang=ru#line-113)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQgetvalue](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_22504fbe18361486"></a>
## `PQgssEncInUse`

Возвращайте true, если используется шифрование GSSAPI.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQgssEncInUse ( PGconn * conn )
```

**Нативный результат:** `int`.

**Форма вызова [`PQgssEncInUse`](../db.lm2#L24184):**

```lm2
db\sql\postgresql_libpq\PQgssEncInUse(input_conn)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращайте true, если используется шифрование GSSAPI.

</details>

**Реализация C — варианты исходников:** [fe-secure-gssapi.c:778](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-gssapi.c&lang=ru#line-778) · [fe-secure.c:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-513)

Источник: [fe-secure-gssapi.c:774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-gssapi.c&lang=ru#line-774) · [libpq-fe.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-440) · [Адаптер LMX: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24146) · [libpq-fe.h:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-441) · [Адаптер LMX: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24146)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_fa1a70c2384010a5"></a>
## `PQhost`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `const: @PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQhost ( const PGconn * conn )
```

**Нативный результат:** `char *`.

**Форма вызова [`PQhost`](../db.lm2#L24495):**

```lm2
db\sql\postgresql_libpq\PQhost(input_conn)
```

**Реализация C:** [fe-connect.c:7511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7511)

Источник: [libpq-fe.h:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-402) · [Адаптер LMX: db.lm2:24479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24479)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQhost](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_f345c1bfb592b769"></a>
## `PQhostaddr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `const: @PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQhostaddr ( const PGconn * conn )
```

**Нативный результат:** `char *`.

**Форма вызова [`PQhostaddr`](../db.lm2#L24500):**

```lm2
db\sql\postgresql_libpq\PQhostaddr(input_conn)
```

**Реализация C:** [fe-connect.c:7534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7534)

Источник: [libpq-fe.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-403) · [Адаптер LMX: db.lm2:24479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24479)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQhostaddr](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_9a93daf5c6108986"></a>
## `PQinitOpenSSL`

Более подробный способ сообщить libpq, нужно ли ему инициализировать OpenSSL.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `do_ssl` | `int` | Признак инициализации подсистемы SSL OpenSSL библиотекой libpq. † |
| `do_crypto` | `int` | Признак инициализации криптографической подсистемы OpenSSL библиотекой libpq. † |

```c
extern void PQinitOpenSSL ( int do_ssl , int do_crypto )
```

**Нативный результат:** `void`.

**Форма вызова [`PQinitOpenSSL`](../db.lm2#L22585):**

```lm2
db\sql\postgresql_libpq\PQinitOpenSSL(input_do_ssl input_do_crypto)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Экспортированная function, позволяющая приложению сообщать нам, что OpenSSL уже инициализирован.  Поскольку OpenSSL 1.1.0 it больше не требуется для явной инициализации libssl и libcrypto, это не является операцией.  Эта function остается для обратной совместимости с API.

</details>

**Реализация C:** [fe-secure.c:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-129)

Источник: [fe-secure.c:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-122) · [libpq-fe.h:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-437) · [Адаптер LMX: db.lm2:22579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22579) · [libpq-fe.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-438) · [Адаптер LMX: db.lm2:22579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22579)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQinitOpenSSL](https://www.postgresql.org/docs/18/libpq-ssl.html#LIBPQ-SSL-INITIALIZE) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_6c1fe25e5e449290"></a>
## `PQinitSSL`

Сообщите libpq, нужно ли инициализировать OpenSSL.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `do_init` | `int` | Признак выполнения libpq инициализации библиотеки SSL от имени приложения. † |

```c
extern void PQinitSSL ( int do_init )
```

**Нативный результат:** `void`.

**Форма вызова [`PQinitSSL`](../db.lm2#L22575):**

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

**Реализация C:** [fe-secure.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-117)

Источник: [fe-secure.c:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-110) · [libpq-fe.h:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-434) · [Адаптер LMX: db.lm2:22570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22570) · [libpq-fe.h:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-435) · [Адаптер LMX: db.lm2:22570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22570)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQinitSSL](https://www.postgresql.org/docs/18/libpq-ssl.html#LIBPQ-SSL-INITIALIZE) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_93f307338fee5218"></a>
## `PQinstanceData`

Получает данные instance PGconn для предоставленной процедуры.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `const: @PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `proc` | `PGEventProc` | Зарегистрированный обработчик событий libpq, идентифицирующий прикладное состояние событий. † |

**Тип результата LMX:** `@`.

```c
extern void * PQinstanceData ( const PGconn * conn , PGEventProc proc )
```

**Нативный результат:** `void *`.

**Форма вызова [`PQinstanceData`](../db.lm2#L23746):**

```lm2
db\sql\postgresql_libpq\PQinstanceData(input_conn input_proc)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Получите "instance data", если таковой имеется, для этого события.

</details>

**Реализация C:** [libpq-events.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=ru#line-121)

Источник: [libpq-events.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=ru#line-117) · [libpq-events.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.h&lang=ru#line-78) · [Адаптер LMX: db.lm2:23738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23738) · [libpq-events.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.h&lang=ru#line-79) · [Адаптер LMX: db.lm2:23738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23738)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQinstanceData](https://www.postgresql.org/docs/18/libpq-events.html#LIBPQ-EVENTS-FUNCS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_eb9f0e6c4b851751"></a>
## `PQisBusy`

Подпрограммы для управления асинхронным запросом

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQisBusy ( PGconn * conn )
```

**Нативный результат:** `int`.

**Форма вызова [`PQisBusy`](../db.lm2#L24190):**

```lm2
db\sql\postgresql_libpq\PQisBusy(input_conn)
```

<details>
<summary>Подробности из документации библиотеки</summary>

PQisBusy Возвращает true, если PQgetResult блокирует ожидание ввода.

</details>

**Реализация C:** [fe-exec.c:2048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2048)

Источник: [fe-exec.c:2042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2042) · [libpq-fe.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-532) · [Адаптер LMX: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24146) · [libpq-fe.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-533) · [Адаптер LMX: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24146)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQisBusy](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a8465bd2557f87b1"></a>
## `PQisnonblocking`

вернуть статус блокировки соединения с базой данных true == неблокируется, false == блокируется

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `const: @PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQisnonblocking ( const PGconn * conn )
```

**Нативный результат:** `int`.

**Форма вызова [`PQisnonblocking`](../db.lm2#L24457):**

```lm2
db\sql\postgresql_libpq\PQisnonblocking(input_conn)
```

**Реализация C:** [fe-exec.c:4014](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4014)

Источник: [fe-exec.c:4009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4009) · [libpq-fe.h:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-560) · [Адаптер LMX: db.lm2:24421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24421)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQisnonblocking](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_552ba7505e6ffeff"></a>
## `PQisthreadsafe`

libpq является thread-safe?

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
extern int PQisthreadsafe ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`PQisthreadsafe`](../db.lm2#L23995):**

```lm2
db\sql\postgresql_libpq\PQisthreadsafe()
```

**Реализация C:** [fe-exec.c:4023](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4023)

Источник: [fe-exec.c:4021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4021) · [libpq-fe.h:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-561) · [Адаптер LMX: db.lm2:23983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23983)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQisthreadsafe](https://www.postgresql.org/docs/18/libpq-threading.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_51a6709113661bd7"></a>
## `PQlibVersion`

Получите используемую версию библиотеки libpq.

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
extern int PQlibVersion ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`PQlibVersion`](../db.lm2#L24001):**

```lm2
db\sql\postgresql_libpq\PQlibVersion()
```

<details>
<summary>Подробности из документации библиотеки</summary>

PQlibVersion: вернуть номер версии libpq.

</details>

**Реализация C:** [fe-misc.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-65)

Источник: [fe-misc.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-61) · [libpq-fe.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-708) · [Адаптер LMX: db.lm2:23983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23983) · [libpq-fe.h:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-709) · [Адаптер LMX: db.lm2:23983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23983)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQlibVersion](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_5efa0868403e3496"></a>
## `PQmakeEmptyPGresult`

Создание и управление PGresults

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `status` | `ExecStatusType` | Код состояния выполнения запроса из ExecStatusType. † |

**Тип результата LMX:** `@PGresult`.

```c
extern PGresult * PQmakeEmptyPGresult ( PGconn * conn , ExecStatusType status )
```

**Нативный результат:** `PGresult *`.

**Форма вызова [`PQmakeEmptyPGresult`](../db.lm2#L22781):**

```lm2
db\sql\postgresql_libpq\PQmakeEmptyPGresult(input_conn input_status)
```

<details>
<summary>Подробности из документации библиотеки</summary>

PQmakeEmptyPGresult возвращает вновь выделенный инициализированный PGresult с заданным статусом.
Если conn не NULL и статус указывает на ошибку, копируется errorMessage conn.  Кроме того, все PGEvents копируются из conn.

Примечание: логика копирования errorMessage conn теперь является рудиментарной; ни один внутренний вызывающий абонент не использует его.  Однако такое поведение задокументировано для внешних вызывающих абонентов, поэтому лучше оставить его.

</details>

**Реализация C:** [fe-exec.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-160)

Источник: [fe-exec.c:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-149) · [libpq-fe.h:635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-635) · [Адаптер LMX: db.lm2:22773](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22773) · [libpq-fe.h:636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-636) · [Адаптер LMX: db.lm2:22773](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22773)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQmakeEmptyPGresult](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_167abcbd36f69441"></a>
## `PQmblen`

Определить длину многобайтового кода char в *s

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Начало закодированного символа, длина в байтах или ширина отображения которого запрашивается. † |
| `encoding` | `int` | Идентификатор кодировки PostgreSQL для трактовки текста. † |

**Тип результата LMX:** `int`.

```c
extern int PQmblen ( const char * s , int encoding )
```

**Нативный результат:** `int`.

**Форма вызова [`PQmblen`](../db.lm2#L22672):**

```lm2
db\sql\postgresql_libpq\PQmblen(input_s input_encoding)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Как pg_encoding_mblen().  Используйте это в вызывающих программах, которым нужна позиция динамически связанной библиотеки libpq в отношении кодировок, даже если это означает различное поведение при разных запусках исполняемого файла.

</details>

**Реализация C:** [fe-misc.c:1399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-1399)

Источник: [fe-misc.c:1393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-1393) · [libpq-fe.h:718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-718) · [Адаптер LMX: db.lm2:22657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22657) · [libpq-fe.h:719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-719) · [Адаптер LMX: db.lm2:22657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22657)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_4f8444466ea33269"></a>
## `PQmblenBounded`

То же, но не более расстояния до конца string s.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Начало закодированного символа, длина в байтах или ширина отображения которого запрашивается. † |
| `encoding` | `int` | Идентификатор кодировки PostgreSQL для трактовки текста. † |

**Тип результата LMX:** `int`.

```c
extern int PQmblenBounded ( const char * s , int encoding )
```

**Нативный результат:** `int`.

**Форма вызова [`PQmblenBounded`](../db.lm2#L22679):**

```lm2
db\sql\postgresql_libpq\PQmblenBounded(input_s input_encoding)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Как pg_encoding_mblen_bounded().  Используйте это в вызывающих программах, которым нужна позиция динамически связанной библиотеки libpq в отношении кодировок, даже если это означает различное поведение при разных запусках исполняемого файла.

</details>

**Реализация C:** [fe-misc.c:1410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-1410)

Источник: [fe-misc.c:1404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-1404) · [libpq-fe.h:721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-721) · [Адаптер LMX: db.lm2:22657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22657) · [libpq-fe.h:722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-722) · [Адаптер LMX: db.lm2:22657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22657)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_8d25bcfd3a33d199"></a>
## `PQnfields`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `const: @PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |

**Тип результата LMX:** `int`.

```c
extern int PQnfields ( const PGresult * res )
```

**Нативный результат:** `int`.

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

Передайте строку подключения к PostgreSQL в аргументах или переменных окружения PG*. По умолчанию выбрана база postgres. Лицензия примера — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

**Форма вызова [`PQnfields`](../db.lm2#L24561):**

```lm2
db\sql\postgresql_libpq\PQnfields(input_res)
```

**Реализация C:** [fe-exec.c:3520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3520)

Источник: [libpq-fe.h:590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-590) · [Адаптер LMX: db.lm2:24551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24551) · [testlibpq.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq.c&lang=ru#line-104)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQnfields](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1c54b57dc0028e9e"></a>
## `PQnotifies`

LISTEN/NOTIFY поддержка

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `@PGnotify`.

```c
extern PGnotify * PQnotifies ( PGconn * conn )
```

**Нативный результат:** `PGnotify *`.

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

**Форма вызова [`PQnotifies`](../db.lm2#L24280):**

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

**Реализация C:** [fe-exec.c:2684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2684)

Источник: [fe-exec.c:2670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2670) · [libpq-fe.h:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-543) · [Адаптер LMX: db.lm2:24274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24274) · [libpq-fe.h:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-544) · [Адаптер LMX: db.lm2:24274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24274) · [testlibpq2.c:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq2.c&lang=ru#line-133)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQnotifies](https://www.postgresql.org/docs/18/libpq-notify.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a14ba45879f8d0ca"></a>
## `PQnparams`

PQnparams: возвращает количество входных parameter подготовленного оператора.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `const: @PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |

**Тип результата LMX:** `int`.

```c
extern int PQnparams ( const PGresult * res )
```

**Нативный результат:** `int`.

**Форма вызова [`PQnparams`](../db.lm2#L24567):**

```lm2
db\sql\postgresql_libpq\PQnparams(input_res)
```

**Реализация C:** [fe-exec.c:3946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3946)

Источник: [fe-exec.c:3942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3942) · [libpq-fe.h:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-607) · [Адаптер LMX: db.lm2:24551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24551)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQnparams](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_71abeabd8e94a5cd"></a>
## `PQntuples`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `const: @PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |

**Тип результата LMX:** `int`.

```c
extern int PQntuples ( const PGresult * res )
```

**Нативный результат:** `int`.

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

Передайте строку подключения к PostgreSQL в аргументах или переменных окружения PG*. По умолчанию выбрана база postgres. Лицензия примера — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

**Форма вызова [`PQntuples`](../db.lm2#L24572):**

```lm2
db\sql\postgresql_libpq\PQntuples(input_res)
```

**Реализация C:** [fe-exec.c:3512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3512)

Источник: [libpq-fe.h:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-589) · [Адаптер LMX: db.lm2:24551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24551) · [testlibpq.c:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq.c&lang=ru#line-110)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQntuples](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_b9e0d4879b63ac42"></a>
## `PQoidStatus`

старый и уродливый

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `const: @PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQoidStatus ( const PGresult * res )
```

**Нативный результат:** `char *`.

**Форма вызова [`PQoidStatus`](../db.lm2#L24582):**

```lm2
db\sql\postgresql_libpq\PQoidStatus(input_res)
```

<details>
<summary>Подробности из документации библиотеки</summary>

PQoidStatus — если последней командой был INSERT, вернуть string oid, если нет, вернуть "".

</details>

**Реализация C:** [fe-exec.c:3796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3796)

Источник: [fe-exec.c:3790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3790) · [libpq-fe.h:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-601) · [Адаптер LMX: db.lm2:24576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24576)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQoidStatus](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-NONSELECT) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1b8dba7f43977f57"></a>
## `PQoidValue`

новый и улучшенный

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `const: @PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |

**Тип результата LMX:** `Oid`.

```c
extern Oid PQoidValue ( const PGresult * res )
```

**Нативный результат:** `Oid`.

**Форма вызова [`PQoidValue`](../db.lm2#L24547):**

```lm2
db\sql\postgresql_libpq\PQoidValue(input_res)
```

<details>
<summary>Подробности из документации библиотеки</summary>

PQoidValue — возможно, предпочтительная форма приведенного выше, которая просто возвращает type Oid.

</details>

**Реализация C:** [fe-exec.c:3824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3824)

Источник: [fe-exec.c:3818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3818) · [libpq-fe.h:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-602) · [Адаптер LMX: db.lm2:24541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24541)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQoidValue](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-NONSELECT) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_659cd3481e2a06ac"></a>
## `PQoptions`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `const: @PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQoptions ( const PGconn * conn )
```

**Нативный результат:** `char *`.

**Форма вызова [`PQoptions`](../db.lm2#L24505):**

```lm2
db\sql\postgresql_libpq\PQoptions(input_conn)
```

**Реализация C:** [fe-connect.c:7573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7573)

Источник: [libpq-fe.h:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-406) · [Адаптер LMX: db.lm2:24479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24479)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQoptions](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_6a20c39eea6ac8ad"></a>
## `PQparameterStatus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `const: @PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `paramName` | `const: @char` | Имя серверного параметра времени выполнения, сообщённое значение которого запрашивается. † |

**Тип результата LMX:** `const: @char`.

```c
extern const char * PQparameterStatus ( const PGconn * conn , const char * paramName )
```

**Нативный результат:** `const char *`.

**Форма вызова [`PQparameterStatus`](../db.lm2#L23758):**

```lm2
db\sql\postgresql_libpq\PQparameterStatus(input_conn input_paramName)
```

**Реализация C:** [fe-connect.c:7599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7599)

Источник: [libpq-fe.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-409) · [Адаптер LMX: db.lm2:23751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23751)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQparameterStatus](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_8b8b260757aca338"></a>
## `PQparamtype`

PQparamtype: возвращает type Oid указанного parameter оператора.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `const: @PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `param_num` | `int` | Индекс параметра в описании подготовленного SQL-оператора, начиная с нуля. † |

**Тип результата LMX:** `Oid`.

```c
extern Oid PQparamtype ( const PGresult * res , int param_num )
```

**Нативный результат:** `Oid`.

**Форма вызова [`PQparamtype`](../db.lm2#L23880):**

```lm2
db\sql\postgresql_libpq\PQparamtype(input_res input_param_num)
```

**Реализация C:** [fe-exec.c:3957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3957)

Источник: [fe-exec.c:3953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3953) · [libpq-fe.h:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-608) · [Адаптер LMX: db.lm2:23872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23872)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQparamtype](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_fe7ea39cdccb8474"></a>
## `PQpass`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `const: @PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQpass ( const PGconn * conn )
```

**Нативный результат:** `char *`.

**Форма вызова [`PQpass`](../db.lm2#L24510):**

```lm2
db\sql\postgresql_libpq\PQpass(input_conn)
```

**Реализация C:** [fe-connect.c:7494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7494)

Источник: [libpq-fe.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-401) · [Адаптер LMX: db.lm2:24479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24479)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQpass](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_6e2d3baf67cf8618"></a>
## `PQping`

PQping

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conninfo` | `const: @char` | Спецификация соединения с параметрами подключения PostgreSQL или URI соединения. † |

**Тип результата LMX:** `PGPing`.

```c
extern PGPing PQping ( const char * conninfo )
```

**Нативный результат:** `PGPing`.

**Форма вызова [`PQping`](../db.lm2#L22510):**

```lm2
db\sql\postgresql_libpq\PQping(input_conninfo)
```

<details>
<summary>Подробности из документации библиотеки</summary>

проверить статус сервера, принимая parameter, идентичные PQconnectdb

</details>

**Реализация C:** [fe-connect.c:836](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-836)

Источник: [fe-connect.c:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-830) · [libpq-fe.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-562) · [Адаптер LMX: db.lm2:22503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22503)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQping](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_f7efc3a945203fa4"></a>
## `PQpingParams`

PQpingParams

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `keywords` | `const_char_ptr_const_ptr` | Массив имён параметров подключения PostgreSQL с завершающим NULL. † |
| `values` | `const_char_ptr_const_ptr` | Значения параметров подключения, соответствующие массиву keywords. † |
| `expand_dbname` | `int` | Признак разрешения развёртывания первого значения dbname как строки или URI подключения. † |

**Тип результата LMX:** `PGPing`.

```c
extern PGPing PQpingParams ( const char * const * keywords , const char * const * values , int expand_dbname )
```

**Нативный результат:** `PGPing`.

**Форма вызова [`PQpingParams`](../db.lm2#L22631):**

```lm2
db\sql\postgresql_libpq\PQpingParams(input_keywords input_values input_expand_dbname)
```

<details>
<summary>Подробности из документации библиотеки</summary>

проверить статус сервера, принимая parameter, идентичные PQconnectdbParams

</details>

**Реализация C:** [fe-connect.c:783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-783)

Источник: [fe-connect.c:777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-777) · [libpq-fe.h:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-563) · [Адаптер LMX: db.lm2:22622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22622)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQpingParams](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a1726c6d25f486d3"></a>
## `PQpipelineStatus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `const: @PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `PGpipelineStatus`.

```c
extern PGpipelineStatus PQpipelineStatus ( const PGconn * conn )
```

**Нативный результат:** `PGpipelineStatus`.

**Форма вызова [`PQpipelineStatus`](../db.lm2#L24417):**

```lm2
db\sql\postgresql_libpq\PQpipelineStatus(input_conn)
```

**Реализация C:** [fe-connect.c:7688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7688)

Источник: [libpq-fe.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-417) · [Адаптер LMX: db.lm2:24412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24412)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQpipelineStatus](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_6eba9f66de093279"></a>
## `PQpipelineSync`

PQpipelineSync Отправьте сообщение синхронизации как часть конвейера и сбросьте его на сервер.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQpipelineSync ( PGconn * conn )
```

**Нативный результат:** `int`.

**Форма вызова [`PQpipelineSync`](../db.lm2#L24196):**

```lm2
db\sql\postgresql_libpq\PQpipelineSync(input_conn)
```

**Реализация C:** [fe-exec.c:3303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3303)

Источник: [fe-exec.c:3298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3298) · [libpq-fe.h:539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-539) · [Адаптер LMX: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24146)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQpipelineSync](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_608f8b8d54740278"></a>
## `PQport`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `const: @PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQport ( const PGconn * conn )
```

**Нативный результат:** `char *`.

**Форма вызова [`PQport`](../db.lm2#L24515):**

```lm2
db\sql\postgresql_libpq\PQport(input_conn)
```

**Реализация C:** [fe-connect.c:7547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7547)

Источник: [libpq-fe.h:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-404) · [Адаптер LMX: db.lm2:24479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24479)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQport](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_bc7928d0325a346f"></a>
## `PQprepare`

PQprepare Создает подготовленный оператор, отправляя сообщение синтаксического анализа.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `stmtName` | `const: @char` | Имя подготовленного оператора на сервере; пустое имя выбирает безымянный оператор. † |
| `query` | `const: @char` | Текст SQL-команды, передаваемый PostgreSQL для подготовки или выполнения. † |
| `nParams` | `int` | Число SQL-параметров, описанных сопровождающими массивами параметров. † |
| `paramTypes` | `const: @Oid` | Массив OID типов PostgreSQL для SQL-параметров; неуказанный тип определяется сервером. † |

**Тип результата LMX:** `@PGresult`.

```c
extern PGresult * PQprepare ( PGconn * conn , const char * stmtName , const char * query , int nParams , const Oid * paramTypes )
```

**Нативный результат:** `PGresult *`.

**Форма вызова [`PQprepare`](../db.lm2#L23181):**

```lm2
db\sql\postgresql_libpq\PQprepare(input_conn input_stmtName input_query input_nParams input_paramTypes)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если запрос даже не был отправлен, верните NULL; conn->errorMessage установлено на соответствующее сообщение.
Если запрос был отправлен, возвращается новый PGresult (который может указывать либо на успех, либо на неудачу).
Пользователь несет ответственность за освобождение PGresult с помощью PQclear() после завершения работы с ним.

</details>

**Реализация C:** [fe-exec.c:2323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2323)

Источник: [fe-exec.c:2311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2311) · [libpq-fe.h:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-495) · [Адаптер LMX: db.lm2:23167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23167)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQprepare](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_2014a73354f65f9c"></a>
## `PQprint`

=== в fe-print.c ===

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fout` | `@FILE` | Output stream. |
| `res` | `const: @PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `po` | `const: @PQprintOpt` | Настройки оформления таблицы результата запроса, включая заголовки, разделители полей, выравнивание и вид вывода. † |

```c
extern void PQprint ( FILE * fout , const PGresult * res , const PQprintOpt * po )
```

**Нативный результат:** `void`.

**Форма вызова [`PQprint`](../db.lm2#L22753):**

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

**Реализация C:** [fe-print.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=ru#line-69)

Источник: [fe-print.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=ru#line-55) · [libpq-fe.h:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-662) · [Адаптер LMX: db.lm2:22743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22743) · [libpq-fe.h:664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-664) · [Адаптер LMX: db.lm2:22743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22743)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQprint](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-SELECT-INFO) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_de477fb6bc7fe76f"></a>
## `PQprintTuples`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `const: @PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `fout` | `@FILE` | Output stream. |
| `PrintAttNames` | `int` | Выводить ли имена attributes. |
| `TerseOutput` | `int` | Выводить ли вертикальные разделители. |
| `colWidth` | `int` | Ширина column; 0 означает переменную ширину. |

```c
extern void PQprintTuples ( const PGresult * res , FILE * fout , int PrintAttNames , int TerseOutput , int colWidth )
```

**Нативный результат:** `void`.

**Форма вызова [`PQprintTuples`](../db.lm2#L23962):**

```lm2
db\sql\postgresql_libpq\PQprintTuples(input_res input_fout input_PrintAttNames input_TerseOutput input_colWidth)
```

**Реализация C:** [fe-print.c:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=ru#line-702)

Источник: [libpq-fe.h:678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-678) · [Адаптер LMX: db.lm2:23952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23952) · [fe-print.c:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=ru#line-704) · [fe-print.c:705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=ru#line-705) · [fe-print.c:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=ru#line-706) · [fe-print.c:703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-print.c&lang=ru#line-703)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1536917162c64970"></a>
## `PQprotocolVersion`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `const: @PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQprotocolVersion ( const PGconn * conn )
```

**Нативный результат:** `int`.

**Форма вызова [`PQprotocolVersion`](../db.lm2#L24462):**

```lm2
db\sql\postgresql_libpq\PQprotocolVersion(input_conn)
```

**Реализация C:** [fe-connect.c:7614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7614)

Источник: [libpq-fe.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-411) · [Адаптер LMX: db.lm2:24421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24421)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQprotocolVersion](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_dc07b41fde6a582f"></a>
## `PQputCopyData`

Подпрограммы для копирования/вывода

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `buffer` | `const: @char` | Исходные байты для отправки в потоке COPY. † |
| `nbytes` | `int` | Объём данных в байтах. † |

**Тип результата LMX:** `int`.

```c
extern int PQputCopyData ( PGconn * conn , const char * buffer , int nbytes )
```

**Нативный результат:** `int`.

**Форма вызова [`PQputCopyData`](../db.lm2#L23196):**

```lm2
db\sql\postgresql_libpq\PQputCopyData(input_conn input_buffer input_nbytes)
```

<details>
<summary>Подробности из документации библиотеки</summary>

PQputCopyData — отправка некоторых данных на сервер во время COPY IN  или COPY BOTH

. Возвращает 1 в случае успеха, 0, если данные не удалось отправить (возможно только в неблокирующем режиме), или -1, если возникает ошибка.

</details>

**Реализация C:** [fe-exec.c:2712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2712)

Источник: [fe-exec.c:2705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2705) · [libpq-fe.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-546) · [Адаптер LMX: db.lm2:23186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23186) · [libpq-fe.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-547) · [Адаптер LMX: db.lm2:23186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23186)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQputCopyData](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-SEND) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_d8bd8e97a94ab97e"></a>
## `PQputCopyEnd`

PQputCopyEnd — отправить индикацию EOF на серверную часть во время COPY IN.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `errormsg` | `const: @char` | Сообщение об ошибке при прерывании COPY; отсутствие сообщения означает нормальное завершение. † |

**Тип результата LMX:** `int`.

```c
extern int PQputCopyEnd ( PGconn * conn , const char * errormsg )
```

**Нативный результат:** `int`.

**Форма вызова [`PQputCopyEnd`](../db.lm2#L22958):**

```lm2
db\sql\postgresql_libpq\PQputCopyEnd(input_conn input_errormsg)
```

<details>
<summary>Подробности из документации библиотеки</summary>

После вызова используйте PQgetResult(), чтобы проверить статус завершения команды.

Возвращает 1 в случае успеха или -1 в случае возникновения ошибки.

</details>

**Реализация C:** [fe-exec.c:2766](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2766)

Источник: [fe-exec.c:2758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2758) · [libpq-fe.h:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-548) · [Адаптер LMX: db.lm2:22950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22950)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQputCopyEnd](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-SEND) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_8c4e46202d2e9589"></a>
## `PQputline`

PQputline — отправляет string на сервер во время COPY IN. . Возвращает 0, если OK, EOF , если нет.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `string` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `int`.

```c
extern int PQputline ( PGconn * conn , const char * string )
```

**Нативный результат:** `int`.

**Форма вызова [`PQputline`](../db.lm2#L23088):**

```lm2
db\sql\postgresql_libpq\PQputline(input_conn input_string)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это устарело в первую очередь потому, что соглашение о возврате не позволяет вызывающей стороне определить разницу между серьезной ошибкой и сбоем отправки в неблочном режиме.

</details>

**Реализация C:** [fe-exec.c:2935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2935)

Источник: [fe-exec.c:2926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2926) · [libpq-fe.h:553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-553) · [Адаптер LMX: db.lm2:23080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23080)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQputline](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-DEPRECATED) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_bb0dc4c26c535b9a"></a>
## `PQputnbytes`

PQputnbytes — аналогично PQputline, но buffer не обязательно должен заканчиваться нулем. Возвращает 0, если OK, EOF , если нет.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `buffer` | `const: @char` | Исходные байты для отправки в потоке COPY. † |
| `nbytes` | `int` | Объём данных в байтах. † |

**Тип результата LMX:** `int`.

```c
extern int PQputnbytes ( PGconn * conn , const char * buffer , int nbytes )
```

**Нативный результат:** `int`.

**Форма вызова [`PQputnbytes`](../db.lm2#L23204):**

```lm2
db\sql\postgresql_libpq\PQputnbytes(input_conn input_buffer input_nbytes)
```

**Реализация C:** [fe-exec.c:2945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2945)

Источник: [fe-exec.c:2940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2940) · [libpq-fe.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-555) · [Адаптер LMX: db.lm2:23186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23186)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQputnbytes](https://www.postgresql.org/docs/18/libpq-copy.html#LIBPQ-COPY-DEPRECATED) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a6ab7031e747b0a8"></a>
## `PQregisterEventProc`

Регистрирует процесс события с данным PGconn.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `proc` | `PGEventProc` | Зарегистрированный обработчик событий libpq, идентифицирующий прикладное состояние событий. † |
| `name` | `const: @char` | Диагностическое имя регистрируемого обработчика событий libpq. † |
| `passThrough` | `@` | Контекст приложения, передаваемый зарегистрированному обработчику событий libpq. † |

**Тип результата LMX:** `int`.

```c
extern int PQregisterEventProc ( PGconn * conn , PGEventProc proc , const char * name , void * passThrough )
```

**Нативный результат:** `int`.

**Форма вызова [`PQregisterEventProc`](../db.lm2#L22866):**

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

**Реализация C:** [libpq-events.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=ru#line-40)

Источник: [libpq-events.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=ru#line-21) · [libpq-events.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.h&lang=ru#line-71) · [Адаптер LMX: db.lm2:22854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22854) · [libpq-events.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.h&lang=ru#line-72) · [Адаптер LMX: db.lm2:22854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22854)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQregisterEventProc](https://www.postgresql.org/docs/18/libpq-events.html#LIBPQ-EVENTS-FUNCS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_972d55051d9c385c"></a>
## `PQregisterThreadLock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `newhandler` | `pgthreadlock_t` | Прикладной обработчик блокировки и разблокировки для общих средств libpq, чувствительных к многопоточности. † |

**Тип результата LMX:** `pgthreadlock_t`.

```c
extern pgthreadlock_t PQregisterThreadLock ( pgthreadlock_t newhandler )
```

**Нативный результат:** `pgthreadlock_t`.

**Форма вызова [`PQregisterThreadLock`](../db.lm2#L24054):**

```lm2
db\sql\postgresql_libpq\PQregisterThreadLock(input_newhandler)
```

**Реализация C:** [fe-connect.c:8302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-8302)

Источник: [libpq-fe.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-470) · [Адаптер LMX: db.lm2:24048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24048)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_24f9f58d02f19d73"></a>
## `PQrequestCancel`

устаревшая версия PQcancel; не thread-safe

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQrequestCancel ( PGconn * conn )
```

**Нативный результат:** `int`.

**Форма вызова [`PQrequestCancel`](../db.lm2#L24202):**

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

**Реализация C:** [fe-cancel.c:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-752)

Источник: [fe-cancel.c:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-cancel.c&lang=ru#line-739) · [libpq-fe.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-395) · [Адаптер LMX: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24146) · [libpq-fe.h:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-396) · [Адаптер LMX: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24146)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQrequestCancel](https://www.postgresql.org/docs/18/libpq-cancel.html#LIBPQ-CANCEL-DEPRECATED) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_531a7731b7f2a7e5"></a>
## `PQresStatus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `status` | `ExecStatusType` | Код состояния выполнения запроса из ExecStatusType. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQresStatus ( ExecStatusType status )
```

**Нативный результат:** `char *`.

**Форма вызова [`PQresStatus`](../db.lm2#L22214):**

```lm2
db\sql\postgresql_libpq\PQresStatus(input_status)
```

**Реализация C:** [fe-exec.c:3450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3450)

Источник: [libpq-fe.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-583) · [Адаптер LMX: db.lm2:22209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22209)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresStatus](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_2a5e68a16c1c201c"></a>
## `PQreset`

Синхронный (блокирующий)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

```c
extern void PQreset ( PGconn * conn )
```

**Нативный результат:** `void`.

**Форма вызова [`PQreset`](../db.lm2#L24316):**

```lm2
db\sql\postgresql_libpq\PQreset(input_conn)
```

<details>
<summary>Подробности из документации библиотеки</summary>

PQreset: сбрасывает соединение с серверной частью, закрыв существующее соединение и создав новое.

</details>

**Реализация C:** [fe-connect.c:5321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-5321)

Источник: [fe-connect.c:5316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-5316) · [libpq-fe.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-365) · [Адаптер LMX: db.lm2:24305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24305) · [libpq-fe.h:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-366) · [Адаптер LMX: db.lm2:24305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24305)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQreset](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_c1e3bbf5e177a551"></a>
## `PQresetPoll`

PQresetPoll: сбрасывает соединение с серверной частью, закрывает существующее соединение и создает новое.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `PostgresPollingStatusType`.

```c
extern PostgresPollingStatusType PQresetPoll ( PGconn * conn )
```

**Нативный результат:** `PostgresPollingStatusType`.

**Форма вызова [`PQresetPoll`](../db.lm2#L24133):**

```lm2
db\sql\postgresql_libpq\PQresetPoll(input_conn)
```

**Реализация C:** [fe-connect.c:5373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-5373)

Источник: [fe-connect.c:5367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-5367) · [libpq-fe.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-363) · [Адаптер LMX: db.lm2:24121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24121)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresetPoll](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_fb6b9afa7f627f9e"></a>
## `PQresetStart`

Асинхронный (неблокирующий)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQresetStart ( PGconn * conn )
```

**Нативный результат:** `int`.

**Форма вызова [`PQresetStart`](../db.lm2#L24208):**

```lm2
db\sql\postgresql_libpq\PQresetStart(input_conn)
```

<details>
<summary>Подробности из документации библиотеки</summary>

PQresetStart:
сбрасывает соединение с серверной частью, закрывает существующее соединение и устанавливает новое. Возвращает 1 в случае успеха, 0 в случае неудачи.

</details>

**Реализация C:** [fe-connect.c:5354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-5354)

Источник: [fe-connect.c:5347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-5347) · [libpq-fe.h:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-361) · [Адаптер LMX: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24146) · [libpq-fe.h:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-362) · [Адаптер LMX: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24146)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresetStart](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_6599626b902f959a"></a>
## `PQresultAlloc`

pqResultAlloc — экспортированная процедура выделения локального storage в PGresult.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `nBytes` | `size_t` | Число байтов для выделения со временем жизни объекта результата. † |

**Тип результата LMX:** `@`.

```c
extern void * PQresultAlloc ( PGresult * res , size_t nBytes )
```

**Нативный результат:** `void *`.

**Форма вызова [`PQresultAlloc`](../db.lm2#L23702):**

```lm2
db\sql\postgresql_libpq\PQresultAlloc(input_res input_nBytes)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Мы принудительно выровняем все такие выделения по максимальному значению, поскольку не знаем, может ли значение быть двоичным.

</details>

**Реализация C:** [fe-exec.c:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-544)

Источник: [fe-exec.c:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-537) · [libpq-fe.h:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-639) · [Адаптер LMX: db.lm2:23694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23694)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresultAlloc](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_086dd6fd63d07323"></a>
## `PQresultErrorField`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `const: @PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `fieldcode` | `int` | Код PG_DIAG_*, выбирающий поле серверной диагностики ошибки. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQresultErrorField ( const PGresult * res , int fieldcode )
```

**Нативный результат:** `char *`.

**Форма вызова [`PQresultErrorField`](../db.lm2#L23868):**

```lm2
db\sql\postgresql_libpq\PQresultErrorField(input_res input_fieldcode)
```

**Реализация C:** [fe-exec.c:3497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3497)

Источник: [libpq-fe.h:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-588) · [Адаптер LMX: db.lm2:23861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23861)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresultErrorField](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_d426753168b4a60d"></a>
## `PQresultErrorMessage`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `const: @PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQresultErrorMessage ( const PGresult * res )
```

**Нативный результат:** `char *`.

**Форма вызова [`PQresultErrorMessage`](../db.lm2#L24587):**

```lm2
db\sql\postgresql_libpq\PQresultErrorMessage(input_res)
```

**Реализация C:** [fe-exec.c:3458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3458)

Источник: [libpq-fe.h:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-584) · [Адаптер LMX: db.lm2:24576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24576)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresultErrorMessage](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_f33a274741a4c5ab"></a>
## `PQresultInstanceData`

Получает данные instance PGresult для предоставленной процедуры.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `const: @PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `proc` | `PGEventProc` | Зарегистрированный обработчик событий libpq, идентифицирующий прикладное состояние событий. † |

**Тип результата LMX:** `@`.

```c
extern void * PQresultInstanceData ( const PGresult * result , PGEventProc proc )
```

**Нативный результат:** `void *`.

**Форма вызова [`PQresultInstanceData`](../db.lm2#L23771):**

```lm2
db\sql\postgresql_libpq\PQresultInstanceData(input_result input_proc)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Получите "instance data", если таковой имеется, для этого события.

</details>

**Реализация C:** [libpq-events.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=ru#line-165)

Источник: [libpq-events.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=ru#line-161) · [libpq-events.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.h&lang=ru#line-84) · [Адаптер LMX: db.lm2:23763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23763) · [libpq-events.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.h&lang=ru#line-85) · [Адаптер LMX: db.lm2:23763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23763)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresultInstanceData](https://www.postgresql.org/docs/18/libpq-events.html#LIBPQ-EVENTS-FUNCS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_0c74532658c20014"></a>
## `PQresultMemorySize`

PQresultMemorySize — возвращает общий объем пространства, выделенного для PGresult.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `const: @PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |

**Тип результата LMX:** `size_t`.

```c
extern size_t PQresultMemorySize ( const PGresult * res )
```

**Нативный результат:** `size_t`.

**Форма вызова [`PQresultMemorySize`](../db.lm2#L24597):**

```lm2
db\sql\postgresql_libpq\PQresultMemorySize(input_res)
```

<a id="worked-capi_0c74532658c20014"></a>
**Пример на LMX · `PQresultMemorySize`**

Сравним результат `PQresultMemorySize` с порогом 16, включая саму границу.

```lm2
size_t: measured := db\sql\postgresql_libpq\PQresultMemorySize(res)
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [fe-exec.c:669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-669)

Источник: [fe-exec.c:664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-664) · [libpq-fe.h:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-640) · [Адаптер LMX: db.lm2:24591](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24591)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresultMemorySize](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_25ba80f8b21d591c"></a>
## `PQresultSetInstanceData`

Устанавливает данные instance PGresult для предоставленной процедуры в data.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `proc` | `PGEventProc` | Зарегистрированный обработчик событий libpq, идентифицирующий прикладное состояние событий. † |
| `data` | `@` | Прикладное состояние, связываемое с этим соединением или результатом и указанным обработчиком событий. † |

**Тип результата LMX:** `int`.

```c
extern int PQresultSetInstanceData ( PGresult * result , PGEventProc proc , void * data )
```

**Нативный результат:** `int`.

**Форма вызова [`PQresultSetInstanceData`](../db.lm2#L23653):**

```lm2
db\sql\postgresql_libpq\PQresultSetInstanceData(input_result input_proc input_data)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Установите "instance data" для события в PGresult.
Возвращает ненулевое значение в случае успеха и ноль в случае неудачи.

</details>

**Реализация C:** [libpq-events.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=ru#line-142)

Источник: [libpq-events.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=ru#line-137) · [libpq-events.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.h&lang=ru#line-81) · [Адаптер LMX: db.lm2:23643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23643) · [libpq-events.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.h&lang=ru#line-82) · [Адаптер LMX: db.lm2:23643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23643)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresultSetInstanceData](https://www.postgresql.org/docs/18/libpq-events.html#LIBPQ-EVENTS-FUNCS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7caee68362a66b3e"></a>
## `PQresultStatus`

function доступа для object PGresult

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `const: @PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |

**Тип результата LMX:** `ExecStatusType`.

```c
extern ExecStatusType PQresultStatus ( const PGresult * res )
```

**Нативный результат:** `ExecStatusType`.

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

Передайте строку подключения к PostgreSQL в аргументах или переменных окружения PG*. По умолчанию выбрана база postgres. Лицензия примера — PostgreSQL AND BSD-3-Clause (SHA1/SHA2/MD5/snprintf support) AND ISC (inet_net_ntop/timingsafe_bcmp).

**Форма вызова [`PQresultStatus`](../db.lm2#L24537):**

```lm2
db\sql\postgresql_libpq\PQresultStatus(input_res)
```

<details>
<summary>Подробности из документации библиотеки</summary>

====== функции доступа для PGresult ========

</details>

**Реализация C:** [fe-exec.c:3442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3442)

Источник: [fe-exec.c:3439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3439) · [libpq-fe.h:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-581) · [Адаптер LMX: db.lm2:24531](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24531) · [libpq-fe.h:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-582) · [Адаптер LMX: db.lm2:24531](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24531) · [testlibpq.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq.c&lang=ru#line-53)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresultStatus](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_db30008ed106c43f"></a>
## `PQresultVerboseErrorMessage`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `const: @PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `verbosity` | `PGVerbosity` | Уровень подробности форматирования сообщений об ошибках PostgreSQL. † |
| `show_context` | `PGContextVisibility` | Правило включения контекста в сообщение об ошибке PostgreSQL. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQresultVerboseErrorMessage ( const PGresult * res , PGVerbosity verbosity , PGContextVisibility show_context )
```

**Нативный результат:** `char *`.

**Форма вызова [`PQresultVerboseErrorMessage`](../db.lm2#L23785):**

```lm2
db\sql\postgresql_libpq\PQresultVerboseErrorMessage(input_res input_verbosity input_show_context)
```

**Реализация C:** [fe-exec.c:3466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3466)

Источник: [libpq-fe.h:585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-585) · [Адаптер LMX: db.lm2:23776](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23776)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQresultVerboseErrorMessage](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-MAIN) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1574e6bb85dda079"></a>
## `PQsendClosePortal`

PQsendClosePortal Отправьте команду закрытия портала, но не ждите ее завершения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `portal` | `const: @char` | Имя серверного портала, обозначающего выполнение запроса или курсор. † |

**Тип результата LMX:** `int`.

```c
extern int PQsendClosePortal ( PGconn * conn , const char * portal )
```

**Результат:** 1 в случае успешной отправки 0 в случае ошибки (установлен conn->errorMessage)

**Форма вызова [`PQsendClosePortal`](../db.lm2#L22983):**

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

**Реализация C:** [fe-exec.c:2586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2586)

Источник: [fe-exec.c:2578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2578) · [libpq-fe.h:620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-620) · [Адаптер LMX: db.lm2:22974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22974)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendClosePortal](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_18d98ab5b962c8d6"></a>
## `PQsendClosePrepared`

PQsendClosePrepared Отправьте команду Close Statement, но не ждите ее завершения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `stmt` | `const: @char` | Имя подготовленного оператора на сервере; пустое имя выбирает безымянный оператор. † |

**Тип результата LMX:** `int`.

```c
extern int PQsendClosePrepared ( PGconn * conn , const char * stmt )
```

**Результат:** 1 в случае успешной отправки 0 в случае ошибки (установлен conn->errorMessage)

**Форма вызова [`PQsendClosePrepared`](../db.lm2#L23049):**

```lm2
db\sql\postgresql_libpq\PQsendClosePrepared(input_conn input_stmt)
```

**Реализация C:** [fe-exec.c:2573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2573)

Источник: [fe-exec.c:2565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2565) · [libpq-fe.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-619) · [Адаптер LMX: db.lm2:23040](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23040)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendClosePrepared](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_5769a7bbf6a50c23"></a>
## `PQsendDescribePortal`

PQsendDescribePortal Отправьте команду описания портала, но не ждите ее завершения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `portal` | `const: @char` | Имя серверного портала, обозначающего выполнение запроса или курсор. † |

**Тип результата LMX:** `int`.

```c
extern int PQsendDescribePortal ( PGconn * conn , const char * portal )
```

**Результат:** 1 в случае успешной отправки 0 в случае ошибки (установлен conn->errorMessage)

**Форма вызова [`PQsendDescribePortal`](../db.lm2#L22991):**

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

**Реализация C:** [fe-exec.c:2521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2521)

Источник: [fe-exec.c:2513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2513) · [libpq-fe.h:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-614) · [Адаптер LMX: db.lm2:22974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22974)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendDescribePortal](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_45aaef07403f834e"></a>
## `PQsendDescribePrepared`

PQsendDescribePrepared Отправьте команду описания оператора, но не ждите ее завершения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `stmt` | `const: @char` | Имя подготовленного оператора на сервере; пустое имя выбирает безымянный оператор. † |

**Тип результата LMX:** `int`.

```c
extern int PQsendDescribePrepared ( PGconn * conn , const char * stmt )
```

**Результат:** 1 в случае успешной отправки 0 в случае ошибки (установлен conn->errorMessage)

**Форма вызова [`PQsendDescribePrepared`](../db.lm2#L23057):**

```lm2
db\sql\postgresql_libpq\PQsendDescribePrepared(input_conn input_stmt)
```

**Реализация C:** [fe-exec.c:2508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2508)

Источник: [fe-exec.c:2500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-2500) · [libpq-fe.h:613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-613) · [Адаптер LMX: db.lm2:23040](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23040)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendDescribePrepared](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_dc3d7031404d37d9"></a>
## `PQsendFlushRequest`

PQsendFlushRequest Отправьте серверу запрос на очистку buffer. Полезно в режиме конвейера, когда точка синхронизации нежелательна.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQsendFlushRequest ( PGconn * conn )
```

**Нативный результат:** `int`.

**Форма вызова [`PQsendFlushRequest`](../db.lm2#L24215):**

```lm2
db\sql\postgresql_libpq\PQsendFlushRequest(input_conn)
```

**Реализация C:** [fe-exec.c:3402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3402)

Источник: [fe-exec.c:3396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3396) · [libpq-fe.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-540) · [Адаптер LMX: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24146)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendFlushRequest](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_500ec2cf085a9f76"></a>
## `PQsendPipelineSync`

PQsendPipelineSync Отправка сообщения синхронизации как часть конвейера без сброса на сервер.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQsendPipelineSync ( PGconn * conn )
```

**Нативный результат:** `int`.

**Форма вызова [`PQsendPipelineSync`](../db.lm2#L24221):**

```lm2
db\sql\postgresql_libpq\PQsendPipelineSync(input_conn)
```

**Реализация C:** [fe-exec.c:3313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3313)

Источник: [fe-exec.c:3308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3308) · [libpq-fe.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-541) · [Адаптер LMX: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24146)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendPipelineSync](https://www.postgresql.org/docs/18/libpq-pipeline-mode.html#LIBPQ-PIPELINE-FUNCTIONS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_f7b62e287666405b"></a>
## `PQsendPrepare`

PQsendPrepare Отправьте сообщение синтаксического анализа, но не ждите его завершения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `stmtName` | `const: @char` | Имя подготовленного оператора на сервере; пустое имя выбирает безымянный оператор. † |
| `query` | `const: @char` | Текст SQL-команды, передаваемый PostgreSQL для подготовки или выполнения. † |
| `nParams` | `int` | Число SQL-параметров, описанных сопровождающими массивами параметров. † |
| `paramTypes` | `const: @Oid` | Массив OID типов PostgreSQL для SQL-параметров; неуказанный тип определяется сервером. † |

**Тип результата LMX:** `int`.

```c
extern int PQsendPrepare ( PGconn * conn , const char * stmtName , const char * query , int nParams , const Oid * paramTypes )
```

**Результат:** 1 в случае успешной отправки 0 в случае ошибки (установлен conn->errorMessage)

**Форма вызова [`PQsendPrepare`](../db.lm2#L23163):**

```lm2
db\sql\postgresql_libpq\PQsendPrepare(input_conn input_stmtName input_query input_nParams input_paramTypes)
```

**Реализация C:** [fe-exec.c:1553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1553)

Источник: [fe-exec.c:1545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1545) · [libpq-fe.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-518) · [Адаптер LMX: db.lm2:23148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23148)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendPrepare](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_21d3c3e6b8fb80da"></a>
## `PQsendQuery`

Интерфейс для множественных результатов или асинхронных запросов

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `query` | `const: @char` | Текст SQL-команды, передаваемый PostgreSQL для подготовки или выполнения. † |

**Тип результата LMX:** `int`.

```c
extern int PQsendQuery ( PGconn * conn , const char * query )
```

**Результат:** 1 в случае успешной отправки 0 в случае ошибки (установлен conn->errorMessage)

PQsendQueryContinue — это неэкспортируемая версия, которая ведет себя идентично, за исключением того, что она не сбрасывает conn->errorMessage.

**Форма вызова [`PQsendQuery`](../db.lm2#L23024):**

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

**Реализация C:** [fe-exec.c:1433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1433)

Источник: [fe-exec.c:1422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1422) · [libpq-fe.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-506) · [Адаптер LMX: db.lm2:23014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23014) · [libpq-fe.h:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-509) · [Адаптер LMX: db.lm2:23014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23014)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendQuery](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_f666e02076d960fb"></a>
## `PQsendQueryParams`

PQsendQueryParams Как и PQsendQuery, но использует расширенный протокол запросов, чтобы можно было передавать parameter.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `command` | `const: @char` | Текст SQL-команды, передаваемый PostgreSQL для подготовки или выполнения. † |
| `nParams` | `int` | Число SQL-параметров, описанных сопровождающими массивами параметров. † |
| `paramTypes` | `const: @Oid` | Массив OID типов PostgreSQL для SQL-параметров; неуказанный тип определяется сервером. † |
| `paramValues` | `const_char_ptr_const_ptr` | Массив адресов значений параметров; элемент NULL означает SQL NULL, остальные значения имеют соответствующий текстовый или двоичный формат. † |
| `paramLengths` | `const: @int` | Длины двоичных значений SQL-параметров в байтах; текстовые параметры используют строки с завершающим нулём. † |
| `paramFormats` | `const: @int` | Коды формата каждого параметра: 0 — текстовый, 1 — двоичный. † |
| `resultFormat` | `int` | Запрошенный формат полей результата: 0 — текстовый, 1 — двоичный. † |

**Тип результата LMX:** `int`.

```c
extern int PQsendQueryParams ( PGconn * conn , const char * command , int nParams , const Oid * paramTypes , const char * const * paramValues , const int * paramLengths , const int * paramFormats , int resultFormat )
```

**Нативный результат:** `int`.

**Форма вызова [`PQsendQueryParams`](../db.lm2#L23280):**

```lm2
db\sql\postgresql_libpq\PQsendQueryParams(input_conn input_command input_nParams input_paramTypes input_paramValues input_paramLengths input_paramFormats input_resultFormat)
```

**Реализация C:** [fe-exec.c:1509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1509)

Источник: [fe-exec.c:1504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1504) · [libpq-fe.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-510) · [Адаптер LMX: db.lm2:23258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23258)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendQueryParams](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_58f09a7b71f4a2ea"></a>
## `PQsendQueryPrepared`

PQsendQueryPrepared Как и PQsendQuery, но выполняет заранее подготовленный оператор, используя расширенный протокол запроса, чтобы мы могли передавать parameter.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `stmtName` | `const: @char` | Имя подготовленного оператора на сервере; пустое имя выбирает безымянный оператор. † |
| `nParams` | `int` | Число SQL-параметров, описанных сопровождающими массивами параметров. † |
| `paramValues` | `const_char_ptr_const_ptr` | Массив адресов значений параметров; элемент NULL означает SQL NULL, остальные значения имеют соответствующий текстовый или двоичный формат. † |
| `paramLengths` | `const: @int` | Длины двоичных значений SQL-параметров в байтах; текстовые параметры используют строки с завершающим нулём. † |
| `paramFormats` | `const: @int` | Коды формата каждого параметра: 0 — текстовый, 1 — двоичный. † |
| `resultFormat` | `int` | Запрошенный формат полей результата: 0 — текстовый, 1 — двоичный. † |

**Тип результата LMX:** `int`.

```c
extern int PQsendQueryPrepared ( PGconn * conn , const char * stmtName , int nParams , const char * const * paramValues , const int * paramLengths , const int * paramFormats , int resultFormat )
```

**Нативный результат:** `int`.

**Форма вызова [`PQsendQueryPrepared`](../db.lm2#L23229):**

```lm2
db\sql\postgresql_libpq\PQsendQueryPrepared(input_conn input_stmtName input_nParams input_paramValues input_paramLengths input_paramFormats input_resultFormat)
```

**Реализация C:** [fe-exec.c:1650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1650)

Источник: [fe-exec.c:1644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1644) · [libpq-fe.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-521) · [Адаптер LMX: db.lm2:23209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23209)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Подготовленный запрос](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%B4%D0%B3%D0%BE%D1%82%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%BD%D1%8B%D0%B9_%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsendQueryPrepared](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_49d20a699dab8821"></a>
## `PQserverVersion`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `const: @PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQserverVersion ( const PGconn * conn )
```

**Нативный результат:** `int`.

**Форма вызова [`PQserverVersion`](../db.lm2#L24467):**

```lm2
db\sql\postgresql_libpq\PQserverVersion(input_conn)
```

**Реализация C:** [fe-connect.c:7634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7634)

Источник: [libpq-fe.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-413) · [Адаптер LMX: db.lm2:24421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24421)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQserverVersion](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_4862c38c91fee26c"></a>
## `PQsetAuthDataHook`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hook` | `PQauthDataHook_type` | Прикладной обработчик предоставления дополнительных данных аутентификации, например учётных данных OAuth. † |

```c
extern void PQsetAuthDataHook ( PQauthDataHook_type hook )
```

**Нативный результат:** `void`.

**Форма вызова [`PQsetAuthDataHook`](../db.lm2#L22416):**

```lm2
db\sql\postgresql_libpq\PQsetAuthDataHook(input_hook)
```

**Реализация C:** [fe-auth.c:1597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-auth.c&lang=ru#line-1597)

Источник: [libpq-fe.h:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-815) · [Адаптер LMX: db.lm2:22411](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22411)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetAuthDataHook](https://www.postgresql.org/docs/18/libpq-oauth.html#LIBPQ-OAUTH-AUTHDATA-HOOKS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_27d2dc7177d1c7fd"></a>
## `PQsetChunkedRowsMode`

Выбор режима обработки результатов по частям

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `chunkSize` | `int` | Максимальное число строк результата, выдаваемых вместе одной порцией. † |

**Тип результата LMX:** `int`.

```c
extern int PQsetChunkedRowsMode ( PGconn * conn , int chunkSize )
```

**Нативный результат:** `int`.

**Форма вызова [`PQsetChunkedRowsMode`](../db.lm2#L23368):**

```lm2
db\sql\postgresql_libpq\PQsetChunkedRowsMode(input_conn input_chunkSize)
```

**Реализация C:** [fe-exec.c:1982](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1982)

Источник: [fe-exec.c:1978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1978) · [libpq-fe.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-529) · [Адаптер LMX: db.lm2:23360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23360)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetChunkedRowsMode](https://www.postgresql.org/docs/18/libpq-single-row-mode.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_c0ec5f7560a1f09c"></a>
## `PQsetClientEncoding`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `encoding` | `const: @char` | Имя кодировки обмена текстом между клиентом и сервером. † |

**Тип результата LMX:** `int`.

```c
extern int PQsetClientEncoding ( PGconn * conn , const char * encoding )
```

**Нативный результат:** `int`.

**Форма вызова [`PQsetClientEncoding`](../db.lm2#L22946):**

```lm2
db\sql\postgresql_libpq\PQsetClientEncoding(input_conn input_encoding)
```

**Реализация C:** [fe-connect.c:7742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7742)

Источник: [libpq-fe.h:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-422) · [Адаптер LMX: db.lm2:22939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22939)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetClientEncoding](https://www.postgresql.org/docs/18/libpq-control.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_d6ef48a0451aaa70"></a>
## `PQsetErrorContextVisibility`

Установите видимость CONTEXT для PQerrorMessage и PQresultErrorMessage.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `show_context` | `PGContextVisibility` | Правило включения контекста в сообщение об ошибке PostgreSQL. † |

**Тип результата LMX:** `PGContextVisibility`.

```c
extern PGContextVisibility PQsetErrorContextVisibility ( PGconn * conn , PGContextVisibility show_context )
```

**Нативный результат:** `PGContextVisibility`.

**Форма вызова [`PQsetErrorContextVisibility`](../db.lm2#L22849):**

```lm2
db\sql\postgresql_libpq\PQsetErrorContextVisibility(input_conn input_show_context)
```

**Реализация C:** [fe-connect.c:7796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7796)

Источник: [libpq-fe.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-449) · [Адаптер LMX: db.lm2:22841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22841) · [libpq-fe.h:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-450) · [Адаптер LMX: db.lm2:22841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22841)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetErrorContextVisibility](https://www.postgresql.org/docs/18/libpq-control.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_07be57f94f2e4840"></a>
## `PQsetErrorVerbosity`

Установите уровень детализации для PQerrorMessage и PQresultErrorMessage.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `verbosity` | `PGVerbosity` | Уровень подробности форматирования сообщений об ошибках PostgreSQL. † |

**Тип результата LMX:** `PGVerbosity`.

```c
extern PGVerbosity PQsetErrorVerbosity ( PGconn * conn , PGVerbosity verbosity )
```

**Нативный результат:** `PGVerbosity`.

**Форма вызова [`PQsetErrorVerbosity`](../db.lm2#L22894):**

```lm2
db\sql\postgresql_libpq\PQsetErrorVerbosity(input_conn input_verbosity)
```

**Реализация C:** [fe-connect.c:7784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7784)

Источник: [libpq-fe.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-446) · [Адаптер LMX: db.lm2:22886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22886) · [libpq-fe.h:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-447) · [Адаптер LMX: db.lm2:22886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22886)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetErrorVerbosity](https://www.postgresql.org/docs/18/libpq-control.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_dae8f0e0d686e8d4"></a>
## `PQsetInstanceData`

Устанавливает данные instance PGconn для предоставленной процедуры в data.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `proc` | `PGEventProc` | Зарегистрированный обработчик событий libpq, идентифицирующий прикладное состояние событий. † |
| `data` | `@` | Прикладное состояние, связываемое с этим соединением или результатом и указанным обработчиком событий. † |

**Тип результата LMX:** `int`.

```c
extern int PQsetInstanceData ( PGconn * conn , PGEventProc proc , void * data )
```

**Нативный результат:** `int`.

**Форма вызова [`PQsetInstanceData`](../db.lm2#L22881):**

```lm2
db\sql\postgresql_libpq\PQsetInstanceData(input_conn input_proc input_data)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Установите "instance data" для события в PGconn.
Возвращает ненулевое значение в случае успеха и ноль в случае неудачи.

</details>

**Реализация C:** [libpq-events.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=ru#line-98)

Источник: [libpq-events.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.c&lang=ru#line-93) · [libpq-events.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.h&lang=ru#line-75) · [Адаптер LMX: db.lm2:22871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22871) · [libpq-events.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-events.h&lang=ru#line-76) · [Адаптер LMX: db.lm2:22871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22871)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetInstanceData](https://www.postgresql.org/docs/18/libpq-events.html#LIBPQ-EVENTS-FUNCS) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_9d0efff01db42379"></a>
## `PQsetNoticeProcessor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `proc` | `PQnoticeProcessor` | Обработчик приложения, получающий уведомления PostgreSQL текстом или структурированным результатом. † |
| `arg` | `@` | Контекст приложения, передаваемый обработчику уведомлений. † |

**Тип результата LMX:** `PQnoticeProcessor`.

```c
extern PQnoticeProcessor PQsetNoticeProcessor ( PGconn * conn , PQnoticeProcessor proc , void * arg )
```

**Нативный результат:** `PQnoticeProcessor`.

**Форма вызова [`PQsetNoticeProcessor`](../db.lm2#L22908):**

```lm2
db\sql\postgresql_libpq\PQsetNoticeProcessor(input_conn input_proc input_arg)
```

**Реализация C:** [fe-connect.c:7825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7825)

Источник: [libpq-fe.h:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-457) · [Адаптер LMX: db.lm2:22899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22899)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetNoticeProcessor](https://www.postgresql.org/docs/18/libpq-notice-processing.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7052b33d44523309"></a>
## `PQsetNoticeReceiver`

Переопределить процедуры обработки уведомлений по умолчанию

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `proc` | `PQnoticeReceiver` | Обработчик приложения, получающий уведомления PostgreSQL текстом или структурированным результатом. † |
| `arg` | `@` | Контекст приложения, передаваемый обработчику уведомлений. † |

**Тип результата LMX:** `PQnoticeReceiver`.

```c
extern PQnoticeReceiver PQsetNoticeReceiver ( PGconn * conn , PQnoticeReceiver proc , void * arg )
```

**Нативный результат:** `PQnoticeReceiver`.

**Форма вызова [`PQsetNoticeReceiver`](../db.lm2#L22923):**

```lm2
db\sql\postgresql_libpq\PQsetNoticeReceiver(input_conn input_proc input_arg)
```

**Реализация C:** [fe-connect.c:7808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7808)

Источник: [libpq-fe.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-453) · [Адаптер LMX: db.lm2:22913](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22913) · [libpq-fe.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-454) · [Адаптер LMX: db.lm2:22913](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22913)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetNoticeReceiver](https://www.postgresql.org/docs/18/libpq-notice-processing.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7d50885762e6316c"></a>
## `PQsetResultAttrs`

PQsetResultAttrs

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `numAttributes` | `int` | Число переданных описаний столбцов результата. † |
| `attDescs` | `@PGresAttDesc` | Описания столбцов результата с именами, идентификаторами таблиц и типов, размерами и форматами. † |

**Тип результата LMX:** `int`.

```c
extern int PQsetResultAttrs ( PGresult * res , int numAttributes , PGresAttDesc * attDescs )
```

**Нативный результат:** `int`.

**Форма вызова [`PQsetResultAttrs`](../db.lm2#L23689):**

```lm2
db\sql\postgresql_libpq\PQsetResultAttrs(input_res input_numAttributes input_attDescs)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Установите атрибуты для данного результата.  Эта function завершается с ошибкой, если в предоставленном результате уже содержатся атрибуты.  Вызов игнорируется, если numAttributes равен нулю или attDescs равен NULL.  Если function завершается неудачно, она возвращает ноль.  Если function завершается успешно, она возвращает ненулевое значение.

</details>

**Реализация C:** [fe-exec.c:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-250)

Источник: [fe-exec.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-240) · [libpq-fe.h:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-638) · [Адаптер LMX: db.lm2:23678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23678)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: SQL](https://ru.wikipedia.org/wiki/SQL) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetResultAttrs](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_841abab3e29dbefb"></a>
## `PQsetSSLKeyPassHook_OpenSSL`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hook` | `PQsslKeyPassHook_OpenSSL_type` | Прикладной обработчик предоставления пароля зашифрованного закрытого ключа TLS. † |

```c
extern void PQsetSSLKeyPassHook_OpenSSL ( PQsslKeyPassHook_OpenSSL_type hook )
```

**Нативный результат:** `void`.

**Форма вызова [`PQsetSSLKeyPassHook_OpenSSL`](../db.lm2#L22486):**

```lm2
db\sql\postgresql_libpq\PQsetSSLKeyPassHook_OpenSSL(input_hook)
```

**Реализация C — варианты исходников:** [fe-secure-openssl.c:1960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=ru#line-1960) · [fe-secure.c:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-491)

Источник: [libpq-fe.h:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-830) · [Адаптер LMX: db.lm2:22481](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22481)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetSSLKeyPassHook_OpenSSL](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_08731f9fe29d51bf"></a>
## `PQsetSingleRowMode`

Выбор режима построчной обработки

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQsetSingleRowMode ( PGconn * conn )
```

**Нативный результат:** `int`.

**Форма вызова [`PQsetSingleRowMode`](../db.lm2#L24227):**

```lm2
db\sql\postgresql_libpq\PQsetSingleRowMode(input_conn)
```

**Реализация C:** [fe-exec.c:1965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1965)

Источник: [fe-exec.c:1961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-1961) · [libpq-fe.h:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-528) · [Адаптер LMX: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24146)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetSingleRowMode](https://www.postgresql.org/docs/18/libpq-single-row-mode.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1c5cd23286110e49"></a>
## `PQsetTraceFlags`

редактировать части некоторых сообщений для тестирования фреймворков

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `flags` | `int` | Битовая маска выбора копируемого содержимого результата либо деталей трассировки протокола согласно этой операции. † |

```c
extern void PQsetTraceFlags ( PGconn * conn , int flags )
```

**Нативный результат:** `void`.

**Форма вызова [`PQsetTraceFlags`](../db.lm2#L23411):**

```lm2
db\sql\postgresql_libpq\PQsetTraceFlags(input_conn input_flags)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Установить flag для текущего сеанса трассировки

</details>

**Реализация C:** [fe-trace.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-trace.c&lang=ru#line-64)

Источник: [fe-trace.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-trace.c&lang=ru#line-62) · [libpq-fe.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-479) · [Адаптер LMX: db.lm2:23403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23403) · [libpq-fe.h:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-481) · [Адаптер LMX: db.lm2:23403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23403)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetTraceFlags](https://www.postgresql.org/docs/18/libpq-control.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_07cb86e3c1e643f5"></a>
## `PQsetdbLogin`

---------------- PQsetdbLogin

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pghost` | `const: @char` | Имя или адрес сервера PostgreSQL либо каталог сокета Unix. † |
| `pgport` | `const: @char` | Номер порта сервера, заданный текстом. † |
| `pgoptions` | `const: @char` | Параметры командной строки сервера, передаваемые при открытии сеанса PostgreSQL. † |
| `pgtty` | `const: @char` | Устаревший параметр подключения tty, сохранённый для совместимости API. † |
| `dbName` | `const: @char` | Имя базы PostgreSQL для подключения. † |
| `login` | `const: @char` | Имя роли или пользователя PostgreSQL для аутентификации либо обработки пароля. † |
| `pwd` | `const: @char` | Пароль для аутентификации соединения PostgreSQL. † |

**Тип результата LMX:** `@PGconn`.

```c
extern PGconn * PQsetdbLogin ( const char * pghost , const char * pgport , const char * pgoptions , const char * pgtty , const char * dbName , const char * login , const char * pwd )
```

**Нативный результат:** `PGconn *`.

**Форма вызова [`PQsetdbLogin`](../db.lm2#L22565):**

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

**Реализация C:** [fe-connect.c:2231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-2231)

Источник: [fe-connect.c:2218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-2218) · [libpq-fe.h:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-334) · [Адаптер LMX: db.lm2:22553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22553)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetdbLogin](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_e2ff0b29dce9a641"></a>
## `PQsetnonblocking`

Установить блокирующее/неблокирующее соединение с серверной частью

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `arg` | `int` | Признак перевода соединения libpq в неблокирующий режим. † |

**Тип результата LMX:** `int`.

```c
extern int PQsetnonblocking ( PGconn * conn , int arg )
```

**Нативный результат:** `int`.

**Форма вызова [`PQsetnonblocking`](../db.lm2#L23356):**

```lm2
db\sql\postgresql_libpq\PQsetnonblocking(input_conn input_arg)
```

<details>
<summary>Подробности из документации библиотеки</summary>

PQsetnonblocking:
устанавливает неблокируемое соединение с базой данных PGconn, если аргумент имеет значение true, или блокирует его, если аргумент имеет значение false. Это не защитит вас от PQexec(), вы будете в безопасности только при использовании неблокирующего API.
Необходимо вызывать только при подключенном соединении с базой данных.

</details>

**Реализация C:** [fe-exec.c:3975](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3975)

Источник: [fe-exec.c:3968](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-3968) · [libpq-fe.h:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-558) · [Адаптер LMX: db.lm2:23348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23348) · [libpq-fe.h:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-559) · [Адаптер LMX: db.lm2:23348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23348)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetnonblocking](https://www.postgresql.org/docs/18/libpq-async.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a60a9700a3175403"></a>
## `PQsetvalue`

Устанавливает значение для field кортежа. tup_num должен быть меньше или равен PQntuples(res). Если он равен, создается новый кортеж и добавляется к результату. Возвращает ненулевое значение в случае успеха и ноль в случае неудачи. (В случае сбоя мы сообщаем о конкретной проблеме через pqInternalNotice.)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@PGresult` | Результат команды PostgreSQL: состояние, сведения о столбцах и возвращённые строки. † |
| `tup_num` | `int` | Индекс строки результата запроса, начиная с нуля. † |
| `field_num` | `int` | Индекс столбца результата запроса, начиная с нуля. † |
| `value` | `@char` | Новое содержимое выбранной ячейки результата; NULL означает SQL NULL. † |
| `len` | `int` | Длина переданного содержимого ячейки результата в байтах. † |

**Тип результата LMX:** `int`.

```c
extern int PQsetvalue ( PGresult * res , int tup_num , int field_num , char * value , int len )
```

**Нативный результат:** `int`.

**Форма вызова [`PQsetvalue`](../db.lm2#L23673):**

```lm2
db\sql\postgresql_libpq\PQsetvalue(input_res input_tup_num input_field_num input_value input_len)
```

**Реализация C:** [fe-exec.c:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-453)

Источник: [fe-exec.c:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-445) · [libpq-fe.h:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-641) · [Адаптер LMX: db.lm2:23658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23658)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsetvalue](https://www.postgresql.org/docs/18/libpq-misc.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_0973d5d1bdfcd4a4"></a>
## `PQsocket`

В Windows значения socket являются unsigned, а недопустимое значение socket (INVALID_SOCKET) — ~0, что при сравнении равно -1 (без предупреждения compiler). В идеале мы должны возвращать unsigned значение для PQsocket() в Windows, но это приведет к тому, что return value function будет отличаться от Unix, поэтому мы просто возвращаем -1 для недопустимых socket. http://msdn.microsoft.com/en-us/library/windows/desktop/cc507522%28v=vs.85%29.aspx http://stackoverflow.com/questions/10817252/why-is-invalid-socket-defined-as-0-in-winsock2-h-c

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `const: @PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQsocket ( const PGconn * conn )
```

**Нативный результат:** `int`.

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

**Форма вызова [`PQsocket`](../db.lm2#L24475):**

```lm2
db\sql\postgresql_libpq\PQsocket(input_conn)
```

**Реализация C:** [fe-connect.c:7670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7670)

Источник: [fe-connect.c:7660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7660) · [libpq-fe.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-415) · [Адаптер LMX: db.lm2:24421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24421) · [testlibpq2.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq2.c&lang=ru#line-117)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsocket](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_7c0046fbe1bb1c37"></a>
## `PQsocketPoll`

Опрос socket на чтение и/или запись с дополнительным timeout

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `int` | Сокет соединения, готовность которого проверяется. † |
| `forRead` | `int` | Признак ожидания готовности сокета к чтению. † |
| `forWrite` | `int` | Признак ожидания готовности сокета к записи. † |
| `end_time` | `pg_usec_time_t` | Абсолютный срок ожидания в микросекундном представлении времени, возвращаемом PQgetCurrentTimeUSec. † |

**Тип результата LMX:** `int`.

```c
extern int PQsocketPoll ( int sock , int forRead , int forWrite , pg_usec_time_t end_time )
```

**Нативный результат:** `int`.

**Форма вызова [`PQsocketPoll`](../db.lm2#L22738):**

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

**Реализация C:** [fe-misc.c:1285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-1285)

Источник: [fe-misc.c:1273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-misc.c&lang=ru#line-1273) · [libpq-fe.h:711](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-711) · [Адаптер LMX: db.lm2:22727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22727) · [libpq-fe.h:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-712) · [Адаптер LMX: db.lm2:22727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22727)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsocketPoll](https://www.postgresql.org/docs/18/libpq-connect.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_e13bce1f165db1d9"></a>
## `PQsslAttribute`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `attribute_name` | `const: @char` | Имя атрибута соединения TLS для получения. † |

**Тип результата LMX:** `const: @char`.

```c
extern const char * PQsslAttribute ( PGconn * conn , const char * attribute_name )
```

**Нативный результат:** `const char *`.

**Форма вызова [`PQsslAttribute`](../db.lm2#L22935):**

```lm2
db\sql\postgresql_libpq\PQsslAttribute(input_conn input_attribute_name)
```

**Реализация C — варианты исходников:** [fe-secure-openssl.c:1703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=ru#line-1703) · [fe-secure.c:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-464)

Источник: [libpq-fe.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-427) · [Адаптер LMX: db.lm2:22928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22928)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsslAttribute](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_168a90da81afb603"></a>
## `PQsslAttributeNames`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `const_char_ptr_const_ptr`.

```c
extern const char * const * PQsslAttributeNames ( PGconn * conn )
```

**Нативный результат:** `const char * const *`.

**Форма вызова [`PQsslAttributeNames`](../db.lm2#L24142):**

```lm2
db\sql\postgresql_libpq\PQsslAttributeNames(input_conn)
```

**Реализация C — варианты исходников:** [fe-secure-openssl.c:1676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=ru#line-1676) · [fe-secure.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-470)

Источник: [libpq-fe.h:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-428) · [Адаптер LMX: db.lm2:24137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24137)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsslAttributeNames](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_6437f8275ec19391"></a>
## `PQsslInUse`

SSL информационные function

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `int`.

```c
extern int PQsslInUse ( PGconn * conn )
```

**Нативный результат:** `int`.

**Форма вызова [`PQsslInUse`](../db.lm2#L24233):**

```lm2
db\sql\postgresql_libpq\PQsslInUse(input_conn)
```

**Реализация C:** [fe-secure.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-103)

Источник: [libpq-fe.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-424) · [Адаптер LMX: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24146) · [libpq-fe.h:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-425) · [Адаптер LMX: db.lm2:24146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24146)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsslInUse](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_ebbc602c948bdeef"></a>
## `PQsslStruct`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `struct_name` | `const: @char` | Имя реализации TLS для выбора структуры соединения конкретной реализации. † |

**Тип результата LMX:** `@`.

```c
extern void * PQsslStruct ( PGconn * conn , const char * struct_name )
```

**Нативный результат:** `void *`.

**Форма вызова [`PQsslStruct`](../db.lm2#L23099):**

```lm2
db\sql\postgresql_libpq\PQsslStruct(input_conn input_struct_name)
```

**Реализация C — варианты исходников:** [fe-secure-openssl.c:1666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure-openssl.c&lang=ru#line-1666) · [fe-secure.c:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-secure.c&lang=ru#line-458)

Источник: [libpq-fe.h:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-426) · [Адаптер LMX: db.lm2:23092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23092)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQsslStruct](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_9b2050117e282cc1"></a>
## `PQstatus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `const: @PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `ConnStatusType`.

```c
extern ConnStatusType PQstatus ( const PGconn * conn )
```

**Нативный результат:** `ConnStatusType`.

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

**Форма вызова [`PQstatus`](../db.lm2#L24399):**

```lm2
db\sql\postgresql_libpq\PQstatus(input_conn)
```

**Реализация C:** [fe-connect.c:7581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7581)

Источник: [libpq-fe.h:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-407) · [Адаптер LMX: db.lm2:24394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24394) · [testlibpq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fpostgresql%2Fsrc%2Ftest%2Fexamples%2Ftestlibpq.c&lang=ru#line-44)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQstatus](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_9c441e6a6aa680d9"></a>
## `PQtrace`

=== в fe-trace.c ===

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `debug_port` | `@FILE` | Файловый поток C, используемый операцией. † |

```c
extern void PQtrace ( PGconn * conn , FILE * debug_port )
```

**Нативный результат:** `void`.

**Форма вызова [`PQtrace`](../db.lm2#L23554):**

```lm2
db\sql\postgresql_libpq\PQtrace(input_conn input_debug_port)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Включить трассировку

</details>

**Реализация C:** [fe-trace.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-trace.c&lang=ru#line-35)

Источник: [fe-trace.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-trace.c&lang=ru#line-33) · [libpq-fe.h:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-472) · [Адаптер LMX: db.lm2:23547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23547) · [libpq-fe.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-473) · [Адаптер LMX: db.lm2:23547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23547)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQtrace](https://www.postgresql.org/docs/18/libpq-control.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_aaca8b2eac1f832c"></a>
## `PQtransactionStatus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `const: @PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `PGTransactionStatusType`.

```c
extern PGTransactionStatusType PQtransactionStatus ( const PGconn * conn )
```

**Нативный результат:** `PGTransactionStatusType`.

**Форма вызова [`PQtransactionStatus`](../db.lm2#L24408):**

```lm2
db\sql\postgresql_libpq\PQtransactionStatus(input_conn)
```

**Реализация C:** [fe-connect.c:7589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7589)

Источник: [libpq-fe.h:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-408) · [Адаптер LMX: db.lm2:24403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24403)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Транзакция (информатика)](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B0%D0%BD%D0%B7%D0%B0%D0%BA%D1%86%D0%B8%D1%8F_%28%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQtransactionStatus](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_accd3a7c7c3ee010"></a>
## `PQtty`

Больше ничего не делает, но function осталась для обратной совместимости API.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `const: @PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQtty ( const PGconn * conn )
```

**Нативный результат:** `char *`.

**Форма вызова [`PQtty`](../db.lm2#L24521):**

```lm2
db\sql\postgresql_libpq\PQtty(input_conn)
```

**Реализация C:** [fe-connect.c:7565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7565)

Источник: [fe-connect.c:7560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7560) · [libpq-fe.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-405) · [Адаптер LMX: db.lm2:24479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24479)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQtty](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_6336daac7f012c89"></a>
## `PQunescapeBytea`

PQunescapeBytea — преобразует строковое представление байта с нулевым завершением, strtext, в двоичное, заполняя buffer. Он возвращает pointer на buffer (или NULL в случае ошибки) и размер buffer в retbuflen. pointer впоследствии может быть использован в качестве argument function PQfreemem.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `strtext` | `const: @uchar` | Текстовое SQL-представление bytea для декодирования в исходные байты. † |
| `retbuflen` | `@size_t` | Принимает число декодированных двоичных байтов. † |

**Тип результата LMX:** `@uchar`.

```c
extern unsigned char * PQunescapeBytea ( const unsigned char * strtext , size_t * retbuflen )
```

**Нативный результат:** `unsigned char *`.

**Форма вызова [`PQunescapeBytea`](../db.lm2#L22708):**

```lm2
db\sql\postgresql_libpq\PQunescapeBytea(input_strtext input_retbuflen)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Производятся следующие преобразования:
\\ == ASCII 92 == \ == byte, значение которого = ooo (ooo — восьмеричное число) == x (x — любой символ, не соответствующий указанным выше преобразованиям)

</details>

**Реализация C:** [fe-exec.c:4631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4631)

Источник: [fe-exec.c:4618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-exec.c&lang=ru#line-4618) · [libpq-fe.h:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-652) · [Адаптер LMX: db.lm2:22698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22698)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQunescapeBytea](https://www.postgresql.org/docs/18/libpq-exec.html#LIBPQ-EXEC-ESCAPE-STRING) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_b020f1a8a3c32deb"></a>
## `PQuntrace`

Отключить отслеживание

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

```c
extern void PQuntrace ( PGconn * conn )
```

**Нативный результат:** `void`.

**Форма вызова [`PQuntrace`](../db.lm2#L24322):**

```lm2
db\sql\postgresql_libpq\PQuntrace(input_conn)
```

**Реализация C:** [fe-trace.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-trace.c&lang=ru#line-49)

Источник: [fe-trace.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-trace.c&lang=ru#line-47) · [libpq-fe.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-474) · [Адаптер LMX: db.lm2:24305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24305)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQuntrace](https://www.postgresql.org/docs/18/libpq-control.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_d1d4ae74e15e059b"></a>
## `PQuser`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `const: @PGconn` | Соединение с PostgreSQL и состояние его протокола. † |

**Тип результата LMX:** `@char`.

```c
extern char * PQuser ( const PGconn * conn )
```

**Нативный результат:** `char *`.

**Форма вызова [`PQuser`](../db.lm2#L24526):**

```lm2
db\sql\postgresql_libpq\PQuser(input_conn)
```

**Реализация C:** [fe-connect.c:7486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-connect.c&lang=ru#line-7486)

Источник: [libpq-fe.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-400) · [Адаптер LMX: db.lm2:24479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24479)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Документация: PQuser](https://www.postgresql.org/docs/18/libpq-status.html) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_b73d4797df732f6b"></a>
## `lo_close`

lo_close закрывает существующий большой object.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `fd` | `int` | Дескриптор открытого большого объекта PostgreSQL в рамках соединения. † |

**Тип результата LMX:** `int`.

```c
extern int lo_close ( PGconn * conn , int fd )
```

**Нативный результат:** `int`.

**Форма вызова [`lo_close`](../db.lm2#L23380):**

```lm2
db\sql\postgresql_libpq\lo_close(input_conn input_fd)
```

<details>
<summary>Подробности из документации библиотеки</summary>

возвращает 0 в случае успеха. Возвращает -1 в случае неудачи.

</details>

**Реализация C:** [fe-lobj.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-96)

Источник: [fe-lobj.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-88) · [libpq-fe.h:690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-690) · [Адаптер LMX: db.lm2:23372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23372)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_5d119dfa6bd9dafe"></a>
## `lo_creat`

lo_creat создать новый большой object, режим игнорируется (когда-то он использовался)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `mode` | `int` | Флаги доступа к большому объекту, выбирающие чтение и/или запись. † |

**Тип результата LMX:** `Oid`.

```c
extern Oid lo_creat ( PGconn * conn , int mode )
```

**Нативный результат:** `Oid`.

**Форма вызова [`lo_creat`](../db.lm2#L23423):**

```lm2
db\sql\postgresql_libpq\lo_creat(input_conn input_mode)
```

<details>
<summary>Подробности из документации библиотеки</summary>

возвращает oid созданного большого object или InvalidOid в случае сбоя

</details>

**Реализация C:** [fe-lobj.c:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-438)

Источник: [fe-lobj.c:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-429) · [libpq-fe.h:695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-695) · [Адаптер LMX: db.lm2:23415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23415)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_be672b335b628e40"></a>
## `lo_create`

lo_create создает новый большой object, если lobjId не InvalidOid, он указывает OID для (попытки) создания

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `lobjId` | `Oid` | OID, идентифицирующий большой объект PostgreSQL. † |

**Тип результата LMX:** `Oid`.

```c
extern Oid lo_create ( PGconn * conn , Oid lobjId )
```

**Нативный результат:** `Oid`.

**Форма вызова [`lo_create`](../db.lm2#L22794):**

```lm2
db\sql\postgresql_libpq\lo_create(input_conn input_lobjId)
```

<details>
<summary>Подробности из документации библиотеки</summary>

возвращает oid созданного большого object или InvalidOid в случае сбоя

</details>

**Реализация C:** [fe-lobj.c:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-474)

Источник: [fe-lobj.c:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-465) · [libpq-fe.h:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-696) · [Адаптер LMX: db.lm2:22786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22786)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_f215e8ad605065c6"></a>
## `lo_export`

lo_export — экспортирует (инверсию) большой object. возвращает -1 в случае сбоя, 1, если OK

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `lobjId` | `Oid` | OID, идентифицирующий большой объект PostgreSQL. † |
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `int`.

```c
extern int lo_export ( PGconn * conn , Oid lobjId , const char * filename )
```

**Нативный результат:** `int`.

**Форма вызова [`lo_export`](../db.lm2#L22821):**

```lm2
db\sql\postgresql_libpq\lo_export(input_conn input_lobjId input_filename)
```

**Реализация C:** [fe-lobj.c:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-748)

Источник: [fe-lobj.c:742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-742) · [libpq-fe.h:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-704) · [Адаптер LMX: db.lm2:22811](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22811)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_1caf7baff5337260"></a>
## `lo_import`

lo_import — импортирует файл как (инверсный) большой object.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `Oid`.

```c
extern Oid lo_import ( PGconn * conn , const char * filename )
```

**Нативный результат:** `Oid`.

**Форма вызова [`lo_import`](../db.lm2#L22970):**

```lm2
db\sql\postgresql_libpq\lo_import(input_conn input_filename)
```

<details>
<summary>Подробности из документации библиотеки</summary>

возвращает oid этого object в случае успеха, возвращает InvalidOid в случае неудачи

</details>

**Реализация C:** [fe-lobj.c:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-626)

Источник: [fe-lobj.c:617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-617) · [libpq-fe.h:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-702) · [Адаптер LMX: db.lm2:22962](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22962)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_6890e9f26bc40f9e"></a>
## `lo_import_with_oid`

lo_import_with_oid — импортирует файл как (инверсный) большой object. можно указать большой идентификатор object.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `lobjId` | `Oid` | OID, идентифицирующий большой объект PostgreSQL. † |

**Тип результата LMX:** `Oid`.

```c
extern Oid lo_import_with_oid ( PGconn * conn , const char * filename , Oid lobjId )
```

**Нативный результат:** `Oid`.

**Форма вызова [`lo_import_with_oid`](../db.lm2#L23114):**

```lm2
db\sql\postgresql_libpq\lo_import_with_oid(input_conn input_filename input_lobjId)
```

<details>
<summary>Подробности из документации библиотеки</summary>

возвращает oid этого object в случае успеха, возвращает InvalidOid в случае неудачи

</details>

**Реализация C:** [fe-lobj.c:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-641)

Источник: [fe-lobj.c:631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-631) · [libpq-fe.h:703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-703) · [Адаптер LMX: db.lm2:23104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23104)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_be303b7b603bdd67"></a>
## `lo_lseek`

lo_lseek изменить текущее местоположение чтения или записи на большом object

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `fd` | `int` | Дескриптор открытого большого объекта PostgreSQL в рамках соединения. † |
| `offset` | `int` | Смещение в байтах для перемещения курсора большого объекта. † |
| `whence` | `int` | Точка отсчёта смещения: начало, текущая позиция или конец. † |

**Тип результата LMX:** `int`.

```c
extern int lo_lseek ( PGconn * conn , int fd , int offset , int whence )
```

**Нативный результат:** `int`.

**Форма вызова [`lo_lseek`](../db.lm2#L23487):**

```lm2
db\sql\postgresql_libpq\lo_lseek(input_conn input_fd input_offset input_whence)
```

**Реализация C:** [fe-lobj.c:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-344)

Источник: [fe-lobj.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-339) · [libpq-fe.h:693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-693) · [Адаптер LMX: db.lm2:23477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23477)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_cf15bec7a2e71bb0"></a>
## `lo_lseek64`

lo_lseek64 изменить текущее местоположение чтения или записи на большом object

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `fd` | `int` | Дескриптор открытого большого объекта PostgreSQL в рамках соединения. † |
| `offset` | `int64_t` | Смещение в байтах для перемещения курсора большого объекта. † |
| `whence` | `int` | Точка отсчёта смещения: начало, текущая позиция или конец. † |

**Тип результата LMX:** `int64_t`.

```c
extern int64_t lo_lseek64 ( PGconn * conn , int fd , int64_t offset , int whence )
```

**Нативный результат:** `int64_t`.

**Форма вызова [`lo_lseek64`](../db.lm2#L23472):**

```lm2
db\sql\postgresql_libpq\lo_lseek64(input_conn input_fd input_offset input_whence)
```

**Реализация C:** [fe-lobj.c:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-385)

Источник: [fe-lobj.c:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-380) · [libpq-fe.h:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-694) · [Адаптер LMX: db.lm2:23460](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23460)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_e564f94d327dea04"></a>
## `lo_open`

Процедуры доступа к большим object

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `lobjId` | `Oid` | OID, идентифицирующий большой объект PostgreSQL. † |
| `mode` | `int` | Флаги доступа к большому объекту, выбирающие чтение и/или запись. † |

**Тип результата LMX:** `int`.

```c
extern int lo_open ( PGconn * conn , Oid lobjId , int mode )
```

**Нативный результат:** `int`.

**Форма вызова [`lo_open`](../db.lm2#L22836):**

```lm2
db\sql\postgresql_libpq\lo_open(input_conn input_lobjId input_mode)
```

<details>
<summary>Подробности из документации библиотеки</summary>

lo_open открывает существующий большой object.

возвращает file descriptor для использования в последующих вызовах lo_*, в случае неудачи возвращает -1.

</details>

**Реализация C:** [fe-lobj.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-57)

Источник: [fe-lobj.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-49) · [libpq-fe.h:688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-688) · [Адаптер LMX: db.lm2:22826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22826) · [libpq-fe.h:689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-689) · [Адаптер LMX: db.lm2:22826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22826)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_20788dcc76eaf198"></a>
## `lo_read`

lo_read читает len byte большого object в buf

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `fd` | `int` | Дескриптор открытого большого объекта PostgreSQL в рамках соединения. † |
| `buf` | `@char` | Место записи байтов, прочитанных из большого объекта. † |
| `len` | `size_t` | Максимальное число байтов для передачи при чтении или записи большого объекта. † |

**Тип результата LMX:** `int`.

```c
extern int lo_read ( PGconn * conn , int fd , char * buf , size_t len )
```

**Нативный результат:** `int`.

**Форма вызова [`lo_read`](../db.lm2#L23504):**

```lm2
db\sql\postgresql_libpq\lo_read(input_conn input_fd input_buf input_len)
```

<details>
<summary>Подробности из документации библиотеки</summary>

возвращает количество прочитанных byte или -1 в случае ошибки.
CALLER должен был выделить достаточно места для хранения возвращаемого результата

</details>

**Реализация C:** [fe-lobj.c:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-245)

Источник: [fe-lobj.c:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-236) · [libpq-fe.h:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-691) · [Адаптер LMX: db.lm2:23492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23492)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_41757a893ccf2860"></a>
## `lo_tell`

lo_tell возвращает текущее местоположение поиска большого object.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `fd` | `int` | Дескриптор открытого большого объекта PostgreSQL в рамках соединения. † |

**Тип результата LMX:** `int`.

```c
extern int lo_tell ( PGconn * conn , int fd )
```

**Нативный результат:** `int`.

**Форма вызова [`lo_tell`](../db.lm2#L23387):**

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

**Реализация C:** [fe-lobj.c:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-515)

Источник: [fe-lobj.c:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-510) · [libpq-fe.h:697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-697) · [Адаптер LMX: db.lm2:23372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23372)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_94e9269a9d49e41e"></a>
## `lo_tell64`

lo_tell64 возвращает текущее местоположение поиска большого object.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `fd` | `int` | Дескриптор открытого большого объекта PostgreSQL в рамках соединения. † |

**Тип результата LMX:** `int64_t`.

```c
extern int64_t lo_tell64 ( PGconn * conn , int fd )
```

**Нативный результат:** `int64_t`.

**Форма вызова [`lo_tell64`](../db.lm2#L23399):**

```lm2
db\sql\postgresql_libpq\lo_tell64(input_conn input_fd)
```

**Реализация C:** [fe-lobj.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-548)

Источник: [fe-lobj.c:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-543) · [libpq-fe.h:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-698) · [Адаптер LMX: db.lm2:23391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23391)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_b63d35d389fbf0a3"></a>
## `lo_truncate`

lo_truncate усекает существующий большой object до заданного размера.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `fd` | `int` | Дескриптор открытого большого объекта PostgreSQL в рамках соединения. † |
| `len` | `size_t` | Новая длина большого объекта в байтах. † |

**Тип результата LMX:** `int`.

```c
extern int lo_truncate ( PGconn * conn , int fd , size_t len )
```

**Нативный результат:** `int`.

**Форма вызова [`lo_truncate`](../db.lm2#L23542):**

```lm2
db\sql\postgresql_libpq\lo_truncate(input_conn input_fd input_len)
```

<details>
<summary>Подробности из документации библиотеки</summary>

возвращает 0 в случае успеха возвращает -1 в случае неудачи

</details>

**Реализация C:** [fe-lobj.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-131)

Источник: [fe-lobj.c:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-123) · [libpq-fe.h:699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-699) · [Адаптер LMX: db.lm2:23532](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23532)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_4e08eab15b69b572"></a>
## `lo_truncate64`

lo_truncate64 усекает существующий большой object до заданного размера.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `fd` | `int` | Дескриптор открытого большого объекта PostgreSQL в рамках соединения. † |
| `len` | `int64_t` | Новая длина большого объекта в байтах. † |

**Тип результата LMX:** `int`.

```c
extern int lo_truncate64 ( PGconn * conn , int fd , int64_t len )
```

**Нативный результат:** `int`.

**Форма вызова [`lo_truncate64`](../db.lm2#L23455):**

```lm2
db\sql\postgresql_libpq\lo_truncate64(input_conn input_fd input_len)
```

<details>
<summary>Подробности из документации библиотеки</summary>

возвращает 0 в случае успеха возвращает -1 в случае неудачи

</details>

**Реализация C:** [fe-lobj.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-195)

Источник: [fe-lobj.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-187) · [libpq-fe.h:700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-700) · [Адаптер LMX: db.lm2:23445](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23445)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_a2ba3fefd354c8f1"></a>
## `lo_unlink`

lo_unlink удалить файл

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `lobjId` | `Oid` | OID, идентифицирующий большой объект PostgreSQL. † |

**Тип результата LMX:** `int`.

```c
extern int lo_unlink ( PGconn * conn , Oid lobjId )
```

**Нативный результат:** `int`.

**Форма вызова [`lo_unlink`](../db.lm2#L22806):**

```lm2
db\sql\postgresql_libpq\lo_unlink(input_conn input_lobjId)
```

**Реализация C:** [fe-lobj.c:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-589)

Источник: [fe-lobj.c:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-583) · [libpq-fe.h:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-701) · [Адаптер LMX: db.lm2:22798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22798)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_5ee0d41b18ff9158"></a>
## `lo_write`

lo_write записать len byte buf в большой object fd

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conn` | `@PGconn` | Соединение с PostgreSQL и состояние его протокола. † |
| `fd` | `int` | Дескриптор открытого большого объекта PostgreSQL в рамках соединения. † |
| `buf` | `const: @char` | Исходные байты для записи в большой объект. † |
| `len` | `size_t` | Максимальное число байтов для передачи при чтении или записи большого объекта. † |

**Тип результата LMX:** `int`.

```c
extern int lo_write ( PGconn * conn , int fd , const char * buf , size_t len )
```

**Нативный результат:** `int`.

**Форма вызова [`lo_write`](../db.lm2#L23440):**

```lm2
db\sql\postgresql_libpq\lo_write(input_conn input_fd input_buf input_len)
```

<details>
<summary>Подробности из документации библиотеки</summary>

возвращает количество записанных byte или -1 в случае ошибки.

</details>

**Реализация C:** [fe-lobj.c:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-295)

Источник: [fe-lobj.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Ffe-lobj.c&lang=ru#line-288) · [libpq-fe.h:692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-692) · [Адаптер LMX: db.lm2:23428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-23428)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_b00b64568a124534"></a>
## `pg_char_to_encoding`

=== в encnames.c ===

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `name` | `const: @char` | Имя кодировки для преобразования в идентификатор кодировки PostgreSQL. † |

**Тип результата LMX:** `int`.

```c
extern int pg_char_to_encoding ( const char * name )
```

**Нативный результат:** `int`.

**Форма вызова [`pg_char_to_encoding`](../db.lm2#L22538):**

```lm2
db\sql\postgresql_libpq\pg_char_to_encoding(input_name)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Поиск кодировки по имени кодировки

Возвращает кодировку ID или -1, если она не распознана.

</details>

**Реализация C:** [encnames.c:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Fcommon%2Fencnames.c&lang=ru#line-552)

Источник: [encnames.c:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Fcommon%2Fencnames.c&lang=ru#line-546) · [libpq-fe.h:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-819) · [Адаптер LMX: db.lm2:22532](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22532) · [libpq-fe.h:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-821) · [Адаптер LMX: db.lm2:22532](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22532)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_8efc0e1eb3dfa629"></a>
## `pg_encoding_to_char`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoding` | `int` | Идентификатор кодировки PostgreSQL для трактовки текста. † |

**Тип результата LMX:** `const: @char`.

```c
extern const char * pg_encoding_to_char ( int encoding )
```

**Нативный результат:** `const char *`.

**Форма вызова [`pg_encoding_to_char`](../db.lm2#L22603):**

```lm2
db\sql\postgresql_libpq\pg_encoding_to_char(input_encoding)
```

**Реализация C:** [encnames.c:590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Fcommon%2Fencnames.c&lang=ru#line-590)

Источник: [libpq-fe.h:822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-822) · [Адаптер LMX: db.lm2:22598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22598)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)


<a id="method-capi_3db551cead9666fa"></a>
## `pg_valid_server_encoding_id`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `encoding` | `int` | Идентификатор кодировки PostgreSQL для трактовки текста. † |

**Тип результата LMX:** `int`.

```c
extern int pg_valid_server_encoding_id ( int encoding )
```

**Нативный результат:** `int`.

**Форма вызова [`pg_valid_server_encoding_id`](../db.lm2#L22594):**

```lm2
db\sql\postgresql_libpq\pg_valid_server_encoding_id(input_encoding)
```

**Реализация C:** [encnames.c:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Fcommon%2Fencnames.c&lang=ru#line-516)

Источник: [libpq-fe.h:823](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpostgresql%2Fsrc%2Finterfaces%2Flibpq%2Flibpq-fe.h&lang=ru#line-823) · [Адаптер LMX: db.lm2:22589](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-22589)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PostgreSQL](https://ru.wikipedia.org/wiki/PostgreSQL) · [Репозиторий: postgresql-libpq](https://git.postgresql.org/gitweb/?p=postgresql.git)
